---
title: "Chrome extension permissions"
description: "Each permission the Blowhorn extension asks for, the sites it runs on, and why."
weight: 220
---


What the Blowhorn extension may do, and why each capability exists.

The extension acts on requests from the Blowhorn app on your computer,
on what you do in its own side panel and pages, and on one request from
the page that finishes a Blowhorn sign-in (below). It opens Blowhorn's
welcome page once after install, which tells blowhorn.ai the extension's
public id; beyond opening Blowhorn's own pages in a tab it sends nothing
to any server, sells no data, and injects no ads. Its single purpose is
carrying out the sign-in, posting, engagement, outreach, search,
analytics, export and session-check actions you queue or start in
Blowhorn, inside the Google Chrome profile you already use.

Its toolbar button opens the Blowhorn side panel, which shows this
profile's status and what a run is doing, and offers Stop, Pause, Take
over and Show me. Between runs the panel offers the activities that fit
the page you are on, the
[snippets](/docs/how-to/publish/reply-to-a-post/#save-a-comment-you-use-often)
you keep for that site, and **Save to Blowhorn** where no activity fits;
every other change happens in the Blowhorn app.

## Sites

The extension runs content only on the sites Blowhorn acts on, and
reads a workspace session only from its sign-in pages:

- `x.com`, `twitter.com`
- `linkedin.com`, `www.linkedin.com`
- `reddit.com`, `www.reddit.com`
- `facebook.com`, `www.facebook.com`
- `news.ycombinator.com`
- `mentorship.lfx.linuxfoundation.org`, `sso.linuxfoundation.org`
- `*.slack.com`

### Sites you turn on

Some sites are not on the extension's list until you turn them on, one
Chrome profile at a time, so adding one never asks everyone who already
uses the extension to approve it:

- `www.youtube.com`, `youtube.com`, `studio.youtube.com` (YouTube and
  YouTube Studio)
- `www.instagram.com`, `instagram.com` (Instagram)

Chrome asks you, and only when you click **Allow YouTube** or **Allow
Instagram** on the Blowhorn page that
`blowhorn chrome open-profile <profile> --sign-in youtube` or
`--sign-in instagram` (or `blowhorn chrome create-profile --sign-in ...`)
opens. For YouTube, the desktop app's **Turn on YouTube** (on a profile's
**Browser** tab) opens the same page; Instagram is turned on with the
command. Until you allow a site, the extension cannot open it, and an
action there stops before it opens anything and says how to turn the
site on. Each site is its own choice: allowing YouTube does not allow
Instagram. Once allowed, the extension treats those sites like the
ones above: the same content script, in the tab it opened. You can take
it back in Chrome at any time, under **Site access** on the Blowhorn
extension's **Details** page in `chrome://extensions`. The extension then
lets go of its tab on that site at once.

`tells.blowhorn.ai`, Blowhorn's own bot-detection page, is the one other
page the extension will open, and only for `blowhorn diagnostics tells-run`.
It adds no permission and no content script, so updating never asks you to
approve anything new: the extension opens the tab and reads it through the
debugger permission below.

The extension acts on no other site. On any site it reads a tab's address,
**Save to Blowhorn** reads the page you save, and a snippet with placeholders
reads the post you use it on, as the `tabs` and `scripting` rows below say. You remain responsible for each destination's
terms and acceptable-use rules; Blowhorn gives you the controls, not
permission to ignore them.

## Permissions

