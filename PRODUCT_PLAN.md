# MDVIEW product plan

Document references, selectors, portable bundles, and validation.

1. Preserve the existing project workspaces, contracts, and review and license records.
2. Use the shared catalog and browser navigation for active project workbenches and their build guides.
3. Verify new shared features through existing consumers so the workspace can evolve with independent project entry points.

Preserve the native CLIs and their file and query contracts. Keep domain ranking and scenario behavior in consumers. Keep governance and public release claims tied to the evidence in the [active wave](context/waves/2026-12-08-portfolio-foundation/WAVE.md).

## MDVIEW document suite

Give readers and maintainers one entry point for working with documents
across the suite. Organize the CLI around tasks and use the owning tools
for their native operations.

| Tool | Owns |
|---|---|
| MDPATH | Resolve a stable document address to its source element. |
| MDCROP | Select a bounded portion of a document or corpus. |
| PROOF | Validate and compile source documents into publishable formats. |
| MDPORT | Carry document context, metadata, and provenance between consumers. |
| SLICE | Query and filter structured records and artifact views. |

### First workflow: build a guide

The proposed entry point is:

    mdview guide build docs/guides/proof-rendering.source.md --format html --output guide.html

Accept one explicit source and output. Call PROOF for compilation. Report
the output path and actual result. A missing source, rejected input, or
failed write must return a nonzero exit and preserve any prior output.
A later successful build must make the newly generated artifact identifiable.
Use the existing PROOF walkthrough as the reference fixture and CHARTER
GUIDE for the authoring and reader-review method.

### Next workflow: resolve, select, and export

Prove one handoff from an MDPATH reference through MDCROP selection to a
portable MDPORT bundle. Verify the selected content, original source
identity, and one existing consumer. Use SLICE when the downstream task
needs a query over structured records.

### Shared suite behavior

Use consistent help, diagnostics, and artifact reporting at the MDVIEW
entry point. Keep the native CLIs and file formats as supported entry
points. Reuse the same project contracts across CLI, browser, and future
clients. Validate each joined workflow against its native result and a
representative failure and recovery. Record the owning versions and
observed results before declaring the workflow ready.

The [suite acceptance record](docs/acceptance.md) tracks the first
workflow and its pending evidence.