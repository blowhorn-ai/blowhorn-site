import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

const source = fs.readFileSync(new URL("./action-filter.js", import.meta.url), "utf8");

function makeClassList(initial = []) {
  const set = new Set(initial);
  return {
    add(name) { set.add(name); },
    remove(name) { set.delete(name); },
    toggle(name, force) {
      if (force === undefined) {
        if (set.has(name)) { set.delete(name); return false; }
        set.add(name);
        return true;
      }
      if (force) { set.add(name); return true; }
      set.delete(name);
      return false;
    },
    contains(name) { return set.has(name); },
  };
}

function makeEl(tag, attrs = {}, initialClasses = [], textContent = "") {
  const listeners = {};
  const attrMap = { ...attrs };
  return {
    tagName: tag.toUpperCase(),
    hidden: false,
    id: attrMap.id || "",
    attrs: attrMap,
    textContent,
    classList: makeClassList(initialClasses),
    children: [],
    listeners,
    scrolled: 0,
    focused: 0,
    addEventListener(type, fn) {
      if (!listeners[type]) listeners[type] = [];
      listeners[type].push(fn);
    },
    dispatch(type, ev = {}) {
      (listeners[type] || []).forEach((fn) => fn(ev));
    },
    getAttribute(name) {
      return Object.prototype.hasOwnProperty.call(this.attrs, name) ? this.attrs[name] : null;
    },
    setAttribute(name, val) {
      this.attrs[name] = String(val);
    },
    hasAttribute(name) {
      return Object.prototype.hasOwnProperty.call(this.attrs, name);
    },
    closest() {
      return null;
    },
    scrollIntoView() {
      this.scrolled += 1;
    },
    focus() {
      this.focused += 1;
    },
    contains(other) {
      return this === other || this.children.includes(other);
    },
  };
}

function createEnv(initialHash = "", search = "") {
  const chipAll = makeEl("a", { "data-action-chip": "", href: "#integrations-title" }, ["is-on"], "All");
  const chipPost = makeEl("a", { "data-action-chip": "post", href: "#action-post" }, [], "Publish a post");
  const chipComment = makeEl("a", { "data-action-chip": "comment", href: "#action-comment" }, [], "Comment or reply");
  const chipStar = makeEl("a", { "data-action-chip": "star", href: "#action-star" }, [], "Star a repository");
  const chips = [chipAll, chipPost, chipComment, chipStar];

  const currentEl = makeEl("span", { "data-action-current": "" }, [], "All");
  const toggleBtn = makeEl("button", { "data-action-toggle": "", "aria-expanded": "false", "aria-controls": "action-filter-picks" });
  toggleBtn.children = [currentEl];
  const filterNav = makeEl("nav", { id: "action-filter", "data-action-nav": "" }, ["action-filter"]);
  filterNav.children = [toggleBtn, ...chips];

  const cardAlpha = makeEl("li", { "data-action-card": "", "data-actions": "post comment" });
  const cardBeta = makeEl("li", { "data-action-card": "", "data-actions": "comment" });
  const cardGamma = makeEl("li", { "data-action-card": "", "data-actions": "star" });
  const cards = [cardAlpha, cardBeta, cardGamma];

  const catBrowser = makeEl("section", { "data-action-catalog": "", id: "cat-browser" });
  catBrowser.children = [cardAlpha, cardBeta];
  catBrowser.querySelectorAll = (sel) => {
    if (sel === "[data-action-card]:not([hidden])") {
      return catBrowser.children.filter((c) => !c.hidden);
    }
    return [];
  };

  const catDev = makeEl("section", { "data-action-catalog": "", id: "cat-dev" });
  catDev.children = [cardGamma];
  catDev.querySelectorAll = (sel) => {
    if (sel === "[data-action-card]:not([hidden])") {
      return catDev.children.filter((c) => !c.hidden);
    }
    return [];
  };

  const groupPost = makeEl("section", { "data-action-group": "post" });
  const root = makeEl("div", { "data-action-filter": "" });
  root.children = [filterNav, ...chips, catBrowser, catDev, groupPost];
  root.querySelectorAll = (sel) => {
    if (sel === "[data-action-chip]") return chips;
    if (sel === "[data-action-card]") return cards;
    if (sel === "[data-action-catalog]") return [catBrowser, catDev];
    if (sel === "[data-action-group]") return [groupPost];
    return [];
  };
  root.querySelector = (sel) => {
    if (sel === "[data-action-card]") return cards[0];
    if (sel === "[data-action-nav]") return filterNav;
    if (sel === "[data-action-toggle]") return toggleBtn;
    if (sel === "[data-action-current]") return currentEl;
    return null;
  };
  root.contains = (node) => node === catBrowser || node === catDev || cards.includes(node);

  const catLink = makeEl("a", { href: "#cat-browser" });
  const outsideEl = makeEl("div");
  const windowListeners = {};
  const docListeners = {};
  const replaceCalls = [];
  let cardDealCalls = 0;

  const windowObj = {
    location: { hash: initialHash, pathname: "/integrations/", search },
    history: {
      replaceState(_state, _title, url) {
        replaceCalls.push(url);
        const idx = url.indexOf("#");
        windowObj.location.hash = idx >= 0 ? url.slice(idx) : "";
      },
    },
    blowhornCardDeal() {
      cardDealCalls += 1;
    },
    addEventListener(type, fn) {
      if (!windowListeners[type]) windowListeners[type] = [];
      windowListeners[type].push(fn);
    },
    dispatchHash(nextHash) {
      windowObj.location.hash = nextHash;
      (windowListeners.hashchange || []).forEach((fn) => fn());
    },
  };

  const documentObj = {
    querySelectorAll(sel) {
      if (sel === "[data-action-filter]") return [root];
      if (sel === '[data-plat-panel="category"] a[href^="#cat-"]') return [catLink];
      return [];
    },
    getElementById(id) {
      if (id === "cat-browser") return catBrowser;
      if (id === "cat-dev") return catDev;
      return null;
    },
    addEventListener(type, fn) {
      if (!docListeners[type]) docListeners[type] = [];
      docListeners[type].push(fn);
    },
    dispatch(type, ev = {}) {
      (docListeners[type] || []).forEach((fn) => fn(ev));
    },
  };

  vm.runInNewContext(source, { window: windowObj, document: documentObj, history: windowObj.history });

  return {
    root,
    filterNav,
    toggleBtn,
    currentEl,
    outsideEl,
    documentObj,
    chips: { all: chipAll, post: chipPost, comment: chipComment, star: chipStar },
    cards: { alpha: cardAlpha, beta: cardBeta, gamma: cardGamma },
    sections: { browser: catBrowser, dev: catDev },
    catLink,
    windowObj,
    replaceCalls,
    getCardDealCalls: () => cardDealCalls,
  };
}

