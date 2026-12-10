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
| Build a guide | Run `mdkit build proof-rendering.source.md`. | Exit 0 and print `proof-rendering.html`. The adjacent artifact opens as HTML. | Exit 0 with the expected path and byte-for-byte equality with native PROOF. |
| Preserve and recover | Run `mdkit build mistyped.source.md -o proof-rendering.html`, then `mdkit build proof-rendering.source.md -o proof-rendering.html`. | The first command exits nonzero and keeps the old artifact. The corrected command exits 0 and prints the current artifact. | Exit 1 for the missing source and unchanged output. After putting stale text in the destination, the corrected command exited 0 and restored the expected HTML. |
| Native compatibility | Run `proof compile proof-rendering.source.md --target html -o proof.html`. | PROOF compiles one guide and produces matching HTML. | PROOF reported one compiled file and zero warnings. Both files had SHA-256 `00bdb81ee28a8be6dd37c472b804fdacad29d5a933a1e203cb8a1bcb7b1ea375`. |
| Failure handling and parallel use | Run `cargo +1.95.0 test --locked --manifest-path tools/mdkit/Cargo.toml` from the repository root. | Rejected input, source collision, and failed replacement preserve the prior file. Independent builds publish separately. | Five tests passed, including a Windows file lock that prevented replacement. |
| Guide usability | Ask a fresh reader to follow the [README build instructions](../README.md#build-a-guide) and recover from a mistyped path. | The reader identifies the current output and recovers using the written instructions. | Pending. |

The fixtures and unchanged PROOF source were tested on base
`d249ee2cf0af6f1cb14121f0ea6870029b8c48c1` with the MDKIT CLI changes
applied. Implementation verification ran on Windows on 2026-12-09.
Native verification ran `cargo +1.95.0 test --locked --manifest-path projects/proof/Cargo.toml --bin proof --test compile_errors`
with 55 CLI unit tests and 9 compiler error tests passing.
The [hosted CLI workflow](../.github/workflows/mdkit-cli.yml) tests the locked CLI on Windows and Linux.
Fresh-reader review and the [host panel](../.roles/ROLE.md) release decision are pending.
