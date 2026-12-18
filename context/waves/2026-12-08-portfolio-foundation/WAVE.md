# Portfolio foundation and project intake

Establish one recognizable home for document references, selectors, portable bundles, and validation while preserving each project's validation, source, and publication contracts.

| Pulse | Scope | Status |
| --- | --- | --- |
| [01](pulses/pulse-01.md) | Workspace governance and imports | Verified |
| 02 | Shared catalog and browser integration | Verify changed routes with the shared launcher |
| 03 | Follow-up consumer compatibility | Check the affected project and its downstream consumers before changing public contracts |

The [review panel](../../../.roles/ROLE.md) owns release and contract decisions. Preserve the native CLIs and their file and query contracts. Keep domain ranking and scenario behavior in consumers.

## Active browser releases

MDKIT qualifies PROOF, MDCROP, MDPATH, MDPORT, and SLICE under its own Pages
release. The PROOF and MDCROP builds use their current imported source and
locked dependency identities. MDCROP's WASM probe uses the same versions at
their owning repositories. A live browser loaded each original and active
WASM and produced matching sample downloads. Use the
[project index](../../../projects/README.md) for the active workbenches.

## GUIDE formatting exercise

On base 4373a800b9aa0c9b2bfb4974069b6c29aec3f975, the [PROOF walkthrough](../../../docs/guides/proof-rendering.source.md)
was built with Rust 1.95.0 and the locked PROOF dependencies. The
documented HTML compile ran with a temporary output path. The generated
HTML contained the title, four ordered task sections, and command block.
A missing input reported no source files with exit 0 and preserved the
existing HTML. Correcting the input restored a successful one-file compile
with the same SHA-256, a6c6f86e043dabf110a0f62b99c48181d72dfb341cfa6b6c9126a89c53faf3be.
Fresh-reader validation remains pending.

## Project membership contract

On base d17c7d7b87f342794ff7d6c2638b22998b78c131, the host enabled CHARTER's structural catalog membership
contract. Running the Rust CHARTER check verified all 5
members, including project review ownership and acceptance record paths.
Initial host-owned records link the project entry points and record the
expected task and recovery checks. Runtime evidence and owner readiness
remain governed by the project records.

## Hosted membership and acceptance replay

The pull request [membership workflow](../../../.github/workflows/project-membership.yml)
uses CHARTER a6d019694d8c7fced17c5fe73ae93d9f1f36cf58 and locked Cargo dependencies.
The first hosted membership check passed. The [PROOF acceptance record](../../../projects/acceptance/proof.md)
records the task and failure recovery replay, including the tested revision.

## Document suite direction

On base cd2caee95609440374d45755b6ea2539d2cb09e5, the host recorded the proposed shared MDVIEW CLI
and opened a suite acceptance record for the guide-build workflow.
Existing PROOF formatting evidence supplies the comparison baseline.
The shared CLI implementation and verification were pending at that revision.

## MDKIT suite name

On base 72e9b600070b713b19a9c42da61502bb44c7b414, the current documentation, catalog, and publishing entry
points move from MDVIEW to MDKIT. The guide-build proposal at that revision was
mdkit guide build. Existing Cargo pins keep their original Git URL and
revision. The project-site workbenches move to the MDKIT Pages path.
The NETWORK launcher retains its original portfolio key for deep links.

## MDKIT guide build

The first suite command is `mdkit build guide.source.md` with optional
`-o <path>`. The CLI uses the PROOF library for compilation and HTML
rendering. It prints the output path after replacing the destination
with the completed artifact. Each build uses its own temporary files.

On base d249ee2cf0af6f1cb14121f0ea6870029b8c48c1 with the CLI changes applied,
Rust 1.95.0 and the locked MDKIT dependencies passed five Windows CLI tests.
The locked PROOF command produced identical HTML for the bundled fixture.
The [suite acceptance record](../../../docs/acceptance.md) captures the
commands, result hash, and pending fresh-reader review. The
[hosted CLI workflow](../../../.github/workflows/mdkit-cli.yml) covers Windows
and Linux.

