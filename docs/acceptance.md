# MDKIT suite acceptance

## Promise and scope

- MDKIT's [host panel](../.roles/ROLE.md) reviews the suite. PROOF owns compilation behavior.
- A maintainer builds one guide from Markdown and can identify the current HTML output.
- The [bundled PROOF walkthrough](guides/proof-rendering.source.md) is the source fixture. Use a locked MDKIT CLI build and the locked native PROOF build.
- The [product plan](../PRODUCT_PLAN.md#mdkit-document-suite) describes the planned cross-tool workflows.

## Verification

Copy the fixture into a temporary directory and run these commands from that directory with the installed binaries.

| Requirement | Exact steps | Expected outcome | Observed on Windows |
|---|---|---|---|
| One useful task | Run `mdkit build proof-rendering.source.md`. | Exit 0 and print `proof-rendering.html`. The adjacent artifact opens as HTML. | Exit 0 with the expected path and byte-for-byte equality with native PROOF. |
| One failure and recovery | Run `mdkit build mistyped.source.md -o proof-rendering.html`, then `mdkit build proof-rendering.source.md -o proof-rendering.html`. | The first command exits nonzero and keeps the old artifact. The corrected command exits 0 and prints the current artifact. | Exit 1 for the missing source and unchanged output. After putting stale text in the destination, the corrected command exited 0 and restored the expected HTML. |
| Native compatibility | Run `proof compile proof-rendering.source.md --target html -o proof.html`. | PROOF compiles one guide and produces matching HTML. | PROOF reported one compiled file and zero warnings. Both files had SHA-256 `00bdb81ee28a8be6dd37c472b804fdacad29d5a933a1e203cb8a1bcb7b1ea375`. |
| Failure handling and parallel use | Run `cargo +1.95.0 test --locked --manifest-path tools/mdkit/Cargo.toml` from the repository root. | Rejected input, source collision, and failed replacement preserve the prior file. Independent builds publish separately. | Five tests passed, including a Windows file lock that prevented replacement. |
| Guide usability | Ask a fresh reader to follow the [README build instructions](../README.md#build-a-guide) and recover from a mistyped path. | The reader identifies the current output and recovers using the written instructions. | Pending. |

The fixtures and unchanged PROOF source were tested on base
`d249ee2cf0af6f1cb14121f0ea6870029b8c48c1` with the MDKIT CLI changes
applied. Implementation verification ran on Windows on 2026-12-09.
Native verification ran `cargo +1.95.0 test --locked --manifest-path projects/proof/Cargo.toml --bin proof --test compile_errors`
with 55 CLI unit tests and 9 compiler error tests passing.
The [hosted CLI workflow](../.github/workflows/mdkit-cli.yml) tests the locked CLI on Windows and Linux.
Tested revision: `aa142a6757a1125dab77d32d0e929fd8b8cc1594`. Its source tree matched the reviewed PR head. Windows and Linux passed the locked CLI checks.
Reviewer and review date: Codex implementation verification, 2026-12-09.
Decision and open evidence: The build and recovery checks passed. Fresh-reader review and the [host panel](../.roles/ROLE.md) release decision are pending.

## Clean-checkout replay on December 10

At `bf48bfd38e24f32ce879785479c4e87620254e51`, a clean Windows
checkout installed the CLI with `cargo +1.95.0 install --locked --path tools/mdkit`.
The README's bundled example built valid HTML with SHA-256
`00bdb81ee28a8be6dd37c472b804fdacad29d5a933a1e203cb8a1bcb7b1ea375`.
A build with a missing source returned a nonzero exit and preserved the HTML.
Repeating the documented example restored a successful build with the same hash.

Chromium loaded PROOF's public example and downloaded `document.html`.
CHARTER `a84dbd4d` reported all five project memberships passing:
PROOF, MDCROP, MDPATH, MDPORT, and SLICE. Evidence covers maintainer replay,
browser export, and structural membership. Fresh-reader and hosted release
evidence remain open.
