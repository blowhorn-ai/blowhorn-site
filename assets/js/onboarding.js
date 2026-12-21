// Platform-aware onboarding for /welcome/ (layouts/onboarding.html).
// Without this script all platform blocks remain visible and readable.
// With it: desktop macOS or Windows is selected automatically when recognized,
// mobile/iPadOS/Linux/unknown systems show the availability notice, and native
// radio controls let any visitor switch platforms manually.
(function () {
  "use strict";

  function detectOs(nav) {
    if (!nav) {
      return null;
    }
    if (nav.userAgentData && nav.userAgentData.mobile === true) {
      return null;
    }
    var platform = (nav.userAgentData && nav.userAgentData.platform) || nav.platform || "";
    var agent = nav.userAgent || "";
    if (/Android|iPhone|iPod|iPad/i.test(agent)) {
      return null;
    }
    // iPadOS Safari in desktop mode reports Macintosh / MacIntel with touch points > 1.
    if ((/Macintosh/i.test(agent) || /^MacIntel$/i.test(platform)) && Number(nav.maxTouchPoints) > 1) {
      return null;
    }
    if (/^win/i.test(platform) || /Windows NT/i.test(agent)) {
      return "windows";
    }
    if (/^mac/i.test(platform) || /Macintosh/i.test(agent)) {
      return "mac";
    }
    return null;
  }

  function initOnboarding(root, nav) {
    if (!root) {
      return null;
    }
    var controls = root.querySelector("[data-os-switch-controls]");
    var radios = Array.prototype.slice.call(root.querySelectorAll("[data-os-radio]"));
    var panels = Array.prototype.slice.call(root.querySelectorAll("[data-os-panel]"));
    var notice = root.querySelector("[data-os-notice]");

    if (!radios.length || !panels.length) {
      return { detectOs: detectOs };
    }

    var available = {};
    radios.forEach(function (radio) {
      available[radio.getAttribute("data-os-radio")] = true;
    });

    if (controls) {
      controls.classList.add("is-enhanced");
    }

    var detected = detectOs(nav);

    function select(os) {
      if (!available[os]) {
        os = radios[0].getAttribute("data-os-radio");
      }
      radios.forEach(function (radio) {
        radio.checked = radio.getAttribute("data-os-radio") === os;
      });
      panels.forEach(function (panel) {
        panel.hidden = panel.getAttribute("data-os-panel") !== os;
      });
    }

    radios.forEach(function (radio) {
      radio.addEventListener("change", function () {
        if (radio.checked) {
          select(radio.getAttribute("data-os-radio"));
        }
      });
    });

    if (detected && available[detected]) {
      if (notice) {
        notice.hidden = true;
      }
      select(detected);
    } else {
      if (notice) {
        notice.hidden = false;
      }
      select(radios[0].getAttribute("data-os-radio"));
    }

    return { detectOs: detectOs, select: select };
  }

  if (typeof document !== "undefined") {
    initOnboarding(
      document.querySelector("[data-onboarding]"),
      typeof window !== "undefined" ? window.navigator : null
    );
  }
})();
