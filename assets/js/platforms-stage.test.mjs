import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

// platforms-stage.js is a classic script, so it runs in a fake page: the
// stage figure with one card and one logo tab per supported platform, the
// Pause motion button, and the strip rows the server renders
// (platforms-stage.html, plat-highlight.html).
const source = readFileSync(new URL("./platforms-stage.js", import.meta.url), "utf8");

const ORDER = ["linkedin", "x", "reddit", "hacker-news"];

function el(extra = {}) {
  const attrs = {};
  const listeners = {};
  return {
    hidden: false,
    tabIndex: 0,
    innerHTML: "",
    listeners,
    focused: false,
    setAttribute(name, value) { attrs[name] = String(value); },
    removeAttribute(name) { delete attrs[name]; },
    getAttribute(name) { return attrs[name] === undefined ? null : attrs[name]; },
    addEventListener(type, fn) { (listeners[type] = listeners[type] || []).push(fn); },
    fire(type, event = {}) { for (const fn of listeners[type] || []) fn({ preventDefault() {}, ...event }); },
    focus() { this.focused = true; },
    ...extra,
  };
}

function loadPage({ reduce = false, io = true, seconds = "2.5" } = {}) {
  const tabs = ORDER.map((id) => el({ id: `plat-stage-tab-${id}`, key: id }));
  const cards = ORDER.map((id, i) => el({ key: id, hidden: i !== 0 }));
  const rows = ORDER.map((id) => el({ key: id }));
  const rail = el({ hidden: true });
  const btn = el({ hidden: true });
  const stage = el();
  let observerCallback = null;
  let observed = null;
  const fig = el({
    querySelector(sel) {
      if (sel === "[data-plat-rail]") return rail;
      if (sel === "[data-plat-stage-pause]") return btn;
      if (sel === ".plat-stage") return stage;
      return null;
    },
    querySelectorAll(sel) {
      if (sel === "[data-plat-tab]") return tabs;
      if (sel === "[data-plat-card]") return cards;
      if (sel === "[data-plat-index]") return rows;
      return [];
    },
  });
  fig.setAttribute("data-plat-seconds", seconds);
  const timers = new Map();
  let nextId = 1;
  const context = {
    document: { querySelector(sel) { return sel === "[data-plat-stage]" ? fig : null; } },
    matchMedia() { return { matches: reduce }; },
    setInterval(fn, ms) { const id = nextId++; timers.set(id, { fn, ms }); return id; },
    clearInterval(id) { timers.delete(id); },
  };
  if (io) {
    context.IntersectionObserver = function (cb) {
      observerCallback = cb;
      this.observe = function (target) { observed = target; };
    };
  }
  context.window = context;
  vm.runInNewContext(source, context);
  return {
    tabs, cards, rows, rail, btn, stage, timers, context,
    get observed() { return observed; },
    view(visible) {
      observerCallback([{ target: stage, isIntersecting: visible, intersectionRatio: visible ? 0.6 : 0 }]);
    },
    tick() { for (const t of [...timers.values()]) t.fn(); },
  };
}

function shown(page) {
  const visible = page.cards.map((c, i) => (c.hidden ? -1 : i)).filter((i) => i !== -1);
  assert.equal(visible.length, 1, "exactly one card shows");
  const selected = page.tabs.filter((t) => t.getAttribute("aria-selected") === "true");
  assert.equal(selected.length, 1, "exactly one tab is selected");
  assert.equal(page.tabs.indexOf(selected[0]), visible[0], "the selected tab is the card on show");
  const current = page.rows.filter((r) => r.getAttribute("aria-current") === "true");
  assert.equal(current.length, 1, "exactly one strip row is current");
  assert.equal(page.rows.indexOf(current[0]), visible[0], "the current strip row is the card on show");
  return ORDER[visible[0]];
}

