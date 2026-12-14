# Performance

Mobile Lighthouse Performance for the home page, measured with the CLI on a
production build. Target: Performance >= 95 (median of 3), LCP < 2.0s,
FCP < 1.5s, TBT < 150ms, CLS < 0.05, Best Practices / Accessibility / SEO 100.

## Results (mobile, Slow 4G simulated, 4x CPU, median of 3 unless noted)

| Build | Perf | FCP | LCP | Speed Index | TBT | CLS | BP/A/SEO |
|---|---:|---:|---:|---:|---:|---:|---|
| Dev build as first served (Python server, no compression) | 88 | 2.19s | 2.52s | 4.20s | 253ms | 0 | 96/100/100 |
| Same dev build, brotli/gzip server | 98 | 1.21s | 2.33s | 1.55s | 35ms | 0.01 | 96/100/100 |
| Production build (Signal hero), brotli/gzip server | 99 | 0.97s | 2.19s | 1.57s | 37ms | 0.022 | 96/100/100 |
| Final production build, brotli/gzip server | **100** | **0.95s** | **0.95s** | **0.95s** | **1ms** | **0** | **100/100/100** |
| After Part C wave travel (3D hero on, desktop chunk only) | **100** | **0.81s** | **0.81s** | **0.81s** | **0ms** | **0** | **100/100/100** |
| After travelling-visibility cap (10% canvas layer) | **100** | **0.81s** | **0.81s** | **0.81s** | **0ms** | **0** | **100/100/100** |
| After dust dissolve (GPU particles, `DUST_VISIBILITY = 0.25`) | **100** | **0.96s** | **0.96s** | **0.96s** | **3ms** | **0** | **100/100/100** |

Final extra checks: applied-throttling mobile run 100 (TBT 30ms, CLS 0.001);
desktop preset 100 (FCP 0.2s, LCP 0.2s, TBT 0ms). After Part C: desktop
median-of-3 still 100 (LCP 0.22s vs the recorded baseline median 0.32s),
mobile simulated median-of-3 100 and applied-throttling median-of-3 100
(TBT 35ms), with zero home-v2.js bytes in every mobile run. After the
travelling-visibility cap: desktop median-of-3 100 (LCP 0.22s, TBT 0ms),
mobile simulated median-of-3 100 (FCP/LCP/SI 0.81s; one of the three runs
spiked to LCP 3.98s / perf 88 with no blocking requests, and a confirmation
run was clean 100), mobile applied-throttling median-of-3 100 (TBT 35ms),
zero home-v2.js bytes in every mobile run. After the dust dissolve:
desktop median-of-3 100 (LCP 0.20s, TBT 0ms), mobile simulated
median-of-3 100 (FCP/LCP/SI 0.96s, TBT 3ms), mobile applied-throttling
median-of-3 100 (LCP 0.81s, TBT 37ms), zero home-v2.js bytes in every
mobile run. Homepage transfer on the
final build: about 740-810KB brotli across ~50 requests (images ~430KB,
fonts 198KB, document 36KB, CSS 44KB, scripts 33KB; the range is lazy
below-fold resources landing inside or outside the audit window).

The 42 first reported from Chrome Incognito (DevTools Lighthouse) was not
reproduced with the CLI on the audit machine (simulated median 88, applied
throttling 93 on the same uncompressed dev build; Best Practices 96 matched
exactly). The GUI run applies throttling to a live page whose three.js init
produced 100-300ms long tasks and a 10.5s time-to-interactive even in CLI
traces, so the collapse is consistent with the causes below; the CLI
median-of-3 on a production build is the gating metric either way.

## What caused the low score (Phase 0 diagnosis)

1. The page served at 127.0.0.1:8080 was a development build
   (`make build`, `-DFE`): it rendered both the home-v2 3D hero and the full
   Signal hero/page (two H1s, 197KB unminified HTML), and production builds
   did not include the 3D hero at all.
2. The three.js bundle (`home-v2.js`, 714,535 bytes raw / 194,654 gzip:
   three, SVGLoader, gsap, lenis, assemble layer) was served uncompressed by
   Python `SimpleHTTPServer` (no gzip/brotli, no cache headers). It was 37%
   of the 1.9MB page transfer; Lighthouse flagged 288KB unused JS in it.
