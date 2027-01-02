import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

const tabsSource = fs.readFileSync(new URL("./tabs.js", import.meta.url), "utf8");
const demoSource = fs.readFileSync(new URL("./demo.js", import.meta.url), "utf8");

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

function createFakeDom({ reduceMotion = false, extraSample = false } = {}) {
  const nodesById = new Map();
  const rootTabs = [];
  const sampleButtons = [];
  let customTextEl;
  let customPlatformEl;
  let customSubmitBtn;
  let formStatusEl;
  let formEl;
  let boardEl;
  let emptyEl;
  let runBtn;
  let resetBtn;
  let summaryEl;
  let pickNameEl;
  let pickLineEl;
  let pickBubbleEl;
  let queueBubbleEl;
  let launchBubbleEl;
  let activeElement = null;

  function makeNode(tag, attrs = {}, initialClasses = []) {
    const captureListeners = {};
    const bubbleListeners = {};
    const attrMap = { ...attrs };
    const node = {
      tagName: tag.toUpperCase(),
      type: attrMap.type || "",
      id: attrMap.id || "",
      hidden: false,
      disabled: false,
      value: "",
      _html: "",
      get innerHTML() { return this._html; },
      set innerHTML(v) {
        this._html = String(v);
        if (v === "") this.children = [];
      },
      children: [],
      parentNode: null,
      attrs: attrMap,
      classList: makeClassList(initialClasses),
      focused: false,
      get textContent() {
        if (this._text !== undefined) return this._text;
        return this.children.map((c) => c.textContent).join("");
      },
      set textContent(v) {
        this._text = String(v);
        this.children = [];
      },
      appendChild(child) {
        if (this._text !== undefined) delete this._text;
        child.parentNode = this;
        this.children.push(child);
        return child;
      },
      focus() {
        this.focused = true;
        activeElement = this;
      },
      addEventListener(type, fn, capture = false) {
        const map = capture ? captureListeners : bubbleListeners;
        if (!map[type]) map[type] = [];
        map[type].push(fn);
      },
      getAttribute(name) {
        return Object.prototype.hasOwnProperty.call(this.attrs, name) ? this.attrs[name] : null;
      },
      setAttribute(name, val) {
        this.attrs[name] = String(val);
        if (name === "aria-selected") notifyMutations();
      },
      removeAttribute(name) {
        delete this.attrs[name];
      },
      hasAttribute(name) {
        return Object.prototype.hasOwnProperty.call(this.attrs, name);
      },
      closest(sel) {
        let cur = this;
        while (cur) {
          if (matches(cur, sel)) return cur;
          cur = cur.parentNode;
        }
        return null;
      },
      querySelector(sel) {
        return this.querySelectorAll(sel)[0] || null;
      },
      querySelectorAll(sel) {
        const out = [];
        const walk = (n) => {
          for (const c of n.children || []) {
            if (matches(c, sel)) out.push(c);
            walk(c);
          }
        };
        walk(this);
        return out;
      },
      _dispatch(type, eventInit = {}) {
        const path = [];
        let cur = this;
        while (cur) {
          path.unshift(cur);
          cur = cur.parentNode;
        }
        let defaultPrevented = false;
        let stoppedImmediate = false;
        const ev = {
          type,
          target: this,
          ...eventInit,
          preventDefault() { defaultPrevented = true; },
          stopImmediatePropagation() { stoppedImmediate = true; },
          get defaultPrevented() { return defaultPrevented; },
        };
        for (const n of path) {
          for (const fn of (n._cap(type) || [])) {
            fn(ev);
            if (stoppedImmediate) return ev;
          }
        }
        for (let i = path.length - 1; i >= 0; i--) {
          for (const fn of (path[i]._bub(type) || [])) {
            fn(ev);
            if (stoppedImmediate) return ev;
          }
        }
        return ev;
      },
      _cap(type) { return captureListeners[type]; },
      _bub(type) { return bubbleListeners[type]; },
    };
    if (node.id) nodesById.set(node.id, node);
    return node;
  }

  function matches(node, sel) {
    if (!node || !node.tagName) return false;
    return sel.split(",").some((part) => {
      const s = part.trim();
      if (s === ".tabs-list") return node.classList.contains("tabs-list");
      if (s === ".bubble-text") return node.classList.contains("bubble-text");
      if (s === "[data-tab]") return node.hasAttribute("data-tab");
      if (s === "[data-tab].is-on") return node.hasAttribute("data-tab") && node.classList.contains("is-on");
      if (s === "[data-tab-panel]") return node.hasAttribute("data-tab-panel");
      if (s === "[data-demo-remove]") return node.hasAttribute("data-demo-remove");
      if (s === "[data-demo-form-status]") return node.hasAttribute("data-demo-form-status");
      if (s === "textarea") return node.tagName === "TEXTAREA";
      if (s === "select") return node.tagName === "SELECT";
      if (s === "button") return node.tagName === "BUTTON";
      if (s === "h3") return node.tagName === "H3";
      if (s === "p") return node.tagName === "P";
      const attrEq = s.match(/^\[([a-zA-Z0-9_-]+)="([^"]*)"\]$/);
      if (attrEq) return node.getAttribute(attrEq[1]) === attrEq[2];
      return false;
    });
  }

  // Build tabsRoot with actual tabs.js DOM structure
  const tabsRoot = makeNode("div", { "data-tabs": "", "data-tabs-id": "demo-machine", "data-tabs-group": "demo-machine" });
  const tabsList = makeNode("div", { class: "tabs-list" }, ["tabs-list"]);
  tabsRoot.appendChild(tabsList);

  const formations = [
    { id: "muster", name: "Muster", headline: "Every computer you own is a recruit." },
    { id: "battalion-map", name: "Battalion Map", headline: "Squad on the map." },
    { id: "one-thunder", name: "One Thunder", headline: "Many voices. One thunder." },
    { id: "call-to-arms", name: "Call to Arms", headline: "Four beats." },
  ];
  const tabsById = {};
  for (let i = 0; i < formations.length; i++) {
    const f = formations[i];
    const tab = makeNode("a", {
      id: `demo-machine-tab-${f.id}`,
      href: `#demo-machine-${f.id}`,
      "data-tab": f.id,
    }, i === 0 ? ["tabs-tab", "is-on"] : ["tabs-tab"]);
    tab.textContent = f.name;
    tabsList.appendChild(tab);
    tabsById[f.id] = tab;

    const panel = makeNode("div", {
      id: `demo-machine-${f.id}`,
      "data-tab-panel": f.id,
    }, ["tabs-panel"]);
    const h3 = makeNode("h3");
    h3.textContent = f.name;
    const p = makeNode("p");
    p.textContent = f.headline;
    panel.appendChild(h3);
    panel.appendChild(p);
    tabsRoot.appendChild(panel);
  }
  rootTabs.push(tabsRoot);

  // Sample add buttons
  const s1 = makeNode("button", { type: "button", "data-demo-add": "", "data-demo-platform": "LinkedIn", "data-demo-text": "First post text" });
  s1.textContent = "Add to queue";
  const s2 = makeNode("button", { type: "button", "data-demo-add": "", "data-demo-platform": "X", "data-demo-text": "Second post text" });
  s2.textContent = "Add to queue";
  sampleButtons.push(s1, s2);
  if (extraSample) {
    const s3 = makeNode("button", { type: "button", "data-demo-add": "", "data-demo-platform": "Bluesky", "data-demo-text": "Third post text" });
    s3.textContent = "Add to queue";
    sampleButtons.push(s3);
  }

  // Custom form
  formEl = makeNode("form", { "data-demo-form": "" });
  customTextEl = makeNode("textarea", { id: "demo-custom-text" });
  customPlatformEl = makeNode("select", { id: "demo-custom-platform" });
  customPlatformEl.value = "Bluesky";
  customSubmitBtn = makeNode("button", { type: "submit" });
  formStatusEl = makeNode("p", { "data-demo-form-status": "" });
  formStatusEl.hidden = true;
  formEl.appendChild(customTextEl);
  formEl.appendChild(customPlatformEl);
  formEl.appendChild(customSubmitBtn);
  formEl.appendChild(formStatusEl);
  formEl.reset = () => { customTextEl.value = ""; };

  boardEl = makeNode("ol", { "data-demo-board": "" });
  emptyEl = makeNode("p", { "data-demo-empty": "" });
  runBtn = makeNode("button", { type: "button", "data-demo-run": "" });
  resetBtn = makeNode("button", { type: "button", "data-demo-reset": "" });
  summaryEl = makeNode("p", { "data-demo-summary": "" });
  pickNameEl = makeNode("b", { "data-demo-pick-name": "" });
  pickLineEl = makeNode("span", { "data-demo-pick-line": "" });

  function makeBubble(id) {
    const b = makeNode("div", { id });
    const span = makeNode("span", { class: "bubble-text" }, ["bubble-text"]);
    b.appendChild(span);
    return b;
  }
  pickBubbleEl = makeBubble("demo-major-pick");
  queueBubbleEl = makeBubble("demo-major-queue");
  launchBubbleEl = makeBubble("demo-major-launch");

  // Fake timers
  let nowMs = 0;
  let nextTimerId = 1;
  const scheduled = new Map();

  const windowObj = {
    location: { hash: "" },
    localStorage: {
      _map: new Map(),
      getItem(k) { return this._map.has(k) ? this._map.get(k) : null; },
      setItem(k, v) { this._map.set(k, String(v)); },
    },
    matchMedia(q) {
      return { matches: q.includes("prefers-reduced-motion") ? reduceMotion : false };
    },
    setTimeout(fn, delay = 0) {
      const id = nextTimerId++;
      scheduled.set(id, { id, at: nowMs + Math.max(0, delay), fn });
      return id;
    },
    clearTimeout(id) {
      scheduled.delete(id);
    },
  };

  const documentObj = {
    get activeElement() { return activeElement; },
    createElement(tag) { return makeNode(tag); },
    createTextNode(text) { return { textContent: String(text), children: [] }; },
    getElementById(id) { return nodesById.get(id) || null; },
    querySelector(sel) {
      if (sel === '[data-tabs-id="demo-machine"]') return tabsRoot;
      if (sel === "[data-demo-board]") return boardEl;
      if (sel === "[data-demo-empty]") return emptyEl;
      if (sel === "[data-demo-run]") return runBtn;
      if (sel === "[data-demo-reset]") return resetBtn;
      if (sel === "[data-demo-summary]") return summaryEl;
      if (sel === "[data-demo-form]") return formEl;
      if (sel === "[data-demo-pick-name]") return pickNameEl;
      if (sel === "[data-demo-pick-line]") return pickLineEl;
      return null;
    },
    querySelectorAll(sel) {
      if (sel === "[data-tabs]") return rootTabs;
      if (sel === "[data-demo-add]") return sampleButtons;
      if (sel.startsWith('[data-tabs-group="')) return rootTabs;
      return [];
    },
  };

  const observers = [];
  class FakeMutationObserver {
    constructor(cb) { this.cb = cb; }
    observe() { observers.push(this); }
  }
  function notifyMutations() {
    observers.forEach((o) => o.cb());
  }

  const ctx = {
    window: windowObj,
    document: documentObj,
    MutationObserver: FakeMutationObserver,
    Intl,
    Date,
    Object,
    Array,
    String,
    Math,
  };
  windowObj.MutationObserver = FakeMutationObserver;
  vm.runInNewContext(tabsSource, ctx);
  vm.runInNewContext(demoSource, ctx);

  function advanceBy(ms) {
    const target = nowMs + ms;
    while (true) {
      let next = null;
      for (const t of scheduled.values()) {
        if (t.at <= target && (!next || t.at < next.at || (t.at === next.at && t.id < next.id))) {
          next = t;
        }
      }
      if (!next) break;
      scheduled.delete(next.id);
      nowMs = next.at;
      next.fn();
    }
    nowMs = target;
  }

  function boardItems() {
    return boardEl.children.map((li) => {
      const text = li.textContent;
      const status = li.querySelector('[data-demo-status="0"], [data-demo-status="1"], [data-demo-status="2"]')?.textContent || null;
      const removeBtn = li.querySelector("[data-demo-remove]");
      return { text, status, removeBtn };
    });
  }

  return {
    tabsRoot,
    tabsById,
    sampleButtons,
    formEl,
    formStatusEl,
    customTextEl,
    customPlatformEl,
    customSubmitBtn,
    boardEl,
    emptyEl,
    runBtn,
    resetBtn,
    summaryEl,
    pickNameEl,
    pickBubbleEl,
    queueBubbleEl,
    launchBubbleEl,
    scheduled,
    advanceBy,
    boardItems,
    activeElement: () => activeElement,
  };
}

