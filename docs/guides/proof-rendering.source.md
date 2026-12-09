---
title: Render a task guide with PROOF
---

# Render a task guide with PROOF

Turn this Markdown guide into an HTML page you can open locally and inspect.

## Start here

Use a checkout of MDVIEW with Git and Rust 1.95.0 installed. Run the commands
from the MDVIEW root. This file, `docs/guides/proof-rendering.source.md`, is the
sample input. The first build may need to fetch Rust dependencies.

## Complete the task

Run this from the MDVIEW root. Cargo builds PROOF, then passes the arguments
after `--` to the compiler.

```sh
cargo +1.95.0 run --locked --manifest-path projects/proof/Cargo.toml --bin proof -- compile docs/guides/proof-rendering.source.md --target html -o guide.html
```

## Check the result

Open `guide.html` in your browser. Look for the title **Render a task guide with
PROOF**, the four task sections in order, and the commands displayed as code
blocks. The HTML file is the rendered artifact. Edit the Markdown source and
rerun the command to revise it.

## Recover from a missing input

If PROOF prints `no .source.md files found`, check the input path and your
working directory. PROOF can exit successfully without compiling a file.
An existing `guide.html` still contains the previous result in that case.
Rerun with `docs/guides/proof-rendering.source.md` as the input, confirm that
PROOF reports one compiled file, and reopen the output before sharing it.