test("default unfiltered view shows all cards and marks All active", () => {
  const env = createEnv("");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.chips.post.getAttribute("aria-current"), "false");
  assert.equal(env.sections.browser.hidden, false);
  assert.equal(env.sections.dev.hidden, false);
});

test("direct navigation to #action-filter keeps all cards visible without rewriting URL", () => {
  const env = createEnv("#action-filter");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.windowObj.location.hash, "#action-filter");
  assert.equal(env.replaceCalls.length, 0);
});

test("hashchange to #action-filter resolves to All consistently with reload", () => {
  const env = createEnv("");
  env.windowObj.dispatchHash("#action-filter");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.sections.browser.hidden, false);
  assert.equal(env.sections.dev.hidden, false);
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");

  // Select a valid action, then navigate to #action-filter: resets to All cleanly
  env.chips.post.dispatch("click", { preventDefault() {} });
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, true);
  assert.equal(env.sections.dev.hidden, true);
  assert.equal(env.chips.post.getAttribute("aria-current"), "true");

  env.windowObj.dispatchHash("#action-filter");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.chips.post.getAttribute("aria-current"), "false");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.sections.browser.hidden, false);
  assert.equal(env.sections.dev.hidden, false);

  // Reloading #action-filter produces the same All state
  const reloaded = createEnv("#action-filter");
  assert.equal(reloaded.chips.all.getAttribute("aria-current"), "true");
  assert.equal(reloaded.cards.alpha.hidden, false);
  assert.equal(reloaded.cards.beta.hidden, false);
  assert.equal(reloaded.cards.gamma.hidden, false);
  assert.equal(reloaded.sections.browser.hidden, false);
  assert.equal(reloaded.sections.dev.hidden, false);
});

test("direct navigation to valid #action-post filters cards and hides empty sections", () => {
  const env = createEnv("#action-post");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, true);
  assert.equal(env.cards.gamma.hidden, true);
  assert.equal(env.sections.browser.hidden, false);
  assert.equal(env.sections.dev.hidden, true);
  assert.equal(env.chips.post.getAttribute("aria-current"), "true");
  assert.equal(env.chips.all.getAttribute("aria-current"), "false");
});

test("legacy #action-reply resolves to comment", () => {
  const env = createEnv("#action-reply");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, false);
  assert.equal(env.cards.gamma.hidden, true);
  assert.equal(env.chips.comment.getAttribute("aria-current"), "true");
  assert.equal(env.chips.all.getAttribute("aria-current"), "false");
});

test("unknown or malformed #action-* fragments fall back to showing all cards", () => {
  for (const badHash of ["#action-nonexistent", "#action-"]) {
    const env = createEnv(badHash);
    assert.equal(env.cards.alpha.hidden, false);
    assert.equal(env.cards.beta.hidden, false);
    assert.equal(env.cards.gamma.hidden, false);
    assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  }

  const env2 = createEnv("#action-post");
  env2.windowObj.dispatchHash("#action-nonexistent");
  assert.equal(env2.cards.alpha.hidden, false);
  assert.equal(env2.cards.beta.hidden, false);
  assert.equal(env2.cards.gamma.hidden, false);
  assert.equal(env2.chips.all.getAttribute("aria-current"), "true");
});

