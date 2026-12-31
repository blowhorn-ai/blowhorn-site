# Blowhorn site design rules

The brand-wide design language (principles, color, type, liquid glass, platform logos, the mascot) lives in `internal/DESIGN.md` in the product repository (private, so it is named rather than linked). This file is the one written source for the site's own rules below; the product page links here and does not repeat them.

- **Design file:** the [Blowhorn Figma design file](https://www.figma.com/design/mM9B4Zv9ON3pIyh3IvB4Il/Blowhorn) holds the components, the page designs and the design system's Foundations page. Start at its [Read me page](https://www.figma.com/design/mM9B4Zv9ON3pIyh3IvB4Il/Blowhorn?node-id=688-5).
- **Brand page:** [blowhorn.ai/brand](https://blowhorn.ai/brand/) is the public brand guide: logos, colors, type, the cast, the live card and speech-bubble specimens, and the brand kit downloads.
- **Tokens:** [`static/assets/brand/tokens.json`](static/assets/brand/tokens.json) is the site's copy of the brand tokens; every value in "Foundations" below is rendered from it.

## Foundations

The design system's foundations, as the site ships them. Light is the default theme and dark follows the OS. Use a token, never a literal, in `assets/css/site.css` (AGENTS.md "Brand tokens only").

<!-- FOUNDATIONS:BEGIN generated from static/assets/brand/tokens.json by `make design-foundations`; do not edit by hand -->

### Color

Theme-independent colors:

| Token | Value | Use |
| --- | --- | --- |
| `teal` | #00B39F | Blowhorn teal, the primary brand fill: Crowhorn icon body, Major's body, primary button fills, large display accents. A fill, never small text on light grounds (2.6:1 on white); text on it is on-teal. |
| `teal-bright` | #00D3A9 | Caribbean green: Major's hackle mane, highlights, accent strokes. On dark grounds it is the link and focus color (8.5:1 on surface). |
| `teal-shade` | #008F80 | Cel shading on illustration (wings, thigh fluff, lower body) and the hover state of teal fills. |
| `teal-deep` | #00756A | Text-safe teal for light grounds: links and focus on surface, surface-raised and surface-tint (4.9:1 or better). Also Major's tail feathers. |
| `charcoal` | #3C494F | Charcoal: the wordmark ink on light grounds, the outline on every Major illustration, the horn mouthpiece. Text on charcoal is white (9.3:1). |
| `near-black` | #1E2117 | Deepest ink and the dark ground: on-dark logo versions, banners, the app icon dark variant. |
| `yellow` | #EBC017 | Horn yellow, the accent: the horn bell, medals, epaulettes, the sunrise disc behind Major. Keep it under a tenth of any layout. Never text on light grounds (1.7:1); text on it is on-yellow. |
| `yellow-shade` | #C99F00 | Shading on yellow: the inside of the horn bell, medal stars, leg scales. |
| `coral` | #EE5A44 | Major's comb and wattle, and the comb on the Crowhorn mark. In UI, the not good / danger status color (Lee, 15 Dec 2026). It is red-500, the base of the red range: use the red step made for the job (text, tint, border, solid fill), not coral everywhere. |
| `coral-shade` | #C2412F | Shading on coral: wattle folds and the inside of Major's open beak. |
| `red-50` | #FEF2F0 | Danger tint on light: the ground of an error banner or a selected danger row. Text on it is red-700 (5.1:1) or red-800. |
| `red-100` | #FEE2DD | A stronger danger tint on light: hover and pressed on red-50. |
| `red-200` | #FFC6BC | The border of a red-50 or red-100 panel on light. |
| `red-300` | #FFA192 | Danger text on red-900 and red-950 grounds, and the hover of red-400 text on dark. |
| `red-400` | #FF7A63 | Danger text and icons on dark grounds (4.8:1 or better on surface, surface-raised and surface-tint). |
| `red-500` | #EE5A44 | The base of the range, the same color as coral: status dots, marks and large fills. Text on it is near-black (4.8:1), never white (3.4:1), and it is never small text on light. |
| `red-600` | #D84734 | Icons and control borders on light, where only 3:1 is needed. Never small text. |
| `red-700` | #B93A27 | Danger text and icons on light grounds (4.9:1 or better), and the solid danger fill under white text (5.7:1). |
| `red-800` | #A03222 | Hover and pressed of a red-700 fill, and danger text where 7:1 is needed (7.1:1 on white). |
| `red-900` | #732318 | The border of a red-950 panel on dark, and danger text on red-100 and red-200 (6.9:1 or better). |
| `red-950` | #40140D | Danger tint on dark: the ground of an error banner. Text on it is red-300 or red-400. |
| `cream` | #FFF6E0 | Warm relief: badge and avatar backgrounds, Major's earlobe, and the keyline around Major on dark grounds. |
| `mint` | #A6EBDF | Major's puffed chest bib. Illustration only. |
| `amber` | #E39A30 | Warm accent from the drill-sergeant direction: Major's hackle and saddle feathers. Illustration and logo art only; never text. |
| `khaki` | #C9995A | The campaign hat's felt in Concept G and in mascot art. Illustration and logo art only. |
| `khaki-shade` | #97683A | Shadow side of the campaign hat crown and brim. |
| `leather` | #5B361F | The campaign hat's band. |
| `white` | #FFFFFF | Eye whites, on-dark wordmark, text on charcoal and near-black. |
| `line-strong` | #7A878C | Input and control borders: 3.4:1 or better on surface and surface-raised in both themes. |
| `on-teal` | #1E2117 | Text and icons on teal (6.2:1) and teal-bright (8.5:1) fills. Never white on teal. |
| `on-yellow` | #1E2117 | Text and icons on yellow fills (9.4:1). |

Theme colors (light is the default; dark follows the OS):

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `surface` | #FFFFFF | #1E2117 | Page background. |
| `surface-raised` | #F4F7F6 | #2A2E25 | Cards, panels, code blocks and tiles that sit on surface. |
| `surface-tint` | #DDF4F1 | #173A34 | Teal relief: the ground behind mascot art, selected rows, callouts. |
| `ink` | #1E2117 | #FFFFFF | Body text and icons on surface, surface-raised and surface-tint (12:1 or better in both themes). |
| `ink-muted` | #5B6A70 | #A3AEB2 | Secondary text, captions and metadata on surface, surface-raised and surface-tint (4.8:1 or better in both themes). |
| `ink-wordmark` | #3C494F | #FFFFFF | Headlines and the Blowhorn wordmark: charcoal on light grounds (8.6:1 on surface-raised), white on dark. |
| `link` | `teal-deep` | `teal-bright` | Links and interactive text on surface, surface-raised and surface-tint (4.9:1 light, 6.4:1 dark, or better). |
| `line` | #D5DEDD | #3C494F | Decorative hairlines and dividers. Not for control borders. |
| `focus-ring` | `teal-deep` | `teal-bright` | Keyboard focus: a solid 2px ring with a 2px offset in the ground color; 4.9:1 or better on every surface in both themes. |
| `ink-prose` | #1E2117 | #D8DCD4 | Docs running text on surface: 11.8:1 in dark, softer than ink for long reading. |
| `ink-nav` | #3C494F | #B8C0BE | Docs sidebar tree links, quieter than the article: 9.3:1 light, 8.8:1 dark on surface. |

### Type

Families (self-hosted, OFL; never loaded from another host):

| Role | Stack |
| --- | --- |
| `display` | `"Bricolage Grotesque", "Instrument Sans", system-ui, sans-serif` |
| `sans` | `"Instrument Sans", system-ui, -apple-system, "Segoe UI", sans-serif` |
| `mono` | `"JetBrains Mono", ui-monospace, "SF Mono", Menlo, monospace` |

Styles:

| Style | Family | Size / line | Weight | Tracking | Use |
| --- | --- | --- | --- | --- | --- |
| `display-xl` | display | 72px / 72px | 800 | -0.02em | Hero headlines on marketing pages and banners. One per page. |
| `display` | display | 56px / 60px | 800 | -0.02em | Section heroes, social cards. |
| `h1` | display | 40px / 46px | 700 | -0.015em | Page titles. |
| `h2` | display | 28px / 34px | 700 | -0.01em | Section titles. |
| `h3` | display | 20px / 26px | 700 | -0.005em | Card and panel titles. |
| `body-lg` | sans | 18px / 28px | 400 | 0 | Lead paragraphs on marketing pages. |
| `body` | sans | 16px / 24px | 400 | 0 | Default reading text. |
| `ui` | sans | 15px / 22px | 500 | 0 | Buttons, inputs, menus, table cells. |
| `caption` | sans | 13px / 18px | 500 | 0 | Captions, helper text, timestamps. |
| `code` | mono | 13px / 20px | 400 | 0 | Code, CLI, IDs, URLs like blowhorn.ai. |
| `label` | mono | 11px / 16px | 500 | 0.14em | Uppercase metric labels, eyebrows and sheet captions. Set the text in capitals. |

### Spacing

| Token | Value | Use |
| --- | --- | --- |
| `space-1` | 4px | Icon-to-label gaps, chip padding. |
| `space-2` | 8px | Tight stacks, inline gaps. |
| `space-3` | 12px | Control padding (vertical), list rows. |
| `space-4` | 16px | Card padding, page gutter on phones. |
| `space-6` | 24px | Gaps between cards; padding of large tiles. |
| `space-8` | 32px | Section padding inside panels. |
| `space-12` | 48px | Gaps between page sections. |
| `space-16` | 64px | Hero padding, banner margins. |

### Radius

| Token | Value | Use |
| --- | --- | --- |
| `radius-sm` | 6px | Inputs, chips, small buttons. |
| `radius-md` | 10px | Buttons, menus, speech-bubble shapes in UI. |
| `radius-lg` | 16px | Cards, panels, cover blocks. |
| `radius-xl` | 24px | Mascot art tiles and marketing cards. |
| `radius-pill` | 999px | Pills and tags. |
| `radius-icon` | 22.5% | App icon corner on the 1024 tile (230px). |

### Stroke

| Token | Value | Use |
| --- | --- | --- |
| `stroke-mascot` | 5px | Charcoal outline on Major art drawn on a 420px-tall canvas (about 1.1% of his height). Scale it with the art, never thinner than 1.5px. |
| `stroke-icon` | 1.75px | UI icon stroke on a 24px grid (lucide-react and the platform marks), round caps and joins. |
| `stroke-hairline` | 1px | Dividers in line and line-strong. |

### Shadow

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `shadow-soft` | `0 8px 24px rgba(30, 33, 23, 0.12)` | `0 8px 24px rgba(0, 0, 0, 0.45)` | Menus, popovers and dialogs. |

<!-- FOUNDATIONS:END -->

## Brand colors and text

- Use the [Blowhorn brand tokens](static/assets/brand/tokens.json) for site components, including imported controls. Map third-party styles to these tokens rather than keeping their default palettes.
- Reserve the primary action text color (Caribbean green or Keppel green) for links and buttons. That color tells readers they can act. For non-interactive text, use an approved text token such as `--ink` or `--ink-muted` so a heading, label, or caption doesn't look clickable. This is a text rule, not a restriction on fills, borders, or illustrations.

## Whitespace and rhythm

Whitespace separates ideas. A title never touches its content, and sections never run together. On the site these rules live in one token block at the end of `assets/css/site.css` ("Whitespace and rhythm"), with the current values set in `assets/css/calm.css`; shared classes (`.section`, `.agent-section`, `.compare-section`, `.brand-section`, `.section-head`, `.page-head`, `.section-body`, `.grid`, `.card`) read the tokens, so spacing is structural, never a per-page patch.

| Token | Mobile | Desktop (>= 900px) | Use |
|---|---|---|---|
| `--head-gap` | 40px | 56px | Section head (or bare h2) to its content, minimum; also the gap between stacked sections |
| `--eyebrow-gap` | 12px | 12px | Label to heading |
| `--intro-gap` | 16px | 16px | Heading to its intro paragraph |
| `--grid-gap` | 24px | 32px | Card grid gutters |
| `--stack-gap` | 16px | 16px | Stacked items (FAQ, lists) |
| `--card-pad` | 28px | 36px | Card padding |
| `--text-measure` | 64ch | 64ch | Paragraph line length (running text only; see Tables and wide content; the full column in a docs column, see Docs reading) |

Rules:

- Never let a title touch its content: heading-to-content is at least `--head-gap` (40px mobile, 56px desktop). Wrap the title and intro in `.section-head`; whatever follows gets the gap automatically.
- Sections have no block padding (`.section`, `.agent-section`, `.compare-section`, `.brand-section`, `.pricing-section`, `.pp-section`). A section that follows other content gets one `--head-gap` of top margin instead, so stacked sections sit one head gap apart on every page and never touch (20 Nov 2026, section padding left too much whitespace). Hero blocks carry no bottom margin; the section after them supplies the gap. There is no `--section-y` token.
- Separate sections with whitespace only; no hairline divider between neighboring sections (calm refresh, 19 Nov 2026). Glass panels that are their own section keep their inner padding and take the same one head gap of air. Use background shifts only where a section is a distinct moment (CTA, the Major); a tinted band pads its own content by `--head-gap`.
- In-page anchors land at the section top: html `scroll-padding-top` clears the sticky header, so sections need no `scroll-margin-top`. The internal header wraps to several rows on narrow screens, so `header-internal.html` sets `scroll-padding-top` from its measured height.
- Keep paragraphs at or under `--text-measure` (about 60-68 characters). Section heads max out at 44rem.
- Cards get `--card-pad` on every side and `--grid-gap` between them. Don't shrink either to fit more in; cut copy instead.
- Never hard-code a margin or padding in px on a page template. Add or reuse a token.
- Check 1280, 390 and 320 widths, light and dark, before merging.

## Docs reading

Docs pages are read for minutes at a time, so they are calmer than the marketing pages. Source: "Docs reading" in `assets/css/site.css`, the docs background in `assets/css/calm.css`, the sidebar link color in `assets/scss/_styles_project.scss`.

| Piece | Light | Dark (contrast on `--surface`) |
|---|---|---|
| Prose ink, `--ink-prose` | `#1E2117` | `#D8DCD4` (11.8:1) |
| Headings, `--ink-wordmark` | unchanged | `#EDEDED` (14.0:1) |
| Sidebar tree links, `--ink-nav` | `#3C494F` | `#B8C0BE` (8.8:1); the current page stays teal |
| Inline code | text color | text color on `--glass-fill-solid` (10.5:1) |

- **Type.** Paragraphs, list items, definitions and quotes are 17/28. Paragraphs sit 20px apart and list items 12px apart. The page lead, tables, cards, the inline contents and the page footer keep their own type. The body face stays Instrument Sans.
- **Measure.** `--text-measure` is 100% in a docs column (`.docs-page`, which the internal pages share): running text fills the content column up to the contents rail, about 850px at 1440px, and leaves no empty strip beside it.
- **Inline code.** 0.875em in running text. A token of 24 characters or fewer never splits, here and on the legal pages (`layouts/_partials/code-short.html` marks it `code-short`); a longer one wraps. `make check-docs-layout` measures it on the legal pages.
- **Ground.** No drifting glow behind docs in dark: a plain, still `--surface`.
- **No pure white.** Docsy's dark text and code colors follow `--ink`.

## Tables and wide content

The measure bounds running text, not the column. Source: "Data tables" and "Line length" in `assets/css/site.css`, `layouts/_markup/render-table.html`.

- **Docs frame.** Docs pages (`body.docs`) frame the header, the docs shell and the footer in `--measure-docs` (1440px) instead of `--measure` (1120px): the shell is three columns (sidebar, content, contents rail), so at 1440px the content column is about 850px, not 530px. Header, sidebar and footer share one left edge.
- **Fluid prose.** A docs column is `.prose.prose-fluid`: it takes its whole grid track. Paragraphs, lists, quotes, headings and the section index keep `--text-measure` (the full column on docs pages, see Docs reading); tables, code cards, figures and card grids use the full column. Use `.prose-fluid` for any other column that mixes prose with wide content; never cap a whole column at the paragraph measure.
- **Data tables.** Every Markdown table renders inside `.table-scroll` (a keyboard-focusable group) with one look: 14/20 type, semibold header in `--ink-wordmark`, a hairline under each row, first column flush with the text. Docs tables span the column. In a three-plus-column docs table each description column (one after the key whose cells average 40 characters or more, else the one with the most text; tagged `table-desc` by the render hook, wherever it sits) keeps a 12rem floor (about 26 characters a line; two of them still fit beside a tool name at 1440px), so a table that must scroll never collapses it to a word a line.
- **The key column fits its content.** A docs table's first column (the tool, flag or field each row is about) is as wide as its widest cell and no wider; the table's spare width goes to the columns after it. A prose key wraps at `--table-key-cap` (14rem), so it cannot dominate a narrow screen; an identifier never wraps, so a key column is never narrower than its longest identifier, and an identifier key is never cut or spilled to meet the cap (below 640px the whole table scrolls, key included). Column headers are short labels and stay on one line; a description header may wrap. The render hook puts each key in a `.table-key` block (as wide as its content, capped, never under its longest unbreakable run).
- **Identifiers never split.** Code in a docs table cell does not wrap; a table too wide for its column scrolls inside its wrapper. Code in other tables (the field manual's commands) breaks only at its spaces. Inline code and running text use `overflow-wrap: break-word`, never `anywhere`: they break inside a token only when it cannot fit on a line of its own, and they never shrink a table or flex column's minimum width. One exception: the internal Browser quality page's Every run table (`internal-browser-quality "runs"`, class `browser-runs`) must fit its 1440px column without scrolling, so it lists suites, versions and failing tests one per line and lets a suite or failing test name break after an underscore when its column is narrower than the name.
- **Scroll affordance.** While a table has more to one side, that edge fades out (a mask driven by the wrapper's scroll position, so it reads on light, dark and the dark glow). A table that fits shows no fade, and a focused table drops it so the focus ring shows whole. From 640px a docs table's first column is sticky: it takes the page surface and a neutral column rule only once the table has scrolled. On a phone the whole table scrolls. Browsers without scroll-driven animations get the same scrolling table without the fade or sticky column.
- **Internal tables maximize.** On the internal site only, every table has a right-aligned **Maximize** button above it (`cmp-bar.html`) that opens it in a full-window dialog with **Full screen** and **Close**. Use the partial for a new internal table template; never restyle the button per page ([docs/deploy.md](docs/deploy.md#internal-tables)).
- `make check-docs-layout` (in `make check`) measures every docs page in headless Chrome at real screen sizes (1440x900, 1024x768, 768x1024, 375x812, 320x568) and fails a sideways page scroll, a wrapped identifier in a table, a table narrower than its column, a key column wider than its widest cell (a prose key counted at 14rem, an identifier in full) or a key spilling over its column, a paragraph without a measure, or a 1440px column under 800px or out of line with the header.

## Docs navigation on narrow screens

A reader who lands on a docs page sees the page first. Source: "Docs menu" and "On this page, inline" in `assets/scss/_styles_project.scss`, `layouts/_partials/sidebar-tree.html`, `layouts/_partials/docs-toc-inline.html`, `assets/js/docs-toggle.js`.

- **One breakpoint.** The docs shell stacks into one column below 992px, and the section nav follows that same breakpoint (Docsy's own is 768px, which put about forty links above the article at 768 to 991px).
- **Docs menu.** Below 992px the sidebar is one row: the search field, always visible, and an outline "Docs menu" button with a chevron. The button's visible text is its name; it carries `aria-expanded` and `aria-controls`. Opened, the nav is a bounded panel (at most 70vh) under the row that scrolls on its own, with the current page scrolled into view; Escape closes it and returns focus to the button. From 992px the nav is always in the sidebar and the button is gone.
- **On this page.** The contents rail shows from 1280px. Below that, the same list is a closed `<details>` disclosure under the page title and lead (a list, not a second nav landmark); following a link closes it. Article pages carry it; the docs landing, a hub of cards, does not.
- Controls use the page's tokens: 40px minimum height, `--line-strong` edge, `--radius-md`, `--surface`, the focus ring (`--focus-ring`), the docs sidebar's 14/20 text size at weight 600, and the one docs chevron (the `docs-chevron` mixin, shared with the sidebar's section folds).
- `make check-docs-layout` fails when the article title starts below the top half of the first screen at any width, when the nav is open on load or the button is missing or off the search row below 992px (or the reverse from 992px), when the inline contents are missing below 1280px or show beside the rail, and when, below 992px, the opened menu is taller than 80% of the screen, marks or shows no current page, or does not close on Escape with focus back on its button. It measures every docs page at real screen sizes (1440x900, 1024x768, 768x1024, 375x812, 320x568).

## Cards

**Liquid glass (Lee, 30 Dec 2026).** `assets/css/calm.css` draws every dealt card (`.card`, `.proof-card`, `.machines-card` with a variant class) as a pane of liquid glass: a bright top edge, a thin rim, a soft shadow, a 24px radius, and one hue per variant pooled in two corners. Field is teal, Plain sky, Stamp violet, Dispatch orchid, Paper yellow, so the neighbor rule that deals variants also deals color. This replaces the calm cards of 19 Nov 2026. Two variants draw themselves in `cards.css`:

- **Beacon** (`card-beacon`): a dark pane with a lit edge and a glow under it, the same in both themes. For AI and agent content, and the one card to look at first. At most one per row.
- **Aurora** (`card-aurora`): glass over a wash of orchid, violet and yellow. For a promise, an outcome or an invitation. At most one per row.

Dealt cards carry no `backdrop-filter`: the field behind them is already soft, and a blur per card costs scrolling speed. The page ground is a faint field of teal, sky and violet, plain behind docs. The table below describes the variant system calm.css sits on; its fills and edges show only where a variant class is used without `.card`.

Two rules, from the owner's order of 2 Nov 2026:

1. **No stripe on one edge.** A card, callout, quote, table row or panel never carries a colored stripe on one side: no `border-left` or `border-right` (or inline start or end) in a color, no inset shadow down one side, no `::before` bar, and no hard offset shadow (an outer shadow with no blur pushed off one or two edges, the retired `shadow-pop` sticker that the Download button and the Major card wore; Lee, 2 Nov 2026). Depth is the soft `--glass-shadow`. A card keeps an even border on all sides, or none. Emphasis comes from the eyebrow label, the type and the fill. Neutral 1px column rules, the selected-tab mark and checkmarks are structure, not stripes.
2. **No single generic card.** Pick the variant by what the content is. No two cards in the same row share a variant, and no card shares one with the card directly above it, at any width the grid is shown at: a 3-column grid that drops to 2 columns on a tablet and 1 on a phone has to hold at all three.

The variants live once, in `assets/css/cards.css`. The same file is published unminified at `/assets/brand/cards.css` for tells.blowhorn.ai. `.card` (padding, radius, gaps) stays the structural base in `site.css`; a variant only sets the look.

How a grid gets its variants:

- **A loop** calls `layouts/_partials/card-variant.html` with the card's index, the grid (`"grid" "grid-3"`, or `"cols"` with every column count it shows), the number of cards (`"n"`, required) and, if the default does not fit the content, the variants in order of preference. `card-deal.html` deals them card by card: each card takes the first variant that no card in its row and not the card above it holds, at any of those widths, and the build fails when the variants run out. A grid that shows 3 or 4 across needs four variants once it has a second row.
- **A grid class** that holds cards lists its column counts in `card-deal.html`, so keep that map in step with the CSS. Card grids use fixed breakpoints, not `auto-fill`, so the counts are known.
- **A filter** that hides cards (`resources.js`, `action-filter.js`) hands the variants out again: the grid prints its deal as `data-card-deal`, and `assets/js/card-deal.js` gives its first k entries to the k visible cards after each change (the deal for fewer cards is always the start of the deal for more). Load the filter through `layouts/_partials/filter-script.html`.
- **Docs cards** come from the synced Markdown without a variant; `layouts/_partials/docs-content.html` deals each grid of them for the columns its container shows. Two grids are dealt by content instead: the start list (Install on paper, the featured item; platforms on dispatch) and the quadrants (Reference on dispatch, Explanation on stamp). `card-deal.html` still checks an explicit deal: one variant per card, a known variant, and the neighbor rule at every width, or the build fails.
- **A hand-written grid** names each card's variant; or, better, calls the helper with literal indexes; check it at every width the grid shows. Count only the cards drawn: collect a filtered list first, then range over it.

Paper and Dispatch keep one palette in both themes, so they also set `--ink`, `--ink-muted`, `--link`, `--line` and `--surface-tint` for everything inside them. A component rule that reads those tokens stays legible inside either card without a per-variant override. A card link's round arrow chip fills with `--card-chip`, which defaults to `--surface-tint`; Field, whose own fill is that tint, sets it to `--surface` so the chip still shows.

| Class | Name | Use for | Fill | Edge | Text (light / dark) | Contrast |
|---|---|---|---|---|---|---|
| `card-paper` | Field order | Major's voice, testimonials, the one featured item in a section | cream in both themes | 1.5px near-black, no shadow | near-black ink, charcoal muted | ink 15.2:1, muted 8.6:1 in both themes |
| `card-dispatch` | Dispatch | developer notes, API and JSON facts, commands | near-black in both themes | 1px dashed teal-shade (#008F80) | cream ink; secondary text and mono `>` label use approved non-action text tokens (target) | cream ink 15.2:1 |
| `card-stamp` | Stamp | facts, stats, guarantees, proof points, compliance | none (the page shows through) | 2px ink (1px border plus a 1px inset ring, so the box matches the other variants); label boxed in mono caps | ink, ink-muted | 16.3:1 and 5.6 / 7.2:1 for muted; edge 16.3:1 |
| `card-field` | Field | feature and explanation grids, the common case | surface-tint | none; the hover edge is line-strong | ink, ink-muted | 14.2 / 12.4:1 ink; 4.9 / 5.5:1 muted |
| `card-plain` | Plain | secondary lists, link lists, low emphasis | none | 1px line-strong on all sides | ink, ink-muted | 16.3 / 16.3:1 ink; 5.6 / 7.2:1 muted; edge 3.7 / 4.4:1 |
| `card-beacon` | Beacon | AI and agent content, the one card to look at first | deep blue-black with a sky glow, both themes | 1px sky-to-violet light | white, pale blue | 7.1:1 or better |
| `card-aurora` | Aurora | a promise, an outcome, an invitation | orchid, violet and yellow wash over surface | 1px orchid | ink, ink at 82% | 4.7:1 or better, both themes |
| `card-glass` | Glass | one floating surface over content: a menu, the header, a hero. Also the `.glass` panel class. Never on a grid | liquid glass (sheen, blur, rim) | rim highlight, no solid edge | ink, ink-muted | 16.0 / 15.0:1 ink; 5.5 / 6.6:1 muted |

The Dispatch text column is the target. Existing styles use muted mint and a teal label in some views. This records current practice, not approval to use illustration tokens for text. Align those styles separately with the approved text tokens.

Ratios are WCAG 2.1 for the pair named, computed for light and dark. Two edges are deliberate:

- **Paper in dark mode** keeps a near-black outline on a near-black page, so the edge you see is the cream fill against the page (15.2:1).
- **Plain uses line-strong, not `--line`.** `--line` is 1.4:1 on white, under the 3:1 a UI boundary needs.

Do:

- Pick the variant by content, then check every card in its row and the card above it at 390, 820 and 1440px.
- Give every card link the same hover: a 2px lift and a stronger edge. Nothing moves under reduced motion.
- Let a featured item be paper, and let one stat row be stamps.
- Let a featured item stand out by fill and type, never by a stripe.

Don't:

- Draw a stripe on one edge, on a card, a quote, a table row or a callout.
- Give a button, card or tile a hard offset shadow (`4px 4px 0 0`); a primary button stands out by its teal fill.
- Put the same variant on two cards in a row or on a card and the one above it, or make a whole grid one variant.
- Put the `card-glass` variant on a grid of cards: a dealt card is already glass, with its own hue.
- Hard-code a card's colors in a template: add a variant, or use an existing one.

Live specimen: [blowhorn.ai/brand/#cards](https://blowhorn.ai/brand/#cards).

## The wide palette

Teal stays the brand and the only color for actions and links. Three hues join it for light and depth (Lee, 30 Dec 2026): glass cards, glows, the menu and the page ground. They are site tokens in `assets/css/site.css` and are not in `tokens.json`, which copies the product repository's file.

| Hue | Base | `-bright` (on dark) | `-deep` (on light) |
| --- | --- | --- | --- |
| `sky` | #4C9BFF | #8CC4FF | #1D5FB4 |
| `violet` | #8E6BFF | #BBA6FF | #5B3BC2 |
| `orchid` | #F26BB5 | #FFA3D3 | #A82A70 |
| `night` | #0A1512, the ground of the open menu | | |

Never use them for a button, a link or a status. Small text takes `-deep` on light and `-bright` on dark, never the base.

## The menu

The header's groups open as a curtain: the bar and its panel turn into one dark surface (`night`) across the page, in both themes, and the page behind dims. Source: `layouts/_partials/header.html`, "Panels" in `assets/css/site.css`, `assets/js/nav.js`.

- **Product** cards are all one size. The art sits in a window of fixed height, so no picture makes its card taller. The name is 23px display type.
- **Solutions** opens with the AI native block: every AI page, then "Works with your agent", which lists each `agents/` page that names a `logo`. A page without one (the CLI) is a product, not an agent, and sits under Product.
- A new role, use case, solution or agent page appears in the menu without an edit here.

## The red range

Red is a range built on `coral` (`red-500`), because coral alone fails as small text on white and under white text. Take the step by its job, and never add a red outside the range:

| Job | Light | Dark |
| --- | --- | --- |
| Danger text and icons (`--danger-text`) | `red-700` | `red-400` |
| Status dot, mark, chart bar | `red-500` | `red-500` |
| Error banner: ground / border / text | `red-50` / `red-200` / `red-700` | `red-950` / `red-900` / `red-300` |
| Solid fill with white text (`--danger-solid`); its hover | `red-700`; `red-800` | `red-700`; `red-800` |
| Coral fill with near-black text; its hover | `red-500`; `red-400` | `red-500`; `red-400` |

Only a third party's own mark and the mascot art (`coral-shade` included) carry another red.

## Buttons

A button does something: it starts a download, opens a step, submits, or takes the visitor to the next part of a task. A link goes somewhere to read. The two must never look alike, because a visitor who mistakes one for the other expects the wrong thing. Every `.button` is exactly one of three kinds, in this order of weight, and `make check-install-cta` fails a `.button` with no kind or two:

| Kind | Class | Looks like | Use it for |
| --- | --- | --- | --- |
| Primary | `.button-primary` | **A fill.** Full Keppel (`teal`), `on-teal` lettering, a `teal-shade` edge on light grounds; `teal-bright` on hover | The one action the view exists for. One per view in its main content. |
| Secondary | `.button-secondary` | **A tonal fill.** `mint` with a 1px `teal-shade` edge and `near-black` lettering; in dark, `teal-deep` mixed into `near-black`, no edge, `white` lettering. One step deeper on hover | The next action, or a sole action that is not the view's purpose. |
| Tertiary | `.button-ghost` | **A line.** No fill, a 1px `line-strong` outline, `ink` lettering; `surface-tint` on hover | A lower-priority action beside a primary or secondary. |
| Text link | none (`a`) | `link`-colored text, no box | Going somewhere to read: docs, release notes, checksums, "See every platform". Never styled as a button, and never a button styled as a link. |

- Weight steps down from full fill to tonal fill to line. The two fills differ in lightness and not only in hue: two greens of equal lightness read as equals, and to a color-blind visitor as the same button. Colors come from the `--button-*` tokens in `site.css`; change them there, never on a page.
- All three share the 44px target (the header and the cookie bar set compact sizes, never under 36px), `radius-md`, `ui`-weight lettering, the focus ring and the pressed inset. Lettering is never the link color, so a button beside a row of links still reads as a button. Hold lettering at 4.5:1 in every state, and at 3:1 against the page the tertiary's outline and, on light grounds, the edges of the primary and secondary. `teal-shade` is an edge, not a fill: `on-teal` lettering on it is under 4.5:1.
- Pick by what the action is on this view, not by habit: the action a page is named for is its primary, even when a later step is the product's favorite.
- A component with its own styled button (the Tells thanks card's `.tells-thanks-button`) is the one exception to the three kinds, listed in `KIND_EXEMPT` in `check_install_cta.py`.
- In Figma, website designs use the [Site button component](https://www.figma.com/design/mM9B4Zv9ON3pIyh3IvB4Il/Blowhorn?node-id=1528-43973), which draws these three kinds in every state, light and dark, from `button/*` variables named after the `--button-*` tokens. Change the two together, and never draw a button by hand. The file's other component, [Button](https://www.figma.com/design/mM9B4Zv9ON3pIyh3IvB4Il/Blowhorn?node-id=37-77), is the desktop app's: its neutral secondary and its boxless Ghost and Link are never used on the site.

## Install call to action

- Every install link says "Download" and comes from `layouts/_partials/download-button.html` (kind primary, secondary or text). The header's is always secondary.
- A view has one teal primary (`.button-primary`) in its main content; see "Buttons" above for the secondary and tertiary. Inline links and free checks stay text links.
- `make check-install-cta` (in `make check`) fails a second primary, a `.button` without exactly one kind, or an old label. Docs are skipped; the home page is pending its rebuild (#418).
- `/download/`: step 1's Download (the Mac app, or the Windows preview for a Windows visitor) is the only primary, because downloading the app is what the page is for and the first thing to do. The extension's "Add to browser" (step 2) is secondary; it becomes the primary on `/download/thanks/`, where it is the next step. Every other Download (the Mac and Windows cards, the Windows pointers ZIP in `static/downloads/`), the CLI and blowhorn-axi links and the bookmarklet are secondary buttons. The Windows app card follows `data/download.json`: with its `windows` field it lists the preview (a boxed "Preview" badge, a secondary Download straight to the installer with its name and size, links to the install guide and the `.sha256`, then the tertiary "Notify me of the full release"); without it, it is the muted coming-soon card with only the notify button. Either way the waitlist form's submit is a form button, not a page call to action. See "Download page" below.

## Download page

`/download/` (`layouts/download.html`) reads top to bottom as: get it, then everything else.

1. **The hero** is the title, one line, and the two setup steps on one glass panel: step 1 the app (its Download is the page's one primary), step 2 the browser extension (secondary). Side by side from 820px, divided by a neutral column rule; stacked below that, with the icon above each step on a phone.
2. **Step 1 is picked for the visitor's computer.** It shows the Mac (and does with no script); `download.js` shows the Windows preview instead to a Windows visitor, only when the page has one. Under the panel one line points to every platform, or, before the preview, to the Windows waitlist. Never guess a download the page does not carry.
3. **Every platform** is one card per platform. A card is a head (icon, title, facts), one sentence, and a file row: the requirement and the file's facts on the left, its secondary Download on the right, between two hairlines. Links (release notes, checksums, install guide) close the card, at its foot.
4. **Tools** are the Blowhorn CLI and blowhorn-axi side by side, each with its eyebrow, its facts, one terminal card and its requirement, button and links at the foot. The bookmarklet and the Windows pointers each span a row below, in two halves: the copy, then the video or the file row.
5. **What you need** closes the page with the exact requirement sentence.

Facts (version, size, date) are one muted caption line joined by middle dots; a wrapped line ends on a dot, never starts with one, and a fact the script has not filled yet takes no space. Statuses such as "Preview" are a boxed mono badge, never a pill. Every card states its own minimum (`.download-req`). The page has no section navigation; the line under the hero is the only jump. `make check-download-page` checks the built structure.

## Concision

Say less, more clearly. Turn the verbosity dial down a notch from your first draft.

- One idea per sentence. Cut a sentence before you add one.
- Section intros are 2 sentences or fewer. Card bodies are about 30 words or fewer.
- Cut redundant clauses, filler ("that is what lets you", "as many as you need"), and doubled examples. One example beats three.
- Keep facts, guardrail wording and SEO terms; cut the padding around them. Don't shorten legal text substantively.
- No em dashes. No period at the end of a section title.

## PR checklist: whitespace, cards and concision

- [ ] Every heading has at least `--head-gap` before its content; nothing touches
- [ ] New sections use the shared section and `.section-head` classes, not page-specific spacing
- [ ] Sections are clearly separated (whitespace, then divider or background shift if needed)
- [ ] Paragraphs stay within `--text-measure`; cards use `--card-pad` and `--grid-gap`
- [ ] Tables, code and figures use the full column (`.prose-fluid`); no identifier in a table wraps; wide tables scroll inside `.table-scroll`
- [ ] Docs pages: the article title is on the first screen at 320 to 1440px; the Docs menu and On this page disclosures work by keyboard
- [ ] No colored stripe on one edge of a card, callout, quote, table row or panel, and no hard offset shadow; no two cards in a row, and no card and the one above it, share a card variant, at any width the grid shows
- [ ] Checked at 1280, 390 and 320 px, light and dark
- [ ] Component colors come from brand tokens; primary action text colors appear only on links or buttons
- [ ] One teal primary per view; install links come from `download-button.html` and say "Download"
- [ ] Intros <= 2 sentences, card bodies <= ~30 words, one idea per sentence
- [ ] No em dashes; no trailing periods on section titles

## Code and commands

Rule (Lee, 12 Oct 2026): **anywhere the site shows a command a reader might run, it can be copied in one click.** Source: `layouts/_partials/code-card.html`, `layouts/_markup/render-codeblock.html`, `assets/js/code-card.js` and the "Terminal code card" section of `assets/css/site.css`.

1. **Every code block is a terminal code card:** title bar with three dots, a file or `terminal` label, a language pill and a Copy button, in a window that is light in light mode and near-black in dark mode (a window, not a card variant; see Cards). Docs fences get it through the render hook; layouts call the partial.
2. **Declare the language.** Each card names the language of its actual content (`bash`, `markdown`, `json`, `toml`, `yaml`...) so Chroma can highlight it with brand tokens. For syntax text, use legible brand foregrounds other than the primary action colors. Audit existing Chroma foregrounds separately for those exact colors. Markdown front matter is highlighted as YAML.
3. **Prompts and output are never copied.** Shell cards draw a `$` before each command line (not before comments, blank lines or continuation lines) as an unselectable element that copy drops. Untyped or `text` fences are sample output: labeled `output`, muted, no copy button.
4. **Inline commands in prose** (`blowhorn ...` in backticks) get a small copy button after them. A layout marks any other inline command with `data-copy` (`<code data-copy>npx blowhorn-axi</code>`), since the script cannot tell it from a name. Commands with placeholders such as `<url>` are not copyable; show them in a card with the placeholder explained instead.
5. **Accessible:** the copy button is a real button with an `aria-label`, reachable by keyboard, and "Copied" is announced through an `aria-live` region. Code scrolls horizontally rather than wrapping; it must work at 320px.
6. **No third-party scripts** for highlighting or copy: Hugo's built-in Chroma with class output, and a small local script.
7. **Set as typed.** JetBrains Mono's ligatures (`calt` and `liga`) draw `-<`, `>-`, `--` and `://` as joined glyphs. `code`, `kbd` and `pre` turn them off with `font-feature-settings: var(--font-mono-features)`; any other rule that sets commands, paths or URLs in `--font-mono` sets it too, after any `font` shorthand, which resets it.

## Interface art

The miniature product UI in the Product menu and the homepage "Ways in" section is one partial, `layouts/_partials/interface-art.html` (styles under "Interface art" in `assets/css/site.css`). It is drawn from the real surfaces, never invented:

- **Desktop app** copies the console: lights at the top of the left rail (hidden-inset title bar, no URL bar), the Crowhorn and wordmark, "+ New activity", the five places (Dashboard, Activity, Profiles, Performance, Posture) and the "on watch" status line, beside Activity's Upcoming list. Sources in the product repository: `desktop/src/renderer/console/ConsoleRail.tsx`, `places.ts` and `desktop/src/ui/PlatformIcon.tsx`. When the app's rail or vocabulary changes, update the art.
- **Web app** and **Chrome extension** share a Chrome-on-Mac frame (`interface-art-browser.html`): lights at the far left of the tab strip, back/forward/reload, the omnibox, a bookmarks bar; the extension adds the pinned Blowhorn icon.
- Platform marks are the app's monoline marks (`interface-art-mark.html`), not filled brand logos. App labels say "activity", never "post".
- The menu's narrow rows draw the art at 92px; a container query in the same CSS keeps each piece legible there. Check both widths, light and dark.

## Home page length

The Signal home page answers one visitor's questions in order: is this my problem, does it work for people like me, what does it do, can I trust it, what does it cost, how do I get it. Ten sections follow the hero. Keep it there:

- A new topic goes into a section that already answers its question, or onto its own page with a link from one. It does not get a new home section.
- Four customer quotes, chosen because they speak to the pains above them. The rest rotate on the role and solution pages.
- The Solutions menu lists use cases and solutions, so the home page does not.
- One thing is said once: AI agents are covered by "Ways in" and `/ai/`, distributed teams by the close of "How it works" and `/solutions/distributed-teams/`, risk by Trust.
- A section that leaves keeps its old anchor working through `anchor_redirects` in `content/en/_index.md`.

## Scroll reveals

On the Signal home page, each `section.section` below the hero settles in once as it scrolls into view. `assets/js/home-reveal.js` (Motion, bundled with `js.Build` in `layouts/home.html`) fades the eyebrow, the headline and the lede in a short stagger, about 0.08s apart, then the body a beat later. Each piece moves from opacity 0 and a 20px rise to rest in about 0.65s, ease `0.2, 0.7, 0.2, 1`. Transform and opacity only.

Pricing, compare, versus and solutions sections settle the same way through `assets/js/section-reveal.js`, a plain script (IntersectionObserver and the Web Animations API, no Motion bundle on marketing pages) loaded only where the page's `main` carries `data-reveal`. The section head staggers, then the body a beat later, on the same timing.

The hidden start is set by the script, never by CSS. With JavaScript off, or with `prefers-reduced-motion: reduce`, every section is fully visible and nothing moves. Anything already in the viewport when the script runs stays visible, so the hero and the first screen do not flash. A hash target (`#platforms`, `#how`, `#trust`, `#download`, or any other id in a section) or focus inside a hidden section shows that section at once, with no animation. Content stays in the accessibility tree.

## Page transitions

Same-origin page loads cross-fade through cross-document view transitions, opted into in `assets/css/site.css` (the sheet every marketing and docs page loads, so both documents in a navigation carry the opt-in). The old page fades out and the new one fades in with a 4px rise, 180ms, opacity and transform only. The sticky header is named (`site-header`), so it holds still while the page under it changes. The whole block sits inside `@media (prefers-reduced-motion: no-preference)`: reduced-motion readers, and browsers without cross-document view transitions, navigate exactly as before, with no JavaScript involved either way.

## Mascot consistency

Mascot art comes from the product repository's locked style (`marketing/cast/major-blowhorn/STYLE-LOCKED.md` and `consistency.md` there: one locked prompt, reference images, no text in the art). The oil-painting process that used to be described here is historical; never start a new scene from it. On the site:

- Use the official art in `static/assets/brand/mascot/`; one character per page, and only Major and the General speak, in a speech bubble below.
- Lore art for /major/ lives in `static/assets/brand/mascot/lore/` as WebP with alt text.

## Speech bubbles

Every bubble uses `layouts/_partials/bubble.html`; styles are under "Speech bubble" in `assets/css/site.css`. The body and tail are one silhouette with one continuous outline. Never draw a tail as its own stroked shape. Tails: `left`, `right`, `top`, `bottom`, or `auto` (bottom on narrow screens, left from 720px). The live specimen is on [blowhorn.ai/brand/#bubbles](https://blowhorn.ai/brand/#bubbles).

| Variant | Use for | Fill | Outline | Text | Contrast |
|---|---|---|---|---|---|
| default (neutral) | quotes, lists of lines | surface | near-black, cream in dark | ink-wordmark | 9.3:1 light, 16.3:1 dark |
| `paper` | Major speaking | cream | yellow-shade | charcoal | 8.6:1 |
| `mint` | what a person says to an agent | mint | teal-deep | charcoal | 6.9:1 |
| `command` | Major's orders, calls to action | teal-deep | none | white | 5.6:1 |

Paper, mint and command keep their colors in dark mode so a voice looks the same in both themes; neutral follows the theme. All pass WCAG AA for body text.

- Do pick the variant by who is talking, and use the same variant for the same voice on every page.
- Do keep command to one per section.
- Don't mix variants within one list, put links or buttons inside a bubble, or use teal (#00B39F) as a fill under white text (2.6:1).
- Current assignments: Major's intros and asides (/major/ hero, the home sign-off above Download, /brand/, the 404) are `paper`; the home "Fall in, profiles" rally and the army demo's yells are `command`; the agent pages' Try saying prompts are `mint`; the /major/ Greatest hits list is neutral.
- The storybook variant is retired: its only page, the /home-alt/ preview, was deleted with the flat storybook art.


The shared site header binds its menu immediately after the header markup and before the page body, so the narrow-screen menu does not move the content on first paint. With scripts disabled, the full navigation remains available.
