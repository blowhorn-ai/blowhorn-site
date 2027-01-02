/* Offline search for the /docs/ section.
 *
 * From Docsy v0.14.3 assets/js/offline-search.js (Apache-2.0), itself
 * adapted from code by Matt Walters. Four changes from upstream:
 * - the attribution comment no longer names a blog URL, because a shipped
 *   script may not reference another host (see the privacy page);
 * - results render in an inline box under the search field instead of a
 *   Bootstrap popover, because Bootstrap's JavaScript is not shipped
 *   (same reason);
 * - loading and building the index waits for first use of the search
 *   field instead of running on page load. The index, the query, and the
 *   result entries are unchanged;
 * - results render on input, not on change: change fires as the field loses
 *   focus, which would replace a result while it is being clicked.
 */

(function ($) {
  'use strict';

  $(document).ready(function () {
    const $searchInput = $('.td-search input');
    if (!$searchInput.length) return;

    //
    // Register handler
    //

    let searchTimer = null;
    let latestSearch = null;
    let activeInput = null;
    let activeIndex = -1;
    let listboxSeq = 0;

    const containerFor = ($input) => {
      const $scope = $input && $input.closest ? $input.closest('.td-search') : null;
      return $scope && $scope.length ? $scope : null;
    };

    const resultsIn = ($input) => {
      const $scope = containerFor($input);
      if ($scope && typeof $scope.find === 'function') {
        const $scoped = $scope.find('.td-offline-search-results');
        if ($scoped.length) return $scoped;
      }
      return $('.td-offline-search-results');
    };

    const clearActiveOption = ($input) => {
      activeIndex = -1;
      if ($input && typeof $input.removeAttr === 'function') {
        $input.removeAttr('aria-activedescendant');
      }
    };

    const setExpanded = ($input, expanded) => {
      if ($input && typeof $input.attr === 'function') {
        $input.attr('aria-expanded', expanded ? 'true' : 'false');
      }
    };

    const initA11y = ($input) => {
      if (typeof $input.attr !== 'function') return;
      $input.attr({
        role: 'combobox',
        'aria-autocomplete': 'list',
        'aria-haspopup': 'listbox',
        'aria-expanded': 'false',
      });
    };

    initA11y($searchInput);

    const dismiss = ($input = activeInput) => {
      clearTimeout(searchTimer);
      latestSearch = null;
      clearActiveOption($input || $searchInput);
      setExpanded($input || $searchInput, false);
      resultsIn($input).remove();
      if (!$input || $input === activeInput) activeInput = null;
    };

    const showStatus = ($input, message) => {
      resultsIn($input).remove();
      clearActiveOption($input);
      setExpanded($input, true);
      activeInput = $input;
      const $box = $('<div>')
        .addClass('td-offline-search-results')
        .attr({ role: 'status', 'aria-live': 'polite' })
        .text(message);
      $input.after($box);
    };

    const optionElements = ($input) => {
      const $box = resultsIn($input);
      if (!$box.length || typeof $box.find !== 'function') return [];
      const $opts = $box.find('[role="option"]');
      return $opts.length ? Array.from($opts) : [];
    };

    const setActiveOption = ($input, nextIndex) => {
      const opts = optionElements($input);
      if (!opts.length) {
        clearActiveOption($input);
        return;
      }
      const count = opts.length;
      activeIndex = ((nextIndex % count) + count) % count;
      opts.forEach((el, idx) => {
        const selected = idx === activeIndex;
        el.setAttribute('aria-selected', selected ? 'true' : 'false');
        el.classList.toggle('is-active', selected);
        if (selected) {
          if (typeof $input.attr === 'function' && el.id) {
            $input.attr('aria-activedescendant', el.id);
          }
          if (typeof el.scrollIntoView === 'function') {
            el.scrollIntoView({ block: 'nearest' });
          }
        }
      });
    };

    $searchInput.on('input', (event) => {
      clearTimeout(searchTimer);
      const $target = $(event.target);
      searchTimer = setTimeout(() => {
        render($target);
      }, 150);
    });

    $searchInput.on('keydown', (event) => {
      const $target = $(event.target);
      const opts = optionElements($target);
      if (!opts.length) return;
      if (event.key === 'ArrowDown') {
        event.preventDefault();
        setActiveOption($target, activeIndex < 0 ? 0 : activeIndex + 1);
      } else if (event.key === 'ArrowUp') {
        event.preventDefault();
        setActiveOption($target, activeIndex < 0 ? opts.length - 1 : activeIndex - 1);
      } else if (event.key === 'Home') {
        event.preventDefault();
        setActiveOption($target, 0);
      } else if (event.key === 'End') {
        event.preventDefault();
        setActiveOption($target, opts.length - 1);
      } else if (event.key === 'Enter' && activeIndex >= 0 && opts[activeIndex]) {
        const link = opts[activeIndex].querySelector('a[href]');
        if (link) {
          event.preventDefault();
          link.click();
        }
      }
    });

    // Dismiss results on Escape or click outside, and focus on '/'.
    $(document).on('keydown', (event) => {
      if (event.key === 'Escape' && ($('.td-offline-search-results').length || latestSearch)) {
        const $current = activeInput || $searchInput;
        dismiss($current);
        if (typeof $current.blur === 'function') $current.blur();
        return;
      }
      if (
        event.key === '/' &&
        !event.metaKey &&
        !event.ctrlKey &&
        !event.altKey &&
        !$(event.target).is('input, textarea, select, [contenteditable="true"]')
      ) {
        if ($searchInput.length) {
          event.preventDefault();
          $searchInput.first().trigger('focus');
        }
      }
    });

    $(document).on('click', (event) => {
      if (
        ($('.td-offline-search-results').length || latestSearch) &&
        !$(event.target).closest('.td-offline-search-results, .td-search').length
      ) {
        dismiss();
      }
    });

    // Prevent reloading page by enter key on sidebar search.
    $searchInput.closest('form').on('submit', () => {
      return false;
    });

    //
    // Lunr
    //

    let idx = null; // Lunr index
    const resultDetails = new Map(); // Will hold the data for the search results (titles and summaries)

    let indexRequest = null;

    const ensureIndex = ($target = $searchInput) => {
      if (indexRequest) return;
      const src = $target.data('offline-search-index-json-src') || $searchInput.data('offline-search-index-json-src');
      indexRequest = Promise.resolve($.ajax(src))
        .then((data) => {
          if (!Array.isArray(data)) {
            throw new TypeError('Offline search index must be an array');
          }
          idx = lunr(function () {
            this.ref('ref');

            // If you added more searchable fields to the search index, list them here.
            // Here you can specify searchable fields to the search index - e.g. individual toxonomies for you project
            // With "boost" you can add weighting for specific (default weighting without boost: 1)
            this.field('title', { boost: 5 });
            this.field('categories', { boost: 3 });
            this.field('tags', { boost: 3 });
            // this.field('projects', { boost: 3 }); // example for an individual toxonomy called projects
            this.field('description', { boost: 2 });
            this.field('body');

            data.forEach((doc) => {
              this.add(doc);

              resultDetails.set(doc.ref, {
                title: doc.title,
                excerpt: doc.excerpt,
              });
            });
          });
          if (latestSearch) render(latestSearch);
        })
        .catch((error) => {
          indexRequest = null;
          console.error('Offline search failed:', error);
          if (latestSearch) {
            showStatus(latestSearch, "Search couldn't load. Type again to retry.");
          }
        });
    };

    const render = ($targetSearchInput) => {
      //
      // Dispose existing results
      //

      resultsIn($targetSearchInput).remove();
      clearActiveOption($targetSearchInput);

      //
      // Search
      //

      const searchQuery = $targetSearchInput.val();
      latestSearch = searchQuery ? $targetSearchInput : null;
      if (!searchQuery) {
        setExpanded($targetSearchInput, false);
        activeInput = null;
        return;
      }
      if (idx === null) {
        showStatus($targetSearchInput, 'Loading search...');
        ensureIndex($targetSearchInput);
        return;
      }

      const allResults = idx.query((q) => {
        const tokens = lunr.tokenizer(searchQuery.toLowerCase());
        tokens.forEach((token) => {
          const queryString = token.toString();
          q.term(queryString, {
            boost: 100,
          });
          q.term(queryString, {
            wildcard:
              lunr.Query.wildcard.LEADING | lunr.Query.wildcard.TRAILING,
            boost: 10,
          });
          q.term(queryString, {
            editDistance: 2,
          });
        });
      });
      const results = allResults.slice(
        0,
        $targetSearchInput.data('offline-search-max-results')
      );

      //
      // Make result html
      //

      const listboxId = `td-offline-search-results-${++listboxSeq}`;
      const $box = $('<div>')
        .addClass('td-offline-search-results')
        .attr({ id: listboxId, role: 'listbox', 'aria-label': 'Search results' });
      if (typeof $targetSearchInput.attr === 'function') {
        $targetSearchInput.attr({ 'aria-controls': listboxId, 'aria-expanded': 'true' });
      }
      activeInput = $targetSearchInput;

      const headerText =
        allResults.length > results.length
          ? `Search results (showing ${results.length} of ${allResults.length})`
          : `Search results (${allResults.length})`;

      $box.append(
        $('<div>')
          .css({
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            marginBottom: '1em',
          })
          .append(
            $('<span>')
              .attr({ role: 'status', 'aria-live': 'polite' })
              .text(headerText)
              .css({ fontWeight: 'bold' })
          )
          .append(
            $('<button>')
              .attr({ type: 'button', 'aria-label': 'Close search results' })
              .addClass('td-offline-search-results__close')
              .text('\u00d7')
              .on('click', () => {
                $targetSearchInput.val('');
                dismiss($targetSearchInput);
                if (typeof $targetSearchInput.trigger === 'function') {
                  $targetSearchInput.trigger('focus');
                }
              })
          )
      );

      const topOffset = Math.max(
        0,
        ($targetSearchInput.offset()?.top || 0) - ($(window).scrollTop() || 0) + 180
      );
      const $searchResultBody = $('<div>').css({
        maxHeight: `max(160px, calc(100vh - ${topOffset}px))`,
        overflowY: 'auto',
      });
      $box.append($searchResultBody);

      if (results.length === 0) {
        $searchResultBody.append(
          $('<p>').text(`No results found for query "${searchQuery}"`)
        );
      } else {
        const baseHref = $targetSearchInput.data('offline-search-base-href') || $searchInput.data('offline-search-base-href') || '/';
        results.forEach((r, idx) => {
          const doc = resultDetails.get(r.ref);
          if (!doc) return;
          const href = baseHref + r.ref.replace(/^\//, '');

          const $entry = $('<div>')
            .addClass('mt-4 td-offline-search-result')
            .attr({
              id: `${listboxId}-opt-${idx}`,
              role: 'option',
              'aria-selected': 'false',
            });

          $entry.append(
            $('<small>').addClass('d-block text-body-secondary').text(r.ref)
          );

          $entry.append(
            $('<a>')
              .addClass('d-block')
              .css({
                fontSize: '1.2rem',
              })
              .attr('href', href)
              .text(doc.title)
          );

          $entry.append($('<p>').text(doc.excerpt));

          $searchResultBody.append($entry);
        });
      }

      $targetSearchInput.after($box);
    };

    $searchInput.on('focus', (event) => {
      const $target = $(event.target);
      ensureIndex($target);
      // Open results stay as they are: rebuilding them here could replace the
      // result being clicked when the window regains focus.
      if ($target.val() && !resultsIn($target).length) render($target);
    });
  });
})(jQuery);

;
// Docs menu for /docs/ pages (DESIGN.md, "Docs navigation on narrow
// screens"). Bootstrap's collapse plugin is not shipped (its bundle names
// documentation hosts, which the privacy page forbids), so the "Docs menu"
// disclosure button is wired here: one class, no dependency. Below the
// docs shell breakpoint the skin shows #td-section-nav only while it
// carries .show; from 992px it is always shown and the button is hidden.
// Opening scrolls the current page into view inside the bounded panel;
// Escape closes it and returns focus to the button; widening past the
// breakpoint resets it to closed.
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState !== 'loading') {
      fn();
    } else {
      document.addEventListener('DOMContentLoaded', fn);
    }
  }

  ready(function () {
    var button = document.querySelector('.td-sidebar__toggle');
    var nav = document.getElementById('td-section-nav');
    if (!button || !nav) {
      return;
    }
    function revealCurrent() {
      var current = nav.querySelector('a.td-sidebar-link.active, a[aria-current="page"]');
      if (!current) {
        return;
      }
      // Scroll the panel only, never the page: offsets are measured against
      // the panel, which the skin positions while it is open.
      var top = current.getBoundingClientRect().top - nav.getBoundingClientRect().top + nav.scrollTop;
      nav.scrollTop = Math.max(0, top - nav.clientHeight / 3);
    }
    function setOpen(open) {
      nav.classList.toggle('show', open);
      button.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) {
        revealCurrent();
      }
    }
    button.addEventListener('click', function () {
      setOpen(!nav.classList.contains('show'));
    });
    function closeOnEscape(event) {
      if (event.key !== 'Escape' || !nav.classList.contains('show')) {
        return;
      }
      event.preventDefault();
      setOpen(false);
      button.focus();
    }
    button.addEventListener('keydown', closeOnEscape);
    nav.addEventListener('keydown', closeOnEscape);
    // Close the mobile drawer when clicking outside it, following a link
    // inside it, or moving keyboard focus out to the rest of the page.
    document.addEventListener('click', function (event) {
      if (!nav.classList.contains('show')) {
        return;
      }
      var target = event.target;
      if (!target) {
        return;
      }
      if (button.contains(target)) {
        return;
      }
      if (nav.contains(target)) {
        if (target.closest && target.closest('a[href]') &&
            !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
          setOpen(false);
        }
        return;
      }
      setOpen(false);
    });
    document.addEventListener('focusin', function (event) {
      if (!nav.classList.contains('show')) {
        return;
      }
      var target = event.target;
      if (target && !nav.contains(target) && !button.contains(target)) {
        setOpen(false);
      }
    });
    // From the shell breakpoint up the nav is always shown and the button is
    // gone: drop the open state so a window widened with the menu open does
    // not keep a stale aria-expanded, and narrows again to a closed menu.
    if (window.matchMedia) {
      var wide = window.matchMedia('(min-width: 992px)');
      var onWide = function () {
        if (wide.matches) {
          setOpen(false);
        }
      };
      if (wide.addEventListener) {
        wide.addEventListener('change', onWide);
      } else if (wide.addListener) {
        wide.addListener(onWide);
      }
    }
  });

  // On this page, inline (layouts/_partials/docs-toc-inline.html): following
  // a link closes the disclosure, so the reader lands on the section, not on
  // an open list.
  ready(function () {
    var inline = document.querySelector('.docs-toc-inline');
    if (!inline) {
      return;
    }
    inline.addEventListener('click', function (event) {
      var target = event.target;
      if (target && target.closest && target.closest('a[href^="#"]')) {
        inline.open = false;
      }
    });
  });

  // Table of contents collapse (layouts/_partials/toc.html): the toggle
  // in the TOC header collapses the whole TOC column to a rail so the
  // content takes the width; the choice persists across docs pages.
  ready(function () {
    var wrap = document.querySelector('.docs-wrap');
    var btn = document.querySelector('[data-toc-toggle]');
    if (!wrap || !btn) {
      return;
    }
    var label = btn.querySelector('.td-toc-toggle__label');
    var collapsed = false;
    try {
      collapsed = window.localStorage.getItem('blowhorn-toc-collapsed') === '1';
    } catch (e) { /* private mode: session-only state is fine */ }
    function apply(state) {
      wrap.classList.toggle('toc-collapsed', state);
      btn.setAttribute('aria-expanded', state ? 'false' : 'true');
      if (label) {
        label.textContent = state ? 'Show table of contents' : 'Hide table of contents';
      }
    }
    apply(collapsed);
    btn.addEventListener('click', function () {
      collapsed = !collapsed;
      try {
        window.localStorage.setItem('blowhorn-toc-collapsed', collapsed ? '1' : '0');
      } catch (e) { /* the toggle still works for this page */ }
      apply(collapsed);
    });
    window.addEventListener('storage', function (event) {
      if (event.key !== 'blowhorn-toc-collapsed') {
        return;
      }
      collapsed = event.newValue === '1';
      apply(collapsed);
    });
  });

  // Collapsible sections in the sidebar tree (layouts/_partials/sidebar-tree.html):
  // each chevron button shows or hides the list it controls.
  ready(function () {
    var folds = document.querySelectorAll('.td-sidebar-fold');
    Array.prototype.forEach.call(folds, function (fold) {
      fold.addEventListener('click', function () {
        var list = document.getElementById(fold.getAttribute('aria-controls'));
        if (!list) {
          return;
        }
        var open = fold.getAttribute('aria-expanded') !== 'true';
        fold.setAttribute('aria-expanded', open ? 'true' : 'false');
        list.hidden = !open;
      });
    });
  });

  // Table of contents scroll awareness:
  // When at the top of the page (y = 0), the "Top of page" link remains hidden
  // even on hover. Once scrolled down, .is-scrolled is added to .docs-toc so
  // the link appears on hover.
  ready(function () {
    var toc = document.querySelector('.docs-toc');
    var topLink = document.querySelector('.td-toc-title__link');
    if (!toc) {
      return;
    }
    var threshold = 100;
    var ticking = false;
    function updateScroll() {
      var scrolled = window.pageYOffset > threshold;
      toc.classList.toggle('is-scrolled', scrolled);
      ticking = false;
    }
    window.addEventListener('scroll', function () {
      if (!ticking) {
        window.requestAnimationFrame(updateScroll);
        ticking = true;
      }
    }, { passive: true });
    updateScroll();

    if (topLink) {
      topLink.addEventListener('click', function (e) {
        e.preventDefault();
        var reduce = false;
        try {
          reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        } catch (err) {}
        window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, '', window.location.pathname + window.location.search);
        }
      });
    }
  });
})();

