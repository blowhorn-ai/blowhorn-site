// Signal home reveals (layouts/_partials/home/signal.html).
// Every piece of each section.section below the hero settles in on its own
// as it scrolls into view, and settles in again each time it comes back:
// opacity and a rise, about 0.65s. The eyebrow, headline and lede arrive a
// beat apart; the blocks beside them follow. A group of cards (a grid or a
// row of quotes) does not move as one block: each card settles in on its
// own, so a card low in a tall section animates when you reach it, not
// before. In a two-column grid on a wide screen the cards slide in from
// their own side. Motion's animate and inView only (layouts/home.html
// builds this file with js.Build). Transform and opacity only. Readers who
// ask for less motion, or without the script, see every section as drawn.
// The hidden start is set here, never in CSS. Nothing already on screen is
// hidden. A hash jump or focus inside a hidden section shows it at once,
// with no animation. .iface-art is left to ai-cards.js.
import { animate } from 'motion/mini';
import { inView } from 'motion';

const main = document.querySelector('main.home-signal');
const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
if (main && !motionQuery.matches && 'IntersectionObserver' in window) {
  const ease = [0.2, 0.7, 0.2, 1];
  const lift = { duration: 0.65, from: 'translateY(20px)', to: 'translateY(0px)' };
  const settle = { duration: 0.7, from: 'translate3d(0px, 26px, 0px) scale(0.985)', to: 'translate3d(0px, 0px, 0px) scale(1)' };
  const slideLeft = 'translate3d(-28px, 0px, 0px) scale(1)';
  const slideRight = 'translate3d(28px, 0px, 0px) scale(1)';
  const step = 0.07;
  const lastStep = 8;
  const cardGroups = '.grid, .agent-grid, .proof-grid, .pricing-grid, .proof-band';
  const wide = window.matchMedia('(min-width: 640px)');
  const items = new Map();
  let queue = [];
  let queued = false;
  let live = true;

  function sectionOf(node) {
    let el = node && node.nodeType === 1 ? node : null;
    while (el && el !== main) {
      if (el.tagName === 'SECTION' && el.classList.contains('section') && el.parentElement === main) return el;
      el = el.parentElement;
    }
    return null;
  }

  function hashSection() {
    const hash = location.hash;
    if (hash.length < 2) return null;
    let id = hash.slice(1);
    try { id = decodeURIComponent(id); } catch (err) { /* keep the raw id */ }
    const el = document.getElementById(id);
    return el ? sectionOf(el) : null;
  }

  // Already on screen at run time: leave it painted. Hiding it would flash
  // and can hurt LCP. Transform and opacity never change layout.
  function onScreen(el) {
    const box = el.getBoundingClientRect();
    return box.bottom > 0 && box.top < window.innerHeight;
  }

  function keep(el) {
    return !el.matches('.iface-art');
  }

  // A group of two or more items (a card grid, a row of quotes): they move
  // one by one and the group itself stays put, so a parent opacity cannot
  // flatten the stagger. The items are the group's direct children, which
  // is the <li> when the card inside it is a link.
  function itemsOf(el) {
    if (!el.matches(cardGroups)) return [];
    const kids = [...el.children].filter(keep);
    return kids.length >= 2 ? kids : [];
  }

  function add(list, el, motion, from) {
    list.push({ el, duration: motion.duration, from: from || motion.from, to: motion.to, state: 'shown', anim: null, token: null });
  }

  // Headline bits, each block beside the head, and each card of a group.
  // Ancestors of the head stay put, so a parent opacity cannot flatten the
  // stagger.
  function piecesOf(section) {
    const list = [];
    const head = section.querySelector('.section-head');
    const blocks = [];
    if (head) {
      [...head.children].filter(keep).forEach((el) => add(list, el, lift));
      let node = head;
      while (node && node !== section) {
        const parent = node.parentElement;
        if (!parent) break;
        [...parent.children].forEach((child) => {
          if (child !== node && keep(child)) blocks.push(child);
        });
        node = parent;
      }
    } else {
      const root = section.querySelector(':scope > .wrap') || section;
      [...root.children].filter(keep).forEach((child) => blocks.push(child));
    }
    blocks.forEach((block) => {
      const group = itemsOf(block);
      if (!group.length) {
        add(list, block, lift);
        return;
      }
      const twoUp = block.classList.contains('grid-2') && wide.matches;
      group.forEach((card, index) => {
        add(list, card, settle, twoUp ? (index % 2 === 0 ? slideLeft : slideRight) : null);
      });
    });
    return list;
  }

  function clear(item) {
    item.el.style.removeProperty('opacity');
    item.el.style.removeProperty('transform');
  }

  function stop(item) {
    item.token = null;
    if (!item.anim) return;
    try { item.anim.stop(); } catch (err) { /* already finished */ }
    item.anim = null;
  }

  function hide(item) {
    stop(item);
    item.el.style.opacity = '0';
    item.el.style.transform = item.from;
    item.state = 'hidden';
  }

  // Motion writes the end keyframes inline, including translateY(0). That
  // still boxes descendants (hover, view timelines, the other home
  // scripts), so drop both properties once the motion is done.
  function finish(item, token) {
    if (item.token !== token) return;
    stop(item);
    clear(item);
    item.state = 'shown';
  }

  function showNow(item) {
    stop(item);
    clear(item);
    item.state = 'shown';
  }

  function play(item, delay) {
    stop(item);
    const token = {};
    item.token = token;
    item.state = 'playing';
    const anim = animate(item.el, { opacity: 1, transform: item.to }, { duration: item.duration, delay, ease });
    item.anim = anim;
    window.setTimeout(() => finish(item, token), (item.duration + delay + 0.05) * 1000);
    anim.then(() => finish(item, token), () => {});
  }

  // Everything that entered in the same moment plays in page order, a
  // short beat apart, so a row of cards settles left to right and a head
  // lands before its body. One item entering alone plays at once.
  function flush() {
    queued = false;
    const batch = queue.filter((item) => item.state === 'hidden');
    queue = [];
    batch.sort((a, b) => (a.el.compareDocumentPosition(b.el) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
    batch.forEach((item, index) => play(item, Math.min(index, lastStep) * step));
  }

  function enter(item) {
    if (item.state !== 'hidden') return;
    queue.push(item);
    if (!queued) {
      queued = true;
      window.requestAnimationFrame(flush);
    }
  }

  // Off screen again: put it back, so it settles in again next time. Not
  // while focus is inside it, and not once reduced motion has been asked.
  function leave(item) {
    queue = queue.filter((queuedItem) => queuedItem !== item);
    if (!live || item.el.contains(document.activeElement)) return;
    hide(item);
  }

  const jumped = hashSection();
  const focused = sectionOf(document.activeElement);

  main.querySelectorAll(':scope > section.section').forEach((section) => {
    const showAtOnce = section === jumped || section === focused;
    piecesOf(section).forEach((item) => {
      items.set(item.el, item);
      if (!showAtOnce && !onScreen(item.el)) hide(item);
    });
  });

  if (items.size) {
    inView([...items.keys()], (el) => {
      const item = items.get(el);
      enter(item);
      return () => leave(item);
    }, { amount: 'some' });
  }

  function showSection(section) {
    items.forEach((item) => {
      if (sectionOf(item.el) === section) showNow(item);
    });
  }

  motionQuery.addEventListener?.('change', (event) => {
    if (!event.matches) return;
    live = false;
    queue = [];
    items.forEach((item) => showNow(item));
  });

  window.addEventListener('hashchange', () => {
    const section = hashSection();
    if (section) showSection(section);
  });
  main.addEventListener('focusin', (event) => {
    const section = sectionOf(event.target);
    if (section) showSection(section);
  });
}