3. Building the extruded logo ran as synchronous long tasks at about 12s
   (206ms + 74ms + 64ms), pushing time-to-interactive past 10s.
4. Production (Signal) LCP was the hero film poster with a 795ms element
   render delay, landing at 2.19s median.
5. Console errors cost Best Practices points: `activity-feed.js` fetched
   `cloud.blowhorn.ai/api/events/feed` from the localhost origin and was
   CORS-blocked (2 console errors). Development builds also failed
   `valid-source-maps` for the home-v2 bundle.
6. Smaller waste on the production build: 6 font files (287KB), oversized
   below-the-fold images (about 336KB of image-delivery waste), and unused
   CSS in the shared whole-site stylesheet (deferred, so it costs transfer,
   not paint).

## Changes by phase

### Phase 1 - hero and LCP

- The home-v2 hero is the production hero behind one switch,
  `hero3d: true` in `content/en/_index.md` (read by `layouts/home.html` and
  `layouts/_partials/home/signal.html`). `false` restores the former Signal
  copy-and-film hero and its `hero-video.js`. The hero keeps the site
  contract IDs (`hero-title` on its H1, `hero-art-title` on the stage
  wordmark).
- First paint needs no JavaScript: headline, tagline and CTAs are plain HTML
  styled by inlined critical CSS plus the inlined home-v2 CSS; the static
  logo SVG (1.4KB, `fetchpriority="high"`, preloaded) is the poster. It is
  also the measured LCP element (1.43s median).
- The 3D bundle is never preloaded and is not a classic script tag. A small
  inline module loader in `layouts/home.html` dynamic-`import()`s it only
  after window load plus `requestIdleCallback` (2.5s timeout fallback), and
  not at all when the viewport is small (<= 40rem), the device is low-power
  (`deviceMemory <= 4`, `hardwareConcurrency <= 4`, or `saveData`), or
  `prefers-reduced-motion` is set. On phones the poster stays; on desktop
  the canvas crossfades in via the existing `.is-live` class.
- Geometry building in `assets/js/home-v2.js` now yields to the event loop
  every few SVG paths (`setTimeout` between `ExtrudeGeometry` builds), so
  init no longer lands as one long task. Renderer pixel ratio was already
  capped at 1; rendering already pauses off-screen and when the tab hides,
  and Lenis already rides the shared `gsap.ticker` loop in this file.

Impact: production LCP 2.19s -> 1.59s median, TBT/TTI no longer dominated by
three.js init on mobile (the bundle does not download at all there).

### Phase 2 - JavaScript and TBT

Measured first: production homepage scripts total 33KB brotli; simulated
TBT was already 37ms before this phase, and applied-throttling main-thread
cost is dominated by style/layout (deferred-stylesheet takeover and reveal
animations), not script evaluation (73ms). The remaining work was therefore
the Phase 1 deferral above (the 714KB bundle was the only real TBT risk).
Everything else was already deferred: all homepage scripts use `defer` or
`type="module"`, GSAP/Lenis share one ticker in `home-v2.js`, pointer
listeners are passive, and animations use transform/opacity. Splitting the
33KB Signal bundle further was measured as unnecessary and skipped (see
"Intentionally not changed").

### Phase 3 - assets, fonts, CSS

- Brand fonts subset to the site's character ranges (ASCII, Latin-1
  supplement, common punctuation/dashes/quotes, arrows, check marks, and
  JetBrains Mono's keyboard symbols): 286,140 -> 196,528 bytes total
  (-31%), variable axes preserved. Regenerate with
  `.github/scripts/subset_fonts.py` after restoring full fonts from git
  (needs `pip install fonttools brotli`). All `@font-face` rules use
  `font-display: swap`; only the hero weight (Bricolage variable) is
  preloaded.
- Already in place before this pass and kept: critical CSS (header + hero +
  tokens, now also the proof ticker layout and section rhythm - see
  Phase 4) inlined via `assets/css/critical.css`, the full stylesheet loaded
  non-blocking (`media="print"` flipped on load, `<noscript>` fallback),
  136+ below-fold images `loading="lazy"` + `decoding="async"`, all videos
  `preload="none"` with posters, the 960px hero poster derivative.

Impact: homepage fonts 287KB -> 198KB brotli on the wire; final LCP median
below 1s (table above).

### Phase 4 - delivery

