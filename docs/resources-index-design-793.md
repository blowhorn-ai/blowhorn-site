# Resources index visual variety: design plan

Issue: [blowhorn-ai/blowhorn-site #793](https://github.com/blowhorn-ai/blowhorn-site/issues/793)
("Enliven Resources index entries with more visual variety").
Author of this plan: ritzorama. Date: 2026-12-12. Status: design;
part 1 (layout) already merged, part 2 (per-entry art) is what this
plan sequences. Related: #253 (Resources center), #338 (site-wide
card-variety audit), #857 (part 1, merged).

## Goal

Make the Resources indexes - articles, tips, and the hub - visually
distinct entry by entry, so a visitor can tell pieces apart at a
glance and the eye has a place to land, while still reading clearly
as Blowhorn: brand tokens, Locked-6 cast art, light and dark, reduced
motion, no generic magazine grid.

## What is true today (verified 2026-12-12 on master `7f67e2f5`)

- Part 1 merged in #857 (2026-11-29). `layouts/_partials/article-card.html`
  already renders a featured lead card, a tip video poster with
  duration badge when the entry has a film, reading time, readable
  tag labels (`tag-label.html`), and dealt card treatments
  (`card-deal.html` / `article-deal.html`). Acceptance criteria for
  hierarchy, posters, badges, and reading time are therefore largely
  met; this plan does not redo them.
- No article or tip carries hero art. Checked every file in
  `content/en/resources/articles/`: none sets `image`, `hero`, or
  `images` front matter, and `layouts/article.html` has no hero slot
  (header, optional video, tags, body, related cards).
- Every article shares the generic Open Graph image:
  `hugo.toml` sets `params.images` / `params.image` to
  `assets/brand/marketing/blowhorn-og-1200x630.png`.
  `layouts/_partials/social-meta.html` already honors a per-page
  `Params.images` override, and video pages already use their poster
  as `og:image` - the override path exists, articles just never use it.
- The hub's four type cards in `layouts/resources.html` (Videos,
  Articles, Field Manual, Docs) are still text-only tiles with four
  background treatments and no art.
- Existing cast art lives in `static/assets/brand/cast/` (30 files,
  WebP, several with `-640` variants). Per the issue and
  @VanshajPoonia's comments, cast art is copied unchanged from
  `marketing/cast/` in the product repo after Lee locks it; new
  scenes are newly drawn per entry, never composited from existing
  illustrations.
- The open question from 2026-12-02 is still open: do new Locked-6
  scenes get drafted for locking in the product repo first, or do
  the three newest articles start with existing cast art as an
  interim step? @leecalcote assigned this issue to ritzorama on
  2026-12-12 and asked for this plan plus a PR.

## Design

### 1. One front matter contract for entry art

Mirror the existing `video:` map (see `template-article.md`):

```yaml
hero:
  src: "assets/brand/cast/<slug>-hero.webp"
  alt: "One sentence describing the scene for screen readers."
```

- `src` is a WebP under `static/assets/brand/cast/`, cataloged in
  the internal marketing asset catalog like every other cast asset.
- `alt` is required whenever `hero` is set; the check in step 4
  enforces it. On index cards the art is decorative (the title link
  already names the entry), so the card renders it the way the video
  poster renders today: `aria-hidden` link, empty `alt`, explicit
  `width`/`height`, lazy loading except on the featured card. On the
  article page the hero renders with its real `alt`.
- Open Graph: extend `social-meta.html` so `Params.hero.src` is the
  fallback before the site default, the same way video posters are
  used today. One source of truth; no duplicated `images:` entry to
  drift. Extend `check_og_image.py` coverage so an article with a
  hero keeps its own art as `og:image`.

### 2. Card and article rendering

- `article-card.html`: when an entry has `hero` and no video poster,
  render the hero in the poster slot (same geometry, so dealt
  treatments and the featured layout do not change shape). A tip
  with a film keeps its poster - the film is the stronger cue - and
  its hero, if any, appears on the tip page only.
- `article.html`: render the hero between the header and the body,
  full column width, brand radius and shadow tokens only. Entries
  with a video keep the video in that position; no entry shows both.
- `resources.html` hub: give each of the four type cards one small,
  distinct piece of existing cast art (no new scenes needed for the
  doors), decorative, sized so the tiles stay scannable at 320px.
  The "Latest from Product intelligence" block inherits entry art
  automatically through `article-card.html`.
- No new colors, type, radius, or shadow values. Platform or topic
  tints stay a secondary cue through the existing dealt treatments,
  per the issue; they never substitute for unique art.

### 3. Art sequencing (the decision this plan needs)

Recommended: interim-first, newest-first.

1. Wire the contract and rendering (steps 1-2) with no art attached.
   Small, reviewable, and it unblocks every later art PR.
2. Attach existing, already-locked cast art to the three newest
   articles, copied unchanged, so the indexes gain variety
   immediately and the layout gets real-world screenshots.
3. Draft new Locked-6 scenes per entry for Lee to lock in the
   product repo, then swap them in entry by entry, newest first,
   in small PRs. Each swap updates the asset catalog entry.
4. Backfill older articles in date order until every published
   article and tip card is visually distinct; tips without films
   (if any publish) join the same queue.

The alternative - wait for locked new scenes before wiring anything -
keeps the indexes text-only for as long as art production takes and
delays layout verification. If Lee or hortison prefer that, step 1
still lands first and steps 2-4 simply wait; nothing in the contract
changes.

### 4. Checks and verification

- Extend `.github/scripts/check_tips.py` (or a sibling source check
  wired into `make check` the same way) to fail when: a `hero.src`
  file does not exist, is not WebP, lacks `alt`, or two published
  entries share the same hero file.
- `make check` green, including `check-og-image`, `check-feeds`
  (feeds and the desktop app contract do not change), and
  `check-brand-kits` if catalog entries move.
- Screenshots at 390 / 820 / 1440px, light and dark, plus a 320px
  no-horizontal-scroll check and a reduced-motion pass, attached to
  the PR that first attaches art. Search, tag and column filters,
  and pagination verified on the articles and tips indexes.
- Coordinate treatments with #338 so the Resources deal does not
  diverge from the site-wide card audit; #714 (heading spacing) is
  out of scope.

## Out of scope

- Reopening the #253 Resources platform or changing feed shapes,
  tag slugs, or column taxonomy.
- New art for the videos index, which already has unique posters.
- Any change to article copy, summaries, or bylines.

## Open decisions

1. Interim existing cast art for the three newest articles, or wait
   for newly locked scenes? (Recommended above: interim-first.)
   Owner: leecalcote / hortison.
2. Who drafts the new Locked-6 scenes - @VanshajPoonia offered on
   2026-11-29 - and where are drafts reviewed before locking?
3. Hub door art: existing cast pieces as proposed, or four new
   locked scenes with the rest of the art queue?
