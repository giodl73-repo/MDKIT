use std::fs;
use std::path::Path;
use std::process::{Command, Output};

const GUIDE: &str = "# Guide\n\nA short guide.\n";

fn mdkit(root: &Path) -> Command {
    let mut command = Command::new(env!("CARGO_BIN_EXE_mdkit"));
    command.current_dir(root).arg("build");
    command
}

fn assert_built(result: Output, output: &str) {
    assert!(result.status.success(), "{result:?}");
    let reported = String::from_utf8(result.stdout).unwrap();
    assert_eq!(Path::new(reported.trim()), Path::new(output));
}

#[test]
fn builds_next_to_the_source_or_at_an_explicit_output() {
    let root = tempfile::tempdir().unwrap();
    fs::create_dir(root.path().join("guides")).unwrap();
    fs::write(root.path().join("guides/guide.v1.source.md"), GUIDE).unwrap();
    let result = mdkit(root.path())
        .arg("guides/guide.v1.source.md")
        .output()
        .unwrap();
    let expected = Path::new("guides").join("guide.v1.html");
    assert_built(result, expected.to_str().unwrap());
    let html = fs::read_to_string(root.path().join(expected)).unwrap();
    assert!(html.contains("<h1>Guide</h1>"));

    let result = mdkit(root.path())
        .args(["guides/guide.v1.source.md", "-o", "custom output.html"])
        .output()
        .unwrap();
    assert_built(result, "custom output.html");
    assert_eq!(
        fs::read_to_string(root.path().join("custom output.html")).unwrap(),
        html
    );
}

#[test]
fn preserves_the_previous_output_until_a_build_succeeds() {
    let root = tempfile::tempdir().unwrap();
    let source = root.path().join("guide.source.md");
    let output = root.path().join("guide.html");
    fs::write(&output, "previous artifact").unwrap();
    fs::write(
        &source,
        "# Invalid\n\n```proof:tree kind=taxonomy source=md://missing.md\n```\n",
    )
    .unwrap();

    for (name, diagnostic) in [
        ("typo.source.md", "opening Markdown source"),
        ("guide.source.md", "PROOF rejected"),
    ] {
        let result = mdkit(root.path())
            .args([name, "-o", "guide.html"])
            .output()
            .unwrap();
        assert!(!result.status.success(), "{result:?}");
        assert!(result.stdout.is_empty());
        assert!(
            String::from_utf8_lossy(&result.stderr).contains(diagnostic),
            "{result:?}"
        );
        assert_eq!(fs::read_to_string(&output).unwrap(), "previous artifact");
    }

    fs::write(&source, GUIDE).unwrap();
    assert_built(
        mdkit(root.path()).arg("guide.source.md").output().unwrap(),
        "guide.html",
    );
    assert!(fs::read_to_string(&output)
        .unwrap()
        .contains("<h1>Guide</h1>"));
}

#[test]
fn rejects_source_collision_and_unwritable_destination() {
    let root = tempfile::tempdir().unwrap();
    let source = root.path().join("guide.md");
    fs::write(&source, GUIDE).unwrap();
    for output in ["./guide.md", "missing-dir/guide.html"] {
        let result = mdkit(root.path())
            .args(["guide.md", "-o", output])
            .output()
            .unwrap();
        assert!(!result.status.success(), "{result:?}");
        assert!(result.stdout.is_empty());
        assert_eq!(fs::read_to_string(&source).unwrap(), GUIDE);
    }
    assert!(!root.path().join("missing-dir").exists());
}

#[test]
fn parallel_builds_can_publish_to_independent_outputs() {
    let root = tempfile::tempdir().unwrap();
    fs::write(root.path().join("guide.source.md"), GUIDE).unwrap();
    let mut first = mdkit(root.path())
        .args(["guide.source.md", "-o", "first.html"])
        .spawn()
        .unwrap();
    let mut second = mdkit(root.path())
        .args(["guide.source.md", "-o", "second.html"])
        .spawn()
        .unwrap();
    assert!(first.wait().unwrap().success());
    assert!(second.wait().unwrap().success());
    let first = fs::read_to_string(root.path().join("first.html")).unwrap();
    let second = fs::read_to_string(root.path().join("second.html")).unwrap();
    assert_eq!(first, second);
}

#[cfg(windows)]
#[test]
fn preserves_existing_artifact_when_windows_refuses_replacement() {
    use std::os::windows::fs::OpenOptionsExt;

    let root = tempfile::tempdir().unwrap();
    let output = root.path().join("guide.html");
    fs::write(root.path().join("guide.source.md"), GUIDE).unwrap();
    fs::write(&output, "previous artifact").unwrap();
    let locked = fs::OpenOptions::new()
        .read(true)
        .share_mode(1) // FILE_SHARE_READ, without FILE_SHARE_DELETE.
        .open(&output)
        .unwrap();

    let result = mdkit(root.path()).arg("guide.source.md").output().unwrap();
    assert!(!result.status.success(), "{result:?}");
    assert!(result.stdout.is_empty());
    assert!(String::from_utf8_lossy(&result.stderr).contains("publishing HTML"));
    assert_eq!(fs::read_to_string(&output).unwrap(), "previous artifact");
    drop(locked);

    assert_built(
        mdkit(root.path()).arg("guide.source.md").output().unwrap(),
        "guide.html",
    );
    assert!(fs::read_to_string(&output)
        .unwrap()
        .contains("<h1>Guide</h1>"));
}
