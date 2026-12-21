// The platforms stage (layouts/_partials/home/platforms-stage.html, data/
// integrations.json stage). The server renders one card per supported
// platform, the first one showing, and a hidden row of platform logos. This
// script turns the row into tabs (arrow keys, Home and End move between them)
// and marks the per-platform strip row (home/plat-highlight.html) of the card
// on show with aria-current.
//
// With motion allowed and IntersectionObserver available, the stage advances
// one platform every data-plat-seconds while about half of it is in view,
// starting from the first platform each time it comes into view. Pause
// motion holds it; picking a platform holds it on that platform. Under prefers-reduced-motion nothing
// advances on its own and Pause motion stays hidden, but the tabs work.
(function () {
  var fig = document.querySelector('[data-plat-stage]');
  if (!fig) return;
  var rail = fig.querySelector('[data-plat-rail]');
  var tabs = Array.prototype.slice.call(fig.querySelectorAll('[data-plat-tab]'));
  var cards = Array.prototype.slice.call(fig.querySelectorAll('[data-plat-card]'));
  var rows = Array.prototype.slice.call(fig.querySelectorAll('[data-plat-index]'));
  var btn = fig.querySelector('[data-plat-stage-pause]');
  if (!rail || !tabs.length || tabs.length !== cards.length) return;

  var PAUSE_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
  var PLAY_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><polygon points="6,4 20,12 6,20"/></svg>';

  var current = -1;
  function show(i) {
    var n = tabs.length;
    i = ((i % n) + n) % n;
    if (i === current) return;
    current = i;
    tabs.forEach(function (t, j) {
      t.setAttribute('aria-selected', j === i ? 'true' : 'false');
      t.tabIndex = j === i ? 0 : -1;
    });
    cards.forEach(function (c, j) { c.hidden = j !== i; });
    rows.forEach(function (r, j) {
      if (j === i) r.setAttribute('aria-current', 'true');
      else r.removeAttribute('aria-current');
    });
  }

  rail.setAttribute('role', 'tablist');
  rail.setAttribute('aria-label', 'Platforms');
  tabs.forEach(function (t) { t.setAttribute('role', 'tab'); });
  cards.forEach(function (c, j) {
    c.setAttribute('role', 'tabpanel');
    c.setAttribute('aria-labelledby', tabs[j].id);
  });
  rail.hidden = false;
  show(0);

  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  var motion = !reduce && 'IntersectionObserver' in window;

  var held = false;
  var inView = false;
  var timer = null;
  var seconds = parseFloat(fig.getAttribute('data-plat-seconds'));
  if (!isFinite(seconds) || seconds <= 0) seconds = 2.5;

  function stop() {
    if (timer !== null) { clearInterval(timer); timer = null; }
  }
  function sync() {
    if (motion && inView && !held) {
      if (timer === null) timer = setInterval(function () { show(current + 1); }, seconds * 1000);
    } else {
      stop();
    }
  }
  function hold(on) {
    held = on;
    if (btn) {
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      btn.setAttribute('aria-label', on ? 'Play motion' : 'Pause motion');
      btn.innerHTML = on ? PLAY_ICON : PAUSE_ICON;
    }
    sync();
  }

  tabs.forEach(function (t, j) {
    t.addEventListener('click', function () {
      show(j);
      if (motion) hold(true);
    });
    t.addEventListener('keydown', function (e) {
      var next = null;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = current + 1;
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') next = current - 1;
      else if (e.key === 'Home') next = 0;
      else if (e.key === 'End') next = tabs.length - 1;
      if (next === null) return;
      e.preventDefault();
      show(next);
      tabs[current].focus();
      if (motion) hold(true);
    });
  });

  if (motion) {
    var stage = fig.querySelector('.plat-stage') || fig;
    if (btn) {
      btn.hidden = false;
      btn.addEventListener('click', function () { hold(!held); });
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var visible = e.isIntersecting && e.intersectionRatio >= 0.5;
        if (visible && !inView && !held) show(0);
        inView = visible;
      });
      sync();
    }, { threshold: [0, 0.5] });
    io.observe(stage);
  }

  if (typeof globalThis !== 'undefined') {
    globalThis.BlowhornPlatformsStage = {
      show: show,
      current: function () { return current; },
      advancing: function () { return timer !== null; },
    };
  }
})();
