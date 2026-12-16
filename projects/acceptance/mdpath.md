# MDPATH browser resolver acceptance

## Promise and scope

Resolve a named element in supplied Markdown and return the element and its source lines.

[Source quickstart and license](../mdpath/README.md) · [Native adapter tests](../mdpath/web/adapter/src/lib.rs) · [Public workbench](https://giodl73-repo.github.io/MDKIT/mdpath/)

Run from the repository root:

    cargo test --locked --manifest-path projects/mdpath/web/adapter/Cargo.toml --lib

## Verification

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
| --- | --- | --- | --- |
| One useful task | Load Named figure and select Resolve in Rust. | Source lines and the resolved element appear. | Native resolver fixture and live browser recovery check passed. |
| One failure and recovery | Run Stale numeric address, then reload and resolve Named figure. | `NumericUriStale` is visible, and the corrected request clears the diagnostic. | The [live recovery check](https://github.com/giodl73-repo/NETWORK/blob/main/tools/check-workbench-recovery.cjs) passed at 390 CSS pixels. |
| Delivery-specific check | Run the locked browser adapter unit tests. | The portable adapter enforces bounds and preserves native diagnostics. | All 6 tests passed. |

Tested revision: 3cc962822fa853feb675b651355ab819a738bf26
Environment and tool versions: Windows, locked Cargo dependencies.
Reviewer and review date: Automated verification run by Codex, December 9, 2026.
Decision and open evidence: The listed fixtures passed. This record applies to the named workflow and tested revision.

## Field notes handoff

Use the synthetic field notes from the [NETWORK document walkthrough](https://giodl73-repo.github.io/NETWORK/journeys.html#mdview).
Resolve `md://field-notes.source.md#observations` in MDPATH, then place the
same Markdown source in a folder by itself for MDCROP. The whole Markdown
file is the handoff. MDCROP uses it to select source units for the
task and budget.

From the MDKIT checkout, run the receiver with the fixture folder:

    cargo run --locked --manifest-path projects/mdcrop/crates/mdcrop-cli/Cargo.toml -- pack --root <fixture-folder> --task "water level observations" --budget 1200

The [live MDPATH build receipt](https://giodl73-repo.github.io/MDKIT/mdpath/provenance.json)
records source commit `354bd0be8acc4ad625a236101622f58dc7061c0e`, whose tree
`567ba88b8c67c4164347bd5885d40908af58cf31` matches `projects/mdpath`
at MDKIT revision `5201c1a297459c0bcd144c2bd9b2d7ed155999fb`.
The deployed build uses Rust 1.95.0 and wasm-bindgen 0.2.127.

MDCROP returned three source units, including the Observations heading and
the steady-water-level sentence. Each unit retained `field-notes.source.md`
and SHA-256 `11d06885b2dc8da376e4244eecc8bfe7b6a11c9b68dc251c64d61235cc91f66a`.
The packet estimated 13 tokens within the requested budget of 1,200.
The locked MDPATH adapter suite passed all six tests on this checkout.

In the live mobile Chromium check on 2026-12-13, the stale numeric fixture
returned `NumericUriStale` and disabled the resolved-text download. The field
notes address resolved after correction and displayed its source lines. The
resolved-text download matched the native report and the original Markdown
download matched the shared fixture. Reproduce with TRACKER's
`node scripts/check-workbench-ux.cjs <path-to-playwright>` using Playwright
1.63.0 at 390 by 844 CSS pixels.

## Published runtime replay

At MDKIT `00480767f941b118aa682b0b9bd343ce7f56211d`, the [published receipt](https://giodl73-repo.github.io/MDKIT/mdpath/provenance.json) matched the exact project tree. The source ZIP, WASM, and JavaScript matched their SHA-256 digests. TRACKER's `scripts/check-workbench-ux.cjs` passed at 390 × 844 and 1280 × 900 CSS pixels.