## Suite acceptance contract

On `aa142a6757a1125dab77d32d0e929fd8b8cc1594`, the suite acceptance
record adopts CHARTER’s task, recovery, and review fields. The record
retains the observed Windows guide replay and the hosted Windows and
Linux CLI checks. Fresh-reader and host panel review remain pending.
Run `charter-repo check . --json` to replay the structural check.

## Document reader entry points

At base `f49bd6eca87e0c179e2055012b89a009dc45f060`, the root README links the
document task flow to the existing project workbenches. Ran
`cargo +1.95.0 run --locked --manifest-path tools/mdkit/Cargo.toml -- build docs/guides/proof-rendering.source.md -o <temporary HTML path>`
on Windows and verified the heading in the rendered page. The screenshot shows
that output.

## CHARTER workbench acceptance pilot

On MDKIT base `5201c1a`, the [integration contract](../../../PROJECT_INTEGRATION.md#workbench-acceptance)
adds release evidence for real browser tasks, recovery, exact downloads,
and any receiving tool. The [MDPATH record](../../../projects/acceptance/mdpath.md#field-notes-handoff)
captures stale-address recovery and the field notes passed to MDCROP.
All five projects passed native CHARTER membership and launcher catalog
parity. The MDKIT routes retain the launcher's `mdview` key.

## MDPATH launcher readiness

MDPATH reports readiness after the current native response resolves a
document address and the content download is enabled. Fatal startup or
runtime errors report failure. A typed stale-address result keeps the
launcher ready and clears the stale content download. The embedded test
forces startup failure, retries by keyboard, and exercises stale-address
recovery and exact report and content downloads.

## MDCROP launcher readiness

The [MDCROP acceptance record](../../../projects/acceptance/mdcrop.md)
covers readiness after the first exportable result, keyboard retry,
invalid-budget rejection, and byte-identical reset. The host stages the
reviewed source and verifies its original native and browser suites
before NETWORK registers the published workbench.

The December 15 published-launcher replay confirmed startup and budget
recovery, exact report parity with the standalone route, and byte parity
for all 175 files in the public source archive.

## MDPORT launcher readiness

The [MDPORT acceptance record](../../../projects/acceptance/mdport.md)
covers readiness after the first compact export, keyboard retry, and exact
recovery after an extension disables compact serialization. MDKIT
publishes the tested producer before NETWORK enables readiness.

The December 15 published-launcher replay at mobile width verified a WASM
startup failure, keyboard retry, original JSON preservation after an unknown
extension, and byte-identical compact export after reset. The acceptance
record includes the export hash, staged provenance, and source ZIP comparison.

## SLICE launcher readiness

The [SLICE acceptance record](../../../projects/acceptance/slice.md)
covers the first exportable native query, keyboard retry after startup
failure, and exact report recovery after a rejected expression.

The December 15 published replay confirmed the same behavior through
NETWORK at mobile width, matched the standalone report bytes, and verified
all 109 files in the public source ZIP against the owning tree.

## PROOF launcher readiness

PROOF reports readiness after rendering and enabling the first native
HTML and JSON exports. A fatal startup error surfaces in the launcher.
Keyboard retry restarts Rust with the current source. The
[acceptance record](../../../projects/acceptance/proof.md) covers
the oversized-input check and byte-identical HTML recovery.

## Shared Pages build receipts

The host stages each workbench from its reviewed project tree. Before
publishing, MDKIT verifies the clean staged commit, every source ZIP member,
and the public license against that tree. Each workbench's
`provenance.json` records the Git tree and SHA-256 hashes for the source ZIP,
deployed WASM, and JavaScript bindings alongside its existing project data.

## MDKIT project acceptance replay

At `00480767`, all five browser workflows passed at mobile and desktop
widths. Each live receipt matched its MDKIT project tree, and the source
ZIP, WASM, and JavaScript matched the listed SHA-256 digests. The MDCROP,
MDPORT, and SLICE records now include their primary task, recovery
result, and exact tested revision. The CHARTER audit cleared all 15
missing items and all five project membership checks passed.

## Review role metadata

Against `6b1ccd34`, fourteen PROOF role cards gained stable slugs and
tiers. Nine MDCROP and SLICE role cards now match their stakeholders
folder. CHARTER reports zero findings across all five projects, and
the catalog check passes. Pages stages the changed documentation from
the reviewed project trees and verifies the archive against each tree.

## SLICE BICK role review

On MDKIT base 3e1bc1a, the shared selector kernel is a kit, SQLite is an
implementation, and the CLI, mock consumer, and web playground are entry
points. The mock and web libraries support their entry points. The same six
production edges and three-package maximum chain remain, with no dependency
findings. The exact Pages source list includes the five role manifests.
BICK enforcement and all 45 locked offline all-feature workspace tests passed.

## PROOF BICK role review

On MDKIT revision 3e1bc1a, PROOF's terminal math renderer and character canvas
have no internal production dependencies and are reusable kits. The native
package and proof-core own document behavior. The web crate is an entry point.
The native package still uses proof-core's rendering, checks and model API.
The two kernel findings clear with the existing runtime dependency graph.
The native-to-core finding and mixed native targets remain under review.

## MDCROP BICK review

On MDKIT base e587475 the MDCROP core owns the implementation. The CLI,
browser, and standalone WASM probe are entry points. Both Cargo workspaces
passed BICK enforcement and 69 locked offline tests passed. The reviewed
probe-to-core path crosses a workspace boundary. The mixed browser and probe
targets are intentional. The public CompetitorAdapter trait has no other
in-tree references and remains with its owner pending consumer evidence.

## PROOF contract consumers

At MDKIT c1d3156, the native library and browser adapter both obtained
Check and Diagnostic through proof-core. They now import those shared
types directly from proof-contract. Existing proof_lib and proof-core
re-exports retain the same type identities. Concrete check, rendering,
configuration, and chart behavior still comes from proof-core, so the
native implementation dependency remains a BICK finding.

Locked native tests for proof and proof-web passed on Windows. The locked
proof-web check with the wasm feature passed on wasm32-unknown-unknown.

## MDKIT CLI crate role and PROOF consumer

The standalone MDKIT CLI at bbced6a composes PROOF compilation, policy
loading, and HTML rendering behind its Build command. Declare the CLI
as an entry point. BICK reports the cross-workspace PROOF Cargo manifest
as an advisory, and the CLI passes enforcement.

The CLI is a concrete consumer of proof_lib. Keep its compile, lint
configuration, and HTML rendering calls in the compatibility review
for any PROOF library split.

All five locked MDKIT CLI integration tests passed on Windows.

### PROOF rendering records

On base 4254985, chart inputs, chart errors, and document outline records move into proof-contract. The browser adapter and native compiler import shared records from that crate. The renderer stays in proof-core, which re-exports the former paths for callers.

Locked tests for proof-contract, proof-core, and proof-web passed 124 tests. The native PROOF package and the proof-web wasm32 target passed locked build checks. Hosted validation is pending.

### PROOF implementation ownership

On MDKIT base 1921df0, PROOF consolidates its native and portable modules
in the proof package. The default native feature serves the CLI and MDKIT.
The browser adapter selects the portable API without enabling native
dependencies. Existing native proof_lib paths remain available. Workspace
consumers of the former proof-core package use proof_lib::portable.

BICK enforcement passed for PROOF across five packages and six internal
normal dependencies, and for the standalone MDKIT CLI. The locked WASM
target check and MDKIT compile check passed. The browser Cargo tree
excluded the native CLI, MDPATH, file watcher, Rayon, and canvas crates.
Both staged Clippy checks and shell syntax validation passed.
Locked offline validation passed 1,174 PROOF workspace tests, 116 portable-library tests, and five MDKIT CLI tests. Hosted workbench validation is pending.
