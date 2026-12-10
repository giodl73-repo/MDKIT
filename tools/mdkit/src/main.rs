use anyhow::{bail, Context, Result};
use clap::{Parser, Subcommand};
use proof_lib::compile::compile_file;
use proof_lib::compile_types::ViolationSeverity;
use proof_lib::lint::load_config_for_path;
use proof_lib::publish::markdown_to_html_document;
use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};
use tempfile::{tempdir, NamedTempFile};

#[derive(Parser)]
#[command(version, about)]
struct Cli {
    #[command(subcommand)]
    command: Command,
}

#[derive(Subcommand)]
enum Command {
    /// Build a Markdown guide as HTML
    Build {
        /// Markdown source file
        source: PathBuf,
        /// Output path (defaults to the source directory and a .html extension)
        #[arg(short, long)]
        output: Option<PathBuf>,
    },
}

fn main() -> Result<()> {
    match Cli::parse().command {
        Command::Build { source, output } => {
            let output = output.unwrap_or_else(|| default_output(&source));
            build(&source, &output)?;
            println!("{}", output.display());
        }
    }
    Ok(())
}

fn default_output(source: &Path) -> PathBuf {
    let stem = source.with_extension("");
    if stem
        .extension()
        .is_some_and(|extension| extension == "source")
    {
        return stem.with_extension("html");
    }
    source.with_extension("html")
}

fn build(source: &Path, output: &Path) -> Result<()> {
    if source
        .extension()
        .is_none_or(|extension| !extension.eq_ignore_ascii_case("md"))
    {
        bail!("expected a Markdown source (.md): {}", source.display());
    }
    let metadata = fs::metadata(source)
        .with_context(|| format!("opening Markdown source {}", source.display()))?;
    if !metadata.is_file() {
        bail!("expected a Markdown file: {}", source.display());
    }
    let source_path = source.canonicalize()?;
    match fs::symlink_metadata(output) {
        Ok(metadata) => {
            if !metadata.is_file() {
                bail!("output must be a regular file: {}", output.display());
            }
            if output.canonicalize()? == source_path {
                bail!("output path is the Markdown source: {}", source.display());
            }
        }
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => {}
        Err(error) => return Err(error).with_context(|| format!("checking {}", output.display())),
    }

    let root = std::env::current_dir().context("reading the project directory")?;
    let config = load_config_for_path(&root, &None)?;
    let staging = tempdir().context("creating a temporary directory for PROOF")?;
    let markdown_path = staging.path().join("compiled.md");
    let result = compile_file(source, &markdown_path, &root, &config)
        .with_context(|| format!("compiling {}", source.display()))?;
    let mut failed = false;
    for violation in result.violations {
        let severity = match violation.severity {
            ViolationSeverity::Error => {
                failed = true;
                "error"
            }
            ViolationSeverity::Warning => "warning",
        };
        eprintln!(
            "{}:{}: {} [{}] {}",
            source.display(),
            violation.source_line,
            severity,
            violation.code,
            violation.message
        );
    }
    if failed {
        bail!("PROOF rejected {}", source.display());
    }
    let markdown = fs::read_to_string(markdown_path).context("reading Markdown from PROOF")?;
    let title = source
        .file_stem()
        .and_then(|stem| stem.to_str())
        .unwrap_or("proof document");
    let html = markdown_to_html_document(&markdown, title);
    let parent = output
        .parent()
        .filter(|path| !path.as_os_str().is_empty())
        .unwrap_or_else(|| Path::new("."));
    let mut staged_html = NamedTempFile::new_in(parent)
        .with_context(|| format!("staging HTML in {}", parent.display()))?;
    staged_html
        .write_all(html.as_bytes())
        .with_context(|| format!("writing HTML for {}", output.display()))?;
    staged_html
        .persist(output)
        .with_context(|| format!("publishing HTML to {}", output.display()))?;
    Ok(())
}
