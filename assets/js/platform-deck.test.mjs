import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

// platform-deck.js is a classic script, so it runs in a fake page: the deck
// with eight server-rendered cards (home/platform-deck.html), its stage,
// buttons and status line.
const source = readFileSync(new URL("./platform-deck.js", import.meta.url), "utf8");
const ORDER = ["linkedin", "x", "reddit", "hacker-news", "slack", "bluesky", "github", "youtube"];

function el(attrs = {}) {
  const listeners = {};
  const a = { ...attrs };
  const e = {
    listeners,
    style: { props: {}, setProperty(k, v) { this.props[k] = v; }, removeProperty(k) { delete this.props[k]; } },
    classList: { set: new Set(), add(c) { this.set.add(c); }, remove(c) { this.set.delete(c); }, contains(c) { return this.set.has(c); } },
    children: [],
    innerHTML: "",
    textContent: "",
    addEventListener(type, fn) { (listeners[type] = listeners[type] || []).push(fn); },
    setAttribute(k, v) { a[k] = String(v); },
    removeAttribute(k) { delete a[k]; },
    getAttribute(k) { return a[k] === undefined ? null : a[k]; },
    hasAttribute(k) { return a[k] !== undefined; },
    getBoundingClientRect() { return { width: 320 }; },
    setPointerCapture() {},
    focus() { e.focused = true; },
    closest() { return null; },
    querySelector() { return null; },
    querySelectorAll() { return []; },
    fire(type, ev = {}) {
      (listeners[type] || []).forEach((fn) => fn({ preventDefault() {}, stopPropagation() {}, target: e, ...ev }));
    },
  };
  return e;
}

function loadPage({ reduce = false } = {}) {
  const cards = ORDER.map((key, i) => {
    const card = el({ "data-plat-deck-card": "", "data-plat": key, "aria-label": `${i + 1} of 8: ${key}` });
    const link = el();
    link.closest = (sel) => (sel === "[data-plat-deck-card]" ? card : null);
    card.closest = (sel) => (sel === "[data-plat-deck-card]" ? card : null);
    card.querySelector = (sel) => (sel === "a" ? link : null);
    card.link = link;
    return card;
  });
  const stage = el();
  const prev = el();
  const next = el();
  const pause = el();
  const status = el();
  const deck = el();
  deck.contains = (node) => node === deck || [stage, prev, next, pause, status].includes(node)
    || cards.some((c) => c === node || c.link === node);
  deck.querySelector = (sel) => ({
    "[data-plat-deck-stage]": stage,
    "[data-plat-deck-status]": status,
    "[data-plat-deck-pause]": pause,
    "[data-plat-deck-prev]": prev,
    "[data-plat-deck-next]": next,
  })[sel] || null;
  deck.querySelectorAll = (sel) => (sel === "[data-plat-deck-card]" ? cards : []);

  const timers = [];
  let observer = null;
  // The prefers-reduced-motion query, which can change while the page is open.
  const motionQuery = {
    matches: reduce,
    listeners: [],
    addEventListener(type, fn) { if (type === "change") this.listeners.push(fn); },
  };
  const docListeners = {};
  const context = {
    document: {
      hidden: false,
      activeElement: null,
      querySelector: (sel) => (sel === "[data-plat-deck]" ? deck : null),
      addEventListener(type, fn) { (docListeners[type] = docListeners[type] || []).push(fn); },
    },
    window: {
      matchMedia: () => motionQuery,
      IntersectionObserver: true,
    },
    IntersectionObserver: class {
      constructor(cb) { this.cb = cb; observer = this; }
      observe() {}
    },
    setTimeout(fn) { timers.push(fn); return timers.length; },
    clearTimeout(id) { if (id) timers[id - 1] = null; },
  };
  context.globalThis = context;
  vm.createContext(context);
  vm.runInContext(source, context);

  return {
    api: context.BlowhornPlatformDeck,
    setActiveElement(node) { context.document.activeElement = node; },
    fireDocument(type, ev = {}) { (docListeners[type] || []).forEach((fn) => fn(ev)); },
    cards, deck, stage, prev, next, pause, status,
    offsets: () => cards.map((c) => Number(c.getAttribute("data-o"))),
    focused: () => cards.findIndex((c) => c.getAttribute("data-o") === "0"),
    pendingTimers: () => timers.filter(Boolean).length,
    runTimers() { const due = timers.splice(0).filter(Boolean); due.forEach((fn) => fn()); },
    scrollIntoView() { observer.cb([{ isIntersecting: true, intersectionRatio: 0.6 }]); },
    setReducedMotion(on) {
      motionQuery.matches = on;
      motionQuery.listeners.forEach((fn) => fn({ matches: on }));
    },
  };
}