test("empty queue launch shows guidance without starting simulation", () => {
  const env = createFakeDom();
  env.runBtn._dispatch("click");
  assert.equal(env.runBtn.getAttribute("aria-disabled"), null);
  assert.match(env.summaryEl.textContent, /Add at least one post/);
  assert.equal(env.scheduled.size, 0);
});

test("single and multiple post simulation keeps senders, formation, statuses, and summary consistent", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  assert.equal(env.sampleButtons[0].disabled, true);
  assert.equal(env.emptyEl.hidden, true);
  env.runBtn._dispatch("click");
  assert.equal(env.runBtn.getAttribute("aria-disabled"), "true");

  env.advanceBy(550);
  assert.match(env.boardEl.textContent, /Posted ✓/);
  env.advanceBy(550);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), null);
  assert.match(env.summaryEl.textContent, /^Posted 1 post across 1 platform as Muster\./);

  // Add second post and run under One Thunder
  env.tabsById["one-thunder"]._dispatch("click");
  env.advanceBy(0);
  env.sampleButtons[1]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(2200);
  const rows = env.boardEl.children;
  assert.match(rows[0].textContent, /from You · Posted ✓/);
  assert.match(rows[1].textContent, /from Designer · Posted ✓/);
  assert.match(env.summaryEl.textContent, /^Posted 2 posts across 2 platforms as One Thunder\./);
});

