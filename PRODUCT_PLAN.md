# MDKIT product plan

Document references, selectors, portable bundles, and validation.

1. Preserve the existing project workspaces, contracts, and review and license records.
2. Use the shared catalog and browser navigation for active project workbenches and their build guides.
3. Verify new shared features through existing consumers so the workspace can evolve with independent project entry points.

Preserve the native CLIs and their file and query contracts. Keep domain ranking and scenario behavior in consumers. Keep governance and public release claims tied to the evidence in the [active wave](context/waves/2026-12-08-portfolio-foundation/WAVE.md).

## MDKIT document suite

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

### Build a guide

`mdkit build guide.source.md` compiles one Markdown source to HTML using
PROOF and prints the output path. The default is `guide.html` next to
the source. Add `-o <path>` to choose the destination. A missing source,
rejected input, or failed write returns a nonzero exit and preserves any
prior output. The existing PROOF walkthrough is the reference fixture,
and CHARTER GUIDE supplies the authoring and reader-review method.

### Planned suite commands

| Command | Intended task |
|---|---|
| `mdkit check` | Validate a Markdown source or document collection with PROOF. |
| `mdkit resolve` | Find the source element addressed by an MDPATH reference. |
| `mdkit pack` | Carry document content and provenance in an MDPORT bundle. |
| `mdkit query` | Filter structured records and artifact views with SLICE. |

Prove one handoff from an MDPATH reference through MDCROP selection to a
portable MDPORT bundle. Verify the selected content, original source
identity, and one existing consumer. Use SLICE when the downstream task
needs a query over structured records.

### Shared suite behavior

Use consistent help, diagnostics, and artifact reporting at the MDKIT
entry point. Keep the native CLIs and file formats as supported entry
points. Reuse the same project contracts across CLI, browser, and future
clients. Validate each joined workflow against its native result and a
representative failure and recovery. Record the owning versions and
observed results before declaring the workflow ready.

The [suite acceptance record](docs/acceptance.md) tracks the first
workflow and its pending evidence.
