# 3D logo hero with hover tilt: design plan

Issue: [blowhorn-ai/blowhorn-site #1177](https://github.com/blowhorn-ai/blowhorn-site/issues/1177)
("[Website] Add a 3D logo hero with hover tilt on desktop").
Status: design plan, written 2026-12-25 at Lee's request on the issue.
No code in this change. Slices below start only after Lee picks the
open decisions at the end.

## What is true today (verified 2026-12-25 on master `798f60ea`)

- The public home page is the Signal theme. `layouts/home.html` renders
  `layouts/_partials/home/signal.html`: a rotating headline and tagline
  from `data/hero.json` (25 heroes, one per UTC day, see
  [hero-variants.md](hero-variants.md)), Download plus one secondary
  button, and the hero film cell (`media.default: "video"`, the
  Battalion Thunder film, `inline-expand` placement) beside the copy
  on desktop and below it on phones.
- There is no 3D logo, no `hero3d` flag, and no pair of hero cards in
  the current hero. The issue's "two hero cards" wording predates the
  Signal hero; the surfaces that can carry depth today are the film
  cell and the copy block.
- `package.json` carries neither `three` nor `gsap`. The home scripts
  are first-party files concatenated in `layouts/home.html`
  (`home-signal.js`, `card-deal.js`, `hero-video.js`, and friends),
  plus two `js.Build` bundles. `home-signal.js` already gates motion
  on `prefers-reduced-motion`.
- Brand logo files live in `static/assets/brand/logo/` (icon, lockup,
  wordmark, app icon, each in light, dark, and mono variants). Brand
  SVGs are used as files and never recolored (AGENTS.md), and every
  color in `assets/css/site.css` is a token from
  `static/assets/brand/tokens.json`.
- Prior attempt: PR #1178 by Aadiverse07 (closed unmerged 2026-12-17)
  built a `home-v2` hero behind a `hero3d` flag with `three` and
  `gsap`, gated to load after load plus idle and skipped on small
  screens, low-power and save-data devices, and reduced motion, with
  a static poster fallback and a WebGL context-loss fallback. Review
  held it for maintainer design sign-off on three points: promoting
  `hero3d: true`, a fixed headline instead of the shared hero data,
  and the `gsap` Standard license. Mia then closed the direction
  down: a 3D graphic on the hero communicates nothing more than the
  existing logo. Lee reopened the work on 2026-12-25 by assigning
  this plan, so the design has to answer that objection, not repeat
  #1178.

## Design position

The 3D logo is an enhancement layer on the existing hero, never a
replacement for it:

1. The rotating headline, tagline, buttons, and film stay exactly as
   they are. No fixed headline, no hero data fork. That removes one
   of the three #1178 blockers outright.
2. The logo tilts with the pointer and the film cell answers with a
   smaller counter-move, so the depth reads as one scene. The logo
   sits in the hero grid as its own element, not tied to scroll
   position, per the issue.
3. It ships behind a `hero3d` flag, default off, previewable with a
   query parameter the way `?hero=<id>` previews heroes today.
   Promotion to default is a separate, later decision with its own
   before and after screenshots. That removes the second blocker
   from the first slice.
4. No new dependency in the first slice. A layered SVG logo (the
   existing brand file, unmodified) under CSS `transform:
   perspective(...) rotateX/rotateY`, eased by a small
   `requestAnimationFrame` lerp in a first-party script, gives the
   tilt and depth the issue asks for with no bundle, no license
   question, and nothing to download on any device. That removes
   the third blocker. A true extruded WebGL logo (`three`) is a
   later slice only if Lee wants real geometry after seeing the
   tilt version; it would need its own license, bundle-size, and
   context-loss review, reusing #1178's gating as the starting
   point.

On Mia's objection: the plan does not claim the logo explains the
product. It is brand presence with a performance budget of zero
extra downloads in slice 1, and it earns promotion only if the
preview looks better than today's hero side by side. If it does
not, the flag stays off and the slice is deleted, which is cheap
because nothing else depends on it.

## Slice 1: flag, static logo, tilt (no new dependencies)

- Data: add `hero3d` to `data/hero.json` media config (schema in
  `schemas/hero.schema.json`, checked by `make check-schemas`):
  `enabled` (default `false`) and the logo variant to use. A
  `?hero3d=1` query parameter forces it on for review, mirroring
  `?hero=`; anything else is ignored.
- Markup: one figure in `layouts/_partials/home/signal.html` inside
  the hero grid, rendered only when the flag or the query parameter
  is on. The figure carries the static brand SVG with explicit
  width and height, so there is no layout shift, and it is
  decorative (`alt=""`, `aria-hidden`) because the header already
  names the product. No-JavaScript visitors see the static logo
  only when the flag is on; with the flag off the hero is byte for
  byte today's.
- Motion: `assets/js/hero3d.js`, loaded with the other home scripts
  only when the figure is present. It listens to pointer movement
  over the hero section, maps it to a clamped tilt (at most 8
  degrees on each axis), and lerps toward it in
  `requestAnimationFrame`. The film cell translates at most 6 px
  against the tilt for depth. Transform only, no layout reads in
  the frame loop beyond one cached hero rectangle, refreshed on
  resize.
- Gating, all checked before any listener is attached:
  - `prefers-reduced-motion: reduce`: static logo, no listeners.
  - Coarse pointer or viewport under 820 px: static logo, no
    listeners. Mobile acceptance is the static fallback at
    360x690 with no overlap.
  - `navigator.connection.saveData` or a low `deviceMemory` /
    `hardwareConcurrency` signal: static logo. Slice 1 downloads
    nothing either way; the gate keeps the behavior identical if
    the WebGL slice ever lands.
  - Tab hidden or hero off screen (`IntersectionObserver`): the
    frame loop stops; it resumes on return, easing back to rest
    when the pointer leaves.
- Styles: tokens only, in `assets/css/site.css` beside the other
  hero rules. Original logo colors, light and dark variants by
  `prefers-color-scheme` like the rest of the site, no JavaScript
  theme switch. `will-change` only while the pointer is over the
  hero, removed at rest.

## Slice 2 (only if Lee asks): true 3D geometry

Extrude the logo mark with `three`, loaded dynamically after load
plus idle, only on devices that pass every slice 1 gate, with the
static SVG as poster and as the context-loss fallback. #1178 is the
reference implementation for the gating and fallbacks; its
`home-v2` layout and fixed headline do not come back. Entry
criteria: a bundle budget Lee accepts, a license note for any new
dependency in `THIRD-PARTY-NOTICES.md`, and Lighthouse parity
below. `gsap` is not needed; the slice 1 lerp already eases.

## Verification (each slice)

- `make check` green, including `check-schemas` for the new flag
  and `check-third-party` (no new host, no CDN).
- Screenshots at 1440x900 and 360x690, light and dark, flag on and
  off: no overlap with headline, buttons, or film cell; no
  horizontal scroll from 320 px.
- Reduced motion emulated: static logo, no transform after pointer
  movement. Keyboard-only pass: the figure takes no focus and adds
  nothing to the tab order.
- Network panel on mobile emulation and with save-data on: no 3D
  bundle request (slice 1 has none to request; the check guards
  slice 2).
- Lighthouse on the home page, desktop, mobile-simulated, and
  mobile-applied, flag on versus a fresh master build: performance
  score not lower in any mode, per the issue's acceptance tests.
  Record both runs in the PR.
- Unit tests beside the script (`hero3d.test.mjs`, following
  `activity-feed.test.mjs`): tilt clamp math, gate decisions, and
  the rest-state reset, with the DOM stubbed the way the existing
  script tests do it.

## Rollout and rollback

Land slice 1 with `enabled: false`. Review on the preview URL with
`?hero3d=1`. Promotion is one data change in its own PR with the
side-by-side screenshots and Lighthouse numbers. Rollback at any
point is the same flag flipped off; deleting the slice is one
figure, one script, one schema field, and one CSS block.

## Decisions for Lee

1. Placement: logo as its own hero-grid element beside the copy
   (this plan), or layered over the film cell's corner? The plan
   assumes beside, so the film keeps its full frame.
2. Which logo form: the icon mark alone, or the stacked lockup?
   The plan assumes the icon mark, since the header already carries
   the lockup.
3. Is slice 1 (CSS tilt, no dependencies) enough to judge the
   direction, with WebGL only on request? The plan assumes yes.
4. Promotion bar: flag stays off until you approve the preview, or
   land it on for desktop only? The plan assumes off until
   approved, given the #1178 history.