test("mouse and keyboard formation changes are blocked while running and restored after", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.sampleButtons[1]._dispatch("click");

  env.runBtn._dispatch("click");
  assert.equal(env.tabsById.muster.getAttribute("aria-disabled"), "true");
  assert.equal(env.tabsById["one-thunder"].getAttribute("aria-disabled"), "true");

  // Attempt mouse and keyboard formation switches during run
  env.tabsById["one-thunder"]._dispatch("click");
  for (const key of ["ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown", "Home", "End", "Enter", " "]) {
    env.tabsById.muster._dispatch("keydown", { key });
  }
  env.advanceBy(0);
  assert.equal(env.pickNameEl.textContent, "Muster");
  assert.equal(env.tabsById.muster.classList.contains("is-on"), true);
  assert.equal(env.tabsById["one-thunder"].classList.contains("is-on"), false);

  env.advanceBy(2200);
  assert.match(env.summaryEl.textContent, /^Posted 2 posts across 2 platforms as Muster\./);
  assert.equal(env.tabsById.muster.getAttribute("aria-disabled"), null);

  // Keyboard navigation works again after completion
  env.tabsById.muster._dispatch("keydown", { key: "ArrowRight" });
  env.advanceBy(0);
  assert.equal(env.pickNameEl.textContent, "Battalion Map");
});