| Permission | Why |
|---|---|
| `nativeMessaging` | Talks to the Blowhorn app on this computer. Every step of a run is a request from that app, and its result goes back to it. When the app connects, the extension answers with its own version, the list of what it can do and this Chrome profile's pairing token. On its own the extension asks the app for this Chrome profile's setup status, tells it what you do in the side panel (Stop, Pause, Take over, Give back, Show me, an activity you start, a snippet you save, change or delete), asks it for your snippets when you open their list, hands it the files you drop in the side panel's media box (in pieces) and the addresses of images you drag or choose there, so it can keep its own copy, and, while the panel is open, sends it the address of the tab you are on, so the app can say which activities fit that page. When something goes wrong that only the extension can see (the app is not installed or did not start, the link to it dropped during a run, the app or the extension is too old for the other, Chrome refused the debugger, or the extension or one of its page scripts raised an error nothing handled) it tells the app one reason from a fixed list, with its own version and Chrome's major version, and nothing else: no address, selector, page text, error message, profile or account name or post text. The app then makes a failure report, only while **Send failure reports** is on, and sends it itself; the extension never contacts a server. At most one such reason a day is kept, and one left over while no app answers waits in the extension's storage until it does. When you press **Send report** in the side panel's Report a problem, it hands the app the report you read there (the activity, the failed step, the kind of page, the versions, the run's steps, the extension's own errors and your note), and the app sends it to the Blowhorn team as a support case; see [Report a problem from Chrome](/docs/how-to/manage/report-a-problem-from-chrome/) |
| `alarms` | A one-minute alarm re-opens the connection to the app after Chrome suspends the worker, so a scheduled run finds the extension ready |
| `tabs` | Opens one background tab on a supported site, or reuses the one it opened earlier in the same run, so the action runs where you are signed in, and closes that tab when the run ends (once you leave it, if you are looking at it; a Chrome profile's last tab is not closed but left on a blank Blowhorn page, so Chrome stays open), along with any tab of its own it left for a fresh one during the run because a sign-in took it off those sites or it was no longer where your window setting puts it. With [where Blowhorn works](/docs/reference/chrome/#extension-mode-classic-or-background) set to a split view, that tab opens beside the tab you are on (in its own window, on a Chrome that cannot make a split). Set to its own window, that tab lives, as the selected tab, in one window the extension opens mostly behind yours without focus, at the size of the window you used last with an edge showing to its right, and closes that window when a run ends, unless you put a tab of your own in it (Chrome's windows API needs no permission of its own). It looks only among tabs on the sites above, only to find its own, and never navigates, drives or closes any other tab, except the one below. It also reads each tab's address, on your computer, to set that tab's toolbar icon and tooltip (a teal dot and "ready on LinkedIn" on a site Blowhorn works on), and the side panel, while it is open between runs, reads the address of the tab you are on when it opens, each time you switch tabs or the tab goes to another page, and when you click **New activity**, to offer what fits the page. The Blowhorn app's New order asks for that tab's address and title too, and the extension keeps the last web page it answered with until Chrome closes. **Save to Blowhorn** opens one tab, the extension's own page that hands the draft to the Blowhorn app, and the panel opens the same kind of page to start the Blowhorn app when you click **New activity** or start an activity and the extension cannot reach the app's helper on your computer. If Blowhorn's tab has gone to a site outside the list (a sign-in that passes through another site) or is no longer where Blowhorn works, Blowhorn's next page opens in a new tab, and the earlier one closes with the run |
| `tabGroups` | In both [classic and background mode](/docs/reference/chrome/#extension-mode-classic-or-background), puts the tab it opened in a tab group named Blowhorn (followed by this Chrome profile's name once the app has named it), right after the tab you were on (or in its own window), collapsed by default, so you can see which tab the app is driving and get back to yours. It opens the group while a step reads or acts on the page and, unless you set the group to stay open, collapses it again 30 seconds after the last one, or as soon as Blowhorn sends the tab to its next page. The group is a label: it never moves, selects or closes your other tabs, a tab you drag into it leaves it when the run ends, and a Chrome that cannot group still gets the tab. A tab Blowhorn opens in a split view beside yours is not grouped, because Chrome keeps both tabs of a split in one group and grouping it would move your tab too. It changes only a group it made: a group of yours keeps its name, color, open state and tabs, even one you named Blowhorn or one you dragged its tab into. It reads this profile's groups only to check that the ones it made are still there. A screenshot is taken through the debugger and does not select the tab. Blowhorn brings the tab or its window forward only when you click **Take over** or **Show me** in the side panel or drag the tab out of its group (a Blowhorn app older than 1.30.3 also selects the tab when it works in it); in its own window the tab is the selected one, so there it shows in front of a tab you moved into that window. When Blowhorn needs you it renames the group "Blowhorn needs you", turns it yellow and opens it, shows **!** on the toolbar button, posts a notification when "Tell me when something needs me" is on in Posture, under Protection, then waits for you to click the tab |
| `cookies` | Reads cookies on the supported sites only when the app asks, to reuse a sign-in you already have, and never sets, changes or deletes one. The cookies of the address the app names go to the local app. Two things the app reads from them are kept beyond your computer, in your account: your Slack workspace session, as that profile's Slack credential, and the account number in one cookie on X, Instagram and Facebook, so Blowhorn can tell when a Chrome profile is signed in to a different account |
| `debugger` | Delivers your queued clicks, key presses and typing as real input in [background mode](/docs/reference/chrome/#extension-mode-classic-or-background) (in classic mode most of them go through the extension's own script on the page), watches the page's own requests to tell when an action finished, takes a screenshot when the app asks for one, and after **Show me** reads which element you clicked. Attached only to the tab the extension opened, and only while that tab is on one of the sites above: if the tab goes anywhere else (a redirect, a sign-in through another site, you browsing in it) the extension lets go of it at once, and attaches again only at the run's next action that needs it once the tab is back on one of those sites (never while you have paused, taken over or stopped it). It attaches only while a run is acting, never for a setup step, a health check or a session check, and never while a run only opens and reads a page: right before the run's first action that needs it, in either mode. It stays attached, once, until the run ends (even a run that stopped without ending cleanly; an X or Reddit post run lets go right after publishing its last post), you pause or take over the run, or 90 seconds pass with nothing to do. Chrome shows its debugging bar while it is attached; pressing Cancel on that bar during a run pauses it and asks in the side panel whether to keep Blowhorn working or stop, and opening developer tools on the tab or closing the tab stops the extension using the debugger until the next run |
| `storage` | Keeps the pairing token `blowhorn chrome map` hands it in this Chrome profile, which tells the app which Chrome profile the extension is in so a run for another Blowhorn profile is refused before it does anything. It also keeps, in session storage that Chrome clears when it closes, the id of the tab and tab groups the extension opened (and of its own window, when it works in one), whether you dragged that tab out of its group, whether the current run is a check or an activity, a tab it still has to close once you leave it, the tabs of its own it left for a fresh one during the run, and whether the debugger was taken away from that tab, so if Chrome restarts the extension's worker it reuses that tab instead of opening another one, and it does not attach the debugger again after it was taken away until the run ends. It keeps three more things on your computer, and a fourth, the failure reasons above that the app has not yet taken (a reason and its day, nothing more), and in session storage up to 10 errors of its own scripts for a problem report, each cut to its kind and the extension file and line, never its words: the app's language and voice setting; what **Show me** taught it (200 hints at most: the step that failed, the page's address without its query, when you showed it, and the role, name and selectors of the element you clicked, where the name is its label or up to 200 characters of its text and a link's selector holds the link's address); and an activity log of the extension's own steps (5,000 records and 14 days at most: time, step name, outcome, error code, duration, the site's host name, the extension's version and a short code for what covered a click, never page content, typed text or a full address), which **Clear activity log** in the side panel empties. The log and what you taught go to the app on your computer when it asks, and the log leaves your computer only in a support package you choose to send. Chrome shows no warning for this permission |
| `sidePanel` | Shows the Blowhorn side panel when you click the toolbar button or press the Snippets shortcut: this profile's setup status, the task a run is doing, its steps and the Blowhorn tab's address, with Stop, Pause / Resume, Take over / Give back and, when Blowhorn offers to be taught a step, Show me. The panel is part of Chrome, not of any page: nothing is added to the sites Blowhorn acts on. Take over brings the Blowhorn tab and its window to the front only when you click it. While a run is working or paused, the panel stays off the tab Blowhorn is driving. Between runs the panel offers the activities that fit the page you are on, and starts the one you choose. Where none fits (a site Blowhorn has no activity for, Hacker News, or a post with nothing to offer), the panel offers **Save to Blowhorn**, a draft from the page's link, the text you selected and its images, which goes only to the Blowhorn app on your computer and only when you choose **Save draft**. Chrome shows no warning for this permission ([Watch, pause or take over a run](/docs/how-to/manage/watch-and-take-over-a-run/)) |
| `scripting` | Runs the extension's own script on a [site you turned on](#sites-you-turn-on), once you turn it on, and stops when you turn it off. It is the same script as on the sites above. It has two other uses, and neither changes anything on the page. **Save to Blowhorn**: each time that view opens for the tab you are on, it reads the page's title, the text you selected (4,000 characters at most) and the addresses of its images and videos (the page's preview image first, then its larger ones). **Pick element** in the same view runs a second extension script on that tab only while you are picking, reads the element you click (its role, name, text, selector and a cropped screenshot of the visible tab), and removes itself when you pick, press Escape or close the panel. **Choose on page** in the media well works the same way: it outlines the page's images and reads the address of the one you click, nothing else, and removes itself when you click, press Escape or close the panel. Chrome allows that read only on a tab you used the toolbar button or the right-click item on, or on one of the sites above; anywhere else the panel offers the page's link alone. **Snippets**: when you use a snippet that holds a placeholder on a LinkedIn or Reddit post, it reads who wrote the post, whether that is a person or a page, and the post's title, to fill the placeholder in. Chrome shows no warning for this permission |
| `activeTab` | Lets **Save to Blowhorn** read the tab you are on, and only that tab, after you click the toolbar button or the right-click menu, or press one of the extension's keyboard shortcuts. It grants nothing on any other tab and ends when you leave the page. The tab's address is read under `tabs`, above, not under this permission. Chrome shows no warning for this permission |
| `contextMenus` | Adds one item, **Save to Blowhorn**, to the right-click menu on web pages, links, images and selected text. Choosing it sends what you clicked (the page's or the link's address, the page title, the text you selected and the image's address, whichever apply) to the Blowhorn app's New activity as a draft. Chrome shows no warning for this permission |
| `downloads` | Catches the one export you asked for (today, a LinkedIn Page analytics export) for the app: it waits for the next download from the site Blowhorn's tab is on, hands the file to the app when the download's address is on that site, then cancels the download and clears it from Chrome's list. A finished file stays where it is; the extension never starts a download on its own |

## Closing the sign-in tab

When you sign in from the Blowhorn app, your sign-in finishes on a Blowhorn page
served by your own computer (`http://127.0.0.1:<port>/callback`). A browser does
not let a page close a tab it did not open, so that page asks the extension to close
it. Chrome lets only pages at `http://127.0.0.1/callback` on your own computer
message the extension: no website, and no other page on your computer, can reach
it or tell it is installed. The extension answers only this one request, and closes
only the tab that asked.

## Related

- [The Chrome extension, at a glance](/docs/reference/use-the-chrome-extension/) - the side panel and its layout.
- [Chrome reference](/docs/reference/chrome/) - install, status, and connection checks.
- [Platforms](/docs/reference/platforms/) - the sites above, per platform.
- [Where your data lives](/docs/explanation/your-data/) - what the extension reads and where it goes.
- [Install the Chrome extension](/docs/how-to/set-up/install-the-chrome-extension/) - install it.
