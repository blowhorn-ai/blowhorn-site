# Home page pains

The "Sound familiar?" section sits right under the home page hero. The hero headline
names one pain; this section takes it up, so the visitor sees their own problem
before any feature. The sections below it then read as answers.

- Copy: [`data/pains.json`](../data/pains.json), checked against
  [`schemas/pains.schema.json`](../schemas/pains.schema.json) by `make check-schemas`.
- Layout: [`layouts/_partials/home/pains.html`](../layouts/_partials/home/pains.html),
  called from `layouts/_partials/home/signal.html`.
- Graphic: [`layouts/_partials/home/pain-graphic.html`](../layouts/_partials/home/pain-graphic.html)
  draws a pain's `rows` as one panel, once per side. The dock icons are
  [`pain-art.html`](../layouts/_partials/home/pain-art.html), by the pain's `id`.
- Script: [`assets/js/pains.js`](../assets/js/pains.js), in the home page bundle
  (`make test-pains`).
- Styles: "Sound familiar?", "Pain graphic" and the stage in `assets/css/home-signal.css`.

## The stage

With motion allowed, the script turns the list into a stage: one pain at a time, the
pain and its graphic on the left, the relief and the same graphic on the right. The
pain side shows first; then the relief side arrives beside it and its marks turn teal
one by one. Both sides stay in view. A dock of tiles under the stage picks the pain. It
plays through the pains while the stage is in view and nobody is pointing at it or
focused in it, and the first pick stops it for good, until the reader presses Play
motion.

As served, with scripting off, or under `prefers-reduced-motion`, the section is a list
of every pain, each with both graphics and both texts, and no dock. Layout is decided by
CSS: the script only sets `data-live` on the stage, `is-on` on the pain shown and
`inert` on the rest, so every row stays in the page. Every row shares one grid cell, so
the stage is as tall as its tallest pain and nothing below it moves.

## The graphic

Each pain has one graphic, drawn twice: a small panel with a `caption` and three `rows`.
The two sides share the caption and every row's `label`; only the value and its mark
change, from `before` (coral, a cross) to `after` (teal, a check). A reader who sees
only the graphic sees what was wrong and that the same thing is now right.

- Keep the two sides the same picture. Never give one side a row, a caption or a drawing
  the other lacks.
- `before` is the visitor's day or a generic tool, never a real competitor's name.
- `after` states only what the row's `how` or a public page already says.
- Color is paired with shape (cross, check), and the graphic is decorative
  (`aria-hidden`): the row's text says everything it shows.
- A new pain also needs a dock icon in `pain-art.html`; the build fails without it.

## A row

Each row is one pain and its relief, side by side (stacked on narrow screens):

| Field | What it says |
| --- | --- |
| `pain` | The pain, named in a few words. |
| `feels` | The pain in the visitor's own words, second person. A scene, not a claim about a competitor. |
| `relief` | What changes, in a few words. |
| `how` | What Blowhorn does about it. |
| `caption`, `rows` | The pain's graphic: see [The graphic](#the-graphic). |
| `link` | Where the proof is: an on-page anchor (`#trust`) or a site path. A path that is not a page fails the build. |

`before_label` and `after_label` name the two sides. They show once above the list from
900px, and in every row below that; screen readers get them in every row.

## Writing a row

- Start from a pain the site already names: the hero variants in
  [`data/hero.json`](../data/hero.json) (their `identification` lines) and the `pains`
  of each role in [`data/roles.json`](../data/roles.json).
- Be on the visitor's side. Say what the day feels like, then what gets easier. Never
  blame the visitor, and never mock them.
- `how` states only what a public page already says, in the same words where it can.
  Sessions for some platforms stay on the computer, but not every sign-in does, so say
  where actions run ("in your own browser, on a computer you own"), not where every
  credential lives ([hero-variants.md](hero-variants.md)).
- No platform names, platform counts, plan names or prices: those are registry and
  pricing facts with their own sources.
- Marketing wording: "your own browser" and "computer", never a browser or operating
  system by name.
- Keep `feels` and `how` to about 30 words, three to six rows, and link each row to a
  different place.
