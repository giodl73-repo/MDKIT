# MDKIT citations for Python-Markdown

Use the extension in a Python-Markdown publisher with a CSL JSON bibliography.

```python
import markdown

html = markdown.markdown(
    "The claim follows from the published result [@source, p. 12].",
    extensions=["footnotes", "mdkit_citations"],
    extension_configs={"mdkit_citations": {"bibliography": "references.json"}},
)
```

Put this directory on the Python import path. Each bibliography record needs
a unique CSL `id` and a `title`. The web formatter also uses `author`, `issued`,
`container-title`, and `URL` when present. It accepts one key per citation marker,
with an optional locator. Line wraps within a locator in the same paragraph
render as spaces. Use separate markers to cite multiple sources.

References are numbered per page, link to the source when a URL is available,
and have backlinks to every occurrence. Ordinary Markdown footnotes use the
publisher's existing footnotes extension. Unknown keys and duplicate source IDs
raise an error during publishing.

Run the extension tests in an environment with Python-Markdown installed.

```sh
python -m unittest discover -s tools/markdown-citations
```

## Import a DOI for review

Retrieve a CSL JSON record from a DOI registration agency through the DOI
resolver. Add `--bibliography` to check the existing file for a duplicate DOI
or citation key before making the request.

```sh
python tools/markdown-citations/import_doi.py 10.1257/aeri.20210236 \
    --key roth2022pretrends --bibliography /path/to/references.json
```

The command prints one draft record. Verify the title, authors, and publication
details before adding it to the bibliography. Read the source and record the
locator that supports the claim you are citing.
