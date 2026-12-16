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
