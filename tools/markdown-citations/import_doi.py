# SPDX-License-Identifier: MIT
"""Fetch a reviewable CSL JSON bibliography record for a DOI."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen


def normalize_doi(value):
    if not isinstance(value, str):
        raise ValueError("DOI must be a string")
    value = value.strip()
    if value.lower().startswith(("https://", "http://")):
        url = urlsplit(value)
        if url.netloc.lower() not in {"doi.org", "dx.doi.org"} or url.query or url.fragment:
            raise ValueError("expected a DOI or a doi.org resolver URL")
        value = unquote(url.path.lstrip("/"))
    elif value.lower().startswith("doi:"):
        value = value[4:].strip()
    if not re.fullmatch(r"10\.[0-9]{4,9}/\S+", value):
        raise ValueError("invalid DOI")
    return value.lower()


def make_record(doi, key, metadata):
    if not isinstance(metadata, dict) or normalize_doi(metadata.get("DOI", "")) != doi:
        raise ValueError("resolver did not return metadata for the requested DOI")
    if not isinstance(metadata.get("title"), str) or not metadata["title"].strip():
        raise ValueError("resolver returned no usable title")
    fields = ("type", "title", "author", "editor", "issued", "container-title",
              "publisher", "volume", "issue", "page", "edition", "ISBN", "ISSN")
    record = {"id": key}
    record.update((field, metadata[field]) for field in fields if field in metadata)
    record["DOI"] = doi
    record["URL"] = f"https://doi.org/{quote(doi, safe='/')}"
    return record


def check_duplicates(path, doi, key):
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list) or not all(isinstance(record, dict) for record in records):
        raise ValueError("bibliography must be a CSL JSON array of records")
    for record in records:
        if record.get("DOI") and normalize_doi(record["DOI"]) == doi:
            raise ValueError(f"DOI already exists as citation key {record.get('id')}")
        if record.get("id") == key:
            raise ValueError(f"citation key {key} already exists")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("doi", help="DOI or doi.org resolver URL")
    parser.add_argument("--key", required=True, help="Stable citation key for the new record")
    parser.add_argument("--bibliography", type=Path, help="Existing CSL JSON file to check for duplicates")
    args = parser.parse_args()
    try:
        doi = normalize_doi(args.doi)
        if not re.fullmatch(r"[A-Za-z0-9_]+(?:[-.:/][A-Za-z0-9_]+)*", args.key):
            raise ValueError("invalid citation key")
        if args.bibliography:
            check_duplicates(args.bibliography, doi, args.key)
        request = Request(
            f"https://doi.org/{quote(doi, safe='/')}",
            headers={"Accept": "application/vnd.citationstyles.csl+json"},
        )
        with urlopen(request, timeout=20) as response:
            metadata = json.load(response)
        print(json.dumps(make_record(doi, args.key, metadata), indent=2, ensure_ascii=True))
    except (OSError, ValueError) as error:
        parser.exit(1, f"import_doi: {error}\n")


if __name__ == "__main__":
    main()
