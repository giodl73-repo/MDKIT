# MDPATH browser resolver acceptance

## Promise and scope

Resolve a named element in supplied Markdown and return the element and its source lines.

[Source quickstart and license](../mdpath/README.md) · [Native adapter tests](../mdpath/web/adapter/src/lib.rs) · [Public workbench](https://giodl73-repo.github.io/MDVIEW/mdpath/)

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
