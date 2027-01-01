import tempfile
import unittest
from pathlib import Path

import check_page_titles as page_titles


def page(title):
    return f"<html><head><title>{title}</title></head><body>x</body></html>"


class PageTitles(unittest.TestCase):
    def test_distinct_titles_pass(self):
        titles = {
            "field-manual/linkedin/index.html": "LinkedIn field manual: Blowhorn",
            "docs/reference/platforms/linkedin/index.html": "LinkedIn: Blowhorn",
        }
        self.assertEqual(page_titles.find_problems(titles), [])

    def test_shared_title_fails(self):
        titles = {
            "field-manual/linkedin/index.html": "LinkedIn: Blowhorn",
            "docs/reference/platforms/linkedin/index.html": "LinkedIn: Blowhorn",
        }
        problems = page_titles.find_problems(titles)
        self.assertEqual(len(problems), 1)
        self.assertIn("LinkedIn: Blowhorn", problems[0])
        self.assertIn("field-manual/linkedin/index.html", problems[0])
        self.assertIn(
            "docs/reference/platforms/linkedin/index.html", problems[0])

    def test_match_ignores_case_and_whitespace(self):
        titles = {
            "field-manual/reddit/index.html": "Reddit:   Blowhorn",
            "docs/reference/platforms/reddit/index.html": "reddit: blowhorn",
        }
        self.assertEqual(len(page_titles.find_problems(titles)), 1)

    def test_page_title_extraction(self):
        self.assertEqual(
            page_titles.page_title(page("  A\n  B: Blowhorn ")), "A B: Blowhorn")
        self.assertIsNone(page_titles.page_title("<p>no title</p>"))
        self.assertIsNone(page_titles.page_title(page("   ")))

    def test_check_build_on_a_minimal_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for scope, title in (
                ("field-manual/linkedin", "LinkedIn field manual: Blowhorn"),
                ("docs/reference/platforms/linkedin", "LinkedIn: Blowhorn"),
                ("resources/articles", "Articles: Blowhorn"),
                ("resources/articles/page/2", "Articles, page 2: Blowhorn"),
            ):
                folder = root / scope
                folder.mkdir(parents=True)
                (folder / "index.html").write_text(page(title))
            self.assertEqual(page_titles.check_build(root), [])

            dup = root / "field-manual/linkedin/index.html"
            dup.write_text(page("LinkedIn: Blowhorn"))
            problems = page_titles.check_build(root)
            self.assertTrue(any("share the <title>" in p for p in problems))

            dup.write_text("<p>no title here</p>")
            problems = page_titles.check_build(root)
            self.assertTrue(any("no <title>" in p for p in problems))

    def test_paginated_articles_sharing_a_title_fails(self):
        titles = {
            "resources/articles/index.html": "Articles: Blowhorn",
            "resources/articles/page/2/index.html": "Articles: Blowhorn",
        }
        problems = page_titles.find_problems(titles)
        self.assertEqual(len(problems), 1)
        self.assertIn("resources/articles/page/2/index.html", problems[0])

    def test_check_build_missing_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            problems = page_titles.check_build(Path(tmp))
            self.assertEqual(len(problems), 3)


if __name__ == "__main__":
    unittest.main()
