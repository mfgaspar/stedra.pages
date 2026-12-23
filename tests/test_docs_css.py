from pathlib import Path
import unittest


class DocumentationStylesheetTests(unittest.TestCase):
    def test_docs_tables_keep_normal_word_wrap_for_column_sizing(self):
        stylesheet = (Path(__file__).resolve().parents[1] / "docs/docs.css").read_text()
        table_rule = stylesheet.split(".docs-content table {", 1)[1].split("}", 1)[0]

        self.assertIn("overflow-wrap: normal;", table_rule)
