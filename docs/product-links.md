# Pages the product links

The desktop app, the side panel, the CLI and the engine open pages on
blowhorn.ai: each feature's Learn more, the pages the app links by hand and
each error code's reference page. Copies people already installed keep opening
those addresses, so a page that is unpublished, moved or renamed here breaks a
link in software this repository cannot update. A draft page is the usual
cause: it still has a source file, so nothing looked wrong, yet Hugo never
builds it and the address answers 404.

Four checks and one published file keep those links working.

## What the site records

The docs sync writes [`data/product_docs.json`](../data/product_docs.json)
(`make docs-sync`, [deploy.md](deploy.md#product-docs-sync)). Never edit it by
hand.

| Field | What it holds |
|---|---|
| `links` | every blowhorn.ai address the product links, as a site path with its `#anchor`, and what links it. The product's own reader prints the list (`node desktop/scripts/docs-links-live.mjs --list` in a product checkout), so the site keeps no second reader. |
| `drafts` | the docs pages the sync left as `draft: true`, relative to `content/en/docs/`. These are the product's draft flags. |

A ref from before the product had that reader keeps the links already
recorded, and the sync says so in its warnings.

## The checks

| Check | When | Fails when |
|---|---|---|
| `make check-product-links` | every build (`site-check`) | a linked page is not in the build and no alias leads to a published page, or a linked `#anchor` is not an id on the page the address lands on |
| `make check-docs-drafts` | every build (`site-check`), source only | a docs page's `draft` flag differs from the product's, as recorded in `drafts` |
| `make check-links` | every build (`site-check`) | any link on the site names an `#anchor` its target page lacks, or points at a page that is missing. A missing page whose source is a draft is named as a draft. |
| `make product-links-live` | daily ([`product-links-live.yml`](../.github/workflows/product-links-live.yml)) | a linked address does not answer 200 on blowhorn.ai, an alias leads to one that does not, or an anchor is missing |

The daily check sends plain GET requests to the public site, with no secret.
When a link is broken it opens one issue, "Pages the product links are broken
on blowhorn.ai", and updates that same issue on later runs; a healthy run
closes it (`make product-links-issue`). This repository is public, so the run
costs no Actions minutes.

## Fixing a failure

- **You moved or renamed a page.** Add the old path to the new page's
  `aliases:` front matter. Docs pages are the product's: make the change
  there, then sync.
- **You renamed a heading.** Keep the old anchor: `### New wording {#old-anchor}`.
- **A page became a draft.** Publish it again, or give its address to a
  published page as an alias. If the page should stay hidden, the product must
  stop linking it first; the next sync then drops it from `links`.
- **A draft flag drifted.** The product owns the flag. Change it in the
  product and run the sync, which updates the page and `drafts` together.
- **The product should link somewhere else.** That is a product change. The
  sync brings its new list.

## Links that were already broken

[`data/known_broken_links.json`](../data/known_broken_links.json) lists the
links that were broken when these checks started, each with its reason:

| List | Keyed by | Read by |
|---|---|---|
| `product_links` | the address the product links | `check-product-links`, `product-links-live` |
| `site_anchors` | `<built page>: <link>`, as `check-links` prints it | `check-links` |

A listed link is reported as a note instead of a failure, so a defect that
needs a product change does not stop every build until that change lands. The
list only shrinks:

- never add an entry to make a failing check pass;
- an entry that works again, or that the product no longer links, is
  reported as removable. Remove it then, so the link cannot break a second
  time unnoticed.

## The published list

The production build writes `published-docs.json` at the site root
([`published_docs.py`](../.github/scripts/published_docs.py), run by
`npm run build:production`; `make published-docs` rewrites it from the build
in `public/`). It is served at `https://blowhorn.ai/published-docs.json` and
`make check-urls` fails if it is gone.

```json
{
  "version": 1,
  "pages": {
    "/docs/reference/profiles/": {
      "aliases": ["/docs/reference/profile/"],
      "anchors": ["fields", "main"]
    }
  }
}
```

`pages` is every page the site publishes, not only the docs, because the
product also links pages such as `/pricing/`. A draft, or a page the docs sync
holds back, is never built and so never listed. `aliases` are the paths that
redirect to the page. The file is sorted and holds no date, so the same build
always writes the same bytes.

`anchors` are the ids inside the page's `<main>`, which is where every
heading is; the ids of the navigation around it are left out (the docs sidebar
alone carries one per docs page).

It lets the product check a link without asking the live site: a path is good
when it is a key of `pages` or one of a page's `aliases`, and an anchor is good
when it is in that page's `anchors`.
