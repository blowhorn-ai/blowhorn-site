#!/usr/bin/env python3
"""Unit tests for the docs readability check.

Run with `make test-scripts` (CI runs it too).
"""

import json
import tempfile
import unittest
from pathlib import Path

import check_docs_readability as check

FM = '---\ntitle: "T"\n---\n'


def words(n: int, end: str = ".") -> str:
    return " ".join(["word"] * n) + end


def analyze(body: str, block: int = 10, sentence: int = 10, front: str = FM):
    return check.analyze(front + body, block, sentence)


class Counting(unittest.TestCase):
    def test_paragraph_over_limit(self):
        result = analyze(words(11) + "\n")
        self.assertEqual([(b[0], b[1]) for b in result["blocks"]], [(4, 11)])

    def test_paragraph_at_limit_passes(self):
        self.assertEqual(analyze(words(10) + "\n")["blocks"], [])

    def test_list_items_are_separate_blocks(self):
        body = f"- {words(6)}\n- {words(6)}\n"
        self.assertEqual(analyze(body)["blocks"], [])

    def test_list_item_continuation_lines_join_the_item(self):
        body = f"- {words(6)}\n  {words(6)}\n"
        self.assertEqual(len(analyze(body)["blocks"]), 1)

    def test_numbered_item_counts(self):
        self.assertEqual(len(analyze(f"1. {words(12)}\n")["blocks"]), 1)

    def test_blank_line_splits_paragraphs(self):
        body = f"{words(6)}\n\n{words(6)}\n"
        self.assertEqual(analyze(body)["blocks"], [])

    def test_line_numbers_include_front_matter(self):
        body = f"intro.\n\n{words(11)}\n"
        self.assertEqual(analyze(body)["blocks"][0][0], 6)

    def test_inline_code_is_one_word(self):
        body = "`" + " ".join(["a"] * 30) + "` " + words(9) + "\n"
        self.assertEqual(analyze(body)["blocks"], [])

    def test_links_and_emphasis_are_stripped(self):
        body = "[" + words(5, "") + "](https://example.com/a/very/long/target) **bold** _it_ " + words(3) + "\n"
        self.assertEqual(analyze(body)["blocks"], [])


class Exclusions(unittest.TestCase):
    def test_front_matter_excluded(self):
        front = '---\ndescription: "' + words(30) + '"\n---\n'
        self.assertEqual(analyze("Short.\n", front=front)["blocks"], [])

    def test_fenced_code_excluded(self):
        self.assertEqual(analyze("```bash\n" + words(30) + "\n```\n")["blocks"], [])
        self.assertEqual(analyze("~~~\n" + words(30) + "\n~~~\n")["blocks"], [])

    def test_text_after_a_fence_counts_again(self):
        body = "```\ncode\n```\n" + words(12) + "\n"
        self.assertEqual(len(analyze(body)["blocks"]), 1)

    def test_table_excluded(self):
        self.assertEqual(analyze("| " + words(30, "") + " | b |\n|---|---|\n")["blocks"], [])

    def test_heading_html_image_excluded(self):
        body = f"## {words(30)}\n\n<div>{words(30)}</div>\n\n![{words(30)}](a.png)\n"
        self.assertEqual(analyze(body)["blocks"], [])

    def test_shortcode_lines_excluded(self):
        body = "{{< note >}}\n" + "{{< major >}}" + words(30) + "{{< /major >}}\n"
        self.assertEqual(analyze(body)["blocks"], [])

    def test_multiline_shortcode_opener_excluded(self):
        body = '{{< card title="' + words(30, "") + '"\n  link="x" >}}\n\nShort.\n'
        self.assertEqual(analyze(body)["blocks"], [])

    def test_draft_page_excluded(self):
        front = "---\ntitle: T\ndraft: true\n---\n"
        self.assertEqual(analyze(words(30) + "\n", front=front), {"blocks": [], "sentences": []})