test("offsetFor wraps every card into the loop around the focused one", () => {
  const { api } = loadPage({ reduce: true });
  assert.deepEqual(ORDER.map((_, i) => api.offsetFor(i, 0, 8)), [0, 1, 2, 3, -4, -3, -2, -1]);
  assert.deepEqual(ORDER.map((_, i) => api.offsetFor(i, 7, 8)), [1, 2, 3, -4, -3, -2, -1, 0]);
  assert.deepEqual([0, 1, 2].map((i) => api.offsetFor(i, 1, 3)), [-1, 0, 1]);
});

test("stepsForDrag ignores a tap and moves one card per step dragged", () => {
  const { api } = loadPage({ reduce: true });
  assert.equal(api.stepsForDrag(3, 200), 0);
  assert.equal(api.stepsForDrag(-90, 200), 0);
  assert.equal(api.stepsForDrag(-120, 200), 1);
  assert.equal(api.stepsForDrag(250, 200), -1);
  assert.equal(api.stepsForDrag(-420, 200), 2);
});

test("shouldAutoplay needs the deck in view, the tab visible, no hover, no press, no hold and no interaction", () => {
  const { api } = loadPage({ reduce: true });
  const base = { inView: true, tabHidden: false, hovered: false, pressed: false, held: false, stopped: false };
  assert.equal(api.shouldAutoplay(base), true);
  for (const k of ["tabHidden", "hovered", "pressed", "held", "stopped"]) {
    assert.equal(api.shouldAutoplay({ ...base, [k]: true }), false, k);
  }
  assert.equal(api.shouldAutoplay({ ...base, inView: false }), false);
});

test("under reduced motion the script leaves every card readable and reachable", () => {
  const page = loadPage({ reduce: true });
  assert.equal(page.cards[0].getAttribute("data-o"), null);
  for (const card of page.cards) {
    assert.equal(card.getAttribute("aria-hidden"), null);
    assert.equal(card.link.getAttribute("tabindex"), null);
  }
  assert.equal(page.pendingTimers(), 0);
});

test("the initial render hides the side cards from assistive tech and the tab order", () => {
  const page = loadPage();
  assert.deepEqual(page.offsets(), [0, 1, 2, 3, -4, -3, -2, -1]);
  assert.equal(page.cards[0].getAttribute("aria-hidden"), null);
  assert.equal(page.cards[0].link.getAttribute("tabindex"), null);
  for (const card of page.cards.slice(1)) {
    assert.equal(card.getAttribute("aria-hidden"), "true");
    assert.equal(card.link.getAttribute("tabindex"), "-1");
  }
});

test("autoplay waits for the deck to be in view, then advances one card at a time", () => {
  const page = loadPage();
  assert.equal(page.pendingTimers(), 0);
  page.scrollIntoView();
  assert.equal(page.pendingTimers(), 1);
  page.runTimers();
  assert.equal(page.focused(), 1);
  assert.equal(page.cards[1].getAttribute("aria-hidden"), null);
  assert.equal(page.cards[0].getAttribute("aria-hidden"), "true");
  assert.equal(page.cards[0].link.getAttribute("tabindex"), "-1");
});

test("the first interaction stops autoplay for good, until Play motion", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.next.fire("click");
  assert.equal(page.focused(), 1);
  assert.equal(page.pendingTimers(), 0);
  assert.equal(page.pause.getAttribute("aria-pressed"), "true");
  assert.equal(page.pause.getAttribute("aria-label"), "Play motion");
  assert.equal(page.status.textContent, "2 of 8: x");
  page.pause.fire("click");
  assert.equal(page.pause.getAttribute("aria-pressed"), "false");
  assert.equal(page.pendingTimers(), 1);
});

test("Play motion starts autoplay with the pointer still over the deck; the next hover pauses it", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.deck.fire("pointerenter", { pointerType: "mouse" });
  page.next.fire("click");
  page.pause.fire("click");
  assert.equal(page.pendingTimers(), 1);
  page.runTimers();
  assert.equal(page.focused(), 2);
  page.deck.fire("pointerleave");
  page.deck.fire("pointerenter", { pointerType: "mouse" });
  assert.equal(page.pendingTimers(), 0);
});

test("keyboard focus on a card or a control stops autoplay until Play motion", () => {
  for (const pick of [(page) => page.cards[0].link, (page) => page.prev, (page) => page.next]) {
    const page = loadPage();
    page.scrollIntoView();
    page.deck.fire("focusin", { target: pick(page) });
    page.deck.fire("focusout");
    assert.equal(page.pendingTimers(), 0);
    assert.equal(page.pause.getAttribute("aria-label"), "Play motion");
    page.pause.fire("click");
    assert.equal(page.pendingTimers(), 1);
  }
});

