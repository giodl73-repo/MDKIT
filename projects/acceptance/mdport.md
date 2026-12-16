# MDPORT membership and acceptance

Open the [shared launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=MDPORT)
or the [standalone inspector](https://giodl73-repo.github.io/MDKIT/mdport/).
The [project README](../mdport/README.md) describes the record format and native inspector.

| Check | Fixture and observed outcome |
|---|---|
| First useful result | Inspect the bundled record. The launcher reports readiness after the compact export is available. The export contains two ordered sections and two references. |
| Startup recovery | Force a WASM fetch failure and retry by keyboard. The launcher reports the startup failure and then readiness after the report is restored. |
| Extension preservation | Add an unknown extension, submit, and inspect the warning. The compact export is disabled and the original input remains downloadable. Reset and inspect to reproduce the first compact export byte for byte. |

The [embedded test](../mdport/tests/browser/launcher-readiness.spec.js)
covers readiness and recovery. The [published provenance](https://giodl73-repo.github.io/MDKIT/mdport/provenance.json)
identifies the staged source.

## Published launcher replay

On December 15, 2026, Chromium via Playwright 1.58.2 exercised the published
NETWORK launcher at 390 × 844 CSS pixels. The MDPORT WASM request returned an
injected HTTP 503. The launcher reported that MDPORT could not start and the
compact export stayed disabled. After removing the failure, pressing Enter
on Retry produced the first usable result and the launcher reported
`MDPORT is ready.` The compact JSON contained two sections and two references.

Adding an unknown extension and pressing Enter on Inspect surfaced the
extension warning. The compact export stayed disabled and the original
download retained the input record including the extension. Keyboard reset
and inspection restored the initial compact JSON byte for byte, with
SHA-256 `aff06ffbcd6eb4b33a527815a47267a5992ba467c782475e81d89c0f85f0567c`.

The published receipt identifies staged commit
`0c0c6e1b0f14841167bbecd4c3afae7cdb6d95f1`, Rust 1.95.0, and wasm-bindgen
0.2.127. All 59 files in the published [source ZIP](https://giodl73-repo.github.io/MDKIT/mdport/source.zip)
matched the corresponding files under `projects/mdport` at MDKIT revision
`7c74fe5` byte for byte.

From `projects/mdport` at that revision,
`cargo test --locked --workspace --all-features` passed all 14 tests.

## Current fixture acceptance

| Requirement | Fixture and steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Inspect the bundled record and download the compact JSON. | The record preserves its sections and references. | The compact export included two ordered sections and two references. |
| One failure and recovery | Add an unknown extension, inspect, then reset and inspect again by keyboard. | The compact export is disabled while the original record remains downloadable. | The original download retained the extension. After reset the compact JSON matched the initial bytes. |

Tested revision: MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`.
Reviewer and review date: Automated Chromium replay, December 16, 2026 UTC.
Decision and open evidence: The launcher reported the injected WASM startup failure, kept the download disabled, and recovered the exact standalone export after keyboard retry. This acceptance covers the shipped fixture.

At MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`, the [published receipt](https://giodl73-repo.github.io/MDKIT/mdport/provenance.json) matched the exact project tree. The source ZIP, WASM, and JavaScript matched their SHA-256 digests. TRACKER's `scripts/check-workbench-ux.cjs` passed at 390 × 844 and 1280 × 900 CSS pixels.