test("Remove and add controls are disabled during run and restored respecting duplicate prevention", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.customTextEl.value = "Draft text kept";

  env.runBtn._dispatch("click");
  assert.equal(env.sampleButtons[1].disabled, true);
  assert.equal(env.customTextEl.disabled, true);
  assert.equal(env.customPlatformEl.disabled, true);
  assert.equal(env.customSubmitBtn.disabled, true);
  assert.equal(env.boardItems()[0].removeBtn.disabled, true);

  // Attempt Remove, sample add, and custom submit during run
  env.boardItems()[0].removeBtn._dispatch("click");
  env.sampleButtons[1]._dispatch("click");
  env.formEl._dispatch("submit");
  assert.equal(env.customTextEl.value, "Draft text kept");
  assert.equal(env.boardEl.querySelectorAll("[data-demo-remove]").length, 1);

  env.advanceBy(1100);
  assert.equal(env.sampleButtons[0].disabled, true);
  assert.equal(env.sampleButtons[1].disabled, false);
  assert.equal(env.customTextEl.disabled, false);
  assert.equal(env.boardItems()[0].removeBtn.disabled, false);
});

test("invalid empty and whitespace-only custom post submissions preserve completed summary and statuses", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(1100);
  const doneSummary = env.summaryEl.textContent;
  assert.match(doneSummary, /as Muster\./);

  env.customTextEl.value = "";
  env.formEl._dispatch("submit");
  assert.equal(env.summaryEl.textContent, doneSummary);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);
  assert.equal(env.formStatusEl.hidden, false);
  assert.match(env.formStatusEl.textContent, /Write the post first/);

  env.customTextEl.value = "   \n\t  ";
  env.formEl._dispatch("submit");
  assert.equal(env.summaryEl.textContent, doneSummary);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);
  assert.equal(env.formStatusEl.hidden, false);

  // Valid custom post clears form validation and resets completed state cleanly
  env.customTextEl.value = "Valid new post";
  env.formEl._dispatch("submit");
  assert.equal(env.formStatusEl.hidden, true);
  assert.equal(env.formStatusEl.textContent, "");
  assert.equal(env.summaryEl.textContent, "");
  assert.match(env.boardEl.children[0].textContent, /Queued/);
});