test("arrow keys browse and wrap; a key from inside a card moves focus to the new card", () => {
  const page = loadPage();
  page.deck.fire("keydown", { key: "ArrowLeft", target: page.cards[0].link });
  assert.equal(page.focused(), 7);
  assert.equal(page.cards[7].link.focused, true);
  page.deck.fire("keydown", { key: "ArrowRight" });
  assert.equal(page.focused(), 0);
  page.deck.fire("keydown", { key: "End" });
  assert.equal(page.focused(), 7);
  page.deck.fire("keydown", { key: "Home" });
  assert.equal(page.focused(), 0);
});

test("a click on a side card brings it to focus; a drag moves by whole cards", () => {
  const page = loadPage();
  page.stage.fire("click", { target: page.cards[2] });
  assert.equal(page.focused(), 2);
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 400, button: 0 });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 200 });
  assert.equal(page.stage.style.props["--deck-drag"], "-200px");
  page.stage.fire("pointerup", { pointerId: 1 });
  assert.equal(page.focused(), 3);
  assert.equal(page.stage.style.props["--deck-drag"], undefined);
});

test("Pause motion pressed from outside the deck stays paused when the pointer leaves", () => {
  const page = loadPage();
  page.scrollIntoView();
  assert.equal(page.pendingTimers(), 1);
  // A mouse press on the button: the pointer enters the deck, the button
  // takes focus, then the click lands.
  page.deck.fire("pointerenter", { pointerType: "mouse" });
  page.deck.fire("focusin", { target: page.pause });
  page.pause.fire("click");
  page.deck.fire("pointerleave");
  assert.equal(page.pause.getAttribute("aria-pressed"), "true");
  assert.equal(page.pause.getAttribute("aria-label"), "Play motion");
  assert.equal(page.pendingTimers(), 0);
  // A second press plays again.
  page.deck.fire("focusin", { target: page.pause });
  page.pause.fire("click");
  assert.equal(page.pause.getAttribute("aria-pressed"), "false");
  assert.equal(page.pendingTimers(), 1);
});

test("a cancelled drag does not eat the next tap on a side card", () => {
  const page = loadPage();
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 400, button: 0 });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 300 });
  page.stage.fire("pointercancel", { pointerId: 1 });
  assert.equal(page.focused(), 0);
  assert.equal(page.stage.style.props["--deck-drag"], undefined);
  page.stage.fire("pointerdown", { pointerId: 2, clientX: 600, button: 0 });
  page.stage.fire("pointerup", { pointerId: 2 });
  page.stage.fire("click", { target: page.cards[1] });
  assert.equal(page.focused(), 1);
});

test("a finished drag still holds back only its own click", () => {
  const page = loadPage();
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 400, button: 0 });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 180 });
  page.stage.fire("pointerup", { pointerId: 1 });
  assert.equal(page.focused(), 1);
  page.stage.fire("click", { target: page.cards[3] });
  assert.equal(page.focused(), 1);
  page.stage.fire("pointerdown", { pointerId: 2, clientX: 600, button: 0 });
  page.stage.fire("pointerup", { pointerId: 2 });
  page.stage.fire("click", { target: page.cards[3] });
  assert.equal(page.focused(), 3);
});

test("turning reduced motion on live releases every card and stops autoplay; turning it off brings the focused card to the front", () => {
  const page = loadPage();
  page.scrollIntoView();
  assert.equal(page.pendingTimers(), 1);
  assert.equal(page.cards[1].getAttribute("aria-hidden"), "true");

  page.setReducedMotion(true);
  assert.equal(page.pendingTimers(), 0);
  for (const card of page.cards) {
    assert.equal(card.getAttribute("aria-hidden"), null);
    assert.equal(card.link.getAttribute("tabindex"), null);
  }
  // Input no longer drives the deck: keys pass through and a click on any
  // card's link is left alone.
  let prevented = false;
  page.deck.fire("keydown", { key: "ArrowRight", preventDefault() { prevented = true; } });
  assert.equal(prevented, false);
  assert.equal(page.focused(), 0);
  page.stage.fire("click", { target: page.cards[2], preventDefault() { prevented = true; } });
  assert.equal(prevented, false);
  assert.equal(page.cards[2].getAttribute("aria-hidden"), null);

  // Tab to the third card's link in the static grid, then turn reduced
  // motion off: that card comes to the front, its link stays reachable, and
  // autoplay stays stopped while focus is there.
  page.setActiveElement(page.cards[2].link);
  page.deck.fire("focusin", { target: page.cards[2].link });
  page.setReducedMotion(false);
  assert.equal(page.focused(), 2);
  assert.equal(page.cards[2].getAttribute("aria-hidden"), null);
  assert.equal(page.cards[2].link.getAttribute("tabindex"), null);
  page.cards.forEach((card, i) => {
    if (i === 2) return;
    assert.equal(card.getAttribute("aria-hidden"), "true");
    assert.equal(card.link.getAttribute("tabindex"), "-1");
  });
  assert.equal(page.pendingTimers(), 0);
  assert.equal(page.pause.getAttribute("aria-pressed"), "true");
  assert.equal(page.pause.getAttribute("aria-label"), "Play motion");

  // Play resumes autoplay from that card.
  page.pause.fire("click");
  assert.equal(page.pendingTimers(), 1);
  page.runTimers();
  assert.equal(page.focused(), 3);
});

