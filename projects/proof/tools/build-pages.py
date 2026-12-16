"""Build PROOF's bounded Markdown workbench from its native Rust core."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)


def command_text(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def write_provenance(output, version):
    commit = command_text("git", "rev-parse", "HEAD")
    prefix = command_text("git", "rev-parse", "--show-prefix").rstrip("/")
    tree = command_text("git", "rev-parse", f"{commit}:{prefix}" if prefix else f"{commit}^{{tree}}")
    dirty = bool(command_text("git", "status", "--porcelain", "--untracked-files=no", "--", "."))
    archive = output / "source.zip"
    repo = command_text("git", "rev-parse", "--show-toplevel")
    run("git", "-C", repo, "-c", "core.autocrlf=false", "archive", "--format=zip", "-o", str(archive), tree)
    with ZipFile(archive) as source:
        if not {"Cargo.lock", "LICENSE", "web/index.html"}.issubset(source.namelist()):
            raise ValueError("Source archive is missing required build or license files")
    paths = ("source.zip", "pkg/proof_web_bg.wasm", "pkg/proof_web.js")
    receipt = {
        "schema": "proof.pages-build.v1",
        "commit": commit,
        "tree": tree,
        "dirty": dirty,
        "rust": command_text("rustc", "--version"),
        "bindings": version,
        "sha256": {path: hashlib.sha256((output / path).read_bytes()).hexdigest() for path in paths},
    }
    (output / "provenance.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("dist/PROOF"))
    args = parser.parse_args()
    output = args.output.resolve()
    if output == ROOT / "dist" or ROOT / "dist" not in output.parents:
        raise ValueError("Output must be a directory inside dist")
    version = subprocess.check_output(["wasm-bindgen", "--version"], text=True).strip()
    if version != "wasm-bindgen 0.2.127":
        raise ValueError(f"Expected wasm-bindgen 0.2.127, found {version}")
    run("cargo", "build", "--locked", "--release", "--target", "wasm32-unknown-unknown", "-p", "proof-web", "--lib", "--features", "wasm")
    metadata = json.loads(subprocess.check_output(["cargo", "metadata", "--no-deps", "--format-version", "1"], cwd=ROOT))
    wasm = Path(metadata["target_directory"]) / "wasm32-unknown-unknown/release/proof_web.wasm"
    output.mkdir(parents=True, exist_ok=True)
    run("wasm-bindgen", str(wasm), "--target", "web", "--out-dir", str(output / "pkg"))
    for name in ("index.html", "style.css", "app.js", "worker.js"):
        shutil.copy2(ROOT / "web" / name, output / name)
    shutil.copy2(ROOT / "LICENSE", output / "LICENSE")
    write_provenance(output, version)
    (output / ".nojekyll").touch()
    size = sum(path.stat().st_size for path in output.rglob("*") if path.is_file())
    if size >= 5_000_000:
        raise ValueError("Explorer exceeds its 5 MB delivery budget")
    print(f"Pages explorer: {size:,} bytes at {output}")


if __name__ == "__main__":
    main()
