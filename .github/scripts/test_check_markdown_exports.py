import tempfile
import unittest
from pathlib import Path

import check_markdown_exports as check


class MarkdownExportsTest(unittest.TestCase):
    def build(self, page: str, full: str = "# Full\n") -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "mcp").mkdir()
        (root / "mcp" / "index.md").write_text(page, encoding="utf-8")
        (root / "llms-full.txt").write_text(full, encoding="utf-8")
        return root

    def test_plain_markdown_and_authored_entities_pass(self):
        root = self.build('{"url": "a+b"} data/&lt;user id&gt;\n')
        self.assertEqual(check.find(root), [])
        self.assertEqual(check.main(["x", str(root)]), 0)

    def test_escaped_page_fails(self):
        root = self.build("{&#34;mcpServers&#34;: {}}\n")
        self.assertEqual(check.find(root), ["mcp/index.md: 2 x, first &#34;"])
        self.assertEqual(check.main(["x", str(root)]), 1)

    def test_escaped_llms_full_fails(self):
        root = self.build("ok\n", "what&#39;s\n")
        self.assertEqual(check.main(["x", str(root)]), 1)

    def test_missing_value_fails(self):
        root = self.build("<no value>\n")
        self.assertEqual(check.main(["x", str(root)]), 1)

    def test_empty_build_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check.main(["x", tmp]), 2)


if __name__ == "__main__":
    unittest.main()