Local audits should not use the Python preview server (no compression, no
cache headers). `scripts/perf-server.mjs` serves a production build with
brotli/gzip and `Cache-Control: public, max-age=31536000, immutable` on
fingerprinted CSS/JS, short cache on HTML. Restart it after each rebuild
(it caches compressed bodies in memory), and warm it with one request to
`/` and the CSS/JS/font URLs before the first audit (see the CLS note
under "Intentionally not changed").

Critical CSS also carries the proof ticker's layout rules and the section
rhythm tokens, copied verbatim from `site.css`/`calm.css`. Measured with
the deferred sheet disabled, the ticker alone was 6,477px tall before the
sheet loaded (unstyled SVG logos at default sizes in a vertical stack;
155,179px document), so every section below it jumped when the sheet
flipped. With the rules inlined, pre-stylesheet and final layouts match
(ticker 98px both ways, platforms section top unchanged).

Deployed hosting is GitHub Pages (see `docs/deploy.md`), which serves gzip
and HTTP/2 automatically but caps cache lifetimes (about 10 minutes) and
offers no brotli or per-path cache rules. Fingerprinted asset URLs make
that safe but waste repeat-visit savings. Since DNS already sits at
Cloudflare, the remaining deployment step is optional and owner-only:
add a Cloudflare cache rule (respect origin, or override) -
fingerprinted `/css/*` and `/js/*` assets: edge TTL 1 year, brotli on;
HTML: no-cache/short TTL. No repository change can set those headers on
GitHub Pages itself.

### Phase 5 - console cleanliness

- The activity feed no longer fetches off production origins:
  `feedTransport()` returns no transport unless the page hostname is
  `blowhorn.ai`/`www.blowhorn.ai` (`assets/js/activity-feed.js`), so
  localhost and previews render the bundled examples with zero console
  errors. Best Practices 96 -> 100 on localhost and the deployed site.
- Production builds pass `valid-source-maps`; the earlier development-only
  failure is gone with the bundle now loaded by dynamic import.
- Final checks: mobile median-of-3 above; desktop 100 (not below the old
  84); desktop and mobile screenshots confirm the hero, headline animation
  end-state, and poster are visually unchanged (`hero3d` keeps the designed
  hero; below-fold sections, copy, and colors are untouched). `make check`
  passes (804 site tests, 226 workflow tests, site contract, CSP, links,
  docs layout).

### Part C - wave-path travel (desktop only)

The old scroll layer (`home-v2-assemble.js`) dismantled the logo into
gutter lanes at the screen edges (the stray specks), drifted it there, and
reassembled it above the Download heading, in a second WebGL context with
its own `requestAnimationFrame` loop. It is replaced by
`home-v2-wave.js` in the same deferred desktop chunk:

- Reversible by construction: model position, rotation, dust phase and
  opacity are pure functions of scroll progress
  `p = scrollY / (documentHeight - viewportHeight)` (clamped 0..1) in
  `home-v2-wave-math.js`. No accumulated state, no velocity or direction
  branches, no time tweens. The only smoothing is critically damped easing
  of `p` toward the true scroll value, snapping exactly when scrolling
  stops. Same `p` gives the same frame in both directions (Playwright
  proof: 0.00px / 0.0000 differences down vs up at p=0, 0.04, 0.25, 0.5,
  0.75, 0.96, 1, plus byte-identical canvas-region pixels on the flat
  background).
- Path: `x_px(p) = centerX + FIRST_CREST_SIGN * A_px * sin(2*pi*FREQ*p)`
  with `FREQ = 2.5`, `FIRST_CREST_SIGN = +1` (first crest RIGHT), and
  `A_px = viewportWidth/2 - modelHalfWidthPx - SIDE_MARGIN_PX` with
  `SIDE_MARGIN_PX = 4`, so the model's edge touches each screen edge at the
  5 crests (R, L, R, L, R at p=0.1, 0.3, 0.5, 0.7, 0.9) with no horizontal
  scroll (body already carries `overflow-x: clip`). Screen pixels convert
  to world units through the camera frustum
  (`worldHalfWidth = tan(fov/2) * distance * aspect`); screen x maps to
  world x without a flip. At `p ~ 0` the position blends from the hero
  stage center into the wave over the same 4% ramp; `y` then stays at the
  viewport center so the model remains in view.
