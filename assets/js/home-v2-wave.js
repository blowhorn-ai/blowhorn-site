// Scroll-driven wave travel + dust dissolve of the hero logo (desktop
// chunk only).
//
// The mark leaves the hero, travels down the page along a vertical sine
// wave whose crests touch the left and right viewport edges, and dissolves
// into fine dust while travelling; the dust reforms into the exact solid
// logo at the page bottom. Everything is a pure function of scroll
// progress p (see home-v2-wave-math.js): the same p always gives the same
// frame in both scroll directions -- position, dust phase, particle
// offsets (a deterministic function of the per-particle seed and p, never
// of time) and visibility. The only state is the smoothed p, critically
// damped toward the true scroll value and converging exactly to it when
// scrolling stops.
//
// Dust: particles are sampled once (MeshSurfaceSampler, area-weighted)
// over the surface of the SAME meshes the solid logo is built from, in
// chunks with a 25 ms time budget. One THREE.Points with a custom
// ShaderMaterial does every motion in the vertex shader from a handful of
// uniforms (p, dust) -- no per-frame CPU loops, no buffer re-uploads.
// Dust offset = seed noise * DUST_SPREAD * dust + a seed swirl that depends
// on p only; a per-particle trail delay makes each particle follow the
// wave at p_i = p - delay * TRAIL_LENGTH * dust, stretching the cloud
// along the path while dissolved and collapsing exactly back onto the
// assembled shape at dust = 0. At dust < 0.001 the solid meshes render and
// the points are hidden; at dust > 0.999 the meshes are hidden and only
// points render; in between the meshes fade out (opacity 1 - dust) while
// the points scale/alpha in, so there is no pop and the solid logo at
// p = 0 and p = 1 is pixel-identical to the pre-dust hero.
//
// Visibility: the whole canvas is one composited layer whose CSS opacity
// is lerp(1, DUST_VISIBILITY, dust(p)) -- pieces/particles inside are drawn
// opaque, so overlapping particles can never compound past the cap.
//
// There is exactly one WebGL context: this module reuses the hero scene,
// renderer, camera and meshes. The hero canvas is moved to a fixed
// full-viewport layer by home-v2.js, particles are baked into tiltGroup
// space (the markGroup transform applied once, so they align with the
// meshes exactly), and screen px convert to world units through the
// camera frustum (worldHalfHeight = tan(fov/2) * distance,
// worldHalfWidth = worldHalfHeight * aspect) -- screen x maps to world x
// with no flip. No new animation loop: home-v2.js calls update() from the
// shared GSAP ticker.
import * as THREE from "three";
import { MeshSurfaceSampler } from "three/addons/math/MeshSurfaceSampler.js";
import {
  FREQ,
  FIRST_CREST_SIGN,
  SIDE_MARGIN_PX,
  DUST_VISIBILITY,
  PARTICLE_COUNT,
  PARTICLE_COUNT_LOW,
  PARTICLE_SIZE_PX,
  DUST_SPREAD,
  TRAIL_LENGTH,
  DISSOLVE_END,
  REFORM_LENGTH,
  amplitudePx,
  crestPs,
  dustAt,
  dustVisibilityAt,
  heroBlendAt,
  particleProgressAt,
  scrollProgress,
  waveXAt,
} from "./home-v2-wave-math.js";

const CAM_Z = 250;
const FOV = 34;
const TAN_HALF = Math.tan(THREE.MathUtils.degToRad(FOV / 2));

const clamp01 = (v) => Math.min(1, Math.max(0, v));
const lerp = (a, b, t) => a + (b - a) * t;

// Deterministic pseudo-random so the dust layout is the same on every load
// (the sampler shares this stream).
function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const yieldChunk = () => (window.scheduler && window.scheduler.yield
  ? window.scheduler.yield()
  : new Promise((resolve) => setTimeout(resolve, 0)));

