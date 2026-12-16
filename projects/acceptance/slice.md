# SLICE membership and acceptance

Open the [shared launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=SLICE)
or the [standalone query playground](https://giodl73-repo.github.io/MDKIT/slice/).
The [project README](../slice/README.md) describes the native query engine.

| Check | Fixture and observed outcome |
|---|---|
| First useful result | Run the bundled expression against its sample records. The launcher reports readiness when the matching rows and canonical report are available. |
| Startup recovery | Force a WASM fetch failure and retry by keyboard. The launcher reports the failure and then reports readiness after a successful query. |
| Query recovery | Submit an incomplete expression. The native diagnostic appears and stale export is disabled. Reset and run to recover the initial report byte for byte. |

The [embedded test](../slice/tests/browser/launcher-readiness.spec.js)
covers readiness and recovery. The [published provenance](https://giodl73-repo.github.io/MDKIT/slice/provenance.json)
identifies the staged source.

## Published launcher replay

On December 15, 2026, Chromium via Playwright 1.58.2 exercised SLICE in the
published NETWORK launcher at 390 × 844 CSS pixels. An injected HTTP 503
on the WASM request produced the launcher startup error and disabled report
download. Removing the failure and pressing Enter on Retry restored readiness.
The bundled selector `status eq 'ready' and score ge 6` returned two matches.

Submitting `(` by keyboard returned the native diagnostic
`expected field path at byte 1`, hid the previous rows, and kept report
download disabled. Keyboard reset and rerun restored the initial report
byte for byte. The standalone route downloaded the same bytes with SHA-256
`dcc399d1062cbc212418eb5d308535c76b4afae66ff8a206069954046f457e1f`.

The published receipt names staged commit
`fe2a85863faed2cdddfe69ce81db2b2cff979f67`, Rust 1.95.0, and wasm-bindgen
0.2.127. All 109 files in the published [source ZIP](https://giodl73-repo.github.io/MDKIT/slice/source.zip)
matched the corresponding files under `projects/slice` at revision
`563d9818325e28dfd09ad6b77d6de8a85a7674b2` byte for byte.
From `projects/slice` at that revision,
`cargo test --locked --workspace --all-features` passed all 45 tests.

## Current fixture acceptance

| Requirement | Fixture and steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Run the bundled selector `status eq 'ready' and score ge 6` and download its report. | The query returns the matching rows. | The selector returned two matches. |
| One failure and recovery | Submit the incomplete selector `(`, then reset and rerun by keyboard. | The prior matches and report disappear and reset recovers the initial bytes. | The engine reported `expected field path at byte 1`, disabled export, and restored the report after reset. |

Tested revision: MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`.
Reviewer and review date: Automated Chromium replay, December 16, 2026 UTC.
Decision and open evidence: The launcher reported the injected WASM startup failure, kept the download disabled, and recovered the exact standalone export after keyboard retry. This acceptance covers the shipped fixture.

At MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`, the [published receipt](https://giodl73-repo.github.io/MDKIT/slice/provenance.json) matched the exact project tree. The source ZIP, WASM, and JavaScript matched their SHA-256 digests. TRACKER's `scripts/check-workbench-ux.cjs` passed at 390 × 844 and 1280 × 900 CSS pixels.
