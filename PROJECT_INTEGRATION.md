# Portfolio project and workbench integration

Use `projects/<id>/` for a named project. Its directory contains its own source, build entry points, tests, licenses, and evidence. Register each import in [the project catalog](projects/catalog.json) using `portfolio.project-catalog.v1`.

| Field | Meaning |
| --- | --- |
| `id` | Stable, human-recognizable project ID used in the launcher URL |
| `label` | A short description of the project |
| `path` | Project directory relative to the destination repository root |
| `source` | Public destination source URL |
| `workbench` | Verified browser entry point, or null for a source-only project |

The [shared launcher](https://giodl73-repo.github.io/NETWORK/) uses the catalog to route browsers to independently built project workbenches. Keep the project's inputs, Rust/WASM module, evidence, and outputs together. A browser release needs an accessible title, a readiness or error state, and reproducible scenario or build provenance. Preserve existing workspace boundaries, source access rules, share URLs, and downloads.

For a cutover, pin the source tree, exercise the original project checks from the new directory, and verify the public route and one representative interaction. For a reusable crate, also exercise an existing downstream consumer. Record exceptions before declaring the cutover complete.

## Shared operating rules

Follow the [portfolio project-hosting standard](https://github.com/giodl73-repo/giodl73-repo/blob/main/docs/project-hosting-standard.md). Keep the [project index](projects/README.md), [catalog data](projects/catalog.json), and [review roles](.roles/ROLE.md) in sync. Record the validation command, source revision, result, and outstanding evidence for changed public contracts.

## Workbench acceptance

Apply [CHARTER's workbench contract](https://github.com/giodl73-repo/CHARTER/blob/main/contracts/workbenches.md)
to the suite. Record the fixture, public route, source and release revisions,
expected result, commands, observed evidence, and remaining checks in the
owning project's acceptance record.

- Open the launcher and standalone route at mobile width, then use the
  keyboard to run the project task after its runtime is ready.
- Reproduce a supported failure, check that stale output is unavailable,
  and recover with corrected input. Compare a current download with the
  native result.
- For a connected task, verify the receiving tool on the same source or
  artifact. Identify its format, any manual transfer, and what the receiver
  selects or preserves.

The [MDPATH acceptance record](projects/acceptance/mdpath.md) demonstrates
address recovery and the manual source handoff to MDCROP. For a CLI or
source-only task, record equivalent evidence through its owning entry point.
