---
title: "Choose where Blowhorn works in Chrome"
description: "Keep Blowhorn's tab beside yours, split beside your tab, or give it a window of its own mostly behind yours, in the app or from the command line."
weight: 185
---


When Blowhorn drives Google Chrome through the Blowhorn Chrome extension, it works in a
tab of its own. Your Blowhorn account has one setting for where that tab lives:

- **Beside your tabs** (the default). An inactive tab right after the tab you are
  on, in the Blowhorn tab group.
- **In its own window, mostly behind yours.** One window of Blowhorn's own, the same size
  as the window you used last and a little to its right, so an edge of it shows,
  opened without taking focus. Your window stays in front, your tab stays selected, and Blowhorn closes the
  window when a run ends, unless you put a tab of your own in it. Its tab sits in its own
  Blowhorn tab group.
- **Split beside your tab.** On Chrome 155 or later, Blowhorn's tab opens in a split
  view beside the tab you are on, visible, with your tab staying selected. It is not
  put in the Blowhorn tab group; see
  [Tell which pane is Blowhorn's](#tell-which-pane-is-blowhorns). On an
  older Chrome it works in a window of its own instead, as above.

Whichever you choose, Blowhorn closes its tab and its tab group when a run ends,
whether the run finished, failed or was stopped. If you are looking at Blowhorn's
tab at that moment, it waits until you switch to another tab or window. A tab of
your own that you dragged into the Blowhorn group stays open and leaves the group.
If Blowhorn's tab is the last tab open in that Chrome profile, it leaves the group
and stays open on a blank page instead, because closing Chrome's last window would
disconnect Blowhorn from Chrome.

On a Mac, a page in a tab you are not looking at reads its window size as zero,
which a site can notice. A page in its own window or split beside your tab can avoid that, so choose
**Split beside your tab** or **In its own window, mostly behind yours** if that matters to you. Beside your tabs stays
the default.

## Tell which pane is Blowhorn's

With **Split beside your tab**, a run can leave you looking at three panes in one
Chrome window: your tab, Blowhorn's tab, and the Blowhorn side panel if you have it
open.

![A Chrome window in three panes: your tab on the left, Blowhorn's tab on the right showing the same Reddit post with its comment box focused, and the Blowhorn side panel reading Comment on a post, Working](/docs/how-to/settings/split-view-three-panes.png)

In the picture, read left to right:

1. **Your tab.** The tab you were on when the run started. It stays selected, and
   Blowhorn never clicks, types or scrolls in it.
2. **Blowhorn's tab.** The tab Blowhorn opened for this run, to the right of yours.
   This is the only pane being automated: here it has put the cursor in the comment
   box.
3. **The Blowhorn side panel.** It names the activity that is running and holds
   **Stop**, **Pause** and **Take over**. It is not a web page and nothing is
   automated in it.

Both web panes can show the same page. That happens when you start an activity from
the page you are reading, such as a comment on the post in front of you: Blowhorn
never works in your tab, so it opens that page again in a tab of its own.

To be sure which pane is Blowhorn's:

- Read the side panel. During a split run it carries a line under the status, such
  as **Blowhorn's tab is on the right of the split. Yours is on the left.** Blowhorn's
  tab opens to the right of yours; if you swap the two panes, the line follows.
- It is the pane that appeared beside your tab when the run started, and it closes
  when the run ends. Your tab then takes the full width again.
- Click **Take over** in the side panel. Chrome selects Blowhorn's tab, and Blowhorn
  does nothing in it until you click **Give back**.
- Blowhorn acts only in the tab it opened, never in the selected tab. Typing or
  scrolling in your own pane cannot land in Blowhorn's, and Blowhorn's cannot land
  in yours, even when both show the same page.

Chrome keeps the two tabs of a split in one tab group, so Blowhorn does not put its
split tab in the Blowhorn tab group: doing so would move your tab into that group
too, and out of any group of your own. If your tab is already in a group of yours,
Chrome shows Blowhorn's tab in that group until the run ends; Blowhorn never renames,
recolors or collapses it. The picture was taken with an earlier version, which
grouped the split, so it shows both tabs in the Blowhorn group.

A split has no Blowhorn group to drag the tab out of, so use **Take over** in the
side panel to take the tab. The button's tip leaves the drag out during a split run.

## Keep that edge showing

On a Mac, Blowhorn's window only avoids this while part of it is visible on the
desktop you are using, which is why it opens with an edge showing beside yours. The page reads like a background tab again when the window is:

- fully covered by other windows
- minimized
- hidden (Command-H)
- on another desktop (Space)

When your Chrome window fills the screen there is no room for the edge, so leave a
little space on the right of your window, or use **Beside your tabs**.

The setting follows your account to every computer you use Blowhorn on, and a run
reads it once when it starts.

## In the app

1. Open **Settings**, then **Setup**.
2. On the **Google Chrome extension** card, under **Where Blowhorn works**, choose
   **Beside your tabs**, **In its own window, mostly behind yours**, or **Split beside your tab**.

## From the command line

Sign in first with `blowhorn auth login`, then:

```bash
blowhorn chrome extension-mode --window own-window   # a window of its own, mostly behind yours
blowhorn chrome extension-mode --window split-view   # a tab split beside yours, on Chrome 155 or later
blowhorn chrome extension-mode --window side-tab     # an inactive tab beside yours
blowhorn chrome extension-mode --window default      # clear it, so runs use the default
blowhorn chrome extension-mode                       # show the setting a run would use
```

Add `--dry-run` to see what would be saved without saving it.

## What stays the same

In all three places Blowhorn never brings its tab or Chrome in front of what you are
doing. When it needs you, it turns its tab group yellow and opens it, and waits for
you to click its tab. In a split there is no group to turn yellow: Blowhorn's tab is
already visible beside yours, and the Blowhorn button and the side panel say what is
needed. If you close Blowhorn's window, the next run makes a new
one. If no Chrome window is open in the profile, Blowhorn opens one behind the window you
are using, without giving it the keyboard. If Chrome does not open it, the run stops and
asks you to open one.

Related: [Extension mode](/docs/reference/chrome/#extension-mode-classic-or-background),
[`blowhorn chrome extension-mode`](/docs/reference/chrome/#blowhorn-chrome-extension-mode),
[Chrome extension permissions](/docs/reference/extension-permissions/).