- Dust dissolve (replaces the earlier piece-drift explosion and the
  `ASSEMBLE_AT`/`explode` terms, now removed): a single pure phase
  `dust(p)` in [0, 1] - 0 = fully assembled solid logo, 1 = fully dust -
  is exactly 0 at `p = 0` and `p = 1`, reaches 1 at `DISSOLVE_END = 0.08`,
  and reforms over the last `REFORM_LENGTH = 0.08` of the page (both
  smoothstep ramps), so the solid logo exists ONLY at the hero and at the
  page bottom, in both scroll directions. Particles are sampled once
  from the SAME meshes (`MeshSurfaceSampler`, area-weighted, colours from
  the source materials, seeded RNG) in 25ms-budget chunks after LCP/idle:
  `PARTICLE_COUNT = 18000` (auto-lowered to 8000 when
  `hardwareConcurrency <= 4` or `deviceMemory <= 4`; on this machine the
  build takes ~5ms wall and ~125ms of chunked main-thread work). One
  `THREE.Points` + custom `ShaderMaterial` computes ALL motion in the
  vertex shader from `(p, dust)` uniforms only - seed noise x
  `DUST_SPREAD = 18` (model-space units, model height = 100), a seed
  swirl and sway that depend on `p` only (never a clock), and a
  per-particle path trail `p_i = p - delay * TRAIL_LENGTH * dust`
  (`TRAIL_LENGTH = 0.02`) that stretches the cloud along the wave while
  dissolved and collapses exactly onto the assembled shape at dust = 0.
  Grain: `PARTICLE_SIZE_PX = 1.6` (no depth attenuation, DPR capped at
  1), soft round sprite in the fragment shader. Transition: below
  dust 0.001 the solid meshes render and points are hidden; above 0.999
  the meshes are hidden and only points render; between, meshes fade
  (`opacity = 1 - dust`, materials made transparent once at build) while
  points scale/alpha in - no pop, and the solid logo at both ends is
  pixel-identical (proof below). Context loss hides the points until
  restore; uniforms are plain JS and need no rebuild.
- Dust visibility: the earlier uniform 10% whole-model cap would make
  fine dust nearly invisible, so visibility now follows the dust phase
  only: canvas CSS opacity = `lerp(1, DUST_VISIBILITY, dust(p))` with
  `DUST_VISIBILITY = 0.25` (chosen from side-by-side captures at 0.10 /
  0.25 / 0.40 in `perf/wave-shots/dust-visibility-compare.png`: 0.10
  almost vanishes, 0.40 competes with card text, 0.25 reads as faint
  coloured grain behind content). The cap is still on the single
  composited canvas layer, so overlapping particles cannot compound past
  it: pixel proof shows maximum deviation from flat white of exactly
  63/255 (24.7%) at every fully-dissolved checkpoint and 255/255 at both
  ends. The solid logo at `p = 0` / `p = 1` stays fully opaque. Text
  paints above the canvas (`z-index: -1`, `pointer-events: none`), and
  even a worst-case 25% blend of the background behind text (toward pure
  white on dark sections, pure black on light ones) keeps WCAG contrast
  at 6.7 (cream on dark) and 8.3 (dark on cream), above the 4.5 floor.
  Tune with the one constant `DUST_VISIBILITY` atop
  `assets/js/home-v2-wave-math.js`. Effective opacity in the debug
  readout = canvas opacity x strongest in-canvas contributor (mesh
  opacity while assembled, point grow-alpha while dust).
- One context, one loop: the hero canvas element itself is moved to a
  fixed full-viewport layer; there is no second WebGLRenderer. Lenis, the
  wave update and rendering all run from the single GSAP ticker callback
  (`renderer.setAnimationLoop` and the assemble `requestAnimationFrame`
  are gone). Rendering pauses when the tab is hidden (ticker rAF plus a
  `document.hidden` guard), pixel ratio stays capped at 1, and
  `prefers-reduced-motion` shows only the static poster. The horn sound
  arcs draw only in the hero and are skipped while travelling.