test("turning reduced motion off with focus outside the deck restores the coverflow and autoplay", () => {
  const page = loadPage({ reduce: true });
  page.scrollIntoView();
  page.setActiveElement(el());
  page.setReducedMotion(false);
  assert.equal(page.focused(), 0);
  assert.equal(page.pendingTimers(), 1);
});

test("a page scroll that starts on the deck leaves autoplay running; a tap stops it", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 200, clientY: 400, button: 0 });
  // Held while pressed, in case this is a tap or a drag.
  assert.equal(page.pendingTimers(), 0);
  page.stage.fire("pointermove", { pointerId: 1, clientX: 208, clientY: 340 });
  page.stage.fire("pointercancel", { pointerId: 1 });
  assert.equal(page.pendingTimers(), 1);
  assert.equal(page.pause.getAttribute("aria-pressed"), "false");
  page.stage.fire("pointerdown", { pointerId: 2, clientX: 200, clientY: 400, button: 0 });
  page.stage.fire("pointerup", { pointerId: 2 });
  assert.equal(page.pendingTimers(), 0);
  assert.equal(page.pause.getAttribute("aria-pressed"), "true");
});

test("a horizontal drag stops autoplay as soon as it moves the deck", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 400, clientY: 300, button: 0 });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 380, clientY: 302 });
  assert.equal(page.pause.getAttribute("aria-pressed"), "true");
  page.stage.fire("pointercancel", { pointerId: 1 });
  assert.equal(page.pendingTimers(), 0);
});

test("a press released outside the deck lets autoplay go again", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 200, clientY: 400, button: 0 });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 204, clientY: 200 });
  page.fireDocument("pointerup", { pointerId: 1 });
  assert.equal(page.pendingTimers(), 1);
  assert.equal(page.pause.getAttribute("aria-pressed"), "false");
});

test("browser shortcuts pass through the deck", () => {
  const page = loadPage();
  page.scrollIntoView();
  for (const mod of ["altKey", "ctrlKey", "metaKey"]) {
    let prevented = false;
    page.deck.fire("keydown", { key: "ArrowLeft", [mod]: true, preventDefault() { prevented = true; } });
    assert.equal(prevented, false, mod);
    assert.equal(page.focused(), 0, mod);
  }
  assert.equal(page.pendingTimers(), 1);
  let prevented = false;
  page.deck.fire("keydown", { key: "ArrowLeft", preventDefault() { prevented = true; } });
  assert.equal(prevented, true);
  assert.equal(page.focused(), 7);
});

test("a drag that starts on the front card's link moves keyboard focus to the new front card", () => {
  const page = loadPage();
  page.scrollIntoView();
  // Press LinkedIn's link (which focuses it) and drag two steps left.
  page.setActiveElement(page.cards[0].link);
  page.deck.fire("focusin", { target: page.cards[0].link });
  page.stage.fire("pointerdown", { pointerId: 1, clientX: 600, clientY: 300, button: 0, target: page.cards[0].link });
  page.stage.fire("pointermove", { pointerId: 1, clientX: 180, clientY: 302 });
  page.stage.fire("pointerup", { pointerId: 1 });
  assert.equal(page.focused(), 2);
  assert.equal(page.cards[2].link.focused, true);
  assert.equal(page.cards[2].getAttribute("aria-hidden"), null);
  assert.equal(page.cards[2].link.getAttribute("tabindex"), null);
  assert.equal(page.pendingTimers(), 0);
});

test("browsing with focus outside the cards leaves focus where it is", () => {
  const page = loadPage();
  page.scrollIntoView();
  page.setActiveElement(page.next);
  page.next.fire("click");
  assert.equal(page.focused(), 1);
  assert.equal(page.cards[1].link.focused, undefined);
});
