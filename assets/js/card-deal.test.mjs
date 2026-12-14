import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync } from 'node:fs';

const source = readFileSync(new URL('./card-deal.js', import.meta.url), 'utf8');

class Card {
  constructor(variant, parent) {
    this.classes = new Set([variant]);
    this.parent = parent;
    this.classList = {
      add: (name) => this.classes.add(name),
      remove: (name) => this.classes.delete(name),
    };
  }

  closest(selector) {
    if (selector !== '[hidden]') return null;
    for (let node = this; node; node = node.parent) {
      if (node.hidden) return node;
    }
    return null;
  }
}

function fixture() {
  const variants = ['card-field', 'card-plain', 'card-stamp', 'card-dispatch'];
  const grid = {
    hidden: false,
    matches: () => true,
    getAttribute: (name) => name === 'data-card-deal' ? variants.join(' ') : null,
    contains: (node) => node === grid || cards.includes(node),
    querySelectorAll: (selector) => {
      const names = selector.split(', ').map((name) => name.slice(1));
      return cards.filter((card) => names.some((name) => card.classes.has(name)));
    },
  };
  const cards = variants.concat('card-field').map((variant) => new Card(variant, grid));
  return { grid, cards, variants };
}

function run(grid) {
  const window = {};
  vm.runInNewContext(source, { window });
  window.blowhornCardDeal(grid);
}

function variant(card, variants) {
  return variants.find((name) => card.classes.has(name));
}

test('filtered grids deal the first variants to visible cards and skip hidden cards', () => {
  const { grid, cards, variants } = fixture();
  cards[1].hidden = true;
  cards[3].hidden = true;

  run(grid);

  assert.deepEqual([0, 2, 4].map((index) => variant(cards[index], variants)), variants.slice(0, 3));
  assert.equal(variant(cards[1], variants), 'card-plain');
  assert.equal(variant(cards[3], variants), 'card-dispatch');
});

test('re-dealing after a filter change removes stale variants from visible cards', () => {
  const { grid, cards, variants } = fixture();
  cards[1].hidden = true;
  cards[3].hidden = true;
  run(grid);

  cards[1].hidden = false;
  run(grid);

  assert.deepEqual(cards.slice(0, 4).map((card) => variant(card, variants)), variants);
});
