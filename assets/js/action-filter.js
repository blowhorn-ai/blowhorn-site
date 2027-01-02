/* By-action filter for /integrations/ and the home platforms treatment.
   Without this file the chips are in-page links to #action-<id> sections.
   With it, chips filter the catalog cards and hide the stacked duplicates. */
(function () {
  function resolveId(valid, raw) {
    if (Object.prototype.hasOwnProperty.call(valid, raw)) return raw;
    if (raw === "reply" && Object.prototype.hasOwnProperty.call(valid, "comment")) return "comment";
    return null;
  }

  function apply(root, id) {
    var chips = Array.prototype.slice.call(root.querySelectorAll("[data-action-chip]"));
    var activeLabel = "";
    chips.forEach(function (chip) {
      var on = (chip.getAttribute("data-action-chip") || "") === id;
      chip.classList.toggle("is-on", on);
      if (chip.hasAttribute("data-action-chip")) {
        chip.setAttribute("aria-current", on ? "true" : "false");
      }
      if (on) {
        activeLabel = (chip.textContent || "").trim();
      }
    });
    var currentEl = root.querySelector("[data-action-current]");
    if (currentEl) {
      currentEl.textContent = activeLabel || "All";
    }
    var toggle = root.querySelector("[data-action-toggle]");
    if (toggle) {
      toggle.classList.toggle("has-active", id !== "");
    }
    root.querySelectorAll("[data-action-card]").forEach(function (card) {
      var actions = (card.getAttribute("data-actions") || "").split(/\s+/);
      var hit = !id || actions.indexOf(id) !== -1;
      card.hidden = !hit;
      var wrap = card.closest("li");
      if (wrap && wrap !== card) wrap.hidden = !hit;
    });
    // Hidden cards leave gaps in the deal; hand it out again to the visible ones (card-deal.js).
    window.blowhornCardDeal(root);
    root.querySelectorAll("[data-action-catalog]").forEach(function (section) {
      var visible = section.querySelectorAll("[data-action-card]:not([hidden])");
      section.hidden = id !== "" && visible.length === 0;
    });
    var catalog = root.querySelector("[data-action-card]");
    root.querySelectorAll("[data-action-group]").forEach(function (group) {
      if (catalog) {
        group.hidden = true;
        return;
      }
      group.hidden = id !== "" && group.getAttribute("data-action-group") !== id;
    });
  }

  function bind(root) {
    if (root.classList.contains("is-action-enhanced")) return;
    var chips = Array.prototype.slice.call(root.querySelectorAll("[data-action-chip]"));
    if (!chips.length) return;
    root.classList.add("is-action-enhanced");
    var nav = root.querySelector("[data-action-nav]");
    var toggle = root.querySelector("[data-action-toggle]");
    function setOpen(open) {
      if (!toggle) return;
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      if (nav) nav.classList.toggle("is-open", !!open);
    }
    if (toggle) {
      toggle.addEventListener("click", function () {
        setOpen(toggle.getAttribute("aria-expanded") !== "true");
      });
      if (nav) {
        nav.addEventListener("keydown", function (ev) {
          if (ev.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
            if (typeof ev.preventDefault === "function") ev.preventDefault();
            setOpen(false);
            if (typeof toggle.focus === "function") toggle.focus();
          }
        });
      }
      if (typeof document.addEventListener === "function") {
        document.addEventListener("click", function (ev) {
          if (toggle.getAttribute("aria-expanded") !== "true") return;
          if (nav && ev.target && typeof nav.contains === "function" && nav.contains(ev.target)) return;
          setOpen(false);
        });
      }
    }
    chips.forEach(function (chip) {
      chip.addEventListener("click", function (ev) {
        var id = chip.getAttribute("data-action-chip") || "";
        var wasOpen = toggle && toggle.getAttribute("aria-expanded") === "true";
        ev.preventDefault();
        apply(root, id);
        setOpen(false);
        if (wasOpen && ev.detail === 0 && typeof toggle.focus === "function") {
          toggle.focus();
        }
        if (id) {
          try {
            history.replaceState(null, "", "#" + "action-" + id);
          } catch (err) {}
        } else {
          try {
            history.replaceState(null, "", window.location.pathname + window.location.search);
          } catch (err) {}
        }
      });
    });
    // Reveal the full catalog before following a category link.
    document.querySelectorAll('[data-plat-panel="category"] a[href^="#cat-"]').forEach(function (link) {
      link.addEventListener("click", function (ev) {
        if (ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.altKey) return;
        apply(root, "");
        setOpen(false);
      });
    });
    var valid = {};
    chips.forEach(function (chip) {
      valid[chip.getAttribute("data-action-chip") || ""] = true;
    });
    var hash = (window.location.hash || "").replace(/^#/, "");
    var start = "";
    if (hash.indexOf("action-") === 0) {
      var resolvedStart = resolveId(valid, hash.slice("action-".length));
      start = resolvedStart !== null ? resolvedStart : "";
    }
    apply(root, start);
    window.addEventListener("hashchange", function () {
      var next = (window.location.hash || "").replace(/^#/, "");
      setOpen(false);
      if (next.indexOf("action-") === 0) {
        var resolvedNext = resolveId(valid, next.slice("action-".length));
        apply(root, resolvedNext !== null ? resolvedNext : "");
      } else if (!next || next === "integrations-title") {
        apply(root, "");
      } else if (next.indexOf("cat-") === 0) {
        var target = document.getElementById(next);
        if (target && root.contains(target)) {
          apply(root, "");
          target.scrollIntoView();
        }
      }
    });
  }

  document.querySelectorAll("[data-action-filter]").forEach(bind);
})();