test("same-formation click and duplicate post attempt preserve completed results", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(1100);
  assert.match(env.summaryEl.textContent, /as Muster\./);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);

  env.tabsById.muster._dispatch("click");
  env.advanceBy(0);
  assert.match(env.summaryEl.textContent, /as Muster\./);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);

  env.sampleButtons[0]._dispatch("click");
  assert.match(env.summaryEl.textContent, /as Muster\./);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);
});

test("post-completion formation change resets statuses and clears summary", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(1100);

  env.tabsById["one-thunder"]._dispatch("click");
  env.advanceBy(0);
  assert.equal(env.summaryEl.textContent, "");
  assert.match(env.boardEl.children[0].textContent, /from You · Queued/);
});

test("post-completion add and remove reset statuses and clear summary", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(1100);

  env.sampleButtons[1]._dispatch("click");
  assert.equal(env.summaryEl.textContent, "");
  assert.match(env.boardEl.children[0].textContent, /Queued/);
  assert.match(env.boardEl.children[1].textContent, /Queued/);

  env.runBtn._dispatch("click");
  env.advanceBy(2200);
  assert.match(env.summaryEl.textContent, /^Posted 2 posts/);
  env.boardItems()[0].removeBtn._dispatch("click");
  assert.equal(env.summaryEl.textContent, "");
  assert.match(env.boardEl.children[0].textContent, /Queued/);
  assert.equal(env.sampleButtons[0].disabled, false);
});

