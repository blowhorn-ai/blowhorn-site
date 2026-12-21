import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

const source = readFileSync(new URL("./onboarding.js", import.meta.url), "utf8");

function makeNode(attrs = {}) {
  const listeners = {};
  const classes = new Set();
  return {
    hidden: false,
    checked: false,
    attrs: { ...attrs },
    classList: {
      add(c) { classes.add(c); },
      contains(c) { return classes.has(c); }
    },
    getAttribute(name) { return name in this.attrs ? this.attrs[name] : null; },
    addEventListener(type, fn) { listeners[type] = fn; },
    fire(type) {
      if (listeners[type]) listeners[type]();
    }
  };
}

function loadOnboarding({ nav, withWindows = true } = {}) {
  const controls = makeNode();
  const notice = makeNode();
  const macRadio = makeNode({ "data-os-radio": "mac" });
  macRadio.checked = true;
  const winRadio = makeNode({ "data-os-radio": "windows" });
  const radios = withWindows ? [macRadio, winRadio] : [];
  const macStep1 = makeNode({ "data-os-panel": "mac" });
  const macStep2 = makeNode({ "data-os-panel": "mac" });
  const macStep3 = makeNode({ "data-os-panel": "mac" });
  const winStep1 = makeNode({ "data-os-panel": "windows" });
  const winStep3 = makeNode({ "data-os-panel": "windows" });
  const panels = withWindows ? [macStep1, winStep1, macStep2, macStep3, winStep3] : [macStep1, macStep2, macStep3];

  const root = {
    querySelector(sel) {
      if (sel === "[data-os-switch-controls]") return withWindows ? controls : null;
      if (sel === "[data-os-notice]") return notice;
      return null;
    },
    querySelectorAll(sel) {
      if (sel === "[data-os-radio]") return radios;
      if (sel === "[data-os-panel]") return panels;
      return [];
    }
  };

  const context = vm.createContext({
    window: { navigator: nav },
    document: {
      querySelector(sel) { return sel === "[data-onboarding]" ? root : null; }
    }
  });
  vm.runInContext(source, context);
  return { controls, notice, macRadio, winRadio, macStep1, macStep2, macStep3, winStep1, winStep3 };
}

test("macOS Chrome and Safari auto-select macOS and hide notice", () => {
  for (const nav of [
    { platform: "MacIntel", userAgent: "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/142.0.0.0", maxTouchPoints: 0 },
    { platform: "MacIntel", userAgent: "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15", maxTouchPoints: 0 }
  ]) {
    const page = loadOnboarding({ nav });
    assert.equal(page.controls.classList.contains("is-enhanced"), true);
    assert.equal(page.macRadio.checked, true);
    assert.equal(page.winRadio.checked, false);
    assert.equal(page.macStep1.hidden, false);
    assert.equal(page.macStep2.hidden, false);
    assert.equal(page.macStep3.hidden, false);
    assert.equal(page.winStep1.hidden, true);
    assert.equal(page.winStep3.hidden, true);
    assert.equal(page.notice.hidden, true);
  }
});

test("Windows Chrome and Edge auto-select Windows Preview and hide notice", () => {
  for (const nav of [
    { platform: "Win32", userAgent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/142.0.0.0" },
    { userAgentData: { platform: "Windows", mobile: false }, userAgent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Edg/142.0.0.0" }
  ]) {
    const page = loadOnboarding({ nav });
    assert.equal(page.winRadio.checked, true);
    assert.equal(page.macRadio.checked, false);
    assert.equal(page.winStep1.hidden, false);
    assert.equal(page.winStep3.hidden, false);
    assert.equal(page.macStep1.hidden, true);
    assert.equal(page.macStep2.hidden, true);
    assert.equal(page.macStep3.hidden, true);
    assert.equal(page.notice.hidden, true);
  }
});

test("Linux, Android, iOS, iPadOS desktop-UA, and unknown navigator show notice", () => {
  const unsupported = [
    { platform: "Linux x86_64", userAgent: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/142.0.0.0" },
    { platform: "Linux armv8l", userAgent: "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Mobile", userAgentData: { platform: "Android", mobile: true } },
    { platform: "iPhone", userAgent: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)", maxTouchPoints: 5 },
    { platform: "MacIntel", userAgent: "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15", maxTouchPoints: 5 },
    {},
    null
  ];
  for (const nav of unsupported) {
    const page = loadOnboarding({ nav });
    assert.equal(page.notice.hidden, false);
    assert.equal(page.macRadio.checked, true);
    assert.equal(page.winStep1.hidden, true);
  }
});

test("manual radio change overrides auto-detection in both directions", () => {
  const page = loadOnboarding({ nav: { platform: "MacIntel", userAgent: "Macintosh", maxTouchPoints: 0 } });
  page.winRadio.checked = true;
  page.macRadio.checked = false;
  page.winRadio.fire("change");
  assert.equal(page.winRadio.checked, true);
  assert.equal(page.winStep1.hidden, false);
  assert.equal(page.winStep3.hidden, false);
  assert.equal(page.macStep1.hidden, true);

  page.macRadio.checked = true;
  page.winRadio.checked = false;
  page.macRadio.fire("change");
  assert.equal(page.macRadio.checked, true);
  assert.equal(page.macStep1.hidden, false);
  assert.equal(page.winStep1.hidden, true);
});

test("Windows Preview absent keeps macOS panels visible without errors", () => {
  const page = loadOnboarding({ nav: { platform: "Win32", userAgent: "Windows NT 10.0" }, withWindows: false });
  assert.equal(page.macStep1.hidden, false);
  assert.equal(page.macStep2.hidden, false);
  assert.equal(page.macStep3.hidden, false);
});
