# MDVIEW suite acceptance

## Promise and scope

- Project and owner: MDVIEW suite, reviewed by the [host panel](../.roles/ROLE.md) with PROOF owning compilation behavior.
- Intended user and task: A maintainer builds one guide from Markdown and can identify the current HTML output.
- Starting point: The [existing PROOF walkthrough](guides/proof-rendering.source.md) and a locked PROOF build.
- Scope: The first shared CLI workflow. The cross-tool export workflow remains planned in the [product plan](../PRODUCT_PLAN.md#mdview-document-suite).

## Verification

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Run the proposed guide build command from the suite plan on the bundled guide. | One HTML artifact is produced at the selected path and matches the reference PROOF build. | Pending |
| One failure and recovery | Build into an existing output path with a mistyped source. Then retry with the bundled guide path. | The first command exits nonzero and preserves the prior output. The corrected command succeeds and reports its artifact. | Pending |
| Native compatibility | Replay the owning PROOF workflow using the same fixture and locked version. | The suite output matches PROOF and the native CLI retains its existing behavior. | Pending |
| Guide usability | Ask a fresh reader to follow the linked walkthrough and recover from a mistyped path. | The reader can identify the current output and recover using the written instructions. | Pending |

Tested revision: Pending
Reviewer and review date: Pending
Decision and open evidence: Planned suite workflow. The prior PROOF replay is recorded in the [PROOF acceptance record](../projects/acceptance/proof.md). The shared CLI checks await implementation.