test("reset during run, reset after completion, and immediate relaunch leave no stale timers", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.sampleButtons[1]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(550);

  // Reset mid-run
  env.resetBtn._dispatch("click");
  assert.equal(env.scheduled.size, 0);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), null);
  assert.equal(env.summaryEl.textContent, "");
  assert.equal(env.emptyEl.hidden, false);
  assert.equal(env.sampleButtons[0].disabled, false);
  assert.equal(env.tabsById.muster.getAttribute("aria-disabled"), null);

  // Immediately load a new post and start a new simulation
  env.tabsById["call-to-arms"]._dispatch("click");
  env.advanceBy(0);
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(1100);
  assert.match(env.summaryEl.textContent, /^Posted 1 post across 1 platform as Call to Arms\./);

  // Reset after completion
  env.resetBtn._dispatch("click");
  assert.equal(env.summaryEl.textContent, "");
  assert.equal(env.emptyEl.hidden, false);
});

test("reduced-motion execution completes in 200ms per post with full consistency", () => {
  const env = createFakeDom({ reduceMotion: true });
  env.sampleButtons[0]._dispatch("click");
  env.runBtn._dispatch("click");
  env.advanceBy(100);
  assert.match(env.boardEl.children[0].textContent, /Posted ✓/);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), "true");
  env.advanceBy(100);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), null);
  assert.match(env.summaryEl.textContent, /^Posted 1 post across 1 platform as Muster\./);
});

test("duplicate custom post keeps the typed text and shows a status until it no longer applies", () => {
  const env = createFakeDom();
  const submit = (value) => {
    env.customTextEl.value = value;
    env.formEl._dispatch("submit");
  };
  const assertDuplicate = () => {
    assert.equal(env.formStatusEl.hidden, false);
    assert.equal(env.formStatusEl.textContent, "That post is already in the queue");
  };
  submit("Same post");
  submit("Other post");

  submit("  Same post ");
  assertDuplicate();
  assert.equal(env.customTextEl.value, "  Same post ");
  assert.equal(env.boardEl.querySelectorAll("[data-demo-remove]").length, 2);

  // Clears when the text changes, including emptying the box
  env.customTextEl.value = "";
  env.customTextEl._dispatch("input");
  assert.equal(env.formStatusEl.hidden, true);

  // Clears when the platform changes
  submit("Same post");
  assertDuplicate();
  env.customPlatformEl._dispatch("change");
  assert.equal(env.formStatusEl.hidden, true);

  // Stays when another post is removed, clears when the queued copy is removed
  submit("Same post");
  env.boardEl.querySelectorAll("[data-demo-remove]")[1]._dispatch("click");
  assertDuplicate();
  env.boardEl.querySelectorAll("[data-demo-remove]")[0]._dispatch("click");
  assert.equal(env.formStatusEl.hidden, true);
  assert.equal(env.customTextEl.value, "Same post");
});

function removeByKeyboard(posts, index) {
  const env = createFakeDom();
  for (const post of posts) {
    env.customTextEl.value = post;
    env.formEl._dispatch("submit");
  }
  const button = env.boardEl.querySelectorAll("[data-demo-remove]")[index];
  button.focus();
  button._dispatch("click");
  return { env, left: env.boardEl.querySelectorAll("[data-demo-remove]") };
}

test("removing a post moves focus to the next Remove button", () => {
  const { env, left } = removeByKeyboard(["One", "Two", "Three"], 1);
  assert.equal(env.activeElement(), left[1]);
  assert.match(left[1].getAttribute("data-demo-remove"), /Three$/);
});

test("removing the last post in the list moves focus to the previous Remove button", () => {
  const { env, left } = removeByKeyboard(["One", "Two"], 1);
  assert.equal(env.activeElement(), left[0]);
});

test("removing the only post moves focus to the custom post input", () => {
  const { env } = removeByKeyboard(["One"], 0);
  assert.equal(env.activeElement(), env.customTextEl);
});

test("the launch button keeps focus during and after a run", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.runBtn.focus();
  env.runBtn._dispatch("click");

  // A disabled button loses focus in a real browser, so it must stay enabled.
  assert.equal(env.runBtn.disabled, false);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), "true");
  assert.equal(env.activeElement(), env.runBtn);

  // A second activation mid-run must not start another run
  const timers = env.scheduled.size;
  env.runBtn._dispatch("click");
  assert.equal(env.scheduled.size, timers);

  env.advanceBy(1100);
  assert.equal(env.runBtn.getAttribute("aria-disabled"), null);
  assert.equal(env.activeElement(), env.runBtn);
});

