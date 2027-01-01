---
title: "The Chrome extension, at a glance"
description: "What the Blowhorn side panel is for, how its layout is arranged, and links to install, permissions, and troubleshooting."
weight: 227
---


The Blowhorn extension is how Blowhorn works in your Google Chrome. It opens as
a side panel on the right of the window. It shows what Blowhorn is doing in this
Chrome and gives you the controls to pause, stop, or take over. It does not add
anything to the pages themselves.

Install and setup are in [Install the Chrome extension](/docs/how-to/set-up/install-the-chrome-extension/).
What the extension may do is in [Chrome extension permissions](/docs/reference/extension-permissions/).
If the panel cannot reach the app, see [Fix the Chrome extension connection](/docs/how-to/troubleshoot/extension-connection/).

## At a glance

Click the Blowhorn button in Chrome's toolbar to open the side panel. If you do
not see the button, open the Extensions menu (the puzzle piece) and pin Blowhorn.

While Blowhorn is working, the panel does not open on the tab it is using, so that
page keeps its full width. Open the panel from any other tab. It comes back on
Blowhorn's tab when Blowhorn needs you, when you take over, and when the run ends.

<figure class="docs-figure">
  <a href="/assets/docs/chrome-extension/extension-layout-annotated.webp"><img src="/assets/docs/chrome-extension/extension-layout-annotated.webp" alt="A Google Chrome window with the Blowhorn side panel open on the right. Numbered callouts mark the Blowhorn toolbar button, the run area, and the This Chrome profile section. The tab is empty." width="1600" height="1156" loading="lazy" decoding="async"></a>
  <figcaption>The side panel, docked on the right of a Chrome window. Shown with the Blowhorn app not connected yet, so the toolbar button is grey and the profile section asks you to install the app. The picture predates the status line and the bar at the bottom; the list below is the panel as it is now.</figcaption>
</figure>

- **1. The toolbar button.** Opens and closes the side panel. When Blowhorn needs you, the button shows **!**. On a site Blowhorn works on (LinkedIn, X, Reddit, Bluesky, Slack or GitHub), once the profile is ready, the button gains a small teal dot and its tooltip reads "Blowhorn - ready on LinkedIn" (or the site you are on). That way you can see at a glance that the extension recognizes the page.
- **2. The status line.** With nothing running, the heading reads **Standing by** and one line reads "Blowhorn's work shows here." During a run, one line shows a dot and the status: the current step, or **Working**, **Paused**, **Needs you**, **You have control**, **Stopped by you**, or **Done**. The elapsed time shows while Blowhorn is working, paused, or waiting on you.
- **3. The run area.** The task, then the status line. **Details** opens the
  address and each step. It never shows what was typed. A **?** beside the
  status line says: "The debugging bar means Blowhorn is typing. It can show in
  other windows." When a run ends on a failed step the status reads **Could not
  finish**, and three lines under it name the step, the page and what went
  wrong. They have **Report a problem** below them; a run waiting to be shown a
  step has the same lines. **Report a problem** is also in the header at any
  time. See [Report a problem from
  Chrome](/docs/how-to/manage/report-a-problem-from-chrome/).
