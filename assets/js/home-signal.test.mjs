import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import vm from "node:vm";

const src = readFileSync(new URL("./home-signal.js", import.meta.url), "utf8");
const steps = ["Queued", "Posting as you", "Went out"];

function el(extra = {}) {
  const listeners = {};
  return {
    listeners,
    hidden: false,
    textContent: "",
    classList: { add() {}, remove() {} },
    addEventListener: (type, fn) => (listeners[type] ||= []).push(fn),
    fire: (type) => (listeners[type] || []).forEach((fn) => fn({ preventDefault() {} })),
    ...extra,
  };
}

function demo({ reduce = false } = {}) {
  const pill = () => {
    const text = el();
    return el({ text, querySelector: () => text });
  };
  const ids = ["x", "linkedin", "bluesky"];
  const boxes = ids.map((value) => el({ value, checked: true }));
  const cards = ids.map(() => {
    const status = pill();
    return el({ status, querySelector: () => status });
  });
  const summary = pill();
  const form = el();
  const root = el({
    querySelector(sel) {
      if (sel === "[data-demo-form]") return form;
      if (sel === "[data-demo-summary]") return summary;
      const card = sel.match(/data-demo-card="(\w+)"/);
      return card ? cards[ids.indexOf(card[1])] : null;
    },
    querySelectorAll(sel) {
      if (sel === "[data-demo-net]") return boxes;
      if (sel.startsWith("[data-demo-card]")) return cards.filter((c) => !c.hidden);
      return [];
    },
  });
  let now = 0;
  let nextId = 0;
  const timers = new Map();
  const window = {
    matchMedia: () => ({ matches: reduce }),
    location: { hash: "" },
    setTimeout: (fn, ms) => (timers.set(++nextId, { fn, at: now + ms }), nextId),
    clearTimeout: (id) => timers.delete(id),
  };
  const document = {
    querySelector: () => null,
    getElementById: () => null,
    querySelectorAll: (sel) => (sel === "[data-hero-demo]" ? [root] : []),
  };
  vm.runInNewContext(src, { window, document, IntersectionObserver: function () {} });
  return {
    timers,
    send: () => form.fire("submit"),
    check(index, on) {
      boxes[index].checked = on;
      boxes[index].fire("change");
    },
    advance(ms) {
      const end = now + ms;
      for (;;) {
        const due = [...timers].filter(([, t]) => t.at <= end).sort((a, b) => a[1].at - b[1].at)[0];
        if (!due) break;
        timers.delete(due[0]);
        now = due[1].at;
        due[1].fn();
      }
      now = end;
    },
    summary: () => summary.text.textContent,
    card: (i) => cards[i].status.text.textContent,
  };
}

test("a second Send cancels the first run's timers", () => {
  const d = demo();
  d.send();
  d.advance(400);
  d.send();
  assert.equal(d.timers.size, 6);
  d.advance(600);
  assert.notEqual(d.card(0), steps[2]);
  d.advance(1439);
  assert.notEqual(d.summary(), steps[2]);
  d.advance(1);
  assert.equal(d.summary(), steps[2]);
});

test("unchecking every platform stops the run", () => {
  const d = demo();
  d.send();
  d.advance(300);
  [0, 1, 2].forEach((i) => d.check(i, false));
  assert.equal(d.timers.size, 0);
  d.advance(5000);
  assert.equal(d.summary(), "Pick a platform");
});

test("changing the selection restarts the run for the cards left", () => {
  const d = demo();
  d.send();
  d.advance(300);
  d.check(2, false);
  assert.equal(d.timers.size, 4);
  d.advance(1520);
  assert.equal(d.summary(), steps[2]);
});

test("reduced motion schedules no timers", () => {
  const d = demo({ reduce: true });
  d.send();
  assert.equal(d.timers.size, 0);
  assert.equal(d.summary(), steps[2]);
});
