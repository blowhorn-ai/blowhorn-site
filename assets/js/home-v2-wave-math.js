// Pure scroll math for the hero logo's wave travel + dust dissolve
// (desktop chunk only).
//
// Everything here is a pure function of scroll progress p in [0, 1] plus the
// viewport size: the same p always gives the same frame in both scroll
// directions. No module state here accumulates over time; the caller may
// smooth p itself (critically damped easing toward the true scroll value,
// converging exactly when scrolling stops), but position, dust phase and
// visibility all derive from p through these functions only.
//
// Two phases, both pure functions of p:
// - Wave position: a vertical sine with crests touching the viewport edges
//   (first crest RIGHT), model centre glued to the viewport centre height.
// - Dust phase: dustAt(p) in [0, 1]; 0 = fully assembled solid logo (only
//   exactly at p = 0 and p = 1), 1 = fully dissolved into a particle cloud
//   travelling the wave. Symmetric dissolve/reform ramps of 8% of the page
//   at each end, so scrolling up from the bottom dissolves again and
//   reforms at the hero by the same function.

export const FREQ = 2.5;
export const FIRST_CREST_SIGN = 1; // +1: the first crest is on the RIGHT
export const SIDE_MARGIN_PX = 4;
// Dust phase constants (fractions of total page scroll).
export const DISSOLVE_END = 0.08; // dust reaches 1 at p = DISSOLVE_END
export const REFORM_LENGTH = 0.08; // dust returns to 0 over the last 8%
export const HERO_BLEND_RAMP = 0.04; // hero pose -> wave path blend window
// Particle system (home-v2-wave.js). Tune here; no magic numbers elsewhere.
export const PARTICLE_COUNT = 18000;
export const PARTICLE_COUNT_LOW = 8000; // hardwareConcurrency <= 4 or deviceMemory <= 4
export const PARTICLE_SIZE_PX = 1.6; // CSS px, no depth attenuation, DPR capped at 1
export const DUST_SPREAD = 18; // max dust offset, model-space units (model height = 100)
// Trail: each particle lags the wave centre by delay * TRAIL_LENGTH * dust
// in progress units, stretching the cloud along the wave while dissolved.
export const TRAIL_LENGTH = 0.02;
// Visibility of the DUST state, applied as CSS opacity on the single wave
// canvas: final canvas opacity = lerp(1, DUST_VISIBILITY, dustAt(p)). The
// cap is on the composited layer, so overlapping particles can never
// compound past it. The solid logo at p = 0 / p = 1 stays fully opaque.
export const DUST_VISIBILITY = 0.25;

const TAU = Math.PI * 2;

export const clamp01 = (v) => Math.min(1, Math.max(0, v));

export const lerp = (a, b, t) => a + (b - a) * t;

export function smoothstep(edge0, edge1, x) {
  const t = clamp01((x - edge0) / (edge1 - edge0));
  return t * t * (3 - 2 * t);
}

// Dust phase: 0 (assembled) exactly at p = 0 and p = 1, 1 (fully dust) for
// the whole middle of the page. Dissolve ramp over [0, DISSOLVE_END],
// reform ramp over [1 - REFORM_LENGTH, 1], both smoothstep.
export function dustAt(p) {
  const progress = clamp01(p);
  return smoothstep(0, DISSOLVE_END, progress)
    * (1 - smoothstep(1 - REFORM_LENGTH, 1, progress));
}

// Canvas-layer visibility: a pure function of dust(p) only, so the same p
// always gives the same opacity in both directions. Exactly 1 at the page
// ends (dust = 0), DUST_VISIBILITY while fully dissolved (dust = 1).
export function dustVisibilityAt(p) {
  return lerp(1, DUST_VISIBILITY, dustAt(p));
}

// Progress a single particle follows: lagged behind the wave centre by
// delay * TRAIL_LENGTH * dust. At dust = 0 the lag is exactly 0, so the
// progress (and therefore the wave position) equals the centre's exactly.
export function particleProgressAt(p, delay, dust = dustAt(p), trailLength = TRAIL_LENGTH) {
  return clamp01(p - clamp01(delay) * trailLength * clamp01(dust));
}

// How far the model center may travel from the viewport center before its
// edge touches the screen edge (minus the side margin).
export function amplitudePx(viewportWidth, modelHalfWidthPx, sideMarginPx = SIDE_MARGIN_PX) {
  return Math.max(0, viewportWidth / 2 - modelHalfWidthPx - sideMarginPx);
}

// Screen x of the model center. sin() > 0 means RIGHT on screen; there is
// no mirror or inversion anywhere between this and the world conversion.
export function waveXAt(p, centerX, ampPx) {
  return centerX + FIRST_CREST_SIGN * ampPx * Math.sin(TAU * FREQ * clamp01(p));
}

// Progress values of the 5 crests: R, L, R, L, R for the default constants.
export function crestPs(freq = FREQ) {
  const count = Math.round(freq * 2);
  return Array.from({ length: count }, (_, k) => (0.25 + k / 2) / freq);
}

// 0 at the hero, 1 once the model is fully on the wave path (same window
// length as before; unrelated to the dust ramps).
export function heroBlendAt(p) {
  return smoothstep(0, HERO_BLEND_RAMP, clamp01(p));
}

export function scrollProgress(scrollY, documentHeight, viewportHeight) {
  const maxScroll = Math.max(1, documentHeight - viewportHeight);
  return clamp01(scrollY / maxScroll);
}