// All motion is computed here from uniforms (uP, uDust, uGrow) and the
// per-particle attributes. Nothing depends on wall-clock time: swirl and
// sway are functions of the seed and uP only, so scrolling up replays the
// exact same frames in reverse.
const DUST_VERTEX_SHADER = `
attribute vec3 aColor;
attribute vec3 aSeed;
attribute float aDelay;
uniform float uP;
uniform float uDust;
uniform float uGrow;
uniform float uSpread;
uniform float uSizePx;
uniform float uCenterXPx;
uniform float uAmpPx;
uniform float uPxToLocal;
uniform float uFreq;
uniform float uTrail;
uniform float uFirstCrestSign;
varying vec3 vColor;
varying float vAlpha;
float waveX(float p) {
  return uCenterXPx + uFirstCrestSign * uAmpPx * sin(6.28318530718 * uFreq * p);
}
void main() {
  vec3 pos = position;
  if (uDust > 0.0) {
    // Deterministic noise vector in [-1, 1]^3 from the seed.
    vec3 noise = aSeed * 2.0 - 1.0;
    vec3 offset = noise * (uSpread * uDust);
    // Gentle along-normal drift so surface particles separate by facing.
    offset += normal * (noise.y * 0.35 * uSpread * uDust);
    // Seed swirl: rotate the dust offset about z by an angle that depends
    // on the seed and on p only (never on time), so it is reversible.
    float ang = (aSeed.z - 0.5) * 4.0 * uDust + uP * 2.0;
    float ca = cos(ang);
    float sa = sin(ang);
    vec2 swirled = vec2(offset.x * ca - offset.y * sa, offset.x * sa + offset.y * ca);
    offset.x = swirled.x;
    offset.y = swirled.y;
    // Gentle p-dependent sway, deterministic per particle.
    offset.x += sin(uP * 80.0 + aSeed.x * 39.0) * 1.5 * uDust;
    offset.y += cos(uP * 64.0 + aSeed.y * 31.0) * 1.2 * uDust;
    pos += offset;
    // Path trail: follow the wave at a lagged progress. The group's own
    // wave position is at uP, so shift by the px difference between the
    // wave at the lagged progress and the wave at uP (converted to local
    // units). At uDust = 0 the lag is 0 -> exact assembled position.
    float pi = clamp(uP - aDelay * uTrail * uDust, 0.0, 1.0);
    pos.x += (waveX(pi) - waveX(uP)) * uPxToLocal;
  }
  // Cheap lambert-ish shading from the baked normal so the cloud keeps the
  // mark's tonal structure (the solid meshes use real lights; at dust = 0
  // the points are hidden entirely so there is no mismatch to expose).
  vec3 n = normalize(normal);
  float shade = 0.72 + 0.38 * clamp(dot(n, normalize(vec3(-0.42, 0.62, 0.66))), 0.0, 1.0);
  vColor = aColor * shade;
  vAlpha = uGrow;
  vec4 mv = modelViewMatrix * vec4(pos, 1.0);
  float jitter = 0.75 + 0.5 * aSeed.y;
  gl_PointSize = uSizePx * mix(0.3, 1.0, uGrow) * jitter;
  gl_Position = projectionMatrix * mv;
}
`;

const DUST_FRAGMENT_SHADER = `
varying vec3 vColor;
varying float vAlpha;
void main() {
  vec2 uv = gl_PointCoord - 0.5;
  float d = length(uv);
  float a = smoothstep(0.5, 0.16, d) * vAlpha;
  if (a < 0.004) discard;
  gl_FragColor = vec4(vColor, a);
}
`;