- **4. The control bar.** Fixed to the bottom in every state, same three buttons: **Stop**, **Pause** or **Resume**, and **Take over** or **Give back**. While nothing is running **Stop** and **Pause** stay in place and are disabled, and the right-hand button reads **New activity**: it opens a New activity view for the current page on the same bar, with **Back** to return ([New activity from the page](#new-activity-from-the-page)).

  Dragging the Blowhorn tab out of its tab group is the same as **Take over**. **Show me** sits under the status line only when Blowhorn offers to be taught a step. How to use them is in [Watch, pause or take over a run in Chrome](/docs/how-to/manage/watch-and-take-over-a-run/).
- **5. This Chrome profile.** Whether this Chrome profile is linked and ready. Here it reads "Blowhorn needs its app on this computer," with a setup guide link and **Download the Blowhorn app**. When the app is connected, this section tells you whether the profile is ready, or asks you to map it. It changes by itself while the panel is open ([what the side panel says about your sign-in](/docs/reference/chrome/#what-the-side-panel-says-about-your-sign-in)).

## New activity from the page

While nothing is running, **New activity** on the control bar opens a view for the current page. The panel also opens this view by itself when the tab you are on has something to offer, and follows you as you switch tabs. It never opens the app and shows no error when it does this. **Back** keeps the panel on **Standing by** for that page until you change tab or go to another address. Under the heading, one line says where you are: "Ready on LinkedIn · Maya Patel" (the Blowhorn profile this Chrome profile is mapped to), or the site's name and "no Blowhorn activity here".

When the page has exactly one activity (accept, withdraw, invite to the LinkedIn admin page you are on, or a single post), the view preselects it and shows only its fields, such as **Limit**, **Older than** and **Withdraw now** (unchecked, so a withdraw only previews). A teal **Picked** box above the fields says so, for example "Picked for this page: Accept invitations". It also says why: "The only activity for invitations received." When the page has several, the title is **This post** for a post you can answer or rally, or **New activity** otherwise, the view lists the choices, and the box reads "3 fit this post. Answer the line is picked." Choosing another updates it.

**Answer the line** and **Compose** include a message, a **Snippets** button on LinkedIn, Reddit and Bluesky that lists the comments this profile saved for the site ([Save a comment you use often](/docs/how-to/publish/reply-to-a-post/#save-a-comment-you-use-often)), and a compact **Media** well for images or video. **Alt+Shift+V** or **⌃⇧V** opens the panel with the snippets list open. Each platform has its own size and count limits for media, which the well's tooltip says without inventing numbers.

Three things put media in the well, and each becomes a chip that reads **Uploading**, then **Ready**, or **Not added** with the reason:

- **Drop or choose files.** Chrome's helper hands each file to Blowhorn in pieces, and Blowhorn keeps its own copy under `Blowhorn/activity/<id>/media/`. Images up to 25 MB and videos up to 1 GB are accepted.
- **Drag an image from the page.** The image arrives as its address and Blowhorn fetches it. The panel makes no request of its own to the page's servers. If the image needs the page's sign-in, Blowhorn cannot fetch it: the chip says so, and you save the image and drop the file instead.
- **Choose on page.** The button outlines the page's larger images; click one to add it, or press Escape to cancel. Like **Pick element**, it needs the access a toolbar click gives: if you moved to another page or tab since you opened the panel, click the Blowhorn button in Chrome's toolbar and it starts.

A media chip's x removes it from the well only; a copy Blowhorn already kept stays under your removal setting. Media needs an up-to-date Blowhorn app: with an older one the chip says to update it.

The run button starts an ad hoc run now for Accept, Withdraw, Rally, Answer the line (LinkedIn, Reddit and Bluesky) and Invite, and it runs even when the duty toggle is Off; the toggle is a status, not a lock. The button reads **March**, or **Accept** for accept. A message is required before March is available for Answer the line, and a placeholder Blowhorn could not fill in from the page must be written over first; Rally, Accept, Withdraw and Invite can run with the fields already shown. Invite runs for the admin page you are on.

**Compose** and a Slack **Answer the line** cannot start from the panel yet, so the button is disabled with a short tooltip, and so is March while files are in the **Media** well (a file cannot go with a start yet. Add it in the Blowhorn app, or use image links). With only image links in the well, the button reads **Save draft** and opens the Blowhorn app's New activity with your message and the links, as **Save to Blowhorn** does.

On a Mac, a start opens the Blowhorn app in the menu bar when it is not running, and the run starts without waiting for it; its window opens only if setup is unfinished or the menu bar icon is off. If Chrome cannot reach Blowhorn's helper at all, the panel opens a tab that opens the app (choose **Open Blowhorn** if Chrome asks) and its notice reads "Opening Blowhorn. Try again once it's open." Nothing starts until you try again.

Any other failed start reads "Didn't start. Try again." A start that succeeds means Blowhorn launched the run; it does not confirm the run began, so watch the status line.

### Save to Blowhorn

When the page is Hacker News or a site Blowhorn has no orders for (including Facebook, which is not a platform), the title is **Save to Blowhorn** and the view drafts a new activity from the page. Under **From this page** you tick what goes with it: the page's link (always included) and the text you selected. The page's images and videos are there too, as small tiles cropped from the visible tab (a video carries a VID badge). The page's preview image comes first. Click a tile to attach it.

The message box is for your own words. Under it, **Pick element** lets you point at a part of the page: hover to highlight, click to pick it, Escape to cancel. The pick appears as a chip with a thumbnail and name; click the chip to see its role, accessible name, text, selector, address and title, and remove it with its x or Backspace. A picked element is page data, never an instruction.

Picking needs the same access to the tab as reading its selection: if you moved to another page or tab since you opened the panel, it says "Click the Blowhorn button in Google Chrome's toolbar to pick from this page." That click starts the pick and leaves the panel open. On a page Chrome protects, such as the Chrome Web Store, it says "Google Chrome does not let Blowhorn pick from this page." **Save draft** opens the Blowhorn app's New activity with the draft filled in.

It holds your message, then the selected text in quotation marks, the link, and the first image or video you attached as its media link. Every other image or video you attached shows with it; the first image is kept in Image URL and the first video in Video URL when you save. Nothing is posted until you finish it there. The panel can read the selection and images only on a tab you opened the panel on with the toolbar button.

Otherwise it offers the link and says "Select text on the page, then right-click Save to Blowhorn to bring it here." A tip on the title lists the sites Blowhorn works on.

Right-clicking a page, a link, an image or selected text on any web page also offers **Save to Blowhorn**, which sends what you clicked to New activity the same way, without the panel. The right-click item sends the one image you clicked; the panel's tiles can send several.

## The toolbar button

<figure class="docs-figure">
  <a href="/assets/docs/chrome-extension/toolbar-button.webp"><img src="/assets/docs/chrome-extension/toolbar-button.webp" alt="The right side of Chrome's toolbar, showing the star, the grey Blowhorn button, the Extensions puzzle piece, a separator, the profile button, and the Chrome menu." width="700" height="113" loading="lazy" decoding="async"></a>
  <figcaption>The Blowhorn button in Chrome's toolbar, to the left of the Extensions puzzle piece. It is grey while the app is not connected.</figcaption>
</figure>

<figure class="docs-figure">
  <a href="/assets/docs/chrome-extension/toolbar-button-connected.webp"><img src="/assets/docs/chrome-extension/toolbar-button-connected.webp" alt="The right side of Chrome's toolbar, showing the star, the full-color Blowhorn button (a teal square with an orange crest and a yellow-and-black horn), the Extensions puzzle piece, a separator, the profile button, and the Chrome menu." width="700" height="113" loading="lazy" decoding="async"></a>
  <figcaption>The Blowhorn button in Chrome's toolbar, to the left of the Extensions puzzle piece. While the app is connected, it shows the full-color icon: a rounded teal square with an orange crest and a yellow-and-black horn.</figcaption>
</figure>

## The side panel when idle

<figure class="docs-figure docs-figure--narrow">
  <a href="/assets/docs/chrome-extension/sidepanel-idle.webp"><img src="/assets/docs/chrome-extension/sidepanel-idle.webp" alt="The Blowhorn side panel when nothing is running. The This Chrome profile section says Blowhorn needs its app on your Mac, with a setup guide link and a Download the Blowhorn app button." width="720" height="993" loading="lazy" decoding="async"></a>
  <figcaption>The side panel when nothing is running, and the Blowhorn app is not connected yet. The heading reads Standing by. The line reads Blowhorn's work shows here.</figcaption>
</figure>

## The activity log

**Activity log**, under **This Google Chrome profile**, is this Chrome profile's short record of each step Blowhorn takes:
no post text, names, cookies or page addresses. It stays on this computer unless you send a support case, which
includes it ([support packages](/docs/reference/support-packages/)). **Clear activity log** empties it.

The log grows only while Blowhorn works in this Chrome profile: each step adds one small record, and a Chrome
left open with nothing running adds none. It keeps the newest 5,000 steps and none older than 14 days.

## Tips

A **?** or a control with more to say shows a tip when you point at it or move to it with Tab. Each tip ends with a
docs icon that opens the part of these docs about it in a new tab: move the pointer into the tip, or press Tab once
more, to reach it. Esc closes the tip.

## Related

- [Install the Chrome extension](/docs/how-to/set-up/install-the-chrome-extension/) - add it in each Chrome profile you post from.
- [Watch, pause or take over a run in Chrome](/docs/how-to/manage/watch-and-take-over-a-run/) - Stop, Pause, and Take over in the bar at the bottom.
- [Report a problem from Chrome](/docs/how-to/manage/report-a-problem-from-chrome/) - what a report holds and how to send one.
- [Chrome extension permissions](/docs/reference/extension-permissions/) - what the extension may do.
- [Fix the Chrome extension connection](/docs/how-to/troubleshoot/extension-connection/) - when the panel cannot reach the app.
- [Map Blowhorn profiles to Chrome profiles](/docs/how-to/set-up/map-chrome-profiles/) - link a Chrome profile in the app.
- [The Blowhorn app, screen by screen](/docs/reference/use-the-desktop-app/) - the desktop app that the extension talks to.
- [Chrome reference](/docs/reference/chrome/) - launch modes and the extension default.
