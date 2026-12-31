// Cookie notice and Google Consent Mode v2 (layouts/_partials/consent.html,
// layouts/_partials/analytics.html). The head has already queued
// consent 'default' (everything denied), 'js' and 'config'. This script asks
// once, remembers the answer in localStorage, and loads gtag.js only after
// the reader accepts. A change in another tab applies the same choice here.
// No third-party library.
//
// The automatic notice dismisses itself on the reader's first scroll or
// after six seconds on screen, whichever comes first, sinking back down the
// way it rose (assets/css/site.css, consent-out). Dismissal is not a choice:
// nothing is remembered, so the notice asks again on the next visit. It does
// not dismiss itself while it has focus or the pointer is over it, and starts
// over once both have left. A notice
// the reader opened on purpose (Trust Center, Cookie preferences) stays
// until they choose.
(function () {
  var KEY = 'blowhorn-consent';
  // data/docs_events.json storage_key: the first touch docs-attribution.js
  // keeps for the session goes with the consent.
  var ATTRIBUTION = 'blowhorn-docs-attribution';
  var AUTO_DISMISS_MS = 6000;
  var LEAVE_MS = 200; // must match the consent-out animation in site.css
  var self = document.currentScript;
  var id = self && self.getAttribute('data-ga-id');
  var notice = document.getElementById('consent');
  var opener = null;
  var loaded = false;
  var autoTimer = null;
  var leaving = false;
  var leaveEpoch = 0;
  var automatic = false;
  var hovered = false;

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function remember(value) {
    try { localStorage.setItem(KEY, value); } catch (e) { /* private mode: ask again next visit */ }
  }

  function load() {
    if (loaded || !id) return;
    loaded = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.appendChild(s);
  }

  function grant() {
    window.gtag('consent', 'update', { analytics_storage: 'granted' });
    load();
    // assets/js/docs-attribution.js starts its capture and events from here.
    document.dispatchEvent(new CustomEvent('blowhorn:consent', { detail: 'granted' }));
  }

  function clearAttribution() {
    try { sessionStorage.removeItem(ATTRIBUTION); } catch (e) { /* private mode */ }
  }

  function deny() {
    window.gtag('consent', 'update', { analytics_storage: 'denied' });
    clearAttribution();
  }

  function reducedMotion() {
    return typeof window.matchMedia === 'function' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function disarmAutoDismiss() {
    if (autoTimer !== null) { clearTimeout(autoTimer); autoTimer = null; }
    window.removeEventListener('scroll', autoDismiss);
  }

  function armAutoDismiss() {
    disarmAutoDismiss();
    autoTimer = setTimeout(autoDismiss, AUTO_DISMISS_MS);
    window.addEventListener('scroll', autoDismiss, { once: true, passive: true });
  }

  function hasFocus() {
    return notice.contains(document.activeElement);
  }

  function autoDismiss() {
    if (!automatic || hovered || hasFocus()) return;
    hide();
  }

  // Focus or the pointer left: give the automatic notice a fresh countdown.
  function rearmAutoDismiss() {
    if (automatic && !notice.hidden && !leaving) armAutoDismiss();
  }

  function focusMain() {
    var main = document.querySelector('main');
    if (!main) return;
    if (!main.hasAttribute('tabindex')) {
      main.setAttribute('tabindex', '-1');
      main.addEventListener('blur', function () { main.removeAttribute('tabindex'); }, { once: true });
    }
    main.focus({ preventScroll: true });
  }

  function finishHide() {
    if (!notice) return;
    var hadFocus = hasFocus();
    notice.hidden = true;
    notice.classList.remove('is-leaving');
    leaving = false;
    hovered = false;
    if (opener) { opener.focus(); opener = null; }
    else if (hadFocus) focusMain();
  }

  function hide() {
    if (!notice || notice.hidden || leaving) return;
    disarmAutoDismiss();
    if (reducedMotion()) { finishHide(); return; }
    leaving = true;
    notice.classList.add('is-leaving');
    var epoch = ++leaveEpoch;
    var done = false;
    function finish() {
      if (done || epoch !== leaveEpoch) return;
      done = true;
      finishHide();
    }
    notice.addEventListener('animationend', finish, { once: true });
    // If the animation never runs, or its event never fires, hide anyway.
    setTimeout(finish, LEAVE_MS + 50);
  }

  function show(from) {
    if (!notice) return;
    leaveEpoch++; // cancel any dismissal still in flight
    notice.classList.remove('is-leaving');
    leaving = false;
    opener = from || null;
    automatic = !from;
    notice.hidden = false;
    if (from) notice.querySelector('.consent-button').focus();
    // Only the automatic notice dismisses itself. A notice the reader
    // opened on purpose stays until they choose.
    if (automatic) armAutoDismiss();
  }

  function applyConsent(value) {
    if (value === 'granted') {
      if (!loaded) grant();
    } else {
      deny();
      // gtag.js can't be unloaded; a reload drops it after a withdrawal.
      // The stored choice may already have changed in another tab.
      if (loaded) { window.location.reload(); return; }
    }
    if (value) hide();
  }

  function choose(value) {
    remember(value);
    applyConsent(value);
  }

  if (typeof window.gtag !== 'function') return;

  if (stored() === 'granted') grant();
  else clearAttribution();

  // localStorage is shared across tabs, but the loaded tag and session
  // attribution belong to this page. Revoke them in every open tab too.
  window.addEventListener('storage', function (event) {
    if (event.key !== KEY && event.key !== null) return;
    try { if (event.storageArea !== localStorage) return; } catch (e) { return; }
    // A queued grant must not load analytics after a later withdrawal.
    if (event.newValue === 'granted' && stored() !== 'granted') return;
    applyConsent(event.newValue);
  });

  // Reconcile pages restored from the back-forward cache that were frozen
  // when the choice changed.
  window.addEventListener('pageshow', function (event) {
    if (!event.persisted) return;
    var value = stored();
    if (value || loaded) applyConsent(value);
    else clearAttribution();
  });

  if (notice) {
    notice.addEventListener('click', function (event) {
      var target = event.target.closest('[data-consent]');
      if (target) choose(target.getAttribute('data-consent'));
    });
    notice.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') choose('denied');
    });
    notice.addEventListener('pointerenter', function () { hovered = true; });
    notice.addEventListener('pointerleave', function () { hovered = false; rearmAutoDismiss(); });
    notice.addEventListener('focusout', rearmAutoDismiss);
  }

  document.addEventListener('click', function (event) {
    var target = event.target.closest('[data-consent-open]');
    if (target) { event.preventDefault(); show(target); }
  });

  if (!stored()) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () { notice = document.getElementById('consent'); show(); });
    } else {
      show();
    }
  }
})();
