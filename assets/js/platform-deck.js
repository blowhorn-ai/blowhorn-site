// The platform deck (layouts/_partials/home/platform-deck.html, #1171).
// The server renders the coverflow with the first card in focus; this
// script only moves each card's data-o offset, so mounting shifts nothing.
// Browsing: autoplay, drag, a click on a side card, the arrow keys (Home
// and End too) and the previous and next buttons. Autoplay advances only
// while about half the deck is in view, the tab is visible and the pointer
// is not over the deck; it stops for good on the first interaction, until
// the reader presses Play motion. Under prefers-reduced-motion the CSS
// shows a static grid of every card: the script then stops autoplay,
// ignores input and leaves every card readable and reachable. It follows
// the setting live, in both directions.
(function () {
  var AUTOPLAY_MS = 3500;
  var DRAG_THRESHOLD_PX = 6;
  // Must match .plat-deck-card's translate step in home-signal.css.
  var STEP_RATIO = 0.62;

  // A card's offset from the focused card, wrapped so the deck loops:
  // with n cards it is in -floor(n/2)..ceil(n/2)-1.
  function offsetFor(i, focus, n) {
    var half = Math.floor(n / 2);
    return ((((i - focus + half) % n) + n) % n) - half;
  }

  // How many cards a drag of dx pixels moves: dragging left (negative dx)
  // brings the next card in. A drag under the threshold moves nothing.
  function stepsForDrag(dx, stepPx) {
    if (!stepPx || Math.abs(dx) < DRAG_THRESHOLD_PX) return 0;
    var s = Math.round(-dx / stepPx);
    return s === 0 ? 0 : s;
  }

  function shouldAutoplay(state) {
    return !!(state.inView && !state.tabHidden && !state.hovered && !state.pressed && !state.held && !state.stopped);
  }

  if (typeof globalThis !== "undefined") {
    globalThis.BlowhornPlatformDeck = {
      offsetFor: offsetFor,
      stepsForDrag: stepsForDrag,
      shouldAutoplay: shouldAutoplay,
      AUTOPLAY_MS: AUTOPLAY_MS,
    };
  }

  if (typeof document === "undefined") return;
  var deck = document.querySelector("[data-plat-deck]");
  if (!deck) return;
  var motionQuery = null;
  try { motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)"); } catch (e) {}

  var stage = deck.querySelector("[data-plat-deck-stage]");
  var cards = Array.prototype.slice.call(deck.querySelectorAll("[data-plat-deck-card]"));
  var status = deck.querySelector("[data-plat-deck-status]");
  var pauseBtn = deck.querySelector("[data-plat-deck-pause]");
  var n = cards.length;
  if (!stage || n < 2) return;

  var focus = 0;
  var timer = 0;
  // True while the coverflow is live; false under reduced motion, when the
  // CSS shows the static grid.
  var active = false;
  var state = { inView: false, tabHidden: !!document.hidden, hovered: false, pressed: false, held: false, stopped: false };

  var PAUSE_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
  var PLAY_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><polygon points="6,4 20,12 6,20"/></svg>';

  function render() {
    cards.forEach(function (card, i) {
      var o = offsetFor(i, focus, n);
      card.setAttribute("data-o", String(o));
      var link = card.querySelector("a");
      if (o === 0) {
        card.removeAttribute("aria-hidden");
        if (link) link.removeAttribute("tabindex");
      } else {
        card.setAttribute("aria-hidden", "true");
        if (link) link.setAttribute("tabindex", "-1");
      }
    });
  }

  // Under the static grid every card is readable and reachable again.
  function release() {
    cards.forEach(function (card) {
      card.removeAttribute("aria-hidden");
      var link = card.querySelector("a");
      if (link) link.removeAttribute("tabindex");
    });
  }

  function announce() {
    if (!status) return;
    var label = cards[focus].getAttribute("aria-label") || "";
    status.textContent = label;
  }

  function syncPauseButton() {
    if (!pauseBtn) return;
    var paused = state.held || state.stopped;
    pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
    pauseBtn.setAttribute("aria-label", paused ? "Play motion" : "Pause motion");
    pauseBtn.innerHTML = paused ? PLAY_ICON : PAUSE_ICON;
  }

  function schedule() {
    clearTimeout(timer);
    timer = 0;
    if (!active || !shouldAutoplay(state)) return;
    timer = setTimeout(function () {
      timer = 0;
      if (!shouldAutoplay(state)) return;
      focus = (focus + 1) % n;
      render();
      schedule();
    }, AUTOPLAY_MS);
  }

  // The first interaction stops autoplay for good, so the list stays put
  // while it is read.
  function stop() {
    if (state.stopped) return;
    state.stopped = true;
    syncPauseButton();
    schedule();
  }

  function go(next, opts) {
    // Keyboard focus on a card's link follows the deck: the old card is
    // about to leave the accessibility tree and the tab order, so focus
    // moves to the new front card's link instead of staying hidden.
    var hadFocus = cardWithFocus() !== -1;
    focus = ((next % n) + n) % n;
    render();
    if (opts && opts.announce) announce();
    if ((opts && opts.moveFocus) || hadFocus) {
      var link = cards[focus].querySelector("a");
      if (link) link.focus({ preventScroll: true });
    }
  }

  // Buttons.
  var prev = deck.querySelector("[data-plat-deck-prev]");
  var next = deck.querySelector("[data-plat-deck-next]");
  if (prev) prev.addEventListener("click", function () { if (!active) return; stop(); go(focus - 1, { announce: true }); });
  if (next) next.addEventListener("click", function () { if (!active) return; stop(); go(focus + 1, { announce: true }); });
  if (pauseBtn) pauseBtn.addEventListener("click", function () {
    if (!active) return;
    if (state.held || state.stopped) {
      state.held = false;
      state.stopped = false;
      // An explicit Play wins over the current hover; the next
      // pointerenter pauses again.
      state.hovered = false;
    } else {
      state.held = true;
    }
    syncPauseButton();
    schedule();
  });

  // Keys, anywhere inside the deck.
  deck.addEventListener("keydown", function (e) {
    // Browser shortcuts such as Alt+Left (Back) or Cmd+Left pass through.
    if (!active || e.altKey || e.ctrlKey || e.metaKey) return;
    var target = null;
    if (e.key === "ArrowRight") target = focus + 1;
    else if (e.key === "ArrowLeft") target = focus - 1;
    else if (e.key === "Home") target = 0;
    else if (e.key === "End") target = n - 1;
    if (target === null) return;
    e.preventDefault();
    stop();
    var inCard = e.target && e.target.closest && e.target.closest("[data-plat-deck-card]");
    go(target, { announce: true, moveFocus: !!inCard });
  });
  // Tabbing into the deck is an interaction too, except onto Pause motion:
  // its own click decides, so focus landing there first must not turn a
  // press of Pause into Play.
  deck.addEventListener("focusin", function (e) {
    if (!active || (pauseBtn && e.target === pauseBtn)) return;
    stop();
  });

  // Drag, and a click on a side card.
  var drag = null;
  var suppressClick = false;
  // One step is the distance from the front card to its right-hand
  // neighbor, measured, since the CSS sets the step per screen width.
  function stepPx() {
    var front = cards[focus].getBoundingClientRect();
    var side = cards[(focus + 1) % n].getBoundingClientRect();
    var d = (side.left + side.width / 2) - (front.left + front.width / 2);
    return d > 0 ? d : front.width * STEP_RATIO;
  }
  stage.addEventListener("pointerdown", function (e) {
    if (!active) return;
    if (e.button !== undefined && e.button !== 0) return;
    // A new gesture starts clean: a click held back for an earlier drag
    // never eats this one.
    suppressClick = false;
    // A press only holds autoplay: it may turn out to be a page scroll,
    // which the browser takes over with pointercancel. A finished tap or a
    // horizontal drag stops it.
    state.pressed = true;
    schedule();
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY || 0, dx: 0, moving: false, step: stepPx() };
  });
  stage.addEventListener("pointermove", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    drag.dx = e.clientX - drag.x;
    var dy = (e.clientY || 0) - drag.y;
    if (!drag.moving && Math.abs(drag.dx) >= DRAG_THRESHOLD_PX && Math.abs(drag.dx) > Math.abs(dy)) {
      drag.moving = true;
      stop();
      deck.classList.add("is-dragging");
      try { stage.setPointerCapture(drag.id); } catch (err) {}
    }
    if (drag.moving) stage.style.setProperty("--deck-drag", drag.dx + "px");
  });
  function clearDrag() {
    drag = null;
    deck.classList.remove("is-dragging");
    stage.style.removeProperty("--deck-drag");
  }
  stage.addEventListener("pointerup", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var d = drag;
    clearDrag();
    state.pressed = false;
    stop();
    if (d.moving) {
      // The browser follows a drag's pointerup with a click; hold it back.
      suppressClick = true;
      var s = stepsForDrag(d.dx, d.step);
      if (s) go(focus + s, { announce: true });
    }
  });
  // A cancelled gesture, such as a page scroll, brings no click, so nothing
  // is held back for it, and autoplay resumes unless the reader stopped it.
  stage.addEventListener("pointercancel", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    clearDrag();
    state.pressed = false;
    schedule();
  });
  // A press released outside the deck, with no drag to capture it, ends
  // there: let autoplay go again.
  document.addEventListener("pointerup", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    clearDrag();
    state.pressed = false;
    schedule();
  });
  stage.addEventListener("click", function (e) {
    if (!active) return;
    if (suppressClick) {
      suppressClick = false;
      e.preventDefault();
      e.stopPropagation();
      return;
    }
    var card = e.target && e.target.closest && e.target.closest("[data-plat-deck-card]");
    if (!card) return;
    var i = cards.indexOf(card);
    if (i === -1 || i === focus) return;
    // A side card's link is not live: the click brings the card to focus.
    e.preventDefault();
    stop();
    go(i, { announce: true });
  }, true);

  // Hover pauses autoplay; leaving resumes it unless the reader interacted.
  deck.addEventListener("pointerenter", function (e) {
    if (e.pointerType === "mouse") { state.hovered = true; schedule(); }
  });
  deck.addEventListener("pointerleave", function () { state.hovered = false; schedule(); });

  document.addEventListener("visibilitychange", function () {
    state.tabHidden = !!document.hidden;
    schedule();
  });

  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        state.inView = entry.isIntersecting && entry.intersectionRatio >= 0.5;
      });
      schedule();
    }, { threshold: [0, 0.5] }).observe(deck);
  }

  // Index of the card that holds keyboard focus, or -1.
  function cardWithFocus() {
    var el = document.activeElement;
    if (!el || !deck.contains(el) || !el.closest) return -1;
    return cards.indexOf(el.closest("[data-plat-deck-card]"));
  }

  // The server leaves every card readable and reachable, for the static
  // grid. With motion, the coverflow goes live: the side cards leave the
  // accessibility tree and the tab order, and autoplay may run. Under
  // reduced motion, autoplay stops and every card is released again.
  function setMotion(reduced) {
    active = !reduced;
    if (active) {
      // Keyboard focus may already sit on a card's link, reached while the
      // static grid showed. Bring that card to the front so focus stays
      // visible and reachable, and keep autoplay stopped, as for any other
      // interaction.
      var held = cardWithFocus();
      if (held !== -1) {
        focus = held;
        state.stopped = true;
      }
      render();
    } else {
      if (drag) clearDrag();
      state.pressed = false;
      suppressClick = false;
      release();
    }
    syncPauseButton();
    schedule();
  }
  setMotion(!!(motionQuery && motionQuery.matches));
  if (motionQuery) {
    var onMotionChange = function (e) { setMotion(!!e.matches); };
    if (motionQuery.addEventListener) motionQuery.addEventListener("change", onMotionChange);
    else if (motionQuery.addListener) motionQuery.addListener(onMotionChange);
  }
})();
