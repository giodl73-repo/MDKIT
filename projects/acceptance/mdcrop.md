# MDCROP membership and acceptance

Open the [shared launcher](https://giodl73-repo.github.io/NETWORK/?portfolio=mdview&project=MDCROP)
or the [standalone workbench](https://giodl73-repo.github.io/MDKIT/mdcrop/).
The [project README](../mdcrop/README.md) describes the native selection task.

| Check | Fixture and observed outcome |
|---|---|
| First useful result | The default fixture selects three notes and excludes one. Readiness follows the rendered, downloadable native report. |
| Startup recovery | Force the WASM download to fail. The launcher reports the error. Keyboard retry restores the selection and export. |
| Invalid budget and reset | Submit a zero budget. Rust rejects the input and previous exports stay disabled. Reset and explore to obtain the identical canonical report. |

The [embedded test](../mdcrop/tests/browser/launcher-readiness.spec.js)
covers the readiness protocol and recovery. The
[published provenance](https://giodl73-repo.github.io/MDKIT/mdcrop/provenance.json)
identifies the staged revision. The release build checks canonical
native-to-WASM parity across the existing 1,024-case control matrix.
