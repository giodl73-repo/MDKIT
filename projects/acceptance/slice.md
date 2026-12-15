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