- Debug/proof: `?debugPath=1` draws the wave path, both viewport edge
  lines, the model-edge touch lines, crest markers and a
  `p / x_px / y_px / dust / visibility / canvasOpacity / meshOpacity /
  pointGrow / effectiveOpacity / particles` readout, and exposes
  `window.__blowhornWave.getState()`. Pure-math unit tests:
  `make test-home-v2-wave` (12 tests: dust exactly 0 at both ends and 1
  across the middle, monotonic ramps, visibility = lerp by dust units,
  path-delay returning the exact centre progress at dust = 0). Browser
  proof: `python3 perf/wave-test.py [smoke|full]` - state AND
  canvas-pixel reversibility down vs up (0.00px / 0.0000, and 0.000
  meanAbsDiff on isolated-canvas screenshots), reassembly vs pre-dust
  baseline screenshots (model bbox at p=1: meanAbs 3.52 with the
  documented overlay-rule allowance; body region alone 0.95), the pixel
  cap test (63/255 travelling, 255/255 at the ends), worst-case
  contrast bound, particle budget, headless scroll FPS (48fps under
  SwiftShader; real GPU is faster), dissolve close-ups at p=0.03-0.06,
  the 0.10/0.25/0.40 visibility comparison, and the mobile zero-3D-bytes
  gate. Full mode also writes debug screenshots (1440/1024/768px at
  p=0, 0.02, 0.05, 0.08, 0.15, 0.3, 0.5, 0.7, 0.92, 0.95, 0.98, 1) and a
  down-and-up GIF (artifacts in `perf/wave-shots/`). The deprecated
  `SVGLoader.createShapes()` call is now `shapePath.toShapes()`, which
  clears the 9 identical console warnings (one per SVG shape) seen on
  desktop.
- To disable: set `hero3d: false` in `content/en/_index.md` (restores the
  Signal film hero and drops the whole 3D chunk, wave and dust included).
  Tune `PARTICLE_COUNT`, `PARTICLE_SIZE_PX`, `DUST_SPREAD`,
  `TRAIL_LENGTH`, `DISSOLVE_END`, `REFORM_LENGTH` or `DUST_VISIBILITY`
  at the top of `assets/js/home-v2-wave-math.js`. Mobile and low-power
  devices never download any of this code.

## What is lazy or deferred, and why

| Resource | Treatment | Why |
|---|---|---|
| three.js/GSAP/Lenis bundle (195KB gzip) | dynamic `import()` after load + idle; skipped entirely on small-screen/low-power/reduced-motion | It is decoration over a finished first paint; downloading it on mobile stole bandwidth and its init blocked the main thread |
| Full site stylesheet (44KB brotli) | inlined critical CSS paints the hero; sheet downloads as print media, flips to all on load, `<noscript>` fallback | Removes render-blocking requests without unstyled flashes |
| Home-v2 CSS | inlined in `<head>` plus deferred sheet for takeover | Hero layout must be right at first paint |
| Activity feed fetch | production origins only (`blowhorn.ai`); examples elsewhere | CORS-blocked localhost fetches cost console errors and nothing else |
| Below-fold images (136+) | `loading="lazy"`, `decoding="async"`, explicit dimensions where the template owns them | They must not compete with the LCP poster on Slow 4G |
| Videos (hero film on resources pages, platform clips) | `preload="none"`, poster shown, plays on user gesture | No autoplay downloads on mobile data |
| Fonts | Bricolage (hero) preloaded; all `font-display: swap`; subset WOFF2 | Text paints instantly; subset saves 90KB |
| Signal/ai-cards/reveal scripts | `defer`/`type="module"`, 33KB brotli total | Already small; no split needed at this size |

## Intentionally not changed

- Platform logo files are used unmodified, per `AGENTS.md`, even where
  Lighthouse flags oversizing (for example `x-logo-black.png`, 102KB shown
  at 13px). They are lazy below-fold assets; resizing owners' logos is a
  brand decision, not a performance one.
- No exact-charset font subset (would save a further ~53KB): the ranges
  version guarantees future copy cannot fall back to a wrong-looking system
  glyph. Regenerate via `.github/scripts/subset_fonts.py` if that trade-off
  changes.
- No named-import refactor of three (`import * as THREE` stays): esbuild
  already bundles one IIFE, and the bundle is now off the critical path.
  Part C removed the assemble layer's second WebGL context and its own
  `requestAnimationFrame` loop; the wave update rides the shared GSAP
  ticker instead (see Part C above).
