// Section reveals beyond the home page (blowhorn#5072 step 6): pricing,
// compare, versus and solutions sections settle in once as they scroll
// into view, on the home pattern (assets/js/home-reveal.js, DESIGN.md
// "Scroll reveals") without bundling Motion onto marketing pages. The
// section head staggers by 0.08s and lands a beat before the body;
// opacity and a 20px rise over about 0.65s, transform and opacity only.
// The hidden start is set here, never in CSS, so readers without the
// script, or who ask for less motion, see every section as drawn.
// Nothing already on screen is hidden. A hash jump or focus inside a
// hidden section shows it at once, with no animation.
(function () {
  var main = document.querySelector('main[data-reveal]');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!main || reduce || !('IntersectionObserver' in window) ||
      !('animate' in Element.prototype)) return;

  var ease = 'cubic-bezier(0.2, 0.7, 0.2, 1)';
  var duration = 650;
  var shift = 'translateY(20px)';
  var rest = 'translateY(0px)';
  var step = 80;
  var jobs = new Map();

  function sectionOf(node) {
    var el = node && node.nodeType === 1 ? node : null;
    while (el && el !== main) {
      if (el.tagName === 'SECTION') return el;
      el = el.parentElement;
    }
    return null;
  }

  function hashSection() {
    var hash = location.hash;
    if (hash.length < 2) return null;
    var id = hash.slice(1);
    try { id = decodeURIComponent(id); } catch (err) { /* keep the raw id */ }
    var el = document.getElementById(id);
    return el ? sectionOf(el) : null;
  }

  // Already on screen at run time: leave it painted. Hiding it would
  // flash and can hurt LCP. Transform and opacity never change layout.
  function onScreen(el) {
    var box = el.getBoundingClientRect();
    return box.bottom > 0 && box.top < window.innerHeight;
  }

  // Headline bits stagger on their own. Everything else in the section
  // follows one beat later. Ancestors of the head stay put, so a parent
  // opacity cannot flatten that stagger.
  function pieces(section) {
    var head = section.querySelector('.section-head');
    if (!head) return { head: [], rest: Array.prototype.slice.call(section.children) };
    var rest = [];
    var node = head;
    while (node && node !== section) {
      var parent = node.parentElement;
      if (!parent) break;
      Array.prototype.forEach.call(parent.children, function (child) {
        if (child !== node) rest.push(child);
      });
      node = parent;
    }
    return { head: Array.prototype.slice.call(head.children), rest: rest };
  }

  function clear(els) {
    els.forEach(function (el) {
      el.style.removeProperty('opacity');
      el.style.removeProperty('transform');
    });
  }

  function showNow(section) {
    var job = jobs.get(section);
    if (!job || job.done) return;
    job.done = true;
    job.anims.forEach(function (anim) { anim.cancel(); });
    clear(job.targets);
  }

  function play(section) {
    var job = jobs.get(section);
    if (!job || job.done || job.played) return;
    job.played = true;
    var frames = [
      { opacity: 0, transform: shift },
      { opacity: 1, transform: rest }
    ];
    function run(els, baseDelay) {
      els.forEach(function (el, i) {
        var anim = el.animate(frames, {
          duration: duration,
          delay: baseDelay + i * step,
          easing: ease,
          fill: 'backwards'
        });
        job.anims.push(anim);
        // Drop the inline hidden start once the motion lands: a leftover
        // transform still boxes descendants (sticky headers, hover).
        anim.onfinish = function () { clear([el]); };
        anim.oncancel = function () { clear([el]); };
      });
    }
    run(job.head, 0);
    run(job.rest, job.head.length * step);
    // Backstop: if a finish event is ever missed, nothing stays hidden.
    window.setTimeout(function () { showNow(section); },
      duration + (job.head.length + job.rest.length) * step + 100);
  }

  var jumped = hashSection();
  var focused = sectionOf(document.activeElement);
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      play(entry.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });

  main.querySelectorAll(
    'section.pricing-section, section.compare-section, section.agent-section'
  ).forEach(function (section) {
    if (section === jumped || section === focused || onScreen(section)) return;
    var part = pieces(section);
    var targets = part.head.concat(part.rest);
    if (!targets.length) return;
    targets.forEach(function (el) {
      el.style.opacity = '0';
      el.style.transform = shift;
    });
    jobs.set(section, {
      head: part.head, rest: part.rest, targets: targets,
      anims: [], done: false, played: false
    });
    observer.observe(section);
  });

  window.addEventListener('hashchange', function () {
    var section = hashSection();
    if (section) showNow(section);
  });
  main.addEventListener('focusin', function (event) {
    var section = sectionOf(event.target);
    if (section) showNow(section);
  });
})();