class Sentences(unittest.TestCase):
    def test_splits_on_terminator_then_capital(self):
        self.assertEqual(check.sentences_of("One two. Three four! Five? Six"), ["One two.", "Three four!", "Five?", "Six"])

    def test_splits_before_digit_quote_bracket(self):
        self.assertEqual(len(check.sentences_of('Go. 2 steps. "Quote" here. [Link] there.')), 4)

    def test_does_not_split_before_lowercase(self):
        self.assertEqual(len(check.sentences_of("See e.g. the guide. Next")), 2)

    def test_only_the_long_sentence_is_reported(self):
        body = "Short one. Long " + words(10) + " Tail.\n"
        result = analyze(body, block=100)
        self.assertEqual(len(result["sentences"]), 1)
        self.assertEqual(result["sentences"][0][1], 11)


class Baseline(unittest.TestCase):
    def found(self, blocks=0, sentences=0):
        return {"p.md": {"blocks": [(1, 130, "a b")] * blocks, "sentences": [(1, 60, "a b")] * sentences}}

    def test_at_baseline_passes(self):
        failures, notes = check.check(self.found(1, 1), {"p.md": {"blocks": 1, "sentences": 1}})
        self.assertEqual((failures, notes), ([], []))

    def test_regression_fails_with_detail(self):
        failures, _ = check.check(self.found(2), {"p.md": {"blocks": 1, "sentences": 0}})
        self.assertTrue(failures[0].startswith("content/en/docs/p.md: 2 over-limit blocks (baseline 1)"))
        self.assertIn("line 1: 130 words: a b", failures[1])

    def test_new_page_fails(self):
        failures, _ = check.check(self.found(1), {})
        self.assertEqual(len(failures), 2)

    def test_shrink_notes_without_failing(self):
        failures, notes = check.check(self.found(0), {"p.md": {"blocks": 2, "sentences": 0}})
        self.assertEqual(failures, [])
        self.assertIn("baseline can shrink", notes[0])

    def test_removed_page_notes(self):
        failures, notes = check.check({}, {"gone.md": {"blocks": 1, "sentences": 0}})
        self.assertEqual(failures, [])
        self.assertIn("gone", notes[0])

    def test_tightened_never_raises_or_adds(self):
        found = {"a.md": self.found(5, 0)["p.md"], "new.md": self.found(3, 3)["p.md"], "z.md": self.found(0, 0)["p.md"]}
        base = {"a.md": {"blocks": 2, "sentences": 4}, "z.md": {"blocks": 1, "sentences": 0}}
        self.assertEqual(check.tightened(found, base), {"a.md": {"blocks": 2, "sentences": 0}})


class Cli(unittest.TestCase):
    def repo(self, tmp: Path, baseline: dict, page: str) -> None:
        (tmp / "data").mkdir()
        (tmp / "content/en/docs").mkdir(parents=True)
        (tmp / "data/docs_readability.json").write_text(
            json.dumps({"description": "d", "max_block_words": 10, "max_sentence_words": 10, "baseline": baseline})
        )
        (tmp / "content/en/docs/p.md").write_text(FM + page)

    def test_update_never_raises_and_still_fails_a_regression(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self.repo(tmp, {"p.md": {"blocks": 1, "sentences": 0}}, words(12) + "\n\n" + words(12) + "\n")
            self.assertEqual(check.main(["--update", str(tmp)]), 1)
            data = json.loads((tmp / "data/docs_readability.json").read_text())
            self.assertEqual(data["baseline"], {"p.md": {"blocks": 1, "sentences": 0}})

    def test_update_lowers_and_check_passes(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self.repo(tmp, {"p.md": {"blocks": 3, "sentences": 2}}, words(12, "") + "\n")
            self.assertEqual(check.main(["--update", str(tmp)]), 0)
            data = json.loads((tmp / "data/docs_readability.json").read_text())
            self.assertEqual(data["baseline"]["p.md"], {"blocks": 1, "sentences": 1})

    def test_repo_passes_today(self):
        self.assertEqual(check.main([]), 0)


if __name__ == "__main__":
    unittest.main()
