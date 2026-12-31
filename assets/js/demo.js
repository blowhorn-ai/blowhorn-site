/* The /demo/ simulation, Major-led. Client-side only: the queue lives in
   this page, nothing is posted, and nothing leaves the browser. The General
   briefs the launch, reacts when the visitor picks a formation or loads the
   queue, and calls each post out as it goes. The tabs component
   (assets/js/tabs.js, bundled with this file) owns the formation picker;
   this file watches which tab it selects. */
(function () {
  "use strict";

  var SENDERS = {
    "muster": ["Desk rig", "Laptop", "Studio box"],
    "battalion-map": ["Desk rig (HQ)", "Laptop (Unit 02)", "Studio box (Unit 03)"],
    "one-thunder": ["You", "Designer", "Engineer"],
    "call-to-arms": ["Enlist", "Muster", "Rally", "Thunder"]
  };
  var FORMATION_LINES = {
    "muster": "Every recruit in line. Each post goes out from the next in the roll call.",
    "battalion-map": "Squad on the map, every unit reporting in turn.",
    "one-thunder": "Many voices, one thunder. The crew speaks as one.",
    "call-to-arms": "One recruit to a full squad. Four beats: Enlist, Muster, Rally, Thunder."
  };
  var LAUNCH_WAITING = "No rounds yet. Load the queue, then I sound the call.";
  var LAUNCH_READY = "Queue is loaded. Say the word and I sound the call.";
  var LAUNCH_START = "Sounding the call. Stand by.";
  var LAUNCH_EMPTY = "No rounds in the queue, recruit. Load a post first.";
  var LAUNCH_DONE = "All posts out. That is how you launch. Dismissed.";
  var QUEUE_EMPTY = "Queue is empty, recruit. Load a round.";
  var QUEUE_PULLED = "Round pulled. The queue adjusts.";
  var ALREADY_QUEUED = "That post is already in the queue";
  var SLOT_MINUTES = 90;
  var STEP_MS = 1100;
  var MIN_SLOTS = 3;

  var tabsRoot = document.querySelector('[data-tabs-id="demo-machine"]');
  var board = document.querySelector("[data-demo-board]");
  var emptyNote = document.querySelector("[data-demo-empty]");
  var runButton = document.querySelector("[data-demo-run]");
  var resetButton = document.querySelector("[data-demo-reset]");
  var summary = document.querySelector("[data-demo-summary]");
  var form = document.querySelector("[data-demo-form]");
  var formStatus = form ? form.querySelector("[data-demo-form-status]") : null;
  var pickName = document.querySelector("[data-demo-pick-name]");
  var pickLine = document.querySelector("[data-demo-pick-line]");
  var pickBubble = document.getElementById("demo-major-pick");
  var queueBubble = document.getElementById("demo-major-queue");
  var launchBubble = document.getElementById("demo-major-launch");
  if (!tabsRoot || !board || !runButton || !resetButton) return;

  var queue = [];
  var timers = [];
  var running = false;
  var completed = false;
  var runId = 0;
  var lastFormation = selectedFormation();
  var duplicateKey = null;

  function reducedMotion() {
    return window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  function setMajor(bubble, text) {
    if (!bubble) return;
    var span = bubble.querySelector(".bubble-text");
    if (span) span.textContent = text;
    else bubble.textContent = text;
  }

  function selectedFormation() {
    var on = tabsRoot.querySelector("[data-tab].is-on");
    if (on) return on.getAttribute("data-tab");
    var first = tabsRoot.querySelector("[data-tab]");
    return first ? first.getAttribute("data-tab") : "muster";
  }

  function formationName(id) {
    var pane = document.getElementById("demo-machine-" + id);
    if (!pane) return id;
    var h = pane.querySelector("h3");
    return h ? h.textContent : id;
  }

  function formationHeadline(id) {
    var pane = document.getElementById("demo-machine-" + id);
    if (!pane) return "";
    var p = pane.querySelector("p");
    return p ? p.textContent : "";
  }

  function senders() {
    return SENDERS[selectedFormation()] || SENDERS.muster;
  }

  function slotTime(index) {
    var start = new Date();
    start.setDate(start.getDate() + 1);
    start.setHours(9, 0, 0, 0);
    var at = new Date(start.getTime() + index * SLOT_MINUTES * 60000);
    return new Intl.DateTimeFormat("en-US", {
      weekday: "short", hour: "numeric", minute: "2-digit"
    }).format(at);
  }

  function keyOf(platform, text) {
    return platform + "\n" + text;
  }

  function queueLine(n) {
    if (n === 0) return QUEUE_EMPTY;
    if (n === 1) return "First round in the chamber. Good. Load more or sound the call.";
    if (n === 2) return "Second round loaded. The queue is forming up.";
    if (n === 3) return "Third round loaded. That is a launch worth sounding.";
    return "Round " + n + " loaded. The queue holds " + n + ".";
  }

  function launchLine(index) {
    if (index === 0) return "First post away. Clean launch.";
    if (index === 1) return "Second front reporting. Keep it moving.";
    if (index === 2) return "Third post out. The line holds.";
    return "Post " + (index + 1) + " away. Still clean.";
  }

  function sampleButton(key) {
    var buttons = document.querySelectorAll("[data-demo-add]");
    for (var i = 0; i < buttons.length; i++) {
      if (keyOf(buttons[i].getAttribute("data-demo-platform"), buttons[i].getAttribute("data-demo-text")) === key) {
        return buttons[i];
      }
    }
    return null;
  }

  function renderBoard() {
    board.innerHTML = "";
    var rows = Math.max(queue.length, MIN_SLOTS);
    var from = senders();
    for (var i = 0; i < rows; i++) {
      var li = document.createElement("li");
      var time = document.createElement("b");
      time.textContent = slotTime(i);
      li.appendChild(time);
      li.appendChild(document.createTextNode(" · "));
      if (i < queue.length) {
        var item = queue[i];
        li.appendChild(document.createTextNode(item.platform + " · " + item.text + " · "));
        var sender = document.createElement("span");
        sender.className = "muted";
        sender.textContent = "from " + from[i % from.length];
        li.appendChild(sender);
        li.appendChild(document.createTextNode(" · "));
        var status = document.createElement("b");
        status.textContent = "Queued";
        status.setAttribute("data-demo-status", String(i));
        li.appendChild(status);
        li.appendChild(document.createTextNode(" "));
        var remove = document.createElement("button");
        remove.type = "button";
        remove.textContent = "Remove";
        remove.disabled = running;
        remove.setAttribute("data-demo-remove", keyOf(item.platform, item.text));
        li.appendChild(remove);
      } else {
        li.appendChild(document.createTextNode("Empty slot"));
      }
      board.appendChild(li);
    }
    if (emptyNote) emptyNote.hidden = queue.length > 0;
  }

  function setStatus(index, text) {
    var cell = board.querySelector('[data-demo-status="' + index + '"]');
    if (cell) cell.textContent = text;
  }

  function setTabsLocked(locked) {
    tabsRoot.querySelectorAll("[data-tab]").forEach(function (tab) {
      if (locked) tab.setAttribute("aria-disabled", "true");
      else tab.removeAttribute("aria-disabled");
    });
  }

  function setAddingDisabled(disabled) {
    document.querySelectorAll("[data-demo-add]").forEach(function (button) {
      if (queue.some(function (q) {
        return keyOf(q.platform, q.text) === keyOf(button.getAttribute("data-demo-platform"), button.getAttribute("data-demo-text"));
      })) return;
      button.disabled = disabled;
    });
    if (form) {
      var controls = form.querySelectorAll("textarea, select, button");
      controls.forEach(function (control) { control.disabled = disabled; });
    }
    board.querySelectorAll("[data-demo-remove]").forEach(function (button) {
      button.disabled = disabled;
    });
    setTabsLocked(disabled);
  }

  function setFormStatus(message, duplicate) {
    duplicateKey = duplicate || null;
    if (!formStatus) return;
    formStatus.textContent = message || "";
    formStatus.hidden = !message;
  }

  function isUsableTarget(el) {
    if (!el || el.disabled || el.hidden) return false;
    if (el.getAttribute && el.getAttribute("aria-disabled") === "true") return false;
    if (el.closest && el.closest("[hidden]")) return false;
    return true;
  }

  function nextAddFocusTarget(button) {
    var buttons = Array.prototype.slice.call(document.querySelectorAll("[data-demo-add]"));
    var idx = buttons.indexOf(button);
    var i;
    for (i = idx + 1; i < buttons.length; i++) {
      if (isUsableTarget(buttons[i])) return buttons[i];
    }
    for (i = 0; i < idx; i++) {
      if (isUsableTarget(buttons[i])) return buttons[i];
    }
    if (isUsableTarget(runButton)) return runButton;
    var customText = document.getElementById("demo-custom-text");
    if (isUsableTarget(customText)) return customText;
    if (isUsableTarget(resetButton)) return resetButton;
    return null;
  }

  function addToQueue(platform, text) {
    if (running) return;
    var item = { platform: platform, text: text };
    var key = keyOf(platform, text);
    if (queue.some(function (q) { return keyOf(q.platform, q.text) === key; })) return false;
    completed = false;
    setFormStatus("");
    queue.push(item);
    var button = sampleButton(key);
    var wasFocused = button && document.activeElement === button;
    if (button) {
      button.disabled = true;
      button.textContent = "Added to queue";
    }
    if (summary) summary.textContent = "";
    setMajor(queueBubble, queueLine(queue.length));
    setMajor(launchBubble, LAUNCH_READY);
    renderBoard();
    if (wasFocused) {
      var target = nextAddFocusTarget(button);
      if (target) target.focus();
    }
    return true;
  }

  function removeFromQueue(key) {
    if (running) return;
    // Rebuilding the board drops the focused button, so remember its row.
    var focused = document.activeElement;
    var row = focused && focused.getAttribute && focused.getAttribute("data-demo-remove") === key
      ? Array.prototype.indexOf.call(board.querySelectorAll("[data-demo-remove]"), focused)
      : -1;
    completed = false;
    if (key === duplicateKey) setFormStatus("");
    queue = queue.filter(function (q) { return keyOf(q.platform, q.text) !== key; });
    var button = sampleButton(key);
    if (button) {
      button.disabled = false;
      button.textContent = "Add to queue";
    }
    if (summary) summary.textContent = "";
    setMajor(queueBubble, queue.length ? QUEUE_PULLED : QUEUE_EMPTY);
    setMajor(launchBubble, queue.length ? LAUNCH_READY : LAUNCH_WAITING);
    renderBoard();
    if (row < 0) return;
    // The next post moved into this row; after the last row, take the previous.
    var left = board.querySelectorAll("[data-demo-remove]");
    var target = left[Math.min(row, left.length - 1)] || document.getElementById("demo-custom-text");
    if (target) target.focus();
  }

  function clearTimers() {
    timers.forEach(function (t) { window.clearTimeout(t); });
    timers = [];
  }

  function runSimulation() {
    if (running) return;
    if (!queue.length) {
      setMajor(launchBubble, LAUNCH_EMPTY);
      if (summary) summary.textContent = "Add at least one post to your queue first.";
      return;
    }
    clearTimers();
    var myRun = ++runId;
    var launchedFormation = selectedFormation();
    completed = false;
    running = true;
    // aria-disabled, not disabled, so the focused button keeps focus.
    runButton.setAttribute("aria-disabled", "true");
    renderBoard();
    setAddingDisabled(true);
    setMajor(launchBubble, LAUNCH_START);
    if (summary) summary.textContent = "";
    var step = reducedMotion() ? 200 : STEP_MS;
    var rows = queue.length;
    for (var i = 0; i < rows; i++) {
      (function (index) {
        timers.push(window.setTimeout(function () {
          if (myRun !== runId || !running) return;
          setStatus(index, "Posting…");
        }, index * step));
        timers.push(window.setTimeout(function () {
          if (myRun !== runId || !running) return;
          setStatus(index, "Posted ✓");
          setMajor(launchBubble, launchLine(index));
        }, index * step + Math.floor(step / 2)));
      })(i);
    }
    timers.push(window.setTimeout(function () {
      if (myRun !== runId || !running) return;
      running = false;
      completed = true;
      runButton.removeAttribute("aria-disabled");
      setAddingDisabled(false);
      setMajor(launchBubble, LAUNCH_DONE);
      var platforms = {};
      queue.forEach(function (q) { platforms[q.platform] = true; });
      var nPlatforms = Object.keys(platforms).length;
      if (summary) {
        summary.textContent = "Posted " + queue.length + (queue.length === 1 ? " post" : " posts") +
          " across " + nPlatforms + (nPlatforms === 1 ? " platform" : " platforms") +
          " as " + formationName(launchedFormation) +
          ". This was a simulation: nothing was sent, and nothing left your browser.";
      }
    }, rows * step));
  }

  function resetDemo() {
    runId += 1;
    clearTimers();
    running = false;
    completed = false;
    runButton.removeAttribute("aria-disabled");
    queue = [];
    document.querySelectorAll("[data-demo-add]").forEach(function (button) {
      button.disabled = false;
      button.textContent = "Add to queue";
    });
    if (form) {
      form.reset();
      var controls = form.querySelectorAll("textarea, select, button");
      controls.forEach(function (control) { control.disabled = false; });
    }
    setTabsLocked(false);
    setFormStatus("");
    if (summary) summary.textContent = "";
    setMajor(queueBubble, QUEUE_EMPTY);
    setMajor(launchBubble, LAUNCH_WAITING);
    syncFormation(true);
    renderBoard();
  }

  function syncFormation(force) {
    var id = selectedFormation();
    if (!force && id === lastFormation) return;
    lastFormation = id;
    if (pickName) pickName.textContent = formationName(id);
    if (pickLine) pickLine.textContent = formationHeadline(id);
    setMajor(pickBubble, FORMATION_LINES[id] || FORMATION_LINES.muster);
    if (completed) {
      completed = false;
      if (summary) summary.textContent = "";
      setMajor(launchBubble, queue.length ? LAUNCH_READY : LAUNCH_WAITING);
      renderBoard();
    } else if (queue.length && !running) {
      renderBoard();
    }
  }

  function blockTabInteraction(event) {
    if (!running) return;
    var tab = event.target && event.target.closest ? event.target.closest("[data-tab]") : null;
    if (!tab) return;
    if (event.type === "keydown") {
      var k = event.key;
      if (k !== "Enter" && k !== " " && k !== "ArrowLeft" && k !== "ArrowRight" && k !== "ArrowUp" && k !== "ArrowDown" && k !== "Home" && k !== "End") {
        return;
      }
    }
    event.preventDefault();
    event.stopImmediatePropagation();
  }

  document.querySelectorAll("[data-demo-add]").forEach(function (button) {
    button.addEventListener("click", function () {
      addToQueue(button.getAttribute("data-demo-platform"), button.getAttribute("data-demo-text"));
    });
  });

  board.addEventListener("click", function (event) {
    var key = event.target && event.target.getAttribute ? event.target.getAttribute("data-demo-remove") : null;
    if (key) removeFromQueue(key);
  });

  if (form) {
    var customInput = document.getElementById("demo-custom-text");
    if (customInput) {
      customInput.addEventListener("input", function () {
        if (duplicateKey || customInput.value.trim()) setFormStatus("");
      });
    }
    var customPlatform = document.getElementById("demo-custom-platform");
    if (customPlatform) {
      customPlatform.addEventListener("change", function () {
        if (duplicateKey) setFormStatus("");
      });
    }
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      if (running) return;
      var text = document.getElementById("demo-custom-text");
      var platform = document.getElementById("demo-custom-platform");
      if (!text || !platform) return;
      var value = text.value.trim();
      if (!value) {
        setFormStatus("Write the post first, then add it to the queue.");
        text.focus();
        return;
      }
      if (addToQueue(platform.value, value) === false) {
        setFormStatus(ALREADY_QUEUED, keyOf(platform.value, value));
      } else {
        text.value = "";
      }
      text.focus();
    });
  }

  runButton.addEventListener("click", runSimulation);
  resetButton.addEventListener("click", resetDemo);

  tabsRoot.addEventListener("click", blockTabInteraction, true);
  tabsRoot.addEventListener("keydown", blockTabInteraction, true);

  if (window.MutationObserver) {
    var observer = new MutationObserver(function () { syncFormation(false); });
    observer.observe(tabsRoot, { attributes: true, subtree: true, attributeFilter: ["class", "aria-selected"] });
  }
  tabsRoot.addEventListener("click", function () {
    window.setTimeout(function () { syncFormation(false); }, 0);
  });

  syncFormation(true);
  renderBoard();
})();
