# Docs readability

The docs read as one voice and one level of effort. `make check-docs-readability` (part of `site-check`) holds the synced docs in `content/en/docs/` to two limits so they cannot get denser unnoticed.

## Writing a docs page

- Lead with the point in the first sentence.
- The front-matter `description` is metadata (meta description, section cards). It is not printed on the page, so the first paragraph must stand on its own.
- One idea per paragraph. Aim for 80 words, never over 120 (`max_block_words`).
- Aim for 25 words a sentence, never over 50 (`max_sentence_words`).
- Steps are numbered lists, one action per item.
- Define a product term on first use, or link to the page that does.
- Optional detail goes on its own page or section and is linked, not dumped inline.
- Hyphens, never em dashes.

The docs copy is fixed upstream in the product repository's `docs/` and synced here (`.github/scripts/sync-docs.py`). Never edit `content/en/docs/` in this repository.

## What the check counts

A block is one prose paragraph or one list item with its continuation lines. Front matter, fenced code, tables, headings, HTML lines, Hugo shortcode lines, images and `draft: true` pages are skipped. Link targets and emphasis markers are stripped, and each inline code span counts as one word. Sentences split on `.`, `!` or `?` followed by whitespace and a capital, digit, quote or bracket.

The limits and the per-page baseline live in `data/docs_readability.json` (schema: `schemas/docs_readability.schema.json`).

## Reading the output

```
content/en/docs/how-to/schedule/pause.md: 2 over-limit blocks (baseline 1):
    line 77: 132 words: In the app this pause is a duty switch. Use the switch ...
```

A page fails when it has more over-limit blocks or sentences than its baseline entry (no entry means none allowed). The listed lines are every over-limit block or sentence on that page, with the word count and the first 12 words; a sentence reports the line where its block starts. Shorten or split them in the product repository's `docs/`, then sync.

When a page is now below its baseline the check prints a `note:` and still passes.

## The baseline only tightens

The baseline records the debt that existed when the check was added. `python3 .github/scripts/check_docs_readability.py --update` lowers each baseline count to today's and drops a page that reaches zero. It never raises a count and never adds a page, so a regression cannot be hidden by running it. To allow a new over-limit block, shorten it instead.