- No `content-visibility` on sections: CLS is already 0, and containing
  sections risks in-page anchor landings that `DESIGN.md` pins to
  `scroll-padding-top`. Proof-ticker logos keep no width/height for the
  same measured reason (CLS 0; the audit is opportunity-only here).
- No change to copy, colors, or section content. The former Signal film
  hero remains available behind `hero3d: false` and on resources pages.
- The 42-vs-88 GUI gap was not reproduced via CLI; the reproducible
  console errors (the 2 errors) are fixed. The 9 DevTools warnings were
  later pasted in full: all nine were the same
  `SVGLoader: createShapes() is deprecated` message, one per logo shape,
  from the desktop-only chunk. Fixed by calling `shapePath.toShapes()`
  (identical return value); the desktop Playwright run confirms zero such
  warnings.
- A sporadic headless CLS 0.2503 (score capped at 87 for that run) is a
  Chrome emulation artifact, not a layout defect in the page. Isolated
  with CDP timeline sampling under Slow 4G + 4x CPU: every measured
  element rect stays constant, while `innerHeight` starts at 3292px
  (exactly 4x the emulated 823px) for about 1.2s and then snaps to 823px;
  the single layout-shift source is the root viewport itself
  (score 0.2503037667 in every occurrence, across unrelated builds).
  When the snap lands after first paint, that paint's LCP is also
  misrecorded (the platforms paragraph, in the oversized initial
  viewport). Warm runs never trigger it, real phones have no such
  transient, and delaying paint to dodge it would harm real users, so it
  is documented rather than chased. It is also why the warm-up request
  above matters for local audits only.

## Re-running the audit

From the repository root:

```bash
make site-build
node scripts/perf-server.mjs public 8080   # leave running; restart after rebuilds
curl -s -o /dev/null http://127.0.0.1:8080/ # warm the compressor cache
npx lighthouse http://127.0.0.1:8080 --form-factor=mobile --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=./lh.json
```

Run the Lighthouse command three times and report the median. Applied
throttling variant: add `--throttlingMethod=devtools`. Desktop:
`--preset=desktop` (still add `--only-categories=performance` as needed).
`perf/measure.py <label> <sim|devtools|desktop> <runs>` wraps the same runs
and prints medians plus whether `home-v2.js` was downloaded.

Wave proof (Part C): with the perf server running,
`python3 perf/wave-test.py smoke` checks console warnings, reversibility,
the pixel visibility cap over a flat background, the worst-case text
contrast bound and the mobile gate; `full` also writes the 24 debug
screenshots and `perf/wave-shots/wave-scroll.gif`. Open
`http://127.0.0.1:8080/?debugPath=1` to scroll the wave with its overlay
(readout shows canvas/material/effective opacity).

## Commits

No commits were made during the audit: the worktree is shared with an
active redesign session, so perf changes are interleaved with in-flight
work. Suggested per-phase commits once that settles (message = change +
metric impact):

1. `perf(hero): defer three.js bundle to load+idle, skip on mobile/low-power; prod LCP 2.19s -> 1.59s`
   - `layouts/home.html`, `layouts/_partials/home/home-v2.html`,
     `layouts/_partials/home/signal.html`, `content/en/_index.md`,
     `assets/js/home-v2.js`
2. `perf(feed): do not fetch the live feed off production origins; BP 96 -> 100`
   - `assets/js/activity-feed.js`, `assets/js/activity-feed.test.mjs`
3. `perf(fonts): subset brand WOFF2 to site ranges, 286KB -> 197KB`
   - `static/assets/brand/fonts/*.woff2`, `.github/scripts/subset_fonts.py`
4. `perf(tooling): add local production-like server and PERFORMANCE.md`
   - `scripts/perf-server.mjs`, `PERFORMANCE.md`

Part B step 1 and Part C landed as small commits on the PR branch
`feature/aadiverse07/hero-3d-wave-dust` (rebased onto current
`upstream/master` for the pull request; not pushed, awaiting maintainer
sign-off on the `hero3d` promotion). Run
`git log --oneline upstream/master..HEAD` for the current hashes; the
sequence is: inline hero SVG poster with `size-adjust` fallbacks,
`shapePath.toShapes()`, pure wave math, reversible wave travel, wave
scale fix, wave docs, traveling visibility cap (10 percent, canvas
layer; pixel-verified), dust math, GPU dust dissolve, and dust docs.
