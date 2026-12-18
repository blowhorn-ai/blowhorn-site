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
  const docListeners = {};
  const context = {
    document: {
      hidden: false,
      querySelector: (sel) => (sel === "[data-plat-deck]" ? deck : null),
      addEventListener(type, fn) { (docListeners[type] = docListeners[type] || []).push(fn); },
    },
    window: {
      matchMedia: () => ({ matches: reduce }),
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
    cards, deck, stage, prev, next, pause, status,
    offsets: () => cards.map((c) => Number(c.getAttribute("data-o"))),
    focused: () => cards.findIndex((c) => c.getAttribute("data-o") === "0"),
    pendingTimers: () => timers.filter(Boolean).length,
    runTimers() { const due = timers.splice(0).filter(Boolean); due.forEach((fn) => fn()); },
    scrollIntoView() { observer.cb([{ isIntersecting: true, intersectionRatio: 0.6 }]); },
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

test("shouldAutoplay needs the deck in view, the tab visible, no hover, no hold and no interaction", () => {
  const { api } = loadPage({ reduce: true });
  const base = { inView: true, tabHidden: false, hovered: false, held: false, stopped: false };
  assert.equal(api.shouldAutoplay(base), true);
  for (const k of ["tabHidden", "hovered", "held", "stopped"]) {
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
