# MDPORT membership and acceptance

Open the [shared launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=MDPORT)
or the [standalone inspector](https://giodl73-repo.github.io/MDKIT/mdport/).
The [project README](../mdport/README.md) describes the record format and native inspector.

| Check | Fixture and observed outcome |
|---|---|
| First useful result | Inspect the bundled record. The launcher reports readiness after the compact export is available. The export contains two ordered sections and two references. |
| Startup recovery | Force a WASM fetch failure and retry by keyboard. The launcher reports the startup failure and then readiness after the report is restored. |
| Extension preservation | Add an unknown extension, submit, and inspect the warning. The compact export is disabled and the original input remains downloadable. Reset and inspect to reproduce the first compact export byte for byte. |

The [embedded test](../mdport/tests/browser/launcher-readiness.spec.js)
covers readiness and recovery. The [published provenance](https://giodl73-repo.github.io/MDKIT/mdport/provenance.json)
identifies the staged source.
