# MDKIT

A document often has to move. A reader wants a link to a particular passage.
A reviewer wants just the evidence they need. A publisher wants Markdown that
builds into a usable guide. MDKIT gives each of those jobs a tool, from pointing
at a source to carrying part of it into another workflow.

Start with the [document walkthrough](https://giodl73-repo.github.io/NETWORK/journeys.html#mdview)
to follow one source through address resolution, selection, validation, and
transfer. For a quick experiment, open [PROOF in the browser](https://giodl73-repo.github.io/MDKIT/proof/)
and compare the Markdown, findings, and HTML preview.

<a href="docs/guides/proof-rendering.source.md"><img src="docs/images/mdkit-rendered-guide.png" alt="Rendered HTML from the bundled Markdown guide, showing the setup and task commands" width="780"></a>

*The bundled Markdown guide after running `mdkit build`. Select the image to
open its source.*

## Add citations to a Markdown site

The [MDKIT citation extension](tools/markdown-citations/README.md) renders shared
CSL JSON references in Python-Markdown sites such as MAXIM.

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

## Find the tool for the document job

Use [MDPATH](https://giodl73-repo.github.io/MDKIT/mdpath/) to point to a
particular source element. Use [MDCROP](https://giodl73-repo.github.io/MDKIT/mdcrop/)
to select a bounded part of a document or collection. When selected context
needs to travel, [MDPORT](https://giodl73-repo.github.io/MDKIT/mdport/) packages
it with its identifying information. [SLICE](https://giodl73-repo.github.io/MDKIT/slice/)
lets you query structured records and artifact views. The
[project catalog](projects/README.md) has the source and build entry points
for each tool.

[Project integration](PROJECT_INTEGRATION.md) · [Review roles](.roles/ROLE.md) · [License and source rights](LICENSE.md)

## Licensing

Destination-owned software is MIT. Original destination content uses CC BY-NC 4.0. Imported projects and data retain their own terms. See the [scoped license notice](LICENSE.md).
