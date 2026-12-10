# MDKIT

**Project portfolio.** Document addressing, selection, validation, and transfer. Projects include PROOF, MDCROP, MDPATH, MDPORT, SLICE. Start with the [project catalog](projects/README.md) for source and workbenches.

[Project integration](PROJECT_INTEGRATION.md) · [Review roles](.roles/ROLE.md) · [License and source rights](LICENSE.md)

Document references, selection, validation, rendering, and transfer.

Start with the [project catalog](projects/README.md) and [review panel](.roles/ROLE.md).

[Render a task guide with PROOF](docs/guides/proof-rendering.source.md) using the [CHARTER GUIDE template](https://github.com/giodl73-repo/CHARTER/blob/main/projects/guide/TEMPLATE.md).

## Build a guide

Install the MDKIT CLI from this checkout with Git and Rust 1.95.0.

```sh
cargo +1.95.0 install --locked --path tools/mdkit
```

Run `mdkit build guide.source.md` to write `guide.html` next to the source.
To try the [bundled guide](docs/guides/proof-rendering.source.md) from the
repository root and choose where to write the HTML, run:

```sh
mdkit build docs/guides/proof-rendering.source.md -o guide.html
```

Open the reported path in a browser. If the command fails, correct the
source or output path and rerun it. Any previous HTML stays in place
until a build succeeds.

MDKIT uses PROOF to compile and render the guide. See the
[acceptance record](docs/acceptance.md) for the task and recovery checks,
and the [product plan](PRODUCT_PLAN.md#mdkit-document-suite) for future workflows.

## Licensing

Destination-owned software is MIT. Original destination content uses CC BY-NC 4.0. Imported projects and data retain their own terms. See the [scoped license notice](LICENSE.md).
