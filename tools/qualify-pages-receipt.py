"""Verify and record the common custody fields for a staged workbench."""

import argparse
import hashlib
import io
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile


def verify_archive(path, tree):
    committed_zip = subprocess.check_output(
        ["git", "-c", "core.autocrlf=false", "archive", "--format=zip", tree]
    )
    with ZipFile(path) as published, ZipFile(io.BytesIO(committed_zip)) as committed:
        published_files = [info.filename for info in published.infolist() if not info.is_dir()]
        committed_files = [info.filename for info in committed.infolist() if not info.is_dir()]
        if sorted(published_files) != sorted(committed_files):
            raise ValueError("Source archive members differ from the staged tree")
        for name in committed_files:
            if published.read(name) != committed.read(name):
                raise ValueError(f"Source archive member differs from the staged tree: {name}")
        return committed.read("LICENSE")


def qualify(output, project, tree, commit):
    receipt_path = output / "provenance.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if receipt.get("dirty") is not False or receipt.get("commit") != commit:
        raise ValueError("Build receipt must identify the clean staged commit")
    license_bytes = verify_archive(output / "source.zip", tree)
    if (output / "LICENSE").read_bytes() != license_bytes:
        raise ValueError("Published license differs from the staged source license")

    paths = ("source.zip", f"pkg/{project}_web_bg.wasm", f"pkg/{project}_web.js")
    hashes = {path: hashlib.sha256((output / path).read_bytes()).hexdigest() for path in paths}
    for field, value in {"tree": tree, "sha256": hashes}.items():
        if field in receipt and receipt[field] != value:
            raise ValueError(f"Build receipt {field} differs from the staged artifacts")
        receipt[field] = value
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("project")
    parser.add_argument("tree")
    parser.add_argument("commit")
    args = parser.parse_args()
    qualify(args.output, args.project, args.tree, args.commit)