;
// Copy to clipboard for anything a reader might run.
// 1. Terminal code cards (layouts/_partials/code-card.html): copies the code
//    only. "$" prompts (.term-ps) are dropped; sample-output cards have no
//    button at all.
// 2. Inline `blowhorn ...` commands in prose get a small copy button, and
//    so does any inline command a layout marks with data-copy (such as
//    `npx blowhorn-axi` on /download/), which this pattern cannot tell from
//    a name.
// Pattern after layer5io/docs click-to-copy.js (Apache-2.0).
(function () {
  var ICON = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" focusable="false"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h8"/></svg>';

  function fallbackCopy(text) {
    if (!document.body || typeof document.execCommand !== 'function') {
      return Promise.reject(new Error('copy failed'));
    }
    var active = document.activeElement;
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    ta.style.pointerEvents = 'none';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try {
      ok = document.execCommand('copy');
    } catch (_) {
      ok = false;
    }
    document.body.removeChild(ta);
    if (active && typeof active.focus === 'function') {
      active.focus({ preventScroll: true });
    }
    return ok ? Promise.resolve() : Promise.reject(new Error('copy failed'));
  }

  function copyText(text) {
    if (typeof navigator !== 'undefined' && navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
      try {
        return Promise.resolve(navigator.clipboard.writeText(text)).catch(function () {
          return fallbackCopy(text);
        });
      } catch (_) {
        return fallbackCopy(text);
      }
    }
    return fallbackCopy(text);
  }

  function textOf(node) {
    var clone = node.cloneNode(true);
    clone.querySelectorAll('.term-ps').forEach(function (n) { n.remove(); });
    return clone.textContent.replace(/\s+$/, '') + '\n';
  }

  function wire(btn, getText, label, status, failureNotice) {
    var timer;
    btn.addEventListener('click', function () {
      clearTimeout(timer);
      copyText(getText()).then(function () {
        btn.classList.add('is-copied');
        btn.classList.remove('is-copy-failed');
        if (label) label.textContent = 'Copied';
        if (failureNotice) failureNotice.hidden = true;
        status.textContent = 'Copied';
      }, function () {
        btn.classList.remove('is-copied');
        btn.classList.add('is-copy-failed');
        if (label) label.textContent = 'Copy failed';
        if (failureNotice) failureNotice.hidden = false;
        status.textContent = 'Copy failed. Select the text and copy it manually.';
      }).then(function () {
        clearTimeout(timer);
        timer = setTimeout(function () {
          btn.classList.remove('is-copied', 'is-copy-failed');
          if (label) label.textContent = 'Copy';
          if (failureNotice) failureNotice.hidden = true;
          status.textContent = '';
        }, 2200);
      });
    });
  }

  document.querySelectorAll('.term').forEach(function (card) {
    var btn = card.querySelector('.term-copy');
    var code = card.querySelector('pre code') || card.querySelector('pre');
    var status = card.querySelector('.term-status');
    if (!btn || !code || !status) return;
    btn.hidden = false;
    wire(btn, function () { return textOf(code); }, btn.querySelector('.term-copy-text'), status);
  });

  document.querySelectorAll('main :not(pre) > code, .td-content :not(pre) > code').forEach(function (code) {
    if (code.dataset.copyWired) return;
    code.dataset.copyWired = '1';
    var cmd = code.textContent.trim();
    var marked = code.hasAttribute('data-copy');
    if ((!marked && !/^blowhorn [a-z]/.test(cmd)) || /[<>]|\.\.\./.test(cmd)) return;
    if (code.closest('a, h1, h2, h3, h4, h5, h6, button, summary, .term')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'code-copy-inline';
    btn.setAttribute('aria-label', 'Copy command: ' + cmd);
    btn.innerHTML = ICON;
    var failureNotice = document.createElement('span');
    failureNotice.className = 'caption code-copy-feedback';
    failureNotice.textContent = ' Copy failed';
    failureNotice.hidden = true;
    failureNotice.setAttribute('aria-hidden', 'true');
    var status = document.createElement('span');
    status.className = 'visually-hidden';
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    code.insertAdjacentElement('afterend', btn);
    btn.insertAdjacentElement('afterend', failureNotice);
    // Keep the absolute-positioned live region out of scrollable code tables.
    document.body.appendChild(status);
    wire(btn, function () { return cmd; }, null, status, failureNotice);
  });
})();

;
/* WAI-ARIA tabs. Without this file every pane stays visible (stacked) and
   the tablist is in-page links. With it: one pane, arrow keys, and a shared
   localStorage key so picking CLI on one set switches every set in the group. */
(function () {
  var STORAGE_KEY = "blowhorn-tab-surface";

  function panelsOf(root) {
    return Array.prototype.slice.call(root.querySelectorAll("[data-tab-panel]"));
  }

  function tabsOf(root) {
    return Array.prototype.slice.call(root.querySelectorAll("[data-tab]"));
  }

  function select(root, id, persist) {
    var tabs = tabsOf(root);
    var panels = panelsOf(root);
    var match = false;
    panels.forEach(function (panel) {
      if (panel.getAttribute("data-tab-panel") === id) match = true;
    });
    if (!match) id = panels.length ? panels[0].getAttribute("data-tab-panel") : id;
    tabs.forEach(function (tab) {
      var on = tab.getAttribute("data-tab") === id;
      tab.classList.toggle("is-on", on);
      tab.setAttribute("aria-selected", on ? "true" : "false");
      tab.setAttribute("tabindex", on ? "0" : "-1");
    });
    panels.forEach(function (panel) {
      var on = panel.getAttribute("data-tab-panel") === id;
      panel.hidden = !on;
    });
    if (persist) {
      var group = root.getAttribute("data-tabs-group");
      if (group) {
        try {
          window.localStorage.setItem(STORAGE_KEY + ":" + group, id);
        } catch (err) {}
        document.querySelectorAll("[data-tabs-group]").forEach(function (other) {
          if (other !== root && other.getAttribute("data-tabs-group") === group) {
            select(other, id, false);
          }
        });
      }
    }
  }

  function decodeHash() {
    var raw = (window.location.hash || "").replace(/^#/, "");
    if (!raw) return "";
    try {
      return decodeURIComponent(raw);
    } catch (err) {
      return raw;
    }
  }

  function applyHash(root, hash) {
    if (!hash) return false;
    var prefix = root.getAttribute("data-tabs-id") || "";
    if (prefix && hash.indexOf(prefix + "-") === 0) {
      var direct = hash.slice(prefix.length + 1);
      var hasTab = tabsOf(root).some(function (t) { return t.getAttribute("data-tab") === direct; });
      if (hasTab) {
        select(root, direct, false);
        return true;
      }
    }
    var target = typeof document.getElementById === "function" ? document.getElementById(hash) : null;
    if (!target) return false;
    var panels = panelsOf(root);
    for (var i = 0; i < panels.length; i++) {
      if (panels[i].contains && panels[i].contains(target)) {
        var wasHidden = panels[i].hidden;
        select(root, panels[i].getAttribute("data-tab-panel"), false);
        if (wasHidden && typeof target.scrollIntoView === "function") {
          target.scrollIntoView();
        }
        return true;
      }
    }
    return false;
  }

  /* The tab layouts/_partials/tabs.html marked is-on: the first available
     surface, or the template's fallback when every surface is a placeholder. */
  function markedTab(tabs) {
    for (var i = 0; i < tabs.length; i++) {
      if (tabs[i].classList.contains("is-on")) return tabs[i].getAttribute("data-tab");
    }
    return tabs.length ? tabs[0].getAttribute("data-tab") : "";
  }

  function saved(group) {
    if (!group) return "";
    try {
      return window.localStorage.getItem(STORAGE_KEY + ":" + group) || "";
    } catch (err) {
      return "";
    }
  }

  function enhance(root) {
    var tabs = tabsOf(root);
    var panels = panelsOf(root);
    if (!tabs.length || !panels.length) return;
    root.classList.add("is-enhanced");
    var list = root.querySelector(".tabs-list");
    if (list) list.setAttribute("role", "tablist");
    tabs.forEach(function (tab, index) {
      var id = tab.getAttribute("data-tab");
      tab.setAttribute("role", "tab");
      tab.setAttribute("aria-controls", root.getAttribute("data-tabs-id") + "-" + id);
      tab.addEventListener("click", function (ev) {
        ev.preventDefault();
        select(root, id, true);
      });
      tab.addEventListener("keydown", function (ev) {
        var next = index;
        if (ev.key === "ArrowRight" || ev.key === "ArrowDown") next = (index + 1) % tabs.length;
        else if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") next = (index - 1 + tabs.length) % tabs.length;
        else if (ev.key === "Home") next = 0;
        else if (ev.key === "End") next = tabs.length - 1;
        else return;
        ev.preventDefault();
        tabs[next].focus();
        select(root, tabs[next].getAttribute("data-tab"), true);
      });
    });
    panels.forEach(function (panel) {
      panel.setAttribute("role", "tabpanel");
      var id = panel.getAttribute("data-tab-panel");
      var tab = tabs.filter(function (t) { return t.getAttribute("data-tab") === id; })[0];
      if (tab && tab.id) panel.setAttribute("aria-labelledby", tab.id);
    });
    var group = root.getAttribute("data-tabs-group");
    var initial = saved(group);
    select(root, initial || markedTab(tabs), false);
    applyHash(root, decodeHash());
  }

  var roots = Array.prototype.slice.call(document.querySelectorAll("[data-tabs]"));
  roots.forEach(enhance);

  if (roots.length && typeof window.addEventListener === "function") {
    window.addEventListener("hashchange", function () {
      var hash = decodeHash();
      if (!hash) return;
      roots.forEach(function (root) { applyHash(root, hash); });
    });
    window.addEventListener("storage", function (event) {
      if (!event || !event.key || event.key.indexOf(STORAGE_KEY + ":") !== 0 || !event.newValue) return;
      var group = event.key.slice((STORAGE_KEY + ":").length);
      roots.forEach(function (root) {
        if (root.getAttribute("data-tabs-group") === group) {
          select(root, event.newValue, false);
        }
      });
    });
  }
})();

;
/* Docs all-actions table (layouts/_partials/action-table.html). Without
   this file the table is plain and every row shows. With it: the filter bar
   appears (action type and platform dropdowns, both built from data), and
   the Action and Platform headers become buttons that sort ascending, then
   descending (aria-sort tells which). */
(function () {
  document.querySelectorAll("[data-action-table]").forEach(function (root) {
    var form = root.querySelector("[data-action-table-filters]");
    var tbody = root.querySelector("tbody");
    var count = root.querySelector("[data-action-table-count]");
    var empty = root.querySelector("[data-action-table-empty]");
    if (!form || !tbody) return;
    var rows = Array.prototype.slice.call(tbody.rows);
    var action = form.querySelector('[data-filter="action"]');
    var platform = form.querySelector('[data-filter="platform"]');
    var total = rows.length;
    form.hidden = false;
    root.classList.add("is-enhanced");

    function filter() {
      var a = action.value;
      var p = platform.value;
      var shown = 0;
      rows.forEach(function (row) {
        var hit = (!p || row.getAttribute("data-platform") === p) &&
          (!a || row.getAttribute("data-action") === a);
        row.hidden = !hit;
        if (hit) shown += 1;
      });
      if (count) count.textContent = "Showing " + shown + " of " + total;
      if (empty) empty.hidden = shown !== 0;
    }

    var heads = Array.prototype.slice.call(root.querySelectorAll("thead th[data-sort]"));
    function sortBy(key, dir) {
      var sorted = rows.slice().sort(function (a, b) {
        var x = a.getAttribute("data-k-" + key);
        var y = b.getAttribute("data-k-" + key);
        var c = x.localeCompare(y);
        if (c === 0) c = Number(a.getAttribute("data-order")) - Number(b.getAttribute("data-order"));
        else if (dir === "descending") c = -c;
        return c;
      });
      sorted.forEach(function (row) { tbody.appendChild(row); });
      heads.forEach(function (th) {
        if (th.getAttribute("data-sort") === key) th.setAttribute("aria-sort", dir);
        else th.removeAttribute("aria-sort");
      });
    }
    heads.forEach(function (th) {
      var key = th.getAttribute("data-sort");
      var button = document.createElement("button");
      button.type = "button";
      button.className = "action-table-sort";
      button.textContent = th.textContent;
      th.textContent = "";
      th.appendChild(button);
      button.addEventListener("click", function () {
        var next = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
        sortBy(key, next);
      });
    });

    action.addEventListener("change", filter);
    platform.addEventListener("change", filter);
    filter();
  });
})();

;
/* Maximize, Full screen and note tooltips for every internal table
   (layouts/_partials/cmp-tools.html, on every internal page; the public docs
   load this bundle without the dialog, so nothing runs there). Behaviors:
   - Note tooltips: status cells keep only their symbol; the note that the
     CSV keeps in a "<provider> notes" column (or the caveat after an em
     dash in the cell) rides on the symbol in data-note and shows here on
     hover or keyboard focus, positioned clear of the table's scroll
     regions. Inside the expanded dialog the tooltip moves into the
     dialog so it paints in the dialog's top layer.
   - Raw HTML tables: the templates put a Maximize button (cmp-bar.html)
     above the tables they render. A table written as HTML, in a page's
     Markdown or in a standalone report, gets the same block here.
   - Maximize: a block's Maximize button clones its table region into the
     dialog; the dialog's own button toggles full screen. */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState !== 'loading') {
      fn();
    } else {
      document.addEventListener('DOMContentLoaded', fn);
    }
  }

  ready(function () {
    var tip = document.getElementById('cmp-tip');
    var dialog = document.getElementById('cmp-dialog');
    if (!tip || !dialog) {
      return;
    }
    var body = dialog.querySelector('.cmp-dialog-body');
    var current = null;

    function show(el) {
      var note = el.getAttribute('data-note');
      if (!note) {
        return;
      }
      current = el;
      var host = document.body;
      if (document.fullscreenElement && document.fullscreenElement.contains(el)) {
        host = document.fullscreenElement;
      } else if (dialog.open && dialog.contains(el)) {
        host = dialog;
      }
      if (tip.parentNode !== host) {
        host.appendChild(tip);
      }
      tip.textContent = note;
      tip.hidden = false;
      var r = el.getBoundingClientRect();
      var x = r.left + r.width / 2 - tip.offsetWidth / 2;
      x = Math.min(Math.max(8, x), window.innerWidth - tip.offsetWidth - 8);
      var y = r.top - tip.offsetHeight - 10;
      if (y < 8) {
        y = r.bottom + 10;
      }
      tip.style.left = x + 'px';
      tip.style.top = y + 'px';
    }

    function hide() {
      tip.hidden = true;
      current = null;
    }

    function notedTarget(node) {
      return node && node.closest ? node.closest('[data-note]') : null;
    }

    document.addEventListener('mouseover', function (e) {
      var el = notedTarget(e.target);
      if (el) {
        if (el !== current) {
          show(el);
        }
      } else if (current) {
        hide();
      }
    });
    document.addEventListener('mouseout', function (e) {
      if (current && !current.contains(e.relatedTarget) && notedTarget(e.relatedTarget) !== current) {
        hide();
      }
    });
    document.addEventListener('focusin', function (e) {
      var el = notedTarget(e.target);
      if (el) {
        show(el);
      }
    });
    document.addEventListener('focusout', function () {
      hide();
    });
    document.addEventListener('scroll', hide, true);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        hide();
      }
    });

    // The scroll box a raw table already sits in (a <div> holding nothing
    // else), or a new one around the table.
    function regionFor(table) {
      var parent = table.parentElement;
      if (parent.tagName === 'DIV' && parent.children.length === 1) {
        return parent;
      }
      var region = document.createElement('div');
      region.className = 'table-scroll';
      region.tabIndex = 0;
      region.setAttribute('role', 'group');
      region.setAttribute('aria-label', 'Table');
      parent.insertBefore(region, table);
      region.appendChild(table);
      return region;
    }

    // The same bar as layouts/_partials/cmp-bar.html.
    function addMaximize(table) {
      var region = regionFor(table);
      var block = document.createElement('div');
      block.setAttribute('data-cmp-block', '');
      region.parentNode.insertBefore(block, region);
      region.setAttribute('data-cmp-region', '');
      var bar = document.createElement('div');
      bar.className = 'cmp-bar';
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'cmp-btn';
      button.setAttribute('data-cmp-maximize', '');
      button.setAttribute('aria-label', 'Maximize the table');
      button.textContent = 'Maximize';
      bar.appendChild(button);
      block.appendChild(bar);
      block.appendChild(region);
      // A page's own CSS may hide the region (the asset catalog's grid
      // view does); the button goes and comes back with it.
      new ResizeObserver(function () {
        bar.style.display = region.getClientRects().length ? '' : 'none';
      }).observe(region);
    }

    document.querySelectorAll('table').forEach(function (table) {
      if (!table.closest('[data-cmp-region]') && !table.parentElement.closest('table')) {
        addMaximize(table);
      }
    });

    // A copy of the region for the dialog: without the rows the page's
    // filters hide, without ids (they would repeat the page's), and inside
    // empty copies of the classed boxes around it, so CSS scoped to them
    // still applies.
    function copyOf(region) {
      var copy = region.cloneNode(true);
      var rows = region.querySelectorAll('tr');
      copy.querySelectorAll('tr').forEach(function (row, i) {
        if (!rows[i].getClientRects().length) {
          row.remove();
        }
      });
      copy.removeAttribute('id');
      copy.querySelectorAll('[id]').forEach(function (el) {
        el.removeAttribute('id');
      });
      // The image lightbox opens under the dialog, so it stays off here.
      copy.querySelectorAll('img').forEach(function (img) {
        img.setAttribute('data-modal', 'false');
      });
      if (region.closest('.docs-page')) {
        for (var box = region.parentElement; !box.matches('.docs-page'); box = box.parentElement) {
          if (box.matches('div[class], section[class]')) {
            var scope = box.cloneNode(false);
            scope.removeAttribute('id');
            scope.setAttribute('data-cmp-scope', '');
            scope.appendChild(copy);
            copy = scope;
          }
        }
      }
      return copy;
    }

    document.addEventListener('click', function (e) {
      var maxBtn = e.target.closest ? e.target.closest('[data-cmp-maximize]') : null;
      if (maxBtn) {
        var block = maxBtn.closest('[data-cmp-block]');
        var region = block ? block.querySelector('[data-cmp-region]') : null;
        if (region && dialog.showModal) {
          body.innerHTML = '';
          body.appendChild(copyOf(region));
          hide();
          dialog.showModal();
        }
        return;
      }
      if (e.target.closest && e.target.closest('[data-cmp-close]')) {
        dialog.close();
        return;
      }
      // A link to a place on this page (a feature's own anchor, a report's
      // assumption) leaves the dialog, so the reader sees where it lands.
      if (dialog.open && e.target.closest && e.target.closest('.cmp-dialog-body a[href^="#"]')) {
        dialog.close();
        return;
      }
      if (e.target.closest && e.target.closest('[data-cmp-fs]')) {
        // Full screen targets the dialog's inner wrapper: a <dialog>
        // itself is not a valid full-screen element in Chrome.
        var inner = document.getElementById('cmp-dialog-inner');
        if (document.fullscreenElement) {
          document.exitFullscreen();
        } else if (inner && inner.requestFullscreen) {
          inner.requestFullscreen();
        }
      }
    });
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) {
        dialog.close();
      }
    });
    dialog.addEventListener('close', function () {
      body.innerHTML = '';
      hide();
      if (document.fullscreenElement) {
        document.exitFullscreen();
      }
    });
  });
})();