test("switching chips, category links, and back/forward hashchanges stay synchronized", () => {
  const env = createEnv("", "?view=grid");
  env.chips.star.dispatch("click", { preventDefault() {} });
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.cards.alpha.hidden, true);
  assert.equal(env.chips.star.getAttribute("aria-current"), "true");
  assert.deepEqual(env.replaceCalls, ["#action-star"]);

  env.chips.all.dispatch("click", { preventDefault() {} });
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.deepEqual(env.replaceCalls, ["#action-star", "/integrations/?view=grid"]);

  env.chips.star.dispatch("click", { preventDefault() {} });
  env.catLink.dispatch("click", {});
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");

  const callsBeforeHashChanges = env.replaceCalls.length;
  env.windowObj.dispatchHash("#action-comment");
  assert.equal(env.chips.comment.getAttribute("aria-current"), "true");
  assert.equal(env.cards.gamma.hidden, true);

  env.windowObj.dispatchHash("#integrations-title");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);

  env.windowObj.dispatchHash("#cat-dev");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.sections.dev.scrolled, 1);
  assert.equal(env.replaceCalls.length, callsBeforeHashChanges);
  assert.ok(env.getCardDealCalls() >= 4);
});

test("navigation from action to #action-filter to category and back/forward stays consistent", () => {
  const env = createEnv("#action-post");
  assert.equal(env.chips.post.getAttribute("aria-current"), "true");
  assert.equal(env.cards.gamma.hidden, true);
  assert.equal(env.sections.dev.hidden, true);

  // Navigate to #action-filter
  env.windowObj.dispatchHash("#action-filter");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.sections.dev.hidden, false);

  // Navigate to #cat-dev
  env.windowObj.dispatchHash("#cat-dev");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.sections.dev.scrolled, 1);

  // Back to #action-filter
  env.windowObj.dispatchHash("#action-filter");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.gamma.hidden, false);

  // Back to #action-post
  env.windowObj.dispatchHash("#action-post");
  assert.equal(env.chips.post.getAttribute("aria-current"), "true");
  assert.equal(env.cards.alpha.hidden, false);
  assert.equal(env.cards.beta.hidden, true);
  assert.equal(env.cards.gamma.hidden, true);
  assert.equal(env.sections.dev.hidden, true);

  // Forward to #action-filter, then #cat-dev
  env.windowObj.dispatchHash("#action-filter");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.cards.gamma.hidden, false);
  assert.equal(env.sections.dev.hidden, false);

  env.windowObj.dispatchHash("#cat-dev");
  assert.equal(env.chips.all.getAttribute("aria-current"), "true");
  assert.equal(env.sections.dev.scrolled, 2);
});

test("compact filter toggle updates aria-expanded, syncs label, and collapses on chip selection", () => {
  const env = createEnv("#action-post");
  assert.equal(env.currentEl.textContent, "Publish a post");
  assert.equal(env.toggleBtn.classList.contains("has-active"), true);
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);

  // Open filter panel via toggle
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  assert.equal(env.filterNav.classList.contains("is-open"), true);

  // Selecting a chip via pointer closes panel without forcing focus jump
  env.chips.star.dispatch("click", { detail: 1, preventDefault() {} });
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);
  assert.equal(env.currentEl.textContent, "Star a repository");
  assert.equal(env.toggleBtn.classList.contains("has-active"), true);
  assert.equal(env.toggleBtn.focused, 0);

  // Reopen and select All via keyboard (detail === 0): collapses and returns focus to toggle
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  env.chips.all.dispatch("click", { detail: 0, preventDefault() {} });
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);
  assert.equal(env.currentEl.textContent, "All");
  assert.equal(env.toggleBtn.classList.contains("has-active"), false);
  assert.equal(env.toggleBtn.focused, 1);
});

test("Escape and outside clicks close the open filter panel", () => {
  const env = createEnv("");
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");

  // Escape closes and returns focus to toggle
  let prevented = false;
  env.filterNav.dispatch("keydown", { key: "Escape", preventDefault() { prevented = true; } });
  assert.equal(prevented, true);
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);
  assert.equal(env.toggleBtn.focused, 1);

  // Reopen; clicking inside nav keeps it open, clicking outside closes it
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  env.documentObj.dispatch("click", { target: env.chips.post });
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  env.documentObj.dispatch("click", { target: env.outsideEl });
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);

  // Reopen; hashchange closes it and syncs label
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  env.windowObj.dispatchHash("#action-comment");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.currentEl.textContent, "Comment or reply");
  assert.equal(env.toggleBtn.classList.contains("has-active"), true);
});

test("loading action-filter.js twice on the same root does not double-bind the toggle", () => {
  const env = createEnv("");
  // Simulate a second bundle executing action-filter.js against the same DOM
  vm.runInNewContext(source, {
    window: env.windowObj,
    document: env.documentObj,
    history: env.windowObj.history,
  });

  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "true");
  assert.equal(env.filterNav.classList.contains("is-open"), true);

  env.toggleBtn.dispatch("click");
  assert.equal(env.toggleBtn.getAttribute("aria-expanded"), "false");
  assert.equal(env.filterNav.classList.contains("is-open"), false);
});
