import { test } from "node:test";
import assert from "node:assert/strict";
import {
  FREQ,
  FIRST_CREST_SIGN,
  SIDE_MARGIN_PX,
  DISSOLVE_END,
  REFORM_LENGTH,
  HERO_BLEND_RAMP,
  PARTICLE_COUNT,
  PARTICLE_COUNT_LOW,
  PARTICLE_SIZE_PX,
  DUST_SPREAD,
  TRAIL_LENGTH,
  DUST_VISIBILITY,
  clamp01,
  dustAt,
  dustVisibilityAt,
  particleProgressAt,
  amplitudePx,
  waveXAt,
  crestPs,
  heroBlendAt,
  scrollProgress,
} from "./home-v2-wave-math.js";

const W = 1440;
const HALF = 180; // model half width in px
const CENTER = W / 2;
const AMP = amplitudePx(W, HALF);
const near = (a, b, eps = 1e-9) => Math.abs(a - b) <= eps;

test("constants match the brief (wave + dust)", () => {
  assert.equal(FREQ, 2.5);
  assert.equal(FIRST_CREST_SIGN, 1);
  assert.equal(SIDE_MARGIN_PX, 4);
  assert.equal(DISSOLVE_END, 0.08);
  assert.equal(REFORM_LENGTH, 0.08);
  assert.equal(HERO_BLEND_RAMP, 0.04);
  assert.equal(PARTICLE_COUNT, 18000);
  assert.equal(PARTICLE_COUNT_LOW, 8000);
  assert.equal(PARTICLE_SIZE_PX, 1.6);
  assert.ok(DUST_SPREAD > 0);
  assert.ok(TRAIL_LENGTH > 0 && TRAIL_LENGTH < 0.1);
  assert.equal(DUST_VISIBILITY, 0.25);
});

test("wave starts and ends at the horizontal center", () => {
  assert.ok(near(waveXAt(0, CENTER, AMP), CENTER));
  assert.ok(near(waveXAt(1, CENTER, AMP), CENTER));
});

test("crests reach exactly the amplitude, alternate R L R L R, first on the right", () => {
  const crests = crestPs();
  assert.equal(crests.length, 5);
  crests.forEach((p, i) => {
    const x = waveXAt(p, CENTER, AMP);
    assert.ok(near(Math.abs(x - CENTER), AMP), `crest ${i} at p=${p} must reach the amplitude`);
    const expectRight = i % 2 === 0;
    assert.equal(x > CENTER, expectRight, `crest ${i} must be on the ${expectRight ? "right" : "left"}`);
  });
  assert.ok(waveXAt(0.1, CENTER, AMP) > CENTER, "first crest is on the RIGHT");
  assert.ok(waveXAt(0.3, CENTER, AMP) < CENTER, "second crest is on the LEFT");
});

test("model edge touches the screen edge (minus margin) at each crest", () => {
  const rightEdge = CENTER + AMP + HALF;
  const leftEdge = CENTER - AMP - HALF;
  assert.ok(near(rightEdge, W - SIDE_MARGIN_PX));
  assert.ok(near(leftEdge, SIDE_MARGIN_PX));
  // Narrow viewports never go negative.
  assert.equal(amplitudePx(320, 400), 0);
});

test("dust is exactly 0 at p=0 and p=1, exactly 1 across the middle", () => {
  assert.equal(dustAt(0), 0);
  assert.equal(dustAt(1), 0);
  assert.equal(dustAt(DISSOLVE_END), 1);
  assert.equal(dustAt(1 - REFORM_LENGTH), 1);
  for (let i = 80; i <= 920; i += 1) {
    const p = i / 1000; // [0.08, 0.92]
    assert.ok(near(dustAt(p), 1), `dust=1 at p=${p}, got ${dustAt(p)}`);
  }
  for (let i = 0; i <= 1000; i += 1) {
    const d = dustAt(i / 1000);
    assert.ok(d >= 0 && d <= 1, `dust in range at p=${i / 1000}`);
  }
});

test("dust ramps are monotonic: dissolve down-ramp... up then reform down", () => {
  let prev = 0;
  for (let i = 0; i <= 80; i += 1) {
    const d = dustAt(i / 1000);
    assert.ok(d >= prev, `dissolve must not decrease at p=${i / 1000}: ${prev} -> ${d}`);
    prev = d;
  }
  assert.ok(near(prev, 1));
  prev = 1;
  for (let i = 921; i <= 1000; i += 1) {
    const d = dustAt(i / 1000);
    assert.ok(d <= prev, `reform must not increase at p=${i / 1000}: ${prev} -> ${d}`);
    prev = d;
  }
  assert.ok(near(prev, 0));
  // Mid-ramp values sit strictly between assembled and dust.
  assert.ok(dustAt(0.04) > 0 && dustAt(0.04) < 1);
  assert.ok(dustAt(0.96) > 0 && dustAt(0.96) < 1);
});

