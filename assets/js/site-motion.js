// Narrative section reveals for opted-in marketing pages. The page is visible
// by default; only non-interactive content is progressively enhanced, after
// reduced-motion and IntersectionObserver checks pass.
// Each piece of a section settles in on its own as it scrolls into view, and
// settles in again each time it comes back. A group of cards does not move
// as one block: each card settles in on its own, so a card low in a tall
// section animates when you reach it, not before. In a two-column grid on a
// wide screen the cards slide in from their own side; elsewhere they rise
// and settle. Transform and opacity only (assets/css/site.css).
const main = document.querySelector('main[data-site-motion="sections"]');
const motionQuery = window.matchMedia?.("(prefers-reduced-motion: reduce)");

if (main && motionQuery && !motionQuery.matches && "IntersectionObserver" in window) {
  const sectionSelector = "section.section, section.agent-section, section.compare-section, section.brand-section, section.pricing-section";
  const candidates = [...main.querySelectorAll(sectionSelector)].filter((section) => {
    let parent = section.parentElement;
    while (parent && parent !== main) {
      if (parent.tagName === "SECTION") return false;
      parent = parent.parentElement;
    }
    return true;
  });
  const candidateSections = new Set(candidates);
  const stagger = 65;
  const duration = 650;
  const lastStep = 7;
  const cardGroups = ".grid, .agent-grid, .proof-grid, .pricing-grid, .proof-band";
  const wide = window.matchMedia("(min-width: 640px)");
  const variants = ["site-motion-card", "site-motion-from-left", "site-motion-from-right"];
  const items = new Map();
  let observer;
  let queue = [];
  let queued = false;
  let live = true;

  function getSection(node) {
    let section = node && node.nodeType === 1 ? node : null;
    while (section && section !== main) {
      if (candidateSections.has(section)) return section;
      section = section.parentElement;
    }
    return null;
  }

  function targetFromHash() {
    if (location.hash.length < 2) return null;
    let id = location.hash.slice(1);
    try { id = decodeURIComponent(id); } catch (error) { /* keep the raw id */ }
    return getSection(document.getElementById(id));
  }

  function inViewport(el) {
    const rect = el.getBoundingClientRect();
    return rect.bottom > 0 && rect.top < window.innerHeight;
  }

  function protectedContent(node) {
    return node.matches("[data-site-motion='skip'], .agent-cta, .cta-signal") ||
      Boolean(node.querySelector("form, button, input, textarea, select, details, summary, table, pre, video, iframe, canvas, [data-action-catalog], [data-platform-page], [data-demo-form], .activity-feed, .matrix-scroll"));
  }

  // The items of a group of two or more (a card grid, a row of quotes): its
  // direct children, each with the motion it starts from. The group itself
  // stays put.
  function groupItems(node) {
    if (!node.matches(cardGroups)) return [];
    const kids = [...node.children];
    if (kids.length < 2) return [];
    return kids.map((el, index) => ({
      el,
      variant: node.classList.contains("grid-2") && wide.matches
        ? (index % 2 === 0 ? "site-motion-from-left" : "site-motion-from-right")
        : "site-motion-card",
    }));
  }

  function settleStyles(item) {
    if (item.timer) window.clearTimeout(item.timer);
    item.timer = 0;
    item.el.classList.remove("site-motion-pending", "site-motion-entered", ...variants);
    item.el.style.removeProperty("--site-motion-delay");
    item.state = "settled";
  }

  // Back to the hidden start, so it settles in again next time.
  function arm(item) {
    if (item.state === "armed") return;
    if (item.timer) window.clearTimeout(item.timer);
    item.timer = 0;
    item.el.classList.remove("site-motion-entered");
    item.el.style.removeProperty("--site-motion-delay");
    item.el.classList.add("site-motion-pending");
    if (item.variant) item.el.classList.add(item.variant);
    item.state = "armed";
  }

  // Everything that entered in the same moment plays in page order, a short
  // beat apart, so a row of cards settles left to right and a head lands
  // before its body. One item entering alone plays at once.
  function flush() {
    queued = false;
    const batch = queue.filter((item) => item.state === "armed");
    queue = [];
    batch.sort((a, b) => (a.el.compareDocumentPosition(b.el) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
    batch.forEach((item, index) => {
      if (motionQuery.matches) {
        settleStyles(item);
        return;
      }
      const delay = Math.min(index, lastStep) * stagger;
      item.el.style.setProperty("--site-motion-delay", `${delay}ms`);
      item.el.classList.add("site-motion-entered");
      item.state = "entering";
      item.timer = window.setTimeout(() => settleStyles(item), duration + delay + 80);
    });
  }

  function enter(item) {
    if (item.state !== "armed") return;
    queue.push(item);
    if (!queued) {
      queued = true;
      window.requestAnimationFrame(flush);
    }
  }

  // Off screen again. Not while focus is inside it.
  function leave(item) {
    queue = queue.filter((queuedItem) => queuedItem !== item);
    if (!live || item.el.contains(document.activeElement)) return;
    arm(item);
  }

  function showSection(section) {
    items.forEach((item) => {
      if (getSection(item.el) === section) settleStyles(item);
    });
  }

  const initialHashSection = targetFromHash();
  const focusedSection = getSection(document.activeElement);

  candidates.forEach((section) => {
    if (
      section.matches(".hero, .ai-code, [data-site-motion='skip']") ||
      protectedContent(section)
    ) return;

    const head = section.querySelector(":scope > .wrap > .section-head, :scope > .section-head, .section-head");
    if (!head) return;
    const container = head.parentElement;
    const content = [];
    [...container.children].forEach((child) => {
      if (child === head) return;
      const group = groupItems(child).filter((card) => !protectedContent(card.el));
      if (group.length) {
        content.push(...group);
      } else if (!protectedContent(child)) {
        content.push({ el: child, variant: "" });
      }
    });
    const targets = [...[...head.children].map((el) => ({ el, variant: "" })), ...content];
    if (!content.length || !targets.length) return;

    const showAtOnce = section === initialHashSection || section === focusedSection;
    targets.forEach((target) => {
      const item = { el: target.el, variant: target.variant, state: "settled", timer: 0 };
      items.set(target.el, item);
      if (!showAtOnce && !inViewport(target.el)) arm(item);
    });
  });

  observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      const item = items.get(entry.target);
      if (!item) return;
      if (entry.isIntersecting) enter(item);
      else leave(item);
    });
  }, { threshold: 0 });

  items.forEach((_item, el) => observer.observe(el));

  window.addEventListener("hashchange", () => {
    const section = targetFromHash();
    if (section) showSection(section);
  });
  main.addEventListener("focusin", (event) => {
    const section = getSection(event.target);
    if (section) showSection(section);
  });

  motionQuery.addEventListener?.("change", (event) => {
    if (!event.matches) return;
    live = false;
    queue = [];
    observer.disconnect();
    items.forEach((item) => settleStyles(item));
  });
}
