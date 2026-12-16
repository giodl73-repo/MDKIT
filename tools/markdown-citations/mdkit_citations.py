# SPDX-License-Identifier: MIT
# MDKIT, by Gio Della-Libera (https://github.com/giodl73-repo/MDKIT)
"""Render a subset of Pandoc citation syntax in Python-Markdown."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
from markdown.treeprocessors import Treeprocessor
from markdown.util import AtomicString


KEY = r"[A-Za-z0-9_]+(?:[-.:/][A-Za-z0-9_]+)*"
CITATION = rf"\[@({KEY})(?:,(?: |[ \t]*\n[ \t]*)([^\]\r\n]+(?:\n[^\]\r\n]+)*))?\]"


def load_bibliography(path):
    """Read CSL JSON records keyed by their case-sensitive IDs."""
    records = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("bibliography must be a CSL JSON array")
    bibliography = {}
    for record in records:
        key = record.get("id", "") if isinstance(record, dict) else ""
        if not isinstance(key, str) or not re.fullmatch(KEY, key):
            raise ValueError(f"invalid bibliography ID: {key!r}")
        if key in bibliography:
            raise ValueError(f"duplicate bibliography ID: {key}")
        if not isinstance(record.get("title"), str) or not record["title"].strip():
            raise ValueError(f"missing bibliography title: {key}")
        if "URL" in record:
            url = record["URL"]
            if not isinstance(url, str) or not re.fullmatch(r"https?://[^\s]+", url) or not urlsplit(url).hostname:
                raise ValueError(f"invalid bibliography URL: {key}")
        bibliography[key] = record
    return bibliography


class CitationInline(InlineProcessor):
    ANCESTOR_EXCLUDES = ('a',)

    def handleMatch(self, match, data):
        # Resolve in the tree pass, where matches appear in reading order.
        node = ET.Element("span", {"data-mdkit-citation": match[1]})
        locator = match[2] or ""
        node.text = AtomicString(re.sub(r"[ \t]*\n[ \t]*", " ", locator))
        return node, match.start(), match.end()


class BibliographyTree(Treeprocessor):
    def __init__(self, md, bibliography):
        super().__init__(md)
        self.bibliography = bibliography

    def run(self, root):
        citations = [node for node in root.iter("span") if "data-mdkit-citation" in node.attrib]
        if not citations:
            return
        ids = {node.get("id") for node in root.iter()}

        def unique_id(base):
            candidate = base
            suffix = 2
            while candidate in ids:
                candidate = f"{base}-{suffix}"
                suffix += 1
            ids.add(candidate)
            return candidate

        section = ET.SubElement(root, "section", {"class": "mdkit-references"})
        ET.SubElement(section, "h2", {"id": unique_id("references")}).text = "References"
        entries = ET.SubElement(section, "ol")
        sources = {}
        for occurrence, citation in enumerate(citations, 1):
            key = citation.attrib.pop("data-mdkit-citation")
            if key not in self.bibliography:
                raise ValueError(f"unknown citation key: {key}")
            if key not in sources:
                record = self.bibliography[key]
                entry = ET.SubElement(entries, "li", {"id": unique_id(f"cite-ref-{key}")})
                sources[key] = len(sources) + 1, entry
                authors = [
                    author.get("literal") or " ".join(
                        author.get(part, "") for part in ("given", "family")
                    ).strip()
                    for author in record.get("author", [])
                ]
                year = (record.get("issued", {}).get("date-parts") or [[]])[0][:1]
                prefix = ", ".join(filter(None, authors))
                if year:
                    prefix = f"{prefix} ({year[0]})".strip()
                entry.text = f"{prefix}. " if prefix else ""
                title = ET.SubElement(entry, "a", {"href": record["URL"]}) if "URL" in record else ET.SubElement(entry, "cite")
                title.text = record["title"]
                if record.get("container-title"):
                    title.tail = f". {record['container-title']}."
            number, entry = sources[key]
            locator = citation.text
            citation.text = None
            citation_id = unique_id(f"cite-call-{occurrence}")
            citation.set("id", citation_id)
            label = f"{number}, {locator}" if locator else str(number)
            ET.SubElement(citation, "a", {"href": f"#{entry.get('id')}"}).text = f"[{label}]"
            backlink = ET.SubElement(entry, "a", {
                "href": f"#{citation_id}",
                "aria-label": f"Back to citation {occurrence}",
            })
            backlink.text = " ↩"


class CitationExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {"bibliography": ["", "Path to a CSL JSON bibliography"]}
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        bibliography = load_bibliography(self.getConfig("bibliography"))
        md.inlinePatterns.register(CitationInline(CITATION, md), "mdkit-citation", 115)
        # Run after inline and attribute processing and before the table of contents.
        md.treeprocessors.register(BibliographyTree(md, bibliography), "mdkit-bibliography", 7)


def makeExtension(**kwargs):
    return CitationExtension(**kwargs)
