# PROOF membership and acceptance

The host owns this record. Follow the [project entry point](../proof/README.md)
and use the project review panel for verification and readiness decisions.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Render the bundled task guide with the locked PROOF HTML command. | One file compiles and the HTML preserves the section order and command block. | The locked Rust 1.95.0 replay produced one HTML file with the expected headings and command block. |
| One failure and recovery | Compile with a missing source, then retry with the documented path. | The previous HTML remains until the corrected compile reproduces the output. | The missing source produced no output and returned exit 0. The prior HTML remained in place. Restoring the documented source reproduced the same HTML SHA-256. |

Tested revision: 0ac01cf37448235360910def1d8e31c6288780b5
Environment and tool versions: Windows, Rust 1.95.0, locked PROOF CLI. Recovered SHA-256 a6c6f86e043dabf110a0f62b99c48181d72dfb341cfa6b6c9126a89c53faf3be.
Reviewer and review date: Integrating agent, 2026-12-09.
Decision and open evidence: The formatting and recovery replay passed. Fresh-reader validation remains pending.

## Browser readiness

The [launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=PROOF)
reports readiness after the first native check renders and makes HTML and
JSON available. The [embedded browser test](../proof/tests/browser/launcher-readiness.spec.js)
blocks WASM startup, retries by keyboard, and verifies that an oversized
draft disables generated exports while Markdown remains available.
Restoring the original draft reproduces the HTML bytes.

## Release source and toolchain

The workbench links to its [committed source ZIP](https://giodl73-repo.github.io/MDKIT/proof/source.zip)
and [build receipt](https://giodl73-repo.github.io/MDKIT/proof/provenance.json).
The receipt records the staged commit and tree, Rust and wasm-bindgen
versions, and SHA-256 hashes for the ZIP, WASM, and JavaScript bindings.
The host release checks that the build used its clean staged tree. The
browser suite downloads the published paths from the staged site and
checks their hashes against the receipt.

## Published runtime replay

At MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`, the [published receipt](https://giodl73-repo.github.io/MDKIT/proof/provenance.json) matched the exact project tree. The source ZIP, WASM, and JavaScript matched their SHA-256 digests. TRACKER's `scripts/check-workbench-ux.cjs` passed at 390 × 844 and 1280 × 900 CSS pixels.
