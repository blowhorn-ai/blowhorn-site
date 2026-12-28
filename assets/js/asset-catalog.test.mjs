import { test } from "node:test";
import assert from "node:assert/strict";
import {
  PAGE_SIZE,
  matchesQuery,
  cardMatches,
  clipMatches,
  countMatches,
  pageOf,
  searchCountText,
} from "./asset-catalog.js";

function card(over = {}) {
  return { kind: "logo", status: "ready", text: "Major Blowhorn logo svg", ...over };
}

test("matchesQuery is a case-insensitive substring match, and empty matches all", () => {
  assert.equal(matchesQuery("Major Blowhorn logo", ""), true);
  assert.equal(matchesQuery("Major Blowhorn logo", "blowhorn"), true);
  assert.equal(matchesQuery("Major Blowhorn logo", "LOGO"), true);
  assert.equal(matchesQuery("Major Blowhorn logo", "cast"), false);
});

test("cardMatches follows the kind and status radios and the search", () => {
  assert.equal(cardMatches(card(), { kind: "all", status: "all", q: "" }), true);
  assert.equal(cardMatches(card(), { kind: "logo", status: "all", q: "" }), true);
  assert.equal(cardMatches(card(), { kind: "cast", status: "all", q: "" }), false);
  assert.equal(cardMatches(card(), { kind: "all", status: "ready", q: "" }), true);
  assert.equal(cardMatches(card(), { kind: "all", status: "held", q: "" }), false);
  assert.equal(cardMatches(card(), { kind: "all", status: "all", q: "blowhorn" }), true);
  assert.equal(cardMatches(card(), { kind: "all", status: "all", q: "thunderlung" }), false);
  // The clips choice hides the whole files section, so no card matches.
  assert.equal(cardMatches(card(), { kind: "clips", status: "all", q: "" }), false);
});

test("pageOf pages 48 at a time and clamps the page", () => {
  const items = Array.from({ length: 1078 }, (_, i) => i);
  const first = pageOf(items, 1);
  assert.equal(first.items.length, PAGE_SIZE);
  assert.equal(first.items[0], 0);
  assert.equal(first.pages, 23);
  assert.equal(first.page, 1);
  const last = pageOf(items, 23);
  assert.equal(last.items.length, 1078 - 22 * PAGE_SIZE);
  assert.equal(last.items[0], 22 * PAGE_SIZE);
  assert.equal(pageOf(items, 0).page, 1);
  assert.equal(pageOf(items, 99).page, 23);
  const empty = pageOf([], 1);
  assert.deepEqual(empty, { items: [], page: 1, pages: 1 });
});

test("searchCountText names the match and stays empty without a query", () => {
  assert.equal(searchCountText(3, 1078, 1, 17, "ox"), '3 of 1078 files, 1 of 17 clips match "ox"');
  assert.equal(searchCountText(0, 1078, 0, 17, ""), "");
});

function file(over = {}) {
  return { kind: "logo", status: "ready", sub: "logo--major", text: "Major Blowhorn logo svg", ...over };
}

function clip(over = {}) {
  return { status: "ready", classes: ["r", "k-clips", "st-ready", "fun-awareness", "seg-fleet", "icp-ops"], text: "Dispatch clip about fleets", ...over };
}

const ALL = { kind: "all", status: "all", sub: "all", seg: "all", icp: "all", funnel: "all", q: "" };

test("cardMatches filters by subcategory from data-sub", () => {
  assert.equal(cardMatches(file(), { ...ALL, sub: "logo--major" }), true);
  assert.equal(cardMatches(file(), { ...ALL, sub: "logo--minor" }), false);
  // A file with no subcategory matches only when none is chosen.
  assert.equal(cardMatches(file({ sub: undefined }), { ...ALL, sub: "logo--major" }), false);
  assert.equal(cardMatches(file({ sub: undefined }), ALL), true);
  assert.equal(cardMatches(file(), { ...ALL, sub: "all", q: "major" }), true);
});

