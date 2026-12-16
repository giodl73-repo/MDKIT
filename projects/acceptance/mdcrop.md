# MDCROP membership and acceptance

Open the [shared launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=MDCROP)
or the [standalone workbench](https://giodl73-repo.github.io/MDKIT/mdcrop/).
The [project README](../mdcrop/README.md) describes the native selection task.

| Check | Fixture and observed outcome |
|---|---|
| First useful result | The default fixture selects three notes and excludes one. Readiness follows the rendered, downloadable native report. |
| Startup recovery | Force the WASM download to fail. The launcher reports the error. Keyboard retry restores the selection and export. |
| Invalid budget and reset | Submit a zero budget. The workbench reports the allowed range and keeps previous exports disabled. Reset and explore to obtain the identical canonical report. |

The [embedded test](../mdcrop/tests/browser/launcher-readiness.spec.js)
covers the readiness protocol and recovery. The
[published provenance](https://giodl73-repo.github.io/MDKIT/mdcrop/provenance.json)
identifies the staged revision. The release build checks canonical
native-to-WASM parity across the existing 1,024-case control matrix.

## Published launcher replay

On December 15, 2026, Chromium via Playwright 1.58.2 exercised the published
NETWORK launcher at 390 × 844 CSS pixels. An injected HTTP 503 on the WASM
request caused a startup error and kept export disabled. Removing the
failure and pressing Enter on Retry restored readiness. The default report
selected three notes and excluded one.

Submitting a zero budget reported `budget must be from 1 to 256.`, hid
the previous results, and kept report download disabled. Keyboard reset and
rerun recovered the initial canonical report byte for byte. The standalone
route downloaded the same report with SHA-256
`6299901ec48728ca4f01ccdba7ab415ceda27734834754b5a874d60efa7a5677`.

The published receipt names staged commit
`26001a4efd808c66b83a8a1273966943c6d5ef30`, Rust 1.95.0, and wasm-bindgen
0.2.127. All 175 files in the [published source ZIP](https://giodl73-repo.github.io/MDKIT/mdcrop/source.zip)
matched the corresponding files under `projects/mdcrop` at MDKIT revision
`c8216cb35ca3f89242acbea4295223723631daa8` byte for byte.

## Current fixture acceptance

| Requirement | Fixture and steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Use the default note-selection fixture and download its report. | The fixture selects three notes and excludes one. | The downloaded report recorded three selected notes and one exclusion. |
| One failure and recovery | Set the budget to zero, submit, then reset and rerun by keyboard. | The invalid budget clears stale results and reset restores the original canonical report. | The native diagnostic reported that budget must be from 1 to 256. The export stayed disabled and reset restored the exact bytes. |

Tested revision: MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`.
Reviewer and review date: Automated Chromium replay, December 16, 2026 UTC.
Decision and open evidence: The launcher reported the injected WASM startup failure, kept the download disabled, and recovered the exact standalone export after keyboard retry. This acceptance covers the shipped fixture.

At MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`, the [published receipt](https://giodl73-repo.github.io/MDKIT/mdcrop/provenance.json) matched the exact project tree. The source ZIP, WASM, and JavaScript matched their SHA-256 digests. TRACKER's `scripts/check-workbench-ux.cjs` passed at 390 × 844 and 1280 × 900 CSS pixels.