// parts: the hero's own [{ group, geometries, materials, fill, z }] in SVG
// units. center/maxDim/modelSize: the whole mark's bounds in SVG units.
// canvas: the single hero WebGL canvas; travelling dust visibility is
// applied to it as CSS opacity (compositor-only, no compounding).
// Async: sampling is chunked with a 25 ms time budget, so the promise
// resolves after the buffers are built (home-v2.js keeps rendering the
// poster meanwhile). Resolves null when there is nothing to travel.
export async function createWave({ stage, canvas, tiltGroup, markGroup, parts, center, maxDim, modelSize, reducedMotion }) {
  if (!parts.length || reducedMotion.matches) return null;

  const lowHardware = (Number(navigator.hardwareConcurrency) || 0) <= 4
    || (Number(navigator.deviceMemory) || 0) <= 4;
  const particleCount = lowHardware ? PARTICLE_COUNT_LOW : PARTICLE_COUNT;
  const rand = rng(20261214);

  // The markGroup transform, baked once: sampled points land in tiltGroup
  // space exactly where the meshes are. (Computed from the known scale /
  // centre rather than live matrixWorld, so the intro scale tween running
  // concurrently in home-v2.js cannot skew the bake.)
  const markScale = 100 / maxDim;
  const toTilt = (v, z, target) => target.set(
    (v.x - center.x) * markScale,
    -(v.y - center.y) * markScale,
    (v.z + z) * markScale,
  );

  // Meshes + materials (unique). Materials become transparent ONCE here so
  // the dissolve can fade them; at opacity 1 they render identically to
  // opaque, keeping p = 0 / p = 1 pixel-identical.
  const allMaterials = [];
  const meshJobs = [];
  for (const part of parts) {
    for (const material of part.materials) {
      if (!allMaterials.includes(material)) allMaterials.push(material);
    }
    const meshes = part.group.children.filter((child) => child.isMesh);
    meshJobs.push(...meshes.map((mesh, i) => ({
      mesh,
      z: part.z,
      // Colour from the source material, converted to sRGB once here
      // (ShaderMaterial output is not colour-converted by three).
      color: mesh.material.color.clone().convertLinearToSRGB(),
      sampler: null,
      area: 0,
      count: 0,
    })));
  }
  for (const material of allMaterials) {
    material.transparent = true;
    material.opacity = 1;
    material.needsUpdate = true;
  }

  // Area-weighted allocation: build one sampler per mesh, then give each
  // mesh particles in proportion to its surface area.
  const buildStart = performance.now();
  let totalArea = 0;
  let chunkStart = performance.now();
  for (const job of meshJobs) {
    job.sampler = new MeshSurfaceSampler(job.mesh).setRandomGenerator(rand).build();
    const dist = job.sampler.distribution;
    job.area = dist && dist.length ? dist[dist.length - 1] : 0;
    totalArea += job.area;
    if (performance.now() - chunkStart > 25) {
      await yieldChunk();
      chunkStart = performance.now();
    }
  }
  if (!(totalArea > 0)) return null;
  let allocated = 0;
  for (const job of meshJobs) {
    job.count = Math.max(1, Math.round((particleCount * job.area) / totalArea));
    allocated += job.count;
  }
  // Fix rounding drift on the largest mesh so the total is exact.
  const largest = meshJobs.reduce((a, b) => (b.area > a.area ? b : a));
  largest.count += particleCount - allocated;

  const positions = new Float32Array(particleCount * 3);
  const normals = new Float32Array(particleCount * 3);
  const colors = new Float32Array(particleCount * 3);
  const seeds = new Float32Array(particleCount * 3);
  const delays = new Float32Array(particleCount);
  const samplePos = new THREE.Vector3();
  const sampleNormal = new THREE.Vector3();
  const tiltPos = new THREE.Vector3();
  let cursor = 0;
  chunkStart = performance.now();
  for (const job of meshJobs) {
    for (let i = 0; i < job.count; i += 1) {
      job.sampler.sample(samplePos, sampleNormal);
      toTilt(samplePos, job.z, tiltPos);
      positions[cursor * 3] = tiltPos.x;
      positions[cursor * 3 + 1] = tiltPos.y;
      positions[cursor * 3 + 2] = tiltPos.z;
      // Normal in tilt space: same y-flip as positions, then normalised.
      const nl = Math.hypot(sampleNormal.x, sampleNormal.y, sampleNormal.z) || 1;
      normals[cursor * 3] = sampleNormal.x / nl;
      normals[cursor * 3 + 1] = -sampleNormal.y / nl;
      normals[cursor * 3 + 2] = sampleNormal.z / nl;
      colors[cursor * 3] = job.color.r;
      colors[cursor * 3 + 1] = job.color.g;
      colors[cursor * 3 + 2] = job.color.b;
      seeds[cursor * 3] = rand();
      seeds[cursor * 3 + 1] = rand();
      seeds[cursor * 3 + 2] = rand();
      delays[cursor] = rand();
      cursor += 1;
      if ((i & 1023) === 1023 && performance.now() - chunkStart > 25) {
        await yieldChunk();
        chunkStart = performance.now();
      }
    }
  }
  const dustBuildMs = Math.round(performance.now() - buildStart);

  const dustGeometry = new THREE.BufferGeometry();
  dustGeometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  dustGeometry.setAttribute("normal", new THREE.BufferAttribute(normals, 3));
  dustGeometry.setAttribute("aColor", new THREE.BufferAttribute(colors, 3));
  dustGeometry.setAttribute("aSeed", new THREE.BufferAttribute(seeds, 3));
  dustGeometry.setAttribute("aDelay", new THREE.BufferAttribute(delays, 1));
  const dustUniforms = {
    uP: { value: 0 },
    uDust: { value: 0 },
    uGrow: { value: 0 },
    uSpread: { value: DUST_SPREAD },
    uSizePx: { value: PARTICLE_SIZE_PX },
    uCenterXPx: { value: 0 },
    uAmpPx: { value: 0 },
    uPxToLocal: { value: 1 },
    uFreq: { value: FREQ },
    uTrail: { value: TRAIL_LENGTH },
    uFirstCrestSign: { value: FIRST_CREST_SIGN },
  };
  const dustMaterial = new THREE.ShaderMaterial({
    uniforms: dustUniforms,
    vertexShader: DUST_VERTEX_SHADER,
    fragmentShader: DUST_FRAGMENT_SHADER,
    transparent: true,
    depthWrite: false,
  });
  const dustPoints = new THREE.Points(dustGeometry, dustMaterial);
  dustPoints.frustumCulled = false; // offsets are computed in the shader
  dustPoints.renderOrder = 10;
  dustPoints.visible = false;
  tiltGroup.add(dustPoints);

  // Context loss: nothing per-frame to rebuild (positions never change);
  // just hide the points until the restored event and let three re-init
  // the program. Uniforms are plain JS objects and survive untouched.
  const onContextLost = (event) => {
    event.preventDefault();
    dustPoints.visible = false;
  };
  const onContextRestored = () => {
    dustMaterial.needsUpdate = true;
  };
  canvas.addEventListener("webglcontextlost", onContextLost);
  canvas.addEventListener("webglcontextrestored", onContextRestored);

  const metrics = {
    W: 1, H: 1, stageCxDoc: 0, stageCyDoc: 0,
    amplitudePx: 0, modelHalfWidthPx: 0, tiltScale: 1, pxPerSvg: 1,
  };
  let state = {
    p: 0, pTrue: 0, xPx: 0, yPx: 0, dust: 0,
    visibility: 1, canvasOpacity: 1, meshOpacity: 1, pointGrow: 0, effectiveOpacity: 1, opacity: 1,
    heroVisible: true, settled: true,
    particleCount, dustBuildMs,
  };
  let pSmooth = null;

  const debugHost =
    window.location.hostname === "localhost" ||
    window.location.hostname === "127.0.0.1" ||
    window.location.hostname.endsWith(".local") ||
    window.location.pathname.startsWith("/pr-preview/");
  const debugEnabled =
    debugHost &&
    new URLSearchParams(window.location.search).get("debugPath") === "1";
  let debugCanvas = null;
  let debugCtx = null;
  let debugReadout = null;
  if (debugEnabled) {
    debugCanvas = document.createElement("canvas");
    debugCanvas.className = "home-v2-wave-debug";
    debugCanvas.setAttribute("aria-hidden", "true");
    document.body.appendChild(debugCanvas);
    debugCtx = debugCanvas.getContext("2d");
    debugReadout = document.createElement("div");
    debugReadout.className = "home-v2-wave-debug-readout";
    debugReadout.setAttribute("aria-hidden", "true");
    document.body.appendChild(debugReadout);
  }

  function measure() {
    const W = Math.max(1, window.innerWidth);
    const H = Math.max(1, window.innerHeight);
    const sr = stage.getBoundingClientRect();
    const stageH = sr.height > 0 ? sr.height : H;
    const scrollX = window.scrollX || 0;
    const scrollY = window.scrollY || 0;
    // World units per pixel at the model plane for the hero-stage canvas
    // the mark was sized in; the fixed full-viewport canvas preserves the
    // hero on-screen size through tiltScale = stageH / viewportH (the
    // model's world height scales by the ratio of the two frustum heights
    // so its pixel height is unchanged).
    const wppStage = (2 * CAM_Z * TAN_HALF) / stageH;
    const heroHeightPx = 100 / wppStage;
    const modelWidthPx = (modelSize.x * (100 / maxDim)) / wppStage;
    metrics.W = W;
    metrics.H = H;
    metrics.stageCxDoc = sr.left + scrollX + sr.width / 2;
    metrics.stageCyDoc = sr.top + scrollY + sr.height / 2;
    metrics.modelHalfWidthPx = modelWidthPx / 2;
    metrics.amplitudePx = amplitudePx(W, metrics.modelHalfWidthPx);
    metrics.tiltScale = stageH / H;
    metrics.pxPerSvg = heroHeightPx / maxDim;
    tiltGroup.scale.setScalar(metrics.tiltScale);
    // Trail conversion: 1 screen px at the model plane =
    // worldPerPx world units = worldPerPx / tiltScale tilt-local units.
    const worldPerPx = (2 * CAM_Z * TAN_HALF) / H;
    dustUniforms.uCenterXPx.value = W / 2;
    dustUniforms.uAmpPx.value = metrics.amplitudePx;
    dustUniforms.uPxToLocal.value = worldPerPx / metrics.tiltScale;
    if (debugCanvas) {
      debugCanvas.width = W;
      debugCanvas.height = H;
    }
    drawDebug();
  }

  function resetDust() {
    markGroup.visible = true;
    dustPoints.visible = false;
    dustUniforms.uDust.value = 0;
    dustUniforms.uGrow.value = 0;
    dustUniforms.uP.value = 0;
    for (const material of allMaterials) material.opacity = 1;
    // Hand opacity back to the stylesheet (poster / reduced-motion states).
    if (canvas) canvas.style.opacity = "";
  }

  function drawDebug() {
    if (!debugCtx) return;
    const { W, H, amplitudePx: amp, modelHalfWidthPx } = metrics;
    const ctx = debugCtx;
    ctx.clearRect(0, 0, W, H);
    // Wave path: sample the same pure function the model follows.
    ctx.beginPath();
    for (let i = 0; i <= 200; i += 1) {
      const x = waveXAt(i / 200, W / 2, amp);
      if (i === 0) ctx.moveTo(x, H / 2);
      else ctx.lineTo(x, H / 2);
    }
    ctx.strokeStyle = "rgba(0, 179, 159, 0.9)";
    ctx.lineWidth = 2;
    ctx.stroke();
    // Viewport edges (faint) and the model-edge touch lines (solid).
    ctx.lineWidth = 1;
    ctx.strokeStyle = "rgba(255, 255, 255, 0.35)";
    for (const x of [0, W]) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke();
    }
    const touchL = W / 2 - amp - modelHalfWidthPx;
    const touchR = W / 2 + amp + modelHalfWidthPx;
    ctx.strokeStyle = "rgba(238, 90, 68, 0.9)";
    for (const x of [touchL, touchR]) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke();
    }
    // Crest markers, alternating R L R L R from the right.
    ctx.font = "12px monospace";
    crestPs().forEach((p, i) => {
      const x = waveXAt(p, W / 2, amp);
      ctx.beginPath();
      ctx.arc(x, H / 2, 5, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(235, 192, 23, 0.95)";
      ctx.stroke();
      ctx.fillStyle = "rgba(235, 192, 23, 0.95)";
      ctx.fillText(i % 2 === 0 ? "R" : "L", x + 8, H / 2 - 8);
    });
    // Current model center.
    ctx.beginPath();
    ctx.arc(state.xPx, state.yPx, 7, 0, Math.PI * 2);
    ctx.strokeStyle = "#ffffff";
    ctx.stroke();
    if (debugReadout) {
      // Effective final opacity = canvas-layer opacity x the strongest
      // in-canvas contributor (mesh opacity while assembled, point grow
      // alpha while dust). At full dust that is exactly DUST_VISIBILITY.
      const text = `p=${state.p.toFixed(3)} x_px=${state.xPx.toFixed(1)} y_px=${state.yPx.toFixed(1)} dust=${state.dust.toFixed(3)} visibility=${state.visibility.toFixed(3)} canvasOpacity=${state.canvasOpacity.toFixed(3)} meshOpacity=${state.meshOpacity.toFixed(3)} pointGrow=${state.pointGrow.toFixed(3)} effectiveOpacity=${state.effectiveOpacity.toFixed(3)} particles=${state.particleCount}`;
      if (debugReadout.textContent !== text) debugReadout.textContent = text;
    }
  }

  function update(deltaMs, timeSec, heroPose) {
    if (reducedMotion.matches) {
      resetDust();
      state = {
        ...state, dust: 0,
        visibility: 1, canvasOpacity: 1, meshOpacity: 1, pointGrow: 0, effectiveOpacity: 1, opacity: 1,
        heroVisible: true, settled: true,
      };
      return state;
    }
    const { W, H } = metrics;
    const scrollY = Math.max(0, window.scrollY || 0);
    const scrollX = window.scrollX || 0;
    const pTrue = scrollProgress(scrollY, document.documentElement.scrollHeight, H);
    if (pSmooth === null || Math.abs(pTrue - pSmooth) > 0.5) {
      pSmooth = pTrue;
    } else {
      // Critically damped easing toward the true value: same behavior in
      // both directions, exact convergence (snap) when scrolling stops.
      const dtSec = Math.min(0.1, Math.max(0, deltaMs / 1000));
      pSmooth += (pTrue - pSmooth) * (1 - Math.exp(-14 * dtSec));
      if (Math.abs(pTrue - pSmooth) < 1e-5) pSmooth = pTrue;
    }
    const blend = heroBlendAt(pSmooth);
    const dust = dustAt(pSmooth);
    const xPx = lerp(metrics.stageCxDoc - scrollX, waveXAt(pSmooth, W / 2, metrics.amplitudePx), blend);
    const yPx = lerp(metrics.stageCyDoc - scrollY, H / 2, blend);

    // Screen pixels to world units at the model plane (z = 0). Screen x
    // maps to world x without a flip; screen y down maps to world y up
    // through the (1 - ...) term only.
    const worldHalfH = CAM_Z * TAN_HALF;
    const worldHalfW = worldHalfH * (W / H);
    tiltGroup.position.set(
      (xPx / W * 2 - 1) * worldHalfW,
      (1 - yPx / H * 2) * worldHalfH,
      0
    );

    // The hero pointer tilt and idle sway fade out as the mark leaves the
    // hero; past the blend range the pose is a pure function of p.
    const heroW = 1 - blend;
    tiltGroup.rotation.x = heroPose.x * heroW + Math.sin(timeSec * 0.24) * 0.018 * heroW;
    tiltGroup.rotation.y = heroPose.y * heroW;
    markGroup.rotation.y = heroPose.m * heroW;
    markGroup.rotation.x = 0;
    // Pieces never drift this phase: every part group sits exactly at its
    // assembled transform, always.
    for (const part of parts) {
      part.group.position.set(0, 0, part.z);
      part.group.rotation.set(0, 0, 0);
    }

    // Dissolve blend: solid meshes fade out as dust -> 1 (hidden at full
    // dust), points grow in (hidden below dust = 0.001). No pop either way.
    const meshOpacity = 1 - dust;
    for (const material of allMaterials) material.opacity = meshOpacity;
    markGroup.visible = dust < 0.999;
    const pointGrow = clamp01(dust * 3);
    dustPoints.visible = dust > 0.001;
    dustUniforms.uP.value = pSmooth;
    dustUniforms.uDust.value = dust;
    dustUniforms.uGrow.value = pointGrow;

    // Whole-model visibility as one composited layer: pure function of
    // dust(p), 1 only at the page ends, DUST_VISIBILITY at full dust.
    // CSS opacity only; no layout/paint work.
    const visibility = dustVisibilityAt(pSmooth);
    if (canvas) canvas.style.opacity = String(visibility);
    const effectiveOpacity = visibility * Math.max(meshOpacity, dust > 0.001 ? pointGrow : 0);

    state = {
      p: pSmooth,
      pTrue,
      xPx,
      yPx,
      dust,
      visibility,
      canvasOpacity: visibility,
      meshOpacity,
      pointGrow,
      effectiveOpacity,
      opacity: effectiveOpacity,
      heroVisible: blend < 0.5,
      settled: pSmooth === pTrue,
      particleCount,
      dustBuildMs,
    };
    drawDebug();
    return state;
  }

  function dispose() {
    resetDust();
    canvas.removeEventListener("webglcontextlost", onContextLost);
    canvas.removeEventListener("webglcontextrestored", onContextRestored);
    tiltGroup.remove(dustPoints);
    dustGeometry.dispose();
    dustMaterial.dispose();
    if (debugCanvas) debugCanvas.remove();
    if (debugReadout) debugReadout.remove();
  }

  measure();
  // Dev/test readout (?debugPath=1 proof): numeric state for the
  // Playwright reversibility check and screenshots.
  window.__blowhornWave = {
    getState: () => ({ ...state, amplitudePx: metrics.amplitudePx, modelHalfWidthPx: metrics.modelHalfWidthPx }),
    constants: {
      FREQ, FIRST_CREST_SIGN, SIDE_MARGIN_PX, DUST_VISIBILITY,
      PARTICLE_COUNT, PARTICLE_COUNT_LOW, PARTICLE_SIZE_PX, DUST_SPREAD,
      TRAIL_LENGTH, DISSOLVE_END, REFORM_LENGTH,
    },
    particleProgressAt,
    measure,
  };
  return { update, measure, resetPieces: resetDust, resetDust, dispose, getState: () => state };
}
