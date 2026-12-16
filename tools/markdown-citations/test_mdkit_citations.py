import json
from pathlib import Path
import tempfile
import unittest

import markdown

from mdkit_citations import CitationExtension


class CitationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.bibliography = Path(temp.name) / "references.json"
        self.source = {
            "id": "sample",
            "title": "Source <title>",
            "URL": "https://example.org/paper?a=1&b=2",
        }
        self.bibliography.write_text(json.dumps([self.source]), encoding="utf-8")

    def renderer(self):
        return markdown.Markdown(extensions=[
            "fenced_code", "footnotes", "toc",
            CitationExtension(bibliography=self.bibliography),
        ])

    def test_links_locators_backlinks_and_footnotes(self):
        rendered = self.renderer().convert(
            "## References\n\nOne [@sample, p. 2] and two [@sample]. Note.[^aside]"
            "\n\n[^aside]: Aside."
        )
        self.assertIn('href="#cite-ref-sample">[1, p. 2]</a>', rendered)
        self.assertIn('href="#cite-ref-sample">[1]</a>', rendered)
        self.assertEqual(rendered.count('id="cite-ref-sample"'), 1)
        self.assertIn('aria-label="Back to citation 2" href="#cite-call-2"', rendered)
        self.assertIn('Source &lt;title&gt;', rendered)
        self.assertIn('id="references_1"', rendered)
        self.assertIn('href="#fn:aside"', rendered)

    def test_soft_wrapped_locators(self):
        rendered = self.renderer().convert(
            "One [@sample, Chapter\n  Two] and two [@sample,\n p. 3]."
        )
        self.assertIn('href="#cite-ref-sample">[1, Chapter Two]</a>', rendered)
        self.assertIn('href="#cite-ref-sample">[1, p. 3]</a>', rendered)
        self.assertEqual(rendered.count('id="cite-ref-sample"'), 1)
        self.assertIn('href="#cite-call-2"', rendered)
        separate = self.renderer().convert("One [@sample, Chapter\n\nTwo].")
        self.assertNotIn("mdkit-references", separate)

    def test_order_and_page_local_state(self):
        self.bibliography.write_text(json.dumps([
            self.source, {"id": "other", "title": "Other"},
        ]), encoding="utf-8")
        renderer = self.renderer()
        self.assertIn('href="#cite-ref-other">[1]</a>', renderer.convert(
            "*First [@other]* and second [@sample]."
        ))
        self.assertIn('href="#cite-ref-sample">[1]</a>', renderer.reset().convert("[@sample]"))

    def test_code_and_escaped_examples_are_literal(self):
        rendered = self.renderer().convert(
            "`[@unknown]`\n\n```md\n[@unknown]\n```\n\n\\[@unknown]"
        )
        self.assertEqual(rendered.count("[@unknown]"), 3)
        self.assertNotIn("mdkit-references", rendered)

    def test_markdown_links_keep_their_labels_and_destinations(self):
        rendered = self.renderer().convert(
            "[See [@unknown]](https://example.com)\n\n"
            "<https://example.com/[@unknown]>\n\n"
            "[@unknown](https://example.com)"
        )
        self.assertIn('<a href="https://example.com">See [@unknown]</a>', rendered)
        self.assertIn('<a href="https://example.com">@unknown</a>', rendered)
        self.assertNotIn("mdkit-references", rendered)

    def test_unknown_key_and_duplicate_id(self):
        with self.assertRaisesRegex(ValueError, "unknown citation key: missing"):
            self.renderer().convert("Claim [@missing].")
        self.bibliography.write_text(json.dumps([self.source, self.source]), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate bibliography ID: sample"):
            self.renderer()


if __name__ == "__main__":
    unittest.main()
