import json
import unittest
from pathlib import Path

import check_design_foundations as foundations

ROOT = Path(__file__).resolve().parent.parent.parent

TOKENS = {
    "color": {"tokens": [
        {"name": "teal", "value": "#00B39F", "usage": "Primary fill | buttons"},
        {"name": "link", "value": {"light": "{teal-deep}", "dark": "{teal-bright}"}, "usage": "Links"},
    ]},
    "type": {
        "families": {"sans": "\"Instrument Sans\", system-ui"},
        "groups": [{"name": "Text", "family": "sans", "styles": [
            {"name": "body", "fontSize": "16px", "lineHeight": "24px", "fontWeight": 400, "usage": "Reading text."},
        ]}],
    },
    "spacing": {"tokens": [{"name": "space-2", "value": "8px", "usage": "Tight stacks."}]},
    "radius": {"tokens": [{"name": "radius-md", "value": "10px", "usage": "Buttons."}]},
    "stroke": {"tokens": [{"name": "stroke-hairline", "value": "1px", "usage": "Dividers."}]},
    "shadow": {"tokens": [{"name": "shadow-soft", "value": {"light": "0 8px 24px a", "dark": "0 8px 24px b"}, "usage": "Menus."}]},
}


def page(block):
    return f"# Rules\n\n## Foundations\n\n{foundations.BEGIN}\n{block}\n{foundations.END}\n\n## Next\n"


class FoundationsTest(unittest.TestCase):
    def test_written_page_passes_and_keeps_the_rest(self):
        written = foundations.write(TOKENS, page("stale"))
        self.assertEqual(foundations.check(TOKENS, written), [])
        self.assertTrue(written.startswith("# Rules\n\n## Foundations\n"))
        self.assertTrue(written.endswith("## Next\n"))

    def test_rendered_tables_carry_values_and_escape_pipes(self):
        block = foundations.render(TOKENS)
        for expected in ("| `teal` | #00B39F | Primary fill \\| buttons |",
                         "| `link` | `teal-deep` | `teal-bright` | Links |",
                         "| `body` | sans | 16px / 24px | 400 | 0 | Reading text. |",
                         "| `space-2` | 8px | Tight stacks. |"):
            self.assertIn(expected, block)

    def test_a_changed_token_fails_until_rewritten(self):
        written = foundations.write(TOKENS, page(""))
        changed = json.loads(json.dumps(TOKENS))
        changed["color"]["tokens"][0]["value"] = "#000000"
        self.assertIn("make design-foundations", foundations.check(changed, written)[0])

    def test_missing_markers_fail(self):
        self.assertIn("markers are missing", foundations.check(TOKENS, "# Rules\n")[0])
        with self.assertRaises(ValueError):
            foundations.write(TOKENS, "# Rules\n")

    def test_the_repository_page_matches_its_tokens(self):
        self.assertEqual(foundations.main(["--tokens", str(foundations.TOKENS), "--design", str(foundations.DESIGN)]), 0)


if __name__ == "__main__":
    unittest.main()
