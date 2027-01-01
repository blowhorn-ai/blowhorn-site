---
title: "Watch, pause or take over a run in Chrome"
description: "Open the Blowhorn side panel to see what Blowhorn is doing in Chrome, pause or stop it, and take over for a sign-in or a check."
weight: 185
---


When Blowhorn works in your Google Chrome through the extension, the Blowhorn side
panel shows what it is doing and lets you stop it, pause it, or take the tab
over for a sign-in or an are-you-human check. Nothing is added to the pages
Blowhorn works on: the panel is part of Chrome, beside the page.

## Open the panel

Click the Blowhorn button in Chrome's toolbar. The side panel opens on the
right of the window. If you do not see the button, open the extensions menu
(the puzzle piece) and pin Blowhorn. While a run is working, the panel stays
closed on the tab Blowhorn is using, so open it from another tab; it is back on
that tab when Blowhorn needs you, when it asks whether to keep working, when you
take over, and when the run ends.

With nothing running the heading reads **Standing by** and the line under it
reads "Blowhorn's work shows here." The bar at the bottom is always there, in
the same order: **Stop**, **Pause**, and **Take over**. With nothing running,
**Stop** and **Pause** are disabled and the right-hand button reads **New
activity**. Click it to start an activity for the page you are on; **Back**
returns to **Standing by**. Below the run, **This Google Chrome profile** shows whether
this profile is linked and ready, as the toolbar button did before (see
[Install the Chrome extension](/docs/how-to/set-up/install-the-chrome-extension/#check-it-from-the-toolbar)).

## Watch a run

While a run works, the panel shows:

- the task, such as **Post the queue**;
- one status line: a dot, the step Blowhorn is on (or **Working**), and how
  long the run has gone;
- **Details**, which opens the address of the Blowhorn tab and each step as a
  short line: done, in progress, or failed. Typing is one line; the panel
  never shows what was typed.

When a run ends on a failed step, the heading reads **Could not finish** and
the panel names the step, the page and what went wrong, with **Report a
problem** under them. See [Report a problem from
Chrome](/docs/how-to/manage/report-a-problem-from-chrome/).

A **?** beside the status line says: "The debugging bar means Blowhorn is
typing. It can show in other windows." That bar is Chrome's own, while
Blowhorn drives. The **?** in the header says: "Close this panel any time.
Blowhorn keeps going."

## Pause and resume

Click **Pause** in the bar at the bottom. Blowhorn finishes the step it is on,
then does nothing at all, in any tab, until you click **Resume** in that same
spot. A paused run is not timed out and is not counted as a failure. The
status line reads **Paused** and keeps the elapsed time. Chrome's debugging bar
goes away a few seconds after you pause, and comes back when the run needs the
debugger again.

## Stop a run

Click **Stop**, the left-hand button in the bar. Blowhorn finishes recording the
post it is on, then does nothing more in any tab and lets go of the tab. The
run is recorded as stopped
by you, never as failed or as a crash; a scheduled activity that was not yet
posted goes back to the queue for its next turn.

You can also press **Alt+Shift+S** or **⌃⇧S** from any tab,
even with the panel closed. To change the keys, open `chrome://extensions/shortcuts`.
Hover **Stop** to see the keys you have set.

The panel shows **Stopped by you** for a few seconds, then goes back to
**Standing by**.
The stopped run stays stopped: nothing it asks for afterwards is done.

If Blowhorn had already clicked Post, it records that post as clicked but not
confirmed and does not post it again. Check the profile on the site before you
retry it. Stop between steps when you can.

Known limit: the panel does not remember its state when Chrome restarts the
extension's background worker.

## When Blowhorn needs you

When a site asks for a sign-in, a two-step code or an are-you-human check,
Blowhorn waits. The Blowhorn button shows **!**, the Blowhorn tab group turns
yellow and reads **Blowhorn needs you**, and the status line says what is needed.
A tab Blowhorn opened in a [split beside yours](/docs/how-to/settings/where-blowhorn-works/#tell-which-pane-is-blowhorns)
has no group to turn yellow; it is already visible beside your tab, and the panel
says which side it is on, such as **Blowhorn's tab is on the right of the split.
Yours is on the left.**

1. Click **Take over**, the right-hand button in the bar. Chrome brings the
   Blowhorn tab and its window to the front. Blowhorn does nothing while you
   have the tab. The status line reads **You have control**.
2. Sign in or finish the check in that tab.
3. Click **Give back** in that same spot. Blowhorn carries on from the page
   you leave it on; it reads the page again rather than repeating what it did.

You can also sign in in the yellow tab without opening the panel, as before:
Blowhorn notices when you are done.

You can take over at any time, not only when Blowhorn asks, and give back the
same way. Dragging the Blowhorn tab out of the Blowhorn tab group, into
another group or into a window of its own, is a take over too: the panel reads
**You have control** and **Give back** hands the tab back. A tab in a split
beside yours is in no Blowhorn group, so take it with **Take over**.

The tab stays where you put it, and Blowhorn carries on in it outside the
group. A group of yours that you drag the tab into stays as you made it:
Blowhorn never renames, recolors, collapses or empties it, even one you titled
Blowhorn. While you have the tab, Blowhorn holds no debugger connection to it,
so Chrome's debugging bar goes away within a few seconds.

## When you press Cancel on Chrome's debugging bar

Pressing Cancel on Chrome's "started debugging this browser" bar during a run
pauses the run, and the panel's status line asks **Keep Blowhorn working?**.
The panel shows on every tab of that window while it asks, the Blowhorn tab
included. Answer in the bar at the bottom:

- **Keep working**, the right-hand button, carries on where the run was. A
  click or key press that was under way is done again only if none of it had
  reached the page; otherwise the run reports it, so check the page before you
  run it again.
- **Stop**, the left-hand button, stops the run, as above.

The run waits for your answer. If the panel is closed, the Blowhorn button
shows **!** and its tooltip asks the question until you open the panel and
answer.

## Teach Blowhorn a step it got stuck on

When a click fails because Blowhorn found nothing to click, or another element
covered the target, the panel offers **Show me**. Some steps look for their
target before clicking it: opening Instagram's New post and pressing its Next
button, and X's Reply and Repost buttons. When one of those finds nothing on
the page, the panel offers **Show me** too. The run waits up to 30
seconds for you to press it, and the Blowhorn button shows **!** while it
waits, so you can open the panel even if it was closed. If nobody presses
**Show me** in that time, the step fails as it would have, and the run goes on
or ends.

1. Click **Show me**. Blowhorn takes you to the tab, as with Take over. The
   run waits for you from here, with no time limit.
2. Click the element yourself, the way the step should have.
3. Click **Give back**. Blowhorn reads the element you clicked through its
   debugger connection - its role, its name and a selector for it - and keeps
   it as a hint for that step on that page.

The step still counts as failed in this run, and Blowhorn does not click the
element again: your own click already reached the page. The run's output
says the hint was kept:

```text
Blowhorn kept the element you showed for this step, and presses it the next time this step finds no target here
```

The next time that step finds nothing to click on that page, Blowhorn clicks
the element you showed it instead, and the run's output says so:

```text
this step did not find its own target, so Blowhorn pressed the element you showed it for this step
```

For a step that looks for its target first, the run's output says:

```text
this step did not find its own target, so Blowhorn uses the element you showed it for this step
```

Blowhorn uses a hint only where it cannot go wrong quietly:

- For the step you taught, on the page you taught it on: the same site and
  path. What you showed for one step is never clicked for another.
- When the step's own click pressed nothing. A click that may have reached the
  page is never followed by a second one.
- While the hint points at exactly one element. If the site changes and the
  hint matches nothing, or more than one element, Blowhorn fails the step as it
  did before and offers **Show me** again.

Showing a step again replaces the hint you gave for it before, which is how
you correct one. Hints stay on this computer, in the extension's own storage;
they are never sent to your Blowhorn account or anywhere else.

Known limits:

- Blowhorn records the element your click focused, for the page the step
  failed on. If your click moved to another page, there is nothing to record
  for that page and the panel says so.
- Of the steps that look for their target first, only the four above offer
  **Show me**. The others stop before any click and offer nothing to show.
  That includes every step that posts, sends, connects, invites, withdraws,
  accepts or signs in, because a hint skips the checks Blowhorn makes before
  those clicks, and they cannot be taken back.
- A step that looks for its target inside one post or one dialog offers
  nothing either: a hint is kept for the whole page, and could point at the
  same button of another post.
- A hint recorded before Blowhorn kept the step with it is not used. Show the
  step again the next time the panel offers.

## Related

- [Report a problem from Chrome](/docs/how-to/manage/report-a-problem-from-chrome/) - send the team a report when a run stops or gets stuck.
- [The Chrome extension, at a glance](/docs/reference/use-the-chrome-extension/) - the side panel layout when nothing is running.
- [Chrome extension permissions](/docs/reference/extension-permissions/) - what
  the side panel permission allows.
- [Fix the Chrome extension connection](/docs/how-to/troubleshoot/extension-connection/)