test("cardMatches stays backward compatible without sub or clip radios", () => {
  // The current page has no subcategory or clip-group radios and no data-sub.
  const legacy = { kind: "all", status: "all", q: "" };
  assert.equal(cardMatches(card(), legacy), true);
  assert.equal(cardMatches(card({ sub: undefined }), legacy), true);
  assert.equal(cardMatches(card(), { kind: "logo", status: "ready", q: "blowhorn" }), true);
  assert.equal(cardMatches(card(), { kind: "logo", status: "ready", sub: undefined, q: "" }), true);
  assert.equal(cardMatches(card(), { kind: "logo", status: "all", sub: "all", q: "" }), true);
});

test("cardMatches hides every file when a segment, profile or funnel clip is chosen", () => {
  assert.equal(cardMatches(file(), { ...ALL, seg: "fleet" }), false);
  assert.equal(cardMatches(file(), { ...ALL, icp: "ops" }), false);
  assert.equal(cardMatches(file(), { ...ALL, funnel: "awareness" }), false);
  assert.equal(cardMatches(file(), { ...ALL, seg: "all", icp: "all", funnel: "all" }), true);
});

test("clipMatches follows kind, status, segment, profile and funnel", () => {
  assert.equal(clipMatches(clip(), ALL), true);
  assert.equal(clipMatches(clip(), { ...ALL, kind: "clips" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, kind: "logo" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, status: "ready" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, status: "held" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, seg: "fleet" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, seg: "retail" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, icp: "ops" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, icp: "owners" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, funnel: "awareness" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, funnel: "trial" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, q: "FLEETS" }), true);
  assert.equal(clipMatches(clip(), { ...ALL, q: "thunderlung" }), false);
});

test("clipMatches hides clips when a subcategory is chosen", () => {
  assert.equal(clipMatches(clip(), { ...ALL, sub: "logo--major" }), false);
  assert.equal(clipMatches(clip(), { ...ALL, sub: undefined }), true);
});

test("countMatches combines the search with kind, status and subcategory", () => {
  const files = [
    file({ text: "Major Blowhorn logo svg" }),
    file({ kind: "logo", status: "held", sub: "logo--minor", text: "Minor logo held" }),
    file({ kind: "cast", status: "ready", sub: "cast--driver", text: "Driver cast photo" }),
  ];
  const clips = [clip(), clip({ status: "held", classes: ["r", "k-clips", "st-held"], text: "Held fleets clip" })];

  assert.deepEqual(countMatches(files, clips, { ...ALL, q: "logo" }), { files: 2, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, kind: "logo", q: "logo" }), { files: 2, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, kind: "logo", status: "ready", q: "logo" }), { files: 1, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, sub: "logo--minor", q: "logo" }), { files: 1, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, sub: "cast--driver", q: "driver" }), { files: 1, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, status: "held", q: "held" }), { files: 1, clips: 1 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, q: "" }), { files: 3, clips: 2 });
});

test("countMatches excludes clips when a file kind is chosen", () => {
  const files = [file()];
  const clips = [clip(), clip({ text: "Another fleets clip" })];
  assert.deepEqual(countMatches(files, clips, { ...ALL, kind: "logo", q: "fleets" }), { files: 0, clips: 0 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, kind: "clips", q: "fleets" }), { files: 0, clips: 2 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, kind: "all", q: "fleets" }), { files: 0, clips: 2 });
});

test("countMatches hides files when a clip group is chosen and clips when a subcategory is", () => {
  const files = [file({ text: "fleets logo" })];
  const clips = [clip()];
  assert.deepEqual(countMatches(files, clips, { ...ALL, seg: "fleet", q: "fleets" }), { files: 0, clips: 1 });
  assert.deepEqual(countMatches(files, clips, { ...ALL, sub: "logo--major", q: "fleets" }), { files: 1, clips: 0 });
});
