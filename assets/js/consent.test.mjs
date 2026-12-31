import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

const source = readFileSync(new URL("./consent.js", import.meta.url), "utf8");

// A minimal page: the cookie notice, a main element and a Cookie preferences
// button. Reduced motion, so the notice closes without waiting for an animation.
function loadPage() {
  let timer = null;
  const windowListeners = {};
  const documentListeners = {};
  const body = {};
  const document = { activeElement: body, readyState: "complete" };
  const element = () => {
    const attrs = new Map();
    const listeners = {};
    return {
      listeners,
      addEventListener(type, fn) { listeners[type] = fn; },
      hasAttribute: (name) => attrs.has(name),
      setAttribute: (name, value) => attrs.set(name, value),
      removeAttribute: (name) => attrs.delete(name),
      focus(options) { document.activeElement = this; this.focusOptions = options; },
    };
  };
  const main = element();
  const opener = element();
  const accept = element();
  const notice = Object.assign(element(), {
    hidden: true,
    classList: { add() {}, remove() {} },
    contains: (target) => target === accept,
    querySelector: () => accept,
  });
  let stored = null;
  Object.assign(document, {
    getElementById: () => notice,
    querySelector: () => main,
    addEventListener(type, fn) { documentListeners[type] = fn; },
    dispatchEvent() {},
  });
  vm.runInNewContext(source, {
    document,
    window: {
      gtag() {},
      matchMedia: () => ({ matches: true }),
      addEventListener(type, fn) { windowListeners[type] = fn; },
      removeEventListener(type) { delete windowListeners[type]; },
    },
    localStorage: { getItem: () => stored, setItem: (_key, value) => { stored = value; } },
    sessionStorage: { removeItem() {} },
    CustomEvent: class {},
    setTimeout(fn) { timer = fn; return 1; },
    clearTimeout() { timer = null; },
  });
  return {
    document, body, main, opener, accept, notice,
    stored: () => stored,
    elapse() { const fn = timer; timer = null; if (fn) fn(); },
    scroll() { const fn = windowListeners.scroll; delete windowListeners.scroll; if (fn) fn(); },
    focusNotice() { document.activeElement = accept; },
    blurNotice() { document.activeElement = body; notice.listeners.focusout(); },
    click(value) {
      notice.listeners.click({ target: { closest: () => ({ getAttribute: () => value }) } });
    },
    open() {
      documentListeners.click({ target: { closest: () => opener }, preventDefault() {} });
    },
  };
}

test("an untouched notice dismisses itself by timer or scroll, without a choice", () => {
  for (const dismiss of ["elapse", "scroll"]) {
    const page = loadPage();
    page[dismiss]();
    assert.equal(page.notice.hidden, true);
    assert.equal(page.document.activeElement, page.body, "focus is not moved");
    assert.equal(page.stored(), null);
  }
});

test("the notice stays while it has focus and dismisses after focus leaves", () => {
  const page = loadPage();
  page.focusNotice();
  page.elapse();
  page.scroll();
  assert.equal(page.notice.hidden, false);
  page.blurNotice();
  page.elapse();
  assert.equal(page.notice.hidden, true);
});

test("the notice stays until both the pointer and focus have left", () => {
  const page = loadPage();
  page.notice.listeners.pointerenter();
  page.focusNotice();
  page.blurNotice();
  page.elapse();
  page.scroll();
  assert.equal(page.notice.hidden, false, "pointer is still over the notice");
  page.focusNotice();
  page.notice.listeners.pointerleave();
  page.elapse();
  assert.equal(page.notice.hidden, false, "notice still has focus");
  page.blurNotice();
  page.scroll();
  assert.equal(page.notice.hidden, true);
});

test("closing the notice moves focus from it to the main content without scrolling", () => {
  for (const value of ["granted", "denied"]) {
    const page = loadPage();
    page.focusNotice();
    page.click(value);
    assert.equal(page.stored(), value);
    assert.equal(page.document.activeElement, page.main);
    assert.equal(page.main.focusOptions.preventScroll, true);
    assert.equal(page.main.hasAttribute("tabindex"), true);
    page.main.listeners.blur();
    assert.equal(page.main.hasAttribute("tabindex"), false);
  }
});

test("Escape declines and moves focus to the main content", () => {
  const page = loadPage();
  page.focusNotice();
  page.notice.listeners.keydown({ key: "Escape" });
  assert.equal(page.stored(), "denied");
  assert.equal(page.document.activeElement, page.main);
});

test("closing the notice leaves focus alone when it was elsewhere", () => {
  const page = loadPage();
  page.click("granted");
  assert.equal(page.document.activeElement, page.body);
});

test("a notice opened from a button stays, then returns focus to the button", () => {
  const page = loadPage();
  page.open();
  page.blurNotice();
  page.elapse();
  page.scroll();
  assert.equal(page.notice.hidden, false);
  page.focusNotice();
  page.click("denied");
  assert.equal(page.document.activeElement, page.opener);
});