test("adding a focused sample post moves focus to the next enabled sample button", () => {
  const env = createFakeDom({ extraSample: true });
  env.sampleButtons[0].focus();
  env.sampleButtons[0]._dispatch("click");

  assert.equal(env.sampleButtons[0].disabled, true);
  assert.equal(env.activeElement(), env.sampleButtons[1]);
});

test("adding a focused sample post skips already-disabled sample buttons and wraps logically", () => {
  const env = createFakeDom({ extraSample: true });
  // Disable middle button first without holding focus
  env.sampleButtons[1]._dispatch("click");
  env.sampleButtons[0].focus();
  env.sampleButtons[0]._dispatch("click");
  assert.equal(env.activeElement(), env.sampleButtons[2]);

  // Adding the last sample when an earlier sample is still enabled moves focus to that enabled sample
  const env2 = createFakeDom({ extraSample: true });
  env2.sampleButtons[1]._dispatch("click");
  env2.sampleButtons[2].focus();
  env2.sampleButtons[2]._dispatch("click");
  assert.equal(env2.activeElement(), env2.sampleButtons[0]);
});

test("adding the final available sample post moves focus to an enabled fallback control", () => {
  const env = createFakeDom();
  env.sampleButtons[0]._dispatch("click");
  env.sampleButtons[1].focus();
  env.sampleButtons[1]._dispatch("click");

  assert.equal(env.sampleButtons[1].disabled, true);
  assert.equal(env.activeElement(), env.runBtn);

  // If Run is unavailable or disabled, falls back to the custom post input
  const env2 = createFakeDom();
  env2.runBtn.disabled = true;
  env2.sampleButtons[0]._dispatch("click");
  env2.sampleButtons[1].focus();
  env2.sampleButtons[1]._dispatch("click");
  assert.equal(env2.activeElement(), env2.customTextEl);
});

test("adding a sample post without button focus does not steal focus", () => {
  const env = createFakeDom();
  env.customTextEl.focus();
  env.sampleButtons[0]._dispatch("click");
  assert.equal(env.activeElement(), env.customTextEl);

  // New custom submission keeps focus on customTextEl
  env.customTextEl.value = "Unique custom post";
  env.customPlatformEl.value = "Bluesky";
  env.formEl._dispatch("submit");
  assert.equal(env.formStatusEl.hidden, true);
  assert.equal(env.activeElement(), env.customTextEl);

  // Actual duplicate submission against a queued sample keeps focus on customTextEl
  env.sampleButtons[1]._dispatch("click");
  env.customTextEl.value = "Second post text";
  env.customPlatformEl.value = "X";
  env.formEl._dispatch("submit");
  assert.equal(env.formStatusEl.hidden, false);
  assert.equal(env.activeElement(), env.customTextEl);
});

test("removing and re-adding a sample post keeps focus management and simulation consistent", () => {
  const env = createFakeDom();
  env.sampleButtons[0].focus();
  env.sampleButtons[0]._dispatch("click");
  assert.equal(env.activeElement(), env.sampleButtons[1]);

  // Remove the queued sample
  const removeBtn = env.boardEl.querySelectorAll("[data-demo-remove]")[0];
  removeBtn.focus();
  removeBtn._dispatch("click");
  assert.equal(env.sampleButtons[0].disabled, false);
  assert.equal(env.sampleButtons[0].textContent, "Add to queue");
  assert.equal(env.activeElement(), env.customTextEl);

  // Re-add the sample via keyboard
  env.sampleButtons[0].focus();
  env.sampleButtons[0]._dispatch("click");
  assert.equal(env.sampleButtons[0].disabled, true);
  assert.equal(env.activeElement(), env.sampleButtons[1]);
});
