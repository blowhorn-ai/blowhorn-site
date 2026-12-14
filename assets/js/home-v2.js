import * as THREE from "three";
import { SVGLoader } from "three/addons/loaders/SVGLoader.js";
import { gsap } from "gsap";
import Lenis from "lenis";
import { createWave } from "./home-v2-wave.js";

const hero = document.querySelector("[data-home-v2]");
if (hero) {
  const stage = hero.querySelector("[data-home-v2-stage]");
  const canvas = hero.querySelector("[data-home-v2-canvas]");
  const headline = hero.querySelector("[data-home-v2-headline]");
  const subheading = hero.querySelector("[data-home-v2-subheading]");
  const actions = hero.querySelector("[data-home-v2-actions]");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const connection = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
  const deviceMemory = Number(navigator.deviceMemory) || 0;
  const cores = Number(navigator.hardwareConcurrency) || 0;
  const lowPower = (deviceMemory > 0 && deviceMemory <= 4) || (cores > 0 && cores <= 4) || Boolean(connection && connection.saveData);
  let introTimeline = null;
  reducedMotion.addEventListener?.("change", (event) => {
    if (event.matches && introTimeline) {
      introTimeline.progress(1).kill();
      hero.classList.remove("home-v2-intro-running");
      introTimeline = null;
    }
  });
  const motionTokens = Object.freeze({
    intro: { duration: 1.62, ease: "power3.out", wordStagger: 0.055, lineStagger: 0.13 },
    emphasis: { duration: 0.48, ease: "power2.out" },
    pixelRatio: 1
  });

  const supportsWebGL = () => {
    try {
      return Boolean(document.createElement("canvas").getContext("webgl2"));
    } catch (error) {
      return false;
    }
  };

  function playIntro() {
    if (reducedMotion.matches) return;
    const header = document.querySelector(".site-header");
    const brand = header?.querySelector(".brand");
    const navItems = header ? header.querySelectorAll(".site-nav > *, .site-nav .mm-item, .site-header .button") : [];
    const lines = headline ? [...headline.querySelectorAll(".home-v2-title-line")] : [];
    const words = lines.map((line) => [...line.querySelectorAll(".home-v2-title-word")]);
    const accentLines = lines.filter((line) => line.classList.contains("home-v2-title-accent"));
    const tl = gsap.timeline({ defaults: { ease: motionTokens.intro.ease }, onComplete: () => hero.classList.remove("home-v2-intro-running") });
    introTimeline = tl;
    hero.classList.add("home-v2-intro-running");

    if (brand) tl.fromTo(brand, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.24 }, 0);
    if (navItems.length) tl.fromTo(navItems, { autoAlpha: 0, y: 5 }, { autoAlpha: 1, y: 0, duration: 0.28, stagger: 0.025 }, 0.05);

    lines.forEach((line, lineIndex) => {
      const lineWords = words[lineIndex];
      const start = 0.17 + lineIndex * motionTokens.intro.lineStagger;
      tl.fromTo(lineWords, { yPercent: 112, autoAlpha: 0 }, {
        yPercent: 0,
        autoAlpha: 1,
        duration: 0.42,
        stagger: motionTokens.intro.wordStagger,
        ease: "power3.out"
      }, start);
    });
    if (accentLines.length) {
      tl.fromTo(accentLines, { textShadow: "0 0 0 transparent" }, {
        textShadow: "0 0 18px color-mix(in srgb, var(--teal-bright) 30%, transparent)",
        duration: 0.42,
        ease: motionTokens.emphasis.ease,
        yoyo: true,
        repeat: 1
      }, 0.75);
    }
    if (subheading) tl.fromTo(subheading, { y: 12, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.34 }, 0.98);
    if (actions) tl.fromTo(actions.children, { y: 10, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.34, stagger: 0.08 }, 1.13);
    return tl;
  }

  if (stage && canvas && !lowPower && supportsWebGL()) {
    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: "high-performance" });
    } catch (error) {
      renderer = null;
    }

    if (renderer) {
      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 1000);
      camera.position.set(0, 0, 250);
      const css = getComputedStyle(hero);
      const colors = {
        teal: css.getPropertyValue("--teal").trim(),
        tealBright: css.getPropertyValue("--teal-bright").trim(),
        nearBlack: css.getPropertyValue("--near-black").trim(),
        cream: css.getPropertyValue("--cream").trim(),
        // The rooster's comb and wattle are coral in the logo (tokens.json: coral).
        coral: css.getPropertyValue("--coral").trim() || "#EE5A44"
      };
      scene.add(new THREE.AmbientLight(colors.cream, 1.6));
      const keyLight = new THREE.DirectionalLight(colors.cream, 2.2);
      keyLight.position.set(-42, 65, 95);
      scene.add(keyLight);
      const rimLight = new THREE.PointLight(colors.tealBright, 6.5, 260);
      rimLight.position.set(54, -18, 70);
      scene.add(rimLight);

      const tiltGroup = new THREE.Group();
      const markGroup = new THREE.Group();
      tiltGroup.add(markGroup);
      scene.add(tiltGroup);
      let waveWorldPerPixel = 1;
      const waveVertices = 48;
      const waveCount = 3;
      const waveSegmentCount = waveVertices - 1;
      const waveGeometry = new THREE.BufferGeometry();
      waveGeometry.setAttribute("position", new THREE.BufferAttribute(new Float32Array(waveCount * waveSegmentCount * 2 * 3), 3));
      const waveMaterial = new THREE.LineBasicMaterial({ color: colors.tealBright, transparent: true, opacity: 0.12, depthWrite: false });
      const waves = new THREE.LineSegments(waveGeometry, waveMaterial);
      const waveGroup = new THREE.Group();
      waveGroup.add(waves);
      scene.add(waveGroup);
      const linePositions = waveGeometry.attributes.position;
      const waveSeed = performance.now();
      let mouthAnchor = new THREE.Vector3();
      // Scroll wave-travel layer (home-v2-wave.js); null until the logo has loaded.
      let wave = null;

      const logoColors = {
        "#EE5A44": colors.coral,
        "#EBC017": colors.cream,
        "#3C494F": colors.nearBlack,
        "#00B39F": colors.teal,
        "#FFFFFF": colors.cream,
        "#1E2117": colors.nearBlack
      };
      // The one canvas becomes a fixed full-viewport layer once the scene
      // goes live (see startMotion), so the renderer is sized to the
      // viewport; the sound-wave arcs keep their hero-stage pixel size via
      // waveWorldPerPixel, measured from the stage height.
      let resizeTimer = 0;
      const resize = () => {
        const width = Math.max(1, window.innerWidth);
        const height = Math.max(1, window.innerHeight);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, motionTokens.pixelRatio));
        renderer.setSize(width, height, false);
        camera.aspect = width / height;
        camera.updateProjectionMatrix();
        const stageHeight = stage.getBoundingClientRect().height || height;
        waveWorldPerPixel = 2 * camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) / stageHeight;
        if (wave) wave.measure();
      };
      const scheduleResize = () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(resize, 120);
      };
      const resizeObserver = new ResizeObserver(scheduleResize);
      window.addEventListener("resize", scheduleResize, { passive: true });
      resize();
      resizeObserver.observe(stage);

      const loader = new SVGLoader();
      // Async so the geometry build can yield between paths (below) instead
      // of one long task that blocks first paint and input on slower CPUs.
      loader.load(hero.dataset.logoSrc, async (svg) => {
        const partsData = [];
        // ExtrudeGeometry is the expensive part of init. Build it in
        // time-budgeted chunks: once a chunk passes ~25 ms of main-thread
        // work, yield (scheduler.yield where available, else a macrotask)
        // so no single task approaches the 50 ms long-task threshold on
        // slow CPUs. The finished scene is identical.
        const yieldChunk = () => (window.scheduler && window.scheduler.yield
          ? window.scheduler.yield()
          : new Promise((resolve) => setTimeout(resolve, 0)));
        let chunkStart = performance.now();
        for (let pathIndex = 0; pathIndex < svg.paths.length; pathIndex++) {
          const path = svg.paths[pathIndex];
          const sourceFill = (path.userData.style.fill || "#00B39F").toUpperCase();
          const fill = logoColors[sourceFill] || colors.teal;
          const part = new THREE.Group();
          part.position.z = pathIndex * 0.08;
          const geometries = [];
          const materials = [];
          for (const shape of path.toShapes()) {
            const geometry = new THREE.ExtrudeGeometry(shape, {
              depth: 4,
              bevelEnabled: true,
              bevelSegments: 2,
              steps: 1,
              bevelSize: 1.2,
              bevelThickness: 1.2
            });
            geometry.computeVertexNormals();
            geometries.push(geometry);
            const material = new THREE.MeshStandardMaterial({ color: fill, roughness: 0.38, metalness: 0.08, side: THREE.DoubleSide });
            materials.push(material);
            const mesh = new THREE.Mesh(geometry, material);
            part.add(mesh);
            if (performance.now() - chunkStart > 25) {
              await yieldChunk();
              chunkStart = performance.now();
            }
          }
          markGroup.add(part);
          partsData.push({ group: part, geometries, materials, fill, z: part.position.z });
        }

        if (!markGroup.children.length) return;
        const bounds = new THREE.Box3().setFromObject(markGroup);
        const center = bounds.getCenter(new THREE.Vector3());
        const size = bounds.getSize(new THREE.Vector3());
        const scale = 100 / Math.max(size.x, size.y);
        markGroup.scale.set(scale, -scale, scale);
        markGroup.position.set(-center.x * scale, center.y * scale, 0);
        // The SVG mouth is its right-facing bell opening, centered near x=92, y=69.
        // Keep the anchor in source SVG coordinates; markGroup applies centering, scale and flip.
        mouthAnchor.set(92, 69, 7);
        // Same pieces, same geometry, same scene: the wave layer owns the
        // model transform from here on (position, pose, dust phase and
        // opacity as pure functions of scroll progress). createWave is
        // async (dust sampling is chunked with a 25 ms budget); until it
        // resolves the ticker stays idle and the inlined SVG poster shows.
        createWave({
          stage,
          canvas,
          tiltGroup,
          markGroup,
          parts: partsData,
          center: { x: center.x, y: center.y },
          maxDim: Math.max(size.x, size.y),
          modelSize: size,
          reducedMotion
        }).then((instance) => {
          wave = instance;
          if (wave) wave.measure();
        }).catch(() => {
          // The SVG poster remains the hero if dust sampling fails.
        });
        const intro = playIntro();
        if (intro) {
          intro.fromTo(markGroup.scale, { x: scale * 0.94, y: -scale * 0.94, z: scale * 0.94 }, {
            x: scale, y: -scale, z: scale, duration: 0.62, ease: "power3.out"
          }, 0.55);
        }
        startMotion();
      }, undefined, () => {
        // The SVG fallback remains visible if the local logo cannot be loaded.
      });

      function updateWaves(time) {
        const positions = linePositions.array;
        const period = 1800;
        for (let wave = 0; wave < waveCount; wave += 1) {
          const phase = ((time - waveSeed) / period + wave / waveCount) % 1;
          const radius = 24 + phase * 260;
          const start = wave * waveSegmentCount * 2 * 3;
          for (let point = 0; point < waveSegmentCount; point += 1) {
            const v = point / (waveVertices - 1) * 2 - 1;
            // A forward-bulging arc, open toward the horn's forward direction.
            const nextV = ((point + 1) / (waveVertices - 1)) * 2 - 1;
            const segment = point * 2 * 3;
            positions[start + segment] = radius * (1 - 0.2 * v * v);
            positions[start + segment + 1] = radius * 0.72 * v;
            positions[start + segment + 2] = 0;
            positions[start + segment + 3] = radius * (1 - 0.2 * nextV * nextV);
            positions[start + segment + 4] = radius * 0.72 * nextV;
            positions[start + segment + 5] = 0;
          }
        }
        linePositions.needsUpdate = true;
        waveMaterial.opacity = 0.035 + (0.075 * (0.5 + 0.5 * Math.sin((time - waveSeed) * 0.001)));
      }

      let target = { x: 0, y: 0 };
      let current = { x: 0, y: 0 };
      let motionReduced = reducedMotion.matches;
      let pointerFine = false;
      let lenis;
      let onTick;
      let ticking = false;
      let onPointerMove;
      let onPointerLeave;
      let onMotionChange;


      function startMotion() {
        // Move the one hero canvas to a fixed full-viewport layer (still
        // the same element, renderer and WebGL context) so the mark can
        // travel the whole page. The inlined SVG poster stays in the
        // stage as the first paint and as the reduced-motion fallback.
        if (canvas.parentNode !== document.body) document.body.appendChild(canvas);
        canvas.classList.remove("home-v2-canvas");
        canvas.classList.add("home-v2-wave-canvas");
        canvas.setAttribute("aria-hidden", "true");
        resize();
        const pointerQuery = window.matchMedia("(hover: hover) and (pointer: fine)");
        pointerFine = pointerQuery.matches;
        onPointerMove = (event) => {
          const bounds = stage.getBoundingClientRect();
          target.x = ((event.clientY - bounds.top) / bounds.height - 0.5) * -0.34;
          target.y = ((event.clientX - bounds.left) / bounds.width - 0.5) * 0.5;
        };
        onPointerLeave = () => { target.x = 0; target.y = 0; };
        if (pointerFine) {
          stage.addEventListener("pointermove", onPointerMove, { passive: true });
          stage.addEventListener("pointerleave", onPointerLeave, { passive: true });
        }

        // One loop for everything: Lenis, the wave update and the render
        // all run from this GSAP ticker callback. The ticker pauses with
        // the tab (rAF), and the hidden guard covers background tabs.
        onTick = (time, deltaTime) => {
          if (lenis) lenis.raf(time * 1000);
          if (motionReduced || document.hidden || !wave) return;
          current.x += (target.x - current.x) * 0.075;
          current.y += (target.y - current.y) * 0.075;
          const waveState = wave.update(deltaTime, time, {
            x: current.x,
            y: current.y,
            m: Math.sin(time * 0.2) * 0.12
          });
          if (waveState.heroVisible) {
            updateWaves(time * 1000);
            const mouth = markGroup.localToWorld(mouthAnchor.clone());
            const forward = markGroup.localToWorld(mouthAnchor.clone().add(new THREE.Vector3(10, 0, 0)));
            const direction = forward.sub(mouth).normalize();
            waveGroup.position.copy(mouth).addScaledVector(direction, 0.8);
            waveGroup.quaternion.copy(tiltGroup.quaternion).multiply(markGroup.quaternion);
            waveGroup.scale.setScalar(waveWorldPerPixel);
            waveGroup.visible = true;
          } else {
            // Travelling: the horn arcs stay in the hero (and their per-frame
            // update is skipped), so nothing trails the mark down the page.
            waveGroup.visible = false;
          }
          renderer.render(scene, camera);
        };
        function syncMotion(shouldReduce = reducedMotion.matches) {
          motionReduced = shouldReduce;
          if (motionReduced) {
            if (lenis) lenis.stop();
            if (ticking) {
              gsap.ticker.remove(onTick);
              ticking = false;
            }
            canvas.classList.remove("is-live");
            stage.classList.remove("is-live");
            if (wave) wave.resetDust();
            return;
          }

          stage.classList.add("is-live");
          canvas.classList.add("is-live");
          if (!lenis) {
            lenis = new Lenis({ lerp: 0.085, smoothWheel: true, syncTouch: false });
          } else {
            lenis.start();
          }
          if (!ticking) {
            gsap.ticker.add(onTick);
            ticking = true;
          }
          gsap.ticker.lagSmoothing(0);
        }
        onMotionChange = (event) => syncMotion(event.matches);
        reducedMotion.addEventListener?.("change", onMotionChange);
        syncMotion();
        window.addEventListener("pagehide", () => {
          resizeObserver.disconnect();
          window.removeEventListener("resize", scheduleResize);
          clearTimeout(resizeTimer);
          if (lenis) lenis.destroy();
          if (ticking) gsap.ticker.remove(onTick);
          if (wave) wave.dispose();
          reducedMotion.removeEventListener?.("change", onMotionChange);
          if (pointerFine) {
            stage.removeEventListener("pointermove", onPointerMove);
            stage.removeEventListener("pointerleave", onPointerLeave);
          }
          waveGeometry.dispose();
          waveMaterial.dispose();
        }, { once: true });
      }
    }
  } else {
    playIntro();
  }
}