;
/* Copy Hugo's rendered Markdown, with source links and accessible copy feedback.
   Pages without a Markdown output use the inline source. */

(function (root) {
  function resolveRelativeLinks(md, pageUrl) {
    if (!pageUrl) return md;
    let base;
    try {
      base = new URL(pageUrl);
    } catch (_) {
      return md;
    }

    const lines = md.split("\n");
    let inFence = false;
    let fenceChar = "";

    return lines
      .map(function (line) {
        const fenceMatch = line.match(/^\s*(`{3,}|~{3,})/);
        if (fenceMatch) {
          const ch = fenceMatch[1][0];
          if (!inFence) {
            inFence = true;
            fenceChar = ch;
          } else if (ch === fenceChar) {
            inFence = false;
            fenceChar = "";
          }
          return line;
        }
        if (inFence) return line;

        return line.replace(/(!?\[[^\]]*\]\()([^)\s]+)([^)]*\))/g, function (match, prefix, href, suffix) {
          if (/^(?:[a-z][a-z0-9+.-]*:|#|\/\/)/i.test(href)) {
            return match;
          }
          try {
            const resolved = new URL(href, base).toString();
            return prefix + resolved + suffix;
          } catch (_) {
            return match;
          }
        });
      })
      .join("\n");
  }

  function stripHugoShortcodes(md) {
    let out = md;
    // Remove Hugo template comments: {{/* ... */}}
    out = out.replace(/\{\{\/\*[\s\S]*?\*\/\}\}/g, "");
    // Unwrap paired shortcodes keeping inner content: {{< name ... >}}...{{< /name >}}
    out = out.replace(/\{\{[<%]\s*([a-zA-Z0-9_-]+)(?:\s[^%>]*)?[%>]\}\}([\s\S]*?)\{\{[<%]\s*\/\1\s*[%>]\}\}/g, function (_, _name, inner) {
      return inner.trim();
    });
    // Remove standalone shortcodes: {{< name ... >}} or {{% name ... %}}
    out = out.replace(/\{\{[<%][\s\S]*?[%>]\}\}/g, "");
    // Collapse excess blank lines created by stripped shortcodes
    out = out.replace(/\n{3,}/g, "\n\n");
    return out.trim();
  }

  function cleanMarkdown(raw, opts) {
    const options = opts || {};
    const title = (options.title || "").trim();
    const pageUrl = (options.pageUrl || "").trim();
    const llmsUrl = (options.llmsUrl || "").trim();

    let body = String(raw || "").trim();
    if (!options.rendered) body = stripHugoShortcodes(body);
    body = resolveRelativeLinks(body, pageUrl);

    const heading = body.match(/^#[\t ]+\S[^\n]*/);
    if (heading) body = body.slice(heading[0].length).trimStart();
    const metaLines = [];
    if (pageUrl) metaLines.push("> Source: " + pageUrl);
    if (llmsUrl) metaLines.push("> LLM docs index: " + llmsUrl);

    const parts = [];
    if (heading) parts.push(heading[0].trimEnd());
    else if (title) parts.push("# " + title);
    if (metaLines.length) parts.push(metaLines.join("\n"));
    if (body) parts.push(body);
    return parts.join("\n\n") + "\n";
  }

  function fallbackCopy(text) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    ta.style.pointerEvents = "none";
    // Selecting the textarea takes focus, and removing it would drop focus to the body.
    const focused = document.activeElement;
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (_) {
      ok = false;
    }
    document.body.removeChild(ta);
    if (focused) focused.focus({ preventScroll: true });
    return ok ? Promise.resolve() : Promise.reject(new Error("copy failed"));
  }

  function copyText(text) {
    if (typeof navigator !== "undefined" && navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () {
        return fallbackCopy(text);
      });
    }
    return fallbackCopy(text);
  }

  async function loadMarkdown(url) {
    const response = await fetch(url, { mode: "same-origin" });
    if (!response.ok || /^text\/html\b/i.test(response.headers.get("Content-Type") || "")) {
      throw new Error("Could not load the Markdown output");
    }
    const text = await response.text();
    if (!text.trim()) throw new Error("The Markdown output is empty");
    return text;
  }

  async function copyRenderedMarkdown(markdown) {
    if (typeof ClipboardItem === "function" && navigator.clipboard?.write) {
      // Start the write inside the click so browsers that require user activation
      // can accept the content once the Markdown request finishes.
      const data = markdown.then(text => new Blob([text], { type: "text/plain" }));
      try {
        await Promise.all([data, navigator.clipboard.write([new ClipboardItem({ "text/plain": data })])]);
        return;
      } catch (_) {
        await data;
      }
    }
    return copyText(await markdown);
  }

  function initCopyMarkdown() {
    if (typeof document === "undefined") return;
    const btn = document.querySelector("[data-copy-markdown]");
    if (!btn) return;
    const sourceUrl = btn.getAttribute("data-md-source");
    const sourceEl = document.querySelector("[data-copy-markdown-source]");
    if (!sourceUrl && !sourceEl) return;

    const labelEl = btn.querySelector("[data-copy-markdown-label]");
    const statusEl = document.querySelector("[data-copy-markdown-status]");
    const defaultLabel = labelEl ? labelEl.textContent : "Copy as Markdown";
    let resetTimer = null;
    let copying = false;
    let cachedMarkdown;

    btn.addEventListener("click", async function () {
      if (copying) return;
      copying = true;
      if (resetTimer) clearTimeout(resetTimer);
      btn.removeAttribute("data-state");
      if (labelEl) labelEl.textContent = "Copying...";
      if (statusEl) statusEl.textContent = "";
      const options = {
        title: btn.getAttribute("data-md-title") || "",
        pageUrl: btn.getAttribute("data-md-url") || window.location.href,
        llmsUrl: btn.getAttribute("data-llms-url") || "",
        rendered: Boolean(sourceUrl)
      };
      try {
        if (cachedMarkdown) {
          await copyText(cachedMarkdown);
        } else if (sourceUrl) {
          const markdown = loadMarkdown(sourceUrl).then(function (text) {
            cachedMarkdown = cleanMarkdown(text, options);
            return cachedMarkdown;
          });
          await copyRenderedMarkdown(markdown);
        } else {
          await copyText(cleanMarkdown(JSON.parse(sourceEl.textContent), options));
        }
        btn.setAttribute("data-state", "copied");
        if (labelEl) labelEl.textContent = "Copied!";
        if (statusEl) statusEl.textContent = "Copied page as Markdown.";
      } catch (_) {
        btn.setAttribute("data-state", "error");
        if (labelEl) labelEl.textContent = "Copy failed";
        if (statusEl) statusEl.textContent = "Could not load or copy the Markdown.";
      } finally {
        copying = false;
        resetTimer = setTimeout(function () {
          btn.removeAttribute("data-state");
          if (labelEl) labelEl.textContent = defaultLabel;
          if (statusEl) statusEl.textContent = "";
        }, 2000);
      }
    });
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { cleanMarkdown, stripHugoShortcodes, resolveRelativeLinks };
  }
  if (root) {
    root.__blowhornCopyMarkdown = { cleanMarkdown, stripHugoShortcodes, resolveRelativeLinks };
  }
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", initCopyMarkdown);
    } else {
      initCopyMarkdown();
    }
  }
})(typeof globalThis !== "undefined" ? globalThis : this);

;
/* Mark the current heading in both renderings of the docs contents list. */
(function () {
  'use strict';
  if (typeof document === 'undefined') return;
  const sections = new Map();
  const links = document.querySelectorAll('#TableOfContents a[href^="#"], .docs-toc-inline__list a[href^="#"]');
  for (const link of links) {
    let id;
    try { id = decodeURIComponent(link.getAttribute('href').slice(1)); } catch { continue; }
    const heading = document.getElementById(id);
    if (!heading) continue;
    if (!sections.has(heading)) sections.set(heading, []);
    sections.get(heading).push(link);
  }
  if (!sections.size) return;
  let active = null;
  let scheduled = false;
  const update = () => {
    scheduled = false;
    const readingLine = Math.min(window.innerHeight / 4, 160);
    let current = null;
    let nearest = -Infinity;
    for (const heading of sections.keys()) {
      const top = heading.getBoundingClientRect().top;
      if (top <= readingLine && top >= nearest) {
        current = heading;
        nearest = top;
      }
    }
    if (current === active) return;
    if (active) for (const link of sections.get(active)) link.removeAttribute('aria-current');
    active = current;
    if (active) for (const link of sections.get(active)) link.setAttribute('aria-current', 'location');
  };
  const schedule = () => {
    if (scheduled) return;
    scheduled = true;
    window.requestAnimationFrame(update);
  };
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  window.addEventListener('hashchange', schedule);
  window.addEventListener('pageshow', schedule);
  schedule();
})();
