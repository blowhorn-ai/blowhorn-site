import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";

const source = readFileSync(new URL("./pricing-print.js", import.meta.url), "utf8");

// The pricing FAQ items, as the script finds them: one already open.
function loadPage() {
  const details = [{ open: true }, { open: false }, { open: false }];
  const listeners = {};
  const context = vm.createContext({
    document: {
      querySelectorAll(selector) {
        assert.match(selector, /pricing/);
        return details;
      },
    },
    window: {
      addEventListener(type, fn) {
        listeners[type] = fn;
      },
    },
  });
  vm.runInContext(source, context);
  return { details, listeners };
}

test("printing opens every closed FAQ answer", () => {
  const { details, listeners } = loadPage();
  listeners.beforeprint();
  assert.deepEqual(details.map((d) => d.open), [true, true, true]);
});

test("after printing, answers that were closed are closed again", () => {
  const { details, listeners } = loadPage();
  listeners.beforeprint();
  listeners.afterprint();
  assert.deepEqual(details.map((d) => d.open), [true, false, false]);
});

test("afterprint on its own changes nothing", () => {
  const { details, listeners } = loadPage();
  listeners.afterprint();
  assert.deepEqual(details.map((d) => d.open), [true, false, false]);
});