test("the logo row becomes tabs over the cards and the first platform shows", () => {
  const page = loadPage();
  assert.equal(page.rail.hidden, false);
  assert.equal(page.rail.getAttribute("role"), "tablist");
  assert.equal(page.rail.getAttribute("aria-label"), "Platforms");
  for (const t of page.tabs) assert.equal(t.getAttribute("role"), "tab");
  page.cards.forEach((c, i) => {
    assert.equal(c.getAttribute("role"), "tabpanel");
    assert.equal(c.getAttribute("aria-labelledby"), page.tabs[i].id);
  });
  assert.equal(shown(page), "linkedin");
  assert.deepEqual(page.tabs.map((t) => t.tabIndex), [0, -1, -1, -1]);
});

test("it advances only while in view, wraps, and restarts from the first platform", () => {
  const page = loadPage();
  assert.equal(page.observed, page.stage);
  assert.equal(page.timers.size, 0, "nothing runs before the stage is in view");
  page.view(true);
  assert.equal(page.timers.size, 1);
  assert.equal([...page.timers.values()][0].ms, 2500);
  page.tick();
  assert.equal(shown(page), "x");
  page.tick(); page.tick(); page.tick();
  assert.equal(shown(page), "linkedin", "it wraps after the last platform");
  page.tick();
  assert.equal(shown(page), "x");
  page.view(false);
  assert.equal(page.timers.size, 0, "it stops when it leaves the view");
  page.view(true);
  assert.equal(shown(page), "linkedin", "it starts from the first platform again");
});

test("Pause motion holds it and Play motion resumes it", () => {
  const page = loadPage();
  assert.equal(page.btn.hidden, false);
  page.view(true);
  page.btn.fire("click");
  assert.equal(page.btn.getAttribute("aria-pressed"), "true");
  assert.equal(page.btn.getAttribute("aria-label"), "Play motion");
  assert.equal(page.timers.size, 0);
  page.btn.fire("click");
  assert.equal(page.btn.getAttribute("aria-label"), "Pause motion");
  assert.equal(page.timers.size, 1);
});

test("picking a platform shows it and holds the stage there", () => {
  const page = loadPage();
  page.view(true);
  page.tabs[2].fire("click");
  assert.equal(shown(page), "reddit");
  assert.equal(page.timers.size, 0);
  assert.equal(page.btn.getAttribute("aria-label"), "Play motion");
  page.view(false);
  page.view(true);
  assert.equal(shown(page), "reddit", "a held stage does not restart when it returns to view");
});

test("arrow keys, Home and End move between the tabs", () => {
  const page = loadPage();
  page.tabs[0].fire("keydown", { key: "ArrowRight" });
  assert.equal(shown(page), "x");
  assert.equal(page.tabs[1].focused, true);
  page.tabs[1].fire("keydown", { key: "End" });
  assert.equal(shown(page), "hacker-news");
  page.tabs[3].fire("keydown", { key: "ArrowRight" });
  assert.equal(shown(page), "linkedin");
  page.tabs[0].fire("keydown", { key: "ArrowLeft" });
  assert.equal(shown(page), "hacker-news");
  page.tabs[3].fire("keydown", { key: "Home" });
  assert.equal(shown(page), "linkedin");
  page.tabs[0].fire("keydown", { key: "a" });
  assert.equal(shown(page), "linkedin");
});

test("under prefers-reduced-motion nothing advances, but the tabs work", () => {
  const page = loadPage({ reduce: true });
  assert.equal(page.btn.hidden, true);
  assert.equal(page.observed, null);
  assert.equal(page.timers.size, 0);
  page.tabs[1].fire("click");
  assert.equal(shown(page), "x");
  assert.equal(page.timers.size, 0);
});

test("without IntersectionObserver nothing advances, but the tabs work", () => {
  const page = loadPage({ io: false });
  assert.equal(page.btn.hidden, true);
  page.tabs[3].fire("click");
  assert.equal(shown(page), "hacker-news");
  assert.equal(page.timers.size, 0);
});

test("a missing or bad interval falls back to 2.5 seconds", () => {
  const page = loadPage({ seconds: "nope" });
  page.view(true);
  assert.equal([...page.timers.values()][0].ms, 2500);
});