test("visibility: 1 at the ends, DUST_VISIBILITY while fully dissolved", () => {
  assert.equal(dustVisibilityAt(0), 1);
  assert.equal(dustVisibilityAt(1), 1);
  for (let i = 80; i <= 920; i += 1) {
    const p = i / 1000;
    assert.ok(near(dustVisibilityAt(p), DUST_VISIBILITY), `p=${p}`);
  }
  // lerp form: visibility is exactly lerp(1, DUST_VISIBILITY, dust(p)).
  for (const p of [0.03, 0.05, 0.3, 0.5, 0.97]) {
    assert.ok(near(dustVisibilityAt(p), 1 + (DUST_VISIBILITY - 1) * dustAt(p)), `p=${p}`);
  }
  // Monotonic down the dissolve ramp, monotonic up the reform ramp.
  let prev = 1;
  for (let i = 0; i <= 80; i += 1) {
    const v = dustVisibilityAt(i / 1000);
    assert.ok(v <= prev && v >= DUST_VISIBILITY, `dissolve visibility at p=${i / 1000}`);
    prev = v;
  }
  prev = DUST_VISIBILITY;
  for (let i = 921; i <= 1000; i += 1) {
    const v = dustVisibilityAt(i / 1000);
    assert.ok(v >= prev && v <= 1, `reform visibility at p=${i / 1000}`);
    prev = v;
  }
});

test("path delay: dust=0 returns the exact centre progress (assembled exactly)", () => {
  for (const p of [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1]) {
    for (const delay of [0, 0.25, 0.5, 1]) {
      assert.equal(particleProgressAt(p, delay, 0), clamp01(p),
        `p=${p} delay=${delay} dust=0 must be exact`);
    }
    // And therefore the wave x equals the centre x exactly.
    assert.equal(
      waveXAt(particleProgressAt(p, 1, 0), CENTER, AMP),
      waveXAt(p, CENTER, AMP),
    );
  }
});

test("path delay: full dust lags by delay * TRAIL_LENGTH, clamped to [0,1]", () => {
  for (const p of [0.3, 0.5, 0.8]) {
    assert.ok(near(particleProgressAt(p, 1, 1), p - TRAIL_LENGTH));
    assert.ok(near(particleProgressAt(p, 0, 1), p));
    assert.ok(near(particleProgressAt(p, 0.5, 1), p - TRAIL_LENGTH / 2));
  }
  // Never negative / never past 1.
  assert.equal(particleProgressAt(0.01, 1, 1), 0);
  assert.equal(particleProgressAt(1, 1, 1), 1 - TRAIL_LENGTH > 0 ? 1 - TRAIL_LENGTH : 0);
  // Default dust argument is dustAt(p).
  assert.ok(near(particleProgressAt(0.5, 0.7), particleProgressAt(0.5, 0.7, dustAt(0.5))));
});

test("hero blend goes 0 to 1 over its ramp", () => {
  assert.equal(heroBlendAt(0), 0);
  assert.equal(heroBlendAt(HERO_BLEND_RAMP), 1);
  assert.equal(heroBlendAt(0.5), 1);
});

test("scroll progress clamps to 0..1", () => {
  assert.equal(scrollProgress(0, 5000, 900), 0);
  assert.equal(scrollProgress(4100, 5000, 900), 1);
  assert.equal(scrollProgress(99999, 5000, 900), 1);
  assert.equal(scrollProgress(-50, 5000, 900), 0);
  assert.ok(near(scrollProgress(2050, 5000, 900), 0.5));
  assert.equal(clamp01(-1), 0);
  assert.equal(clamp01(2), 1);
});

test("same p gives the same frame in both directions (pure functions)", () => {
  // No state exists to differ between a downward and an upward pass; this
  // pins the pure-function shape the Playwright reversibility test relies on.
  const frame = (p) => [
    waveXAt(p, CENTER, AMP),
    dustAt(p),
    dustVisibilityAt(p),
    particleProgressAt(p, 0.5),
  ];
  for (const p of [0, 0.04, 0.1, 0.25, 0.5, 0.75, 0.9, 0.96, 1]) {
    assert.deepEqual(frame(p), frame(p));
  }
});
