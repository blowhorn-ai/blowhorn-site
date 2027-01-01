---
title: "The Blowhorn app, screen by screen"
description: "The popover, the console screens, Setup, Settings, and what each one does."
weight: 211
---

What each part of the Blowhorn desktop app shows and does. For step-by-step
tasks, follow the how-to guides under [Related](#related).

## The app at a glance

The app has two parts: a small popover that opens from the Blowhorn icon, and a
full window called the console. The sketch below numbers the
console's main areas.

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/desktop-app-layout-annotated.webp"><img src="/assets/docs/desktop-app/desktop-app-layout-annotated.webp" alt="Layout sketch of the Blowhorn console window with numbered callouts: 1 window controls, 2 the rail on the left, 3 the screen toolbar, 4 the main area, 5 a details window, 6 the footer, 7 the New order button, 9 the notice line." width="1600" height="1095" loading="lazy" decoding="async"></a>
  <figcaption>The console layout, from the Blowhorn design file. The app may differ in small details.</figcaption>
</figure>

- **1. Window controls.** Close, minimize and resize, as in any other app.
- **2. The rail.** The column on the left: the places you can go, this computer's
  duty switch and your account button.
- **3. The screen toolbar.** The screen's tabs and filters, its one button,
  and **Search** with its `⌘K` or `Ctrl+K` chip in the upper right corner.
- **4. The main area.** The screen's list, table, calendar or cards.
- **5. Details window.** Clicking a row opens its details over the screen.
- **6. The footer.** A status line at the bottom of some screens.
- **7. The New order button.** The round **+** in the lower right of every
  screen.
- **8. The dimmed layer.** The screen dims behind an open window, such as New
  order. It is not drawn in the sketch.
- **9. The notice line.** Appears under the toolbar only when something needs
  you, such as an outage.

Hover or focus a control, a rail item or a `?`, and a tip says what it is. A
tip always sits on its own color, never the color of what it describes: a
cream panel in the Light and Day themes, a darker warm grey in Dark and a
slate in Night. Its words keep the contrast the accessibility guidelines ask
for (WCAG AA) on that color in every theme.

A tip that explains part of Blowhorn ends with a docs icon, a page with lines,
that opens the part of these docs about it in your browser. When that part has
a video, a play icon beside it plays the video in a window over the app; press
Esc or click outside it to close the video. Move the pointer into the tip, or
press Tab from what it describes, to reach the icons. A tip that only shows
the full text of something shortened, such as a long name or an exact date,
has no icons.

## The icon and the popover

The Blowhorn icon sits where your system keeps app icons: the menu bar on a
Mac, the notification area by the clock on Windows. Each place has its own
page, [The menu bar icon](/docs/reference/menu-bar/) and
[The system tray icon](/docs/reference/system-tray/), saying what a click and a right click
do and what each icon state means.

<figure class="docs-figure docs-figure--narrow">
  <a href="/assets/docs/desktop-app/popover.webp"><img src="/assets/docs/desktop-app/popover.webp" alt="The Blowhorn popover showing the header with help, settings and quit icons, three stats, the New order button, NEXT UP with three items, RECENTLY DONE with three posts, the This computer and Fleet duty switches, and the Open console button." width="760" height="876" loading="lazy" decoding="async"></a>
  <figcaption>The popover, opened from the Blowhorn icon. Shown with demo data.</figcaption>
</figure>

From top to bottom, the popover shows:

- **The header:** a `?` that says what the popover is for, **Settings** and
  **Quit**.
- **The scheduler line:** **Working now** while a check runs, or **Last check**
  and when it finished.
- **Three stats:** items that need you, runs in the last seven days, and the
  success share for that week. A dash means no runs or no reading.
- **New order**, or **New activity** when the Voice in Settings, Language and voice, is Plain. The + button, File > New, the form title and the setup steps all use the same word.
  Under it, a dashed box reads "or drop a link, image or video here" and takes
  a drop (see [Drop a link, image or video](#drop-a-link-image-or-video)).
- **NEXT UP:** the next three due items. **open ›** opens one in Activity, and
  **N more ›** opens the rest in Activity.
- **RECENTLY DONE:** the three newest posts from the last seven days. **↗**
  opens a post's proof link in Google Chrome, and **N more ›** opens the rest
  in Content's **Sent** tab.
- **Duty:** the **This computer** and **Fleet** switches. Each name opens its
  screen.
- **Open console**. When a new version is ready, the same row shows it with
  **Update** at its right end.

A notice line appears under the header when something needs you, such as an
outage. To stop everything, use the [Posture](#posture) screen or
`blowhorn stop --all`.

<figure class="docs-figure docs-figure--narrow">
  <a href="/assets/docs/desktop-app/popover-off-duty-design.webp"><img src="/assets/docs/desktop-app/popover-off-duty-design.webp" alt="Design of the popover while this computer is off duty: an OFF DUTY board says what holds this computer and lists four waiting items, above RECENTLY DONE and the duty switches." width="760" height="1098" loading="lazy" decoding="async"></a>
  <figcaption>Off duty, the <strong>OFF DUTY</strong> board replaces <strong>NEXT UP</strong>. From the design file.</figcaption>
</figure>

While this computer is off duty, the **OFF DUTY** board replaces NEXT UP. It
says what holds this computer (its own switch, the fleet, quiet hours or a
stop) and lists the first waiting items. NEXT UP comes back when you go on
duty again.

### Drop a link, image or video

Drop something on the popover to start from it:

- **A link to a post or comment** on LinkedIn, X, Reddit, Bluesky, Slack or
  GitHub opens the engage sheet. It offers only the verbs that platform takes:
  Respond, Amplify or both. Only profiles with an active account on that
  platform are offered.
- **Any other link,** such as a Hacker News item, starts a new order from the
  page's title and summary.
- **An image or video** starts a new order with the file already in its drop
  area, as if you had dropped it there. The file uploads to your Google Drive
  and posts as itself, with no link; see the **Landing zone** step under
  [New order](#new-order).
- **Anything else** is refused with "Links, images or video only".

The dashed box under **New order** is the drop target: while you drag something
over the window it turns teal and reads "Stand by to receive", and a file it
refuses turns the line and words orange. The box keeps its height in every
state. Its picture, a file sliding toward a pointer with a plus badge, plays
once each time the window opens and once each time the pointer passes over the
box. It never loops, and it stays still when your computer is set to reduce
motion.

**The window stays up while you drag.** Pressing a file or a picture in another
app, such as your file manager or a browser, normally moves focus there and
closes the popover. If the mouse button is held when the popover loses focus, Blowhorn
keeps the window up until you let go: released over the window it stays, and
released anywhere else it closes. A plain click elsewhere still closes it, once
you release the button. Blowhorn's own engine reads the button, which asks for no
permission. If it cannot, the window closes as soon as it loses focus, and the
log says why.

**On a Mac, a picture on a web page drags like a file.** Opening the popover
leaves the app you were in at the front, so a picture or a link pressed in Google
Chrome drags straight onto the box. Blowhorn reads the picture from the drag
itself, and the new order opens with it in its drop area.

**The window is as tall as what it shows.** It has no fixed height: it grows
with its content, and scrolls only once it is nearly as tall as your display.

**On a Mac, drag onto the menu-bar icon.** A drag that reaches the icon opens
the popover without taking focus, and a drop on the icon acts like a drop in the
window, a picture dragged from a web page included. Windows cannot do this: it sends no drag or drop to a notification-area
icon, so click the icon first and then drag onto the window.

Respond or Amplify writes an approved item, due now, for each profile you pick.
**Undo** stays available for 10 seconds.

**New order** reads the page in front from the Blowhorn extension in Google
Chrome. An open post opens the engage sheet, and any other page starts a new
order from that page. Without the extension, New order still opens, and any
kind that needs the extension says so with **Install the extension** and **Try
again**.

When an update is ready, **Update** at the bottom of the popover installs it
and relaunches the app. See [Update Blowhorn](/docs/how-to/manage/update-blowhorn/).

## The console

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-home.webp"><img src="/assets/docs/desktop-app/console-home.webp" alt="The Blowhorn 3.0.28 console on Home in dark mode, with no Mac window frame: the rail on the left with Dashboard selected, Activity, Profiles, Performance and Posture, a duty switch and the account button; in the main area a note from Major Blowhorn and a Recent activity card; in the right column Your results, with the Fleet card below it, where the Studio laptop's On duty switch is lit and the two other computers are dimmed; the round plus button in the lower right." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>The console on Home, with the rail on the left. Shown with demo data.</figcaption>
</figure>

The console is the full window. Open it from the popover. The rail lists five
places:

- **Dashboard**, which opens Home.
- **Activity**
- **Profiles**
- **Performance**
- **Posture**

Hover a place to see what it holds. In a narrow window the rail shows only
icons, and hovering one names the place as well.

Each screen reads live state when it opens. Until you are signed in and the
extension is ready, every place but Home is locked. See
[Set up Blowhorn at first muster](/docs/how-to/set-up/first-muster-setup/).

### Search and commands

Press `⌘K` or `Ctrl+K`, or choose **Search** in the upper right of a
screen, to open the command box. Type to narrow what it lists, use the arrow
keys to pick and press Return to run it.

- **Filter this screen.** On Activity, Routines, History and Profiles, the first
  line filters the screen's list for what you typed. The filter then shows as a
  chip beside **Search**. Click its **x** to clear it.
- **This screen's other actions.** For example, Reload activity and Capture a
  page from Chrome on Activity, Add sample routines on Routines, and
  Re-authenticate all profiles on Profiles.
- **Go anywhere.** Every place on the rail, This computer, Setup and Settings,
  plus New activity (`⌘N` or `Ctrl+N`).

On Windows the console's menu bar (File, Edit, View, Window, Help) stays hidden
until you tap Alt. Tapping Alt shows it and opens **File**: the arrow keys move
through its items, Enter chooses one and Esc closes the menu. Alt with a menu's
first letter opens that menu (`Alt+E` for Edit, `Alt+V` for View, `Alt+W` for
Window, `Alt+H` for Help). Tap Alt again to hide the bar. Settings is in
**File**, and `Ctrl+,` opens it from anywhere in the console.

Lists that update on their own, such as History, have no Refresh button.
Activity reads again when you come back to the window.

### The duty switch

The switch at the bottom of the rail covers this computer only: **On duty** or
**Off duty**. Press it, or press `⌘⇧P` or `Ctrl+Shift+P`, to change it. Hover it to see the next
scheduled run.

If the background service is not running, a line with a red light appears above
the switch: **Blowhorn service is not running on this computer**. Nothing
scheduled goes out until the service runs again. Click the line to open
[This computer](#this-computer), which says why and offers the fix; keyboard
focus moves to the heading of the card that names the problem. To take
every computer off duty, see [Pause and resume posting](/docs/how-to/schedule/pause/).

When a press does not go through, the answer shows on the control you pressed.
If Blowhorn refuses to change the duty, one red line appears directly under the
switch, in plain words, with the technical text behind its help button. With
dry fire on, a gray line there says nothing changed. The line stays until you
press the switch again. The same holds for the Fleet card's **Take leave** and
**Reenlist**, the popover's duty switches, **Respond**, **Amplify** and **Undo**
in the popover's engage sheet, the popover's **Update**, Home's **Check again**,
and **Sign out**, whose line appears under the account button.

The same holds on the Activity screens. A routine's duty switch shows **Working**
while it writes and its own red or gray line under it, in the Jobs list, the
calendar and the routine's details. In the details, the state pill, **Resume**,
**Delete**, the next-run chip and **Do it now** each answer under themselves.
In New order, **Hold in reserve** says the drafts are held in a gray line under
it, and a refusal shows in red there; an unconnected platform's tile, the
extension buttons and **Deploy** do the same.

**Add** in the sample chooser,
Findings' **Mark**, Approvals' decisions, the Content buttons and the setup
wizard's buttons answer under themselves too. A change that saves by itself and
is refused says **Not saved** under the field you changed. A toast remains only
when the button you pressed goes away, such as deleting or approving a post.

Settings and the tools work the same way. If Blowhorn cannot save a setting, a
red line says "Not saved" directly under the option you changed, and the page
header stays quiet. **Connect**, **Disconnect**, **Install Google Chrome extension**,
**Recheck**, **Set up Blowhorn's desktop**, **Uninstall**, **Collect now**,
**Discover** and **Create profile** answer under their own button, and a
switch that cannot be saved says so under itself. "Changes saved" still appears
as a short message when an edit goes through.

### The account button

The account button under the switch shows your photo or initials, your name, and
your organization and plan, for example "Acme · Free plan". It shows only while
this computer is signed in, by the same test every screen that reads your account
uses. A sign-in saved on this computer that Blowhorn cannot read, such as one
another build of Blowhorn saved, counts as signed out, so the button is gone and
those screens offer **Sign in**. When your sign-in expires or is revoked, the app
sees it the next time it reads your account and checks your sign-in again: the
button is gone and the app opens on **Welcome back**, with no click needed. It
opens a menu with:

- Your organization and plan, under your name and email. When you belong to
  more than one organization, this line is the **Switch organization** picker.
  An organization named My Blowhorn wears a **Suggested** badge there; the list
  keeps your account's order.
- **Your account and plan**, which opens your account at
  [cloud.blowhorn.ai](https://cloud.blowhorn.ai).
- **Settings** (`⌘,` or `Ctrl+,`).
- **Debug**, which opens the [Debug area](#debug-area-and-support).
- **Help and docs**.
- **Sign out**.

The menu works from the keyboard: the arrow keys move, Return chooses and Esc
closes.

To switch organization, choose the organization line under your email. A list
drops down from it, with a filter when you belong to more than eight. Choosing
an organization switches to it and closes the menu. From the keyboard, Return,
Space or the down arrow opens the list from that line, and Esc closes only the
list. To move on from the line without opening it, press End, or the up arrow.

When Blowhorn can't read who is signed in, the button says **Your account** with
a warning dot, and Search and the **+** button are hidden. Blowhorn tries again
by itself, after a few seconds at first and then every minute, and everything
comes back when the read answers. To try at once, choose **Try again** in the
menu. Once you have finished setup, Home and the popover also say
**Couldn't check your sign-in**, and Home has its own **Try again** beside that
message, at the top of its status column.

## New order

The round **+** button in the lower right of every screen opens **New order**.
You can also press `⌘N` or `Ctrl+N`. Press and hold the button to fan
out shortcuts for each kind of order and each connected platform. When Blowhorn
can't read which accounts are connected, the fan offers every platform.

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-new-order.webp"><img src="/assets/docs/desktop-app/console-new-order.webp" alt="The New order window over the dimmed console, open on step 1 Dispatch to with platform tiles for LinkedIn, X, Reddit, Bluesky, Slack and GitHub, and the later steps From the desk of, The message, Landing zone and When to march waiting below." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>New order open on its first step, <strong>Dispatch to</strong>.</figcaption>
</figure>

An order is a form you fill in one step at a time. A finished step folds to a
one-line summary, and you can press it to change it.

1. **Dispatch to.** Pick one or more platforms: LinkedIn, X, Reddit, Bluesky,
   Slack, GitHub or YouTube. Then pick the kind of order. **Compose a dispatch** is a
   post, **Answer the line** is a reply to a link, and **Rally the troops**
   amplifies a link. Only kinds that every picked platform supports are
   offered. **Or run** lists one-off actions, such as **Accept invitations** on
   LinkedIn, **Follow accounts** on X, or **Collect analytics** on YouTube.
   **Watch keywords** searches Bluesky, GitHub and Reddit, and shows only with
   your organization's permission. See
   [Watch keywords](/docs/how-to/grow/watch-keywords/).
2. **From the desk of.** Pick one or more profiles. Each profile sends its own
   copy to each platform, so two platforms from two profiles makes four posts.
3. **The message.** Type the post, with a character count. Type `@` to tag
   someone, and [Who's who](#whos-who) confirms each tag when you leave this step.
   A **Radio net** sketches a conversation between profiles, but cannot deploy yet.
   From the keyboard, the arrow keys move between **Single dispatch** and
   **Radio net**, Space or Return picks one, and focus stays on your pick.
4. **Landing zone.** Drop or paste images or videos, or choose **LZ clear** for
   none. Once a file has landed, the drop area shrinks to one line so the whole
   step stays in view at the window's default size; drop more files on it, or
   choose **Browse the field**, as before. Remove the last file and the drop
   area grows back. The picture you dropped or linked shows beside the link
   field.

   A dropped photo or video needs no link. It uploads to your Google Drive
   through your Blowhorn account, one file at a time, and each file carries a
   status: **Waiting**, **Uploading**, **Ready** or **Failed**. A failed
   file says why under the files and offers **Try again**. A file that is not
   an image or video Blowhorn can post, is a kind or a size your organization
   does not take, or is empty, fails the same way on every try, so it offers
   no **Try again**: remove it, then add another file. **Deploy** and **Hold in reserve**
   stay off until every file is **Ready**, and the footer says what is
   missing. Files post in the order you dropped them.

   Blowhorn posts no uploaded file to some platforms yet, such as Slack and
   Reddit. With a file landed and one of them picked, **Deploy** and **Hold in
   reserve** stay off and the footer names the platform: remove each file, or
   leave that platform out.

   A post carries one photo or video on LinkedIn, X, Bluesky and YouTube, so
   with one of them picked the Landing zone takes one file and says so before
   you drop. If an order already has more files than that, for example
   because you picked the platform after the files landed, **Deploy** and
   **Hold in reserve** stay off and the footer names the platform: remove a
   file to continue.

   To use a file already in Google Drive, choose **Pick from Drive** beside
   **Browse the field**. Blowhorn opens Google's file picker in your browser;
   choose one or more photos or videos from My Drive or a shared drive, and
   they come back as **Ready** files with no upload. While the picker is open
   the button reads **Waiting for the picker...** and **Deploy** stays off;
   close the picker or finish choosing to go on. A file Blowhorn cannot take is
   listed with the reason and the rest still land. The picker needs a connected
   Google Drive; if none is connected, or it needs a sign-in again, the same
   line that connects it says so.

   If no Google Drive is connected, the files wait and **Connect Google Drive**
   opens Google's page in your browser; come back to the window and the files
   upload. If Google needs you to sign in again, the button reads **Reconnect
   Google Drive**. With more than one Drive connected, **Upload to** asks which,
   and the next order starts with the one you used last. A file with a link
   typed beside it posts the file, not the link. Manage your Drives under
   Settings, Connections.

   A media link you paste beside the files is checked while the order is still
   a draft. Blowhorn fetches it over http or https, checks that it is an image
   or video, and keeps its own copy in your Google Drive, so the post cannot
   lose the file if the link stops working. A status appears under the link:
   **Checking**, **Ready** with the file's name, type and size, **Private
   file**, **Checked** or **Failed**. **Deploy** and **Hold in reserve** stay
   off until the link is settled. A **Failed** link says why and offers **Try
   again**.

   A **Private file** is a Google Drive file that is not shared with Blowhorn:
   **Allow in Google Drive** opens Google's file picker on that one file, and
   one click lets Blowhorn copy it and nothing else. With no Google Drive
   connected the link is only **Checked**, **Connect Google Drive** is
   offered, and the post uses the link as before. An order to several
   platforms keeps a copy for each activity, made when you deploy. The same
   status shows under the link of a post in the content editor.
5. **When to march.** When the order goes out; see [When to march](#when-to-march).

The **?** beside **Orders that fit** opens the **Mockup** panel on the order's
left: what the activity will look like once it runs, the post first, then the
reply, then engagement, with one tab for each platform you picked. It reads
your order as you type. Media whose type was not checked is never drawn as a
picture; the panel says so. The panel opens the first time you pick a
platform, and after that it stays as you left it.

The order moves over so the order and the panel both
show whole. The **Manifest**, the summary on the order's right, tucks away
while the panel is open if the window has no room for all three. Press Esc, or
the **?** again, to close the panel.

The panel always shows at its full width, so the **?** is offered only where
the window has room for the whole panel beside the order: about 970 pixels
wide in English, and wider in a language with longer words. Narrowing the
window past that closes the panel and takes the **?** away until the window is
wide enough again. There, the info button on each kind of order still says what
that order does.

The order keeps your place when you work from the keyboard. **Next** and
**LZ clear** move you to the first control of the step they open, and
**Lock it in** leaves you on **When to march**, so Tab carries on from there.
Removing a file or a radio net reply moves you to the one after it, or to the
control that adds another. A removed file fades and shrinks away, and the files
after it slide into its place. Holding Return down on one of these buttons presses
it once, never the control you land on.

The buttons at the bottom:

- **Post now** or **Schedule** adds one post per platform and profile to the queue.
  Where your posts wait for [approval before
  publishing](/docs/reference/configuration/#approval-before-publishing), the button reads **Send
  for approval**. An action, such as **Watch keywords** or **Follow**, posts nothing,
  so its button reads **Run now** and the line beside it says when it runs. With
  **Now** chosen, the action starts at once, and the result shows a line for each one:
  **Starting** on your computer, **Next in line** when the computer is busy with
  another activity for the same profile, then **Running** and **Done**.

  Each one is still recorded in your schedule. A post, reply or amplify with **Now**
  chosen goes out at once the same way, and is recorded in your content queue and your
  schedule; where your posts wait for approval it waits as before. See [Start an
  activity now](/docs/how-to/schedule/schedule-a-job/#start-an-activity-now).
- **Dry fire** rehearses the order. For each platform and profile, it opens the
  profile's browser, checks the sign-in and stops before composing. API-backed
  platforms open no browser and stop before sending. It saves nothing and ends
  with "Nothing was posted." Dry fire is for posts, not actions.
- **Hold in reserve** saves the posts unapproved, so nothing goes out until
  someone approves them in Activity.
- **Cancel** closes the order without saving.

### Who's who

Who's who asks you to confirm each tag's handle on each platform. It opens
every time you leave **The message** with a tag in it. LinkedIn can't carry
tags yet, and YouTube takes none, so tags go to both as plain text. Handles
your organization has already confirmed are filled in and marked *confirmed*;
the rest are guesses until you check them. **Looks right** remembers any
handle you added or changed, for everyone in your organization, even if you
never send the order. If Blowhorn can't read or save the answers, the order
still goes ahead and a line says so.

### When to march

Choose **On my mark** to send now, or pick a date and time. **Repeat it?**
turns the order into a routine. See
[Schedule a job](/docs/how-to/schedule/schedule-a-job/).

### The debrief

After you deploy, the debrief lists each platform and when its posts go out.
**Debrief** opens Performance on this order's posts. If a platform
refuses, the debrief lists each refusal with **Re-engage** to retry or
**Withdraw** to drop it. What already went out is never sent twice.

## Activity

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-activity.webp"><img src="/assets/docs/desktop-app/console-activity.webp" alt="The Activity screen in List view: a toolbar with Filters, List and Calendar, and a table of posts and routines with columns for number, platform, profile, status, when it goes out and a preview." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>Activity in <strong>List</strong> view. Shown with demo data.</figcaption>
</figure>

Activity holds every post, routine and past run in one place.

- **List** and **Calendar** show the same items. Calendar has day, week and
  month views.
- The first time Activity or its routines load, **List** shows the first rows
  while the rest are read, and the footer says "loading the rest". Scrolling to
  the end shows more as they arrive. Counts and the calendar wait for the whole
  list, so a number you see is never a partial one.
- If Activity cannot load, a **Can't load your activity** panel says why, with
  **Try again** or **Sign in**. Items read earlier stay in view under it. With
  none read yet, the panel shows alone.
- **Filters** narrows by time (the **Past** and **Upcoming** checkboxes; with both off
  nothing matches), recurrence (Any, Once, Recurring), status and date. Status
  and Date are lists where one choice is picked at a time: pressing **Done**
  while **Failed** is picked changes it to **Done**. Press **Any** to clear a
  group, or **Reset** in the drawer's header to clear them all.
- In a narrow window, each status keeps to one line, and a long one is cut
  short. Click or tap the **?** beside a status to see all of it: who a post
  is waiting for, or a note that it needs the Blowhorn extension in Google
  Chrome or is left for another computer. Press Escape or click anywhere else
  to close it. Opening it does not open the item.
- The line at the bottom of the Recurring list, with how many items show,
  when they were read and that the list updates with this computer, stays to
  the left of the round **+** button. In a narrow window it takes a few short
  lines instead of running under the button.
- **Findings** shows once you have a keyword watch routine. It lists what
  your watches found, newest first, in **New**, **Snoozed**, **Handled**,
  **Ignored** and **All** tabs, with the number of new findings beside the
  title. Each finding has **Open**; on **New** it also has **Mark**, which
  opens **Mark handled**, **Ignore** and **Snooze a week**, and on the other
  tabs **Move to new**. The **Findings** button shows how many findings are
  still new, and a notice in the lower-right corner says so when a watch run
  records new ones.

  Click the notice, or the system notification sent while the window is
  closed or minimized, to open Findings on **New** showing only the findings
  of the watches it names, with **Show all watches** above the list to see
  every watch's. With the daily digest on, the **New** tab starts with **New
  by watch**, a count for each watch and platform with **Open newest**. See
  [Watch keywords](/docs/how-to/grow/watch-keywords/#watch-from-the-app).
- **Replies**, beside **Findings**, lists your Instagram message threads in
  **Waiting**, **Answered** and **Closed** tabs. A waiting row shows who wrote,
  the first line of their latest message, the time left of the 24 hours
  Instagram allows a reply in, **Reply** and **Open in Instagram**. It reads
  from Instagram when it opens and on **Refresh**, and keeps nothing. Home
  says when a message waited at the last read. See
  [Reply to Instagram messages](/docs/how-to/grow/reply-to-instagram-messages/#answer-from-the-app).
  Its **Comments** tab lists the comments on your newest posts, each with
  **Reply**, **Message them**, **Hide** or **Show** and **Delete**, read the same
  way and kept nowhere. See
  [Reply to Instagram comments](/docs/how-to/grow/reply-to-instagram-comments/#answer-from-the-app).
- **History** is Activity with Past on and Upcoming off. Click a run to see
  what ran, how it ended and its log. A run that went through but did less
  than expected is marked done with a one-line result beside it, such as
  "Sent 0: Acme has no invite credits right now". The run's details show how
  it ended as a status pill at the top right. When your rules held a run, a
  **Why it stopped** box gives the reason; with one held item, **Do it
  anyway** is the footer's right button (a failed run shows **Try again**
  there instead), and with several, each reason has its own.

Click any item to open its details. Edits save as you make them.

- **A post** shows its message, where and when it goes out, and its result
  once sent. **Approve** or **Hold back** sits in the footer. A post waiting
  for approval reads in saffron beside **Approve**. An image in the message
  shows as a small thumbnail that opens full size when pressed; a video shows
  as a still with a play badge and its length. A reply shows the post it
  answers in a card on top.

  When other posts repost or reply to the same link, a **Same post · 2 of 4**
  card says who goes before and after. **Show in agenda** (Calendar view)
  lights that set: its rows get a rail and their place, the others fade, and
  the chip above the agenda clears it. The **Where** row carries the
  platform's logo.
- **A routine** shows **What**, **When**, **Rules** and **Log** rows. Use
  **Do it now** to run it, the state pill to put it **On hold**, or its duty
  switch to hold just that routine. **Log** shows the last run's log when that
  run was on this computer, for about two weeks after it. A log stays on the
  computer that did the run, so for a run on another one, open the app there.
- **A routine left for another computer** says so under its status in the
  list (behind the status's **?** in a narrow window) and at the top of its
  details. A Windows computer cannot run every kind
  of routine yet, so it leaves the ones it cannot run for another computer. The
  routine stays scheduled, its next time goes by and nothing has failed.
- **A routine whose sign-in ends first** has a warning mark beside its
  platform in the list. When Blowhorn knows when an account's sign-in ends
  and the next run comes after that, the mark's tip and the top of the
  details name the platform, the account and the date. Editing a routine's
  date (the **When** row, or the routine editor) shows the same warning
  under the date for the time you pick. Use **Sign in again** there to sign
  in again before the run.

  New activity's **When to march** step shows the same warning for the
  profiles and platforms you picked, so you can choose an earlier time or
  sign in again once the activity is saved. The **Next** line on the on-duty
  switch's tip warns the same way when the next run comes after a sign-in
  ends. When Blowhorn does not know when a sign-in ends, nothing is marked.
  That does not mean the sign-in is still good.

Drag a routine on the calendar to move its next run. Times after the next one
are dashed because they are estimates.

## Profiles

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-profiles.webp"><img src="/assets/docs/desktop-app/console-profiles.webp" alt="The Profiles screen: tabs for All, Needs you and Excluded, buttons to check and re-authenticate all profiles, and one row per profile with dots for its Chrome profile and each platform, plus when it was last checked." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>Profiles, one row per profile. A gold dot marks something that needs you. Shown with demo data.</figcaption>
</figure>

Profiles lists every profile and the state of its accounts: one column for its
Chrome profile, then one per platform, from LinkedIn to GitHub and then
YouTube. Point at a dot to read its state. A YouTube account is its channel,
which no check reads, so the YouTube dot says only whether a channel is set:
**Channel set**, **Needs channel ID** when the saved address is a handle that
runs refuse, or **Not set up**. Click a profile to open it. It has four tabs:

- **Accounts:** each connected account. One that needs you reads **Reconnect**.
  Pressing it shows **Reconnecting** and disables the button until the sign-in
  ends (at most about ten minutes), brings the browser tab to the front, then
  says in a toast that the account is connected again or why it was not and
  what to do next. Hacker News has no Reconnect sign-in: sign in to it in the
  profile's Chrome profile and use **Discover** on the Browser tab.
- **Browser:** the Google Chrome profiles on this computer. Turn each one on or
  off for Blowhorn, sign in to accounts, and set up YouTube: its channel
  address, your own Google OAuth client (**Client ID** and **Client secret**,
  saved when you leave each field and never shown back) and the Data API consent
  that runs through it. An account's last check, such as **Session valid**,
  shows only on the Chrome profile Blowhorn uses for that account.

  Another Chrome profile names the one in use, such as **On in Work.** When the
  profile has several Chrome profiles and none is chosen for an account,
  Blowhorn won't use that account until you choose one. The account is off on
  every Chrome profile, each reads **Choose which Chrome profile to use for X**,
  and turning it on in one Chrome profile chooses it. On the Browser tab, a
  Bluesky switch says what turning it on allows: Blowhorn can post, reply,
  follow and send direct messages as that account.

  If you are signed in to bsky.app in that Chrome profile with the account's own
  password, you paste nothing: saving the card makes the app password, named
  `Blowhorn <profile>`. If Blowhorn can't make it, Bluesky is left as it was and
  the row says why in one line, with **Add app password** to paste one instead.
  Setup's Confirm troops step works the same way.

  Any other case opens the app password panel, which starts with one line for
  its case: not signed in to bsky.app, signed in with an app password, a sign-in
  that needs bsky.app opened once, or signed in as a different account than the
  profile's. A Chrome profile with no Bluesky sign-in at all still offers
  Bluesky: its row reads **Needs an app password to post.** with **Add app
  password**, whose panel asks for the **Bluesky handle** (filled with the
  profile's own handle when it has one) beside the app password.

  Bluesky signs in with those over its API and never needs Chrome. Once Bluesky
  accepts them, Bluesky turns on for that Chrome profile and saves. In setup and
  in Profiles, an app password you paste must have "Allow access to your direct
  messages" turned on, or the check refuses it and says so, even one you used
  before.
- **Snippets:** the ready-made comments this profile keeps for LinkedIn, Reddit
  and Bluesky. Add, edit or delete them here, and use them from the side panel
  in Chrome ([Save a comment you use often](/docs/how-to/publish/reply-to-a-post/#save-a-comment-you-use-often)).
- **About:** the name, description and who the profile is for, and **Delete**.

Profiles shows the profiles of the organization you are signed in to. When it
has none, the screen names that organization and, if you belong to others,
points you to **Switch organization** in the account menu. A warning at the
bottom of the screen means Blowhorn could not read your profiles' accounts
right now, not that you have no profiles.

With plan checks on, a line above **Add profile** counts your voices, for
example "2 of 5 voices". When you have more than your plan includes, a sentence
names the ones that sit out, with **Manage your plan**; **Add profile** warns
when every included voice is in use. See
[See your voice count](/docs/how-to/set-up/see-your-voice-count/).

See [Map Blowhorn profiles to Chrome profiles](/docs/how-to/set-up/map-chrome-profiles/).

## Home

Home has two tabs:

- **Today:** whether Blowhorn is working and whether it needs you, your results,
  recent activity and what went wrong. The **Fleet** card lists every computer
  with its own duty switch. When the fleet's duty cannot be read because this
  computer is signed out, the card offers **Sign in** in place of Retry and
  Report. **Needs you** offers **Reconnect** for any account that has signed
  out.

  When a Reconnect does not finish, the row says why in one line and what to do
  in the next, the same words as the toast, and counts the scheduled posts
  waiting only when there are some. While setup is unfinished, the button that
  takes you back to it, such as **Finish setting up**, is in the lower right
  corner.
- **Resources:** tips, videos and the latest articles from Blowhorn.

## Performance

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-performance.webp"><img src="/assets/docs/desktop-app/console-performance.webp" alt="The Performance screen: a period trend, six figures, and cards for the top post, the best time and where it lands." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>Performance.</figcaption>
</figure>

**Performance** shows how the period went. Pick 30 days, 90 days or 12 months, a
day, week or month grain, and all accounts or one. The chart draws impressions,
engagement or followers, and Compare adds the previous period as a dashed line.
Six figures sit under it: followers, engagement, clicks, reach, posts and click
rate. A LinkedIn page's impressions, reach, engagement and clicks are each day's
own figures from the page's analytics exports, added up over the period.

Reach is the exception: it counts different people each day, so it shows the
average day, and with several accounts in view the average for one account. A
day no export covers is a gap in the line, never a zero, and a figure that was
not collected says "Not collected yet". The header's **?** says when each export
was last imported. Engagement opens the rate by platform or by type. Three cards
name the top post, the best time to post, and where the impressions landed.

Point at the trend, a figure or a card and its tools appear at its top right;
Tab reaches them too. **Chart** and **Table** swap the picture for its rows, and
a column header sorts them. **Export** saves what you see as a PNG, or its rows
as a CSV. **Open** shows the details behind it: the top posts, one day,
followers, one time slot or one platform. Press Esc or select outside to close.

On a plan with workspace analytics, the account picker also offers
**Workspace**, under **All accounts**. **Workspace** shows one row a period (weeks on 30 and 90 days,
months on 6 months, 12 months and year to date) with every seat's profiles added
together, one column for each figure that adds, and "days read" for a period built
from part of its days. **Open** marks a period that can still be restated. A figure
that does not add, such as the people reached, is named under the table and never
summed; a figure no profile reported is a dash. Picking an account or **All
accounts** returns to the trend. The picker does not offer **Workspace** on a plan
without workspace analytics.

**Posts** counts every post made in the period: each one Blowhorn sent, and
each one a LinkedIn page's export lists that Blowhorn did not send. A post
sent from several profiles counts once. **Top post** is the post with the most
impressions at its latest reading, and the chart's highest point is labelled
with the top post of that day. The label names the post's opening text whole, up
to 120 characters (then it ends in three dots), on one line; when it is wider
than the chart it ends in an ellipsis at the chart's edge.

**Best time** is the weekday and hour, in your time zone, when the posts sent
then had the most engagement; a post with no send time, such as one written on
LinkedIn itself, is left out of it. A post with no figures yet still counts as
a post, but is never ranked as having none.

**Details** opens a dialog with a tab each for activity per profile
(**Runs**), follower health (**Health**) and **LinkedIn pages**; the HTML
report and **Collect now** are at its foot. The screen refreshes every 60
seconds. The trend, the engagement chart and the charts inside Details each
have **Export**, which saves a PNG or a CSV. With no readings yet, the screen
draws no figures: it offers **Collect now**, which takes the first readings.
See [Collect and read your analytics](/docs/how-to/measure/analytics/).

## This computer

Open This computer from its row on Home's Fleet card, or from the warning line
above the duty switch. It shows whether this computer is on duty, the
background service's state, the engine's version, and the Blowhorn extension
in each Chrome profile. A profile whose extension is a major version behind
the app is listed first, under a notice you can dismiss; see
[Fix the extension's connection](/docs/how-to/troubleshoot/extension-connection/).

When something is wrong, it offers the one fix, such as **Register the
service** or **Start the service**. Its **Troubleshooting** tab shows the
service's log. See
[Keep posting when the app is closed](/docs/how-to/schedule/background-service/).

## Posture

<figure class="docs-figure">
  <a href="/assets/docs/desktop-app/console-posture.webp"><img src="/assets/docs/desktop-app/console-posture.webp" alt="The Posture screen on its Rules tab: a slider with Major Blowhorn at three positions set to Weapons tight, and below it a grid of profiles and platforms showing each one's preset, such as Safety on, Weapons tight, Weapons free or Warming." width="1400" height="1141" loading="lazy" decoding="async"></a>
  <figcaption>Posture on its <strong>Rules</strong> tab with <strong>Show all controls</strong> on. Shown with demo data.</figcaption>
</figure>

Posture holds every rule and limit Blowhorn keeps. **Take leave for the
fleet** and **Stop everything** sit beside its tabs.

- **Rules:** a slider sets how carefully Blowhorn works for everyone:
  **Safety on** (slow), **Weapons tight** (normal) or **Weapons free** (fast).
  A grid below sets a different choice for one platform, one profile, or one
  profile on one platform. Each cell is a bullhorn mark (outline, filled, or filled with arcs for the three levels, in teal, yellow and coral): a tinted disc is a choice, a dashed ring is inherited, and a flame badge means the spot is warming up. A legend above the grid explains each mark.
  See the precedence rules below.
- **Limits:** pace, daily caps, quiet hours, dry fire, typing and pointer
  timing. Each saves as you change it. **Require approval before publishing**
  is a Team plan feature: it shows off and cannot be turned on until your plan
  includes it. Hover or focus it for a link to the plans.
- **Protection:** what happens when a platform pushes back, what the last
  check held back (a row that shows only when the last check held something).
  It also has **How Blowhorn keeps your accounts safe**, one read-only
  section with two headed parts: **Where your sign-ins live** (where your
  sign-ins and passwords are kept) and **Blowhorn will never** (what Blowhorn
  will never do). The first two rows open a dialog whose title has an info
  button beside it; hover the title to see it, with what the section covers
  and a link to its docs page.

  Beside a hold your rules caused, **Do it anyway** runs that one activity
  once, now, and leaves your rules as they are; hover or focus the button to
  read that. In these dialogs and in Limits, a setting's explanation is behind
  its info button, and only state you need at a glance, such as a sign-in
  problem, shows under its name.

**Simple and Advanced.** Posture opens in Simple: the Everyone slider, the
number of exceptions, a warm-up line while a profile warms up, and a link to the
trust section. **Show all controls** switches to Advanced, which has the grid
and every limit, for this visit only. Choose which view Posture opens in at
**Settings > General > Rules of engagement > Open Rules of engagement in**.
Stop everything is in both views; Take leave for the fleet shows in Advanced
(and in Simple while a leave stands).

When a change on Posture does not go through, the answer shows on the control
you used: a red line under the slider, the chip, **Take leave for the fleet**,
**Reenlist** or **Stop everything**, or under the limit you changed in a Limits
window. With dry fire on, a gray line there says nothing changed. A choice kept
on this computer only says so in a gray line under the grid. The line stays
until you use that control again.

See [Choose your rules of engagement](/docs/how-to/settings/choose-your-rules-of-engagement/)
and [Which choice wins](/docs/reference/configuration/#which-choice-wins).

## Settings

Open Settings from the account menu, the popover's gear, or press `⌘,` or
`Ctrl+,`. It opens as a window over the screen you are on, with its sections listed
down the left. Changes save as you make them, so there is no Save button. Close
it with the X or Esc and you are back where you were.

- **General:** appearance, language and voice, notifications, Major Blowhorn, sounds and
  usage sharing. See [Change how the app looks](/docs/how-to/settings/appearance/).
  **Language** is System, which follows your computer's language, English (US) or English
  (UK). English (UK) spells words the British way (organisation, cancelled) and writes dates
  day first; a computer set to English for Australia, New Zealand, Ireland or India gets
  English (UK) under System. Dates, times and numbers across the app are written in the
  language you pick, on your computer's 12- or 24-hour clock. **Voice** picks Military or
  Plain words for the console, menus and popover.

  The Blowhorn extension in Chrome follows the language and voice you pick here once the app
  is running; before it hears from the app, the extension uses Chrome's own language and
  Plain words.
- **Connections:** your Google Drive connections: connect, check again, rename
  and disconnect, and **Remove media after posting**: when Blowhorn deletes its
  copy of a post's media, **Right after it posts**, **30 days after it posts**
  or **Never**. It applies to your whole organization. See [Connect Google Drive](/docs/how-to/set-up/connect-google-drive/).
- **Background & updates:** startup, staying on duty after you quit, the
  update channel and uninstall.
- **Setup:** guided setup and the extension card, which sets the
  [extension mode](/docs/reference/chrome/#extension-mode-classic-or-background).
- **Advanced:** app paths and engine defaults.

Settings edits the same `.blowhorn.yaml` file the command line reads. See
[Settings and configuration](/docs/reference/configuration/).

### Language and voice

**Language** picks English (US) or English (UK), or System to follow your
computer. **Voice** sets the app's wording: **Military** is Blowhorn's own
voice and the default ("New order", "Dry fire", "Rules of engagement",
"Posture"), and **Plain** says the same things in everyday words ("New
activity", "Dry run", "Safety rules", "Safety"). Both voices say On duty, Off
duty and Take leave. Major Blowhorn and his cast stay in both. The change
shows at once.

### Major Blowhorn

Major Blowhorn and his cast guide you through setup and fill empty screens
with a word of advice. Turn off his tips and reactions under **General**,
**Notifications**.

### New findings

When a keyword watch records new findings, the app shows a notice and a count
on Activity's **Findings** button, and sends a system notification instead of
the notice while its window is closed or minimized. Turn all three off under
**General**, **Notifications**, **New findings**. It is on by default.

**Daily report** (**Daily digest** in the plain voice), shown under it while
**New findings** is on, tells you once a day instead of after each watch run.
It is off by default. See
[Hear about new findings](/docs/how-to/grow/watch-keywords/#hear-about-new-findings)
and [Get one digest a day](/docs/how-to/grow/watch-keywords/#get-one-digest-a-day).

### Sounds

Short sounds play for launches, new orders and a reenlist after leave. Turn them off under
**General**, **Notifications**, or pick the family they come from in
**Sound genre**: bugle, pipes, drums or fanfare.

The speaker button in the update window and at the top right of the
Rules tab's Everyone panel turns them off and on too.

## Setup

Setup is a checklist the app opens on when its engine is not ready. It checks
the engine, your organization connection, your Chrome profiles, and whether
this computer is on duty. Each row reports ok, warn or off, with the fix that
clears it. A fix button sits beside its check, or under the check's words when
it is too long to fit beside them, so a check's name stays on one line. You can
map Chrome profiles and register the background service right from this screen.

Under the checklist, the **Update** card shows whether the app is up to date,
with **Check now** and **Update now** on their own row. Beside them, the
Chrome extension card is followed by the switches that set whether the
Blowhorn icon shows, whether Blowhorn starts with only the icon, opens at
login, keeps this computer on duty after you quit, and dry fires by default.

A switch something else holds off says why on the line under it, such as
**Turn on Show in the menu bar first.** The two columns end on the same line,
with **Skip for now** and **Open console** in one row under both. **Open
console** stops just short of the round New activity button, never under it.
In a narrow window the screen is one column in that order.

If you are setting up for the first time, the app opens guided setup instead.
See [Set up Blowhorn at first muster](/docs/how-to/set-up/first-muster-setup/).

## Debug area and support

Something wrong, or a question? Write to the team from the app. No terminal needed. The Contact
support dialog opens from any of these:

- **Help > Contact support…** in the app's menu.
- **Settings > General > Support**, the **Contact support** row.
- The Debug area's **Support** card, from the account menu.
- The **Contact support** buttons beside a failed store read, a stopped service or a fleet read error, which fill in a short report for you.

On Windows, **Help > About Blowhorn** opens an About dialog in the app's own design, over whatever the console shows: the Blowhorn mark, the app's version, and its copyright and license. Close it with **Close** or Escape.

The dialog walks these steps:

1. **Write.** Choose a reason (Report a problem, Share feedback, Ask about the product, Pricing or licensing, Get in touch) and write your message. The reply address starts as your account's email when you are signed in; clear it to send anonymously. **Attach diagnostics** starts on for Report a problem and off for every other reason, and your own choice outranks that default.
2. **Build and review**, only while Attach diagnostics is on. Build the package on this computer, then look at every included file. Nothing is uploaded.
3. **Confirm.** The dialog shows the exact request, the destination and, when a package is attached, its checksum. A request without diagnostics says so.
4. **Send.** One button sends the case.

Sending opens a support ticket with the team, and the dialog shows your case reference. Keep it if you write in. Replies go only to people who gave a reply address, and we do not promise a response time. Anonymous cases are read but get no reply. Going back from Confirm keeps your draft. A failed send keeps its state, so Try again resumes the same case without a duplicate. If support turns the case down, Try again cannot help, so the dialog offers Start over: a new case, keeping what you wrote.

What the package holds, and the matching CLI flow: [Reviewed support packages](/docs/reference/support-packages/).

## Links into the app

The installed desktop app handles `blowhorn://` links without the Chrome
extension. On macOS the link can start the app or reach an open app. On Windows
and Linux, open Blowhorn before using a link to a specific screen.

The view and Support links only navigate. They don't send, save or start an action,
and opening Debug through one skips the in-app audit event. The table shows
common links.

| Link | Opens |
|---|---|
| `blowhorn://open` | The console, where you left it |
| `blowhorn://view/home` | Home (Dashboard) |
| `blowhorn://view/content`, `blowhorn://view/jobs` or `blowhorn://view/runs` | Activity |
| `blowhorn://view/profiles` | Profiles |
| `blowhorn://view/analytics` | Performance |
| `blowhorn://view/safety` | Posture |
| `blowhorn://view/service` | This computer |
| `blowhorn://view/settings` | Settings |
| `blowhorn://view/setup` | Setup |
| `blowhorn://view/diagnostics` or `blowhorn://view/debug` | The Debug area |
| `blowhorn://debug/support` | The Debug area, at the Support card |
| `blowhorn://debug/support/send` | The Support card with **Contact support** open on its first step. Nothing is built or sent until you choose to. |
| `blowhorn://setup/chrome` | Setup, with the Chrome panel open |
| `blowhorn://post/<id>`, `blowhorn://profile/<name>`, `blowhorn://activity/<id>`, `blowhorn://routine/<id>` | That item's details |
| `blowhorn://new` | New order |
| `blowhorn://onboarding`, `blowhorn://signin`, `blowhorn://signup` | Guided setup, sign in, create an account |

Until you are signed in and the extension is ready, a link to a locked screen
opens Home instead. Home, Settings, Setup and the Debug area are always open.

Where a `blowhorn://` link cannot be clicked, as in an email, use its web form:
`https://blowhorn.ai/open/` followed by the same route, for example
`https://blowhorn.ai/open/debug/support/`. The page opens the app, and offers
the download when the app is not installed. It covers every link above except
the item details, guided setup, sign in and create an account.

## Related

- [Set up Blowhorn at first muster](/docs/how-to/set-up/first-muster-setup/) - guided setup.
- [Map Blowhorn profiles to Chrome profiles](/docs/how-to/set-up/map-chrome-profiles/) - the Setup panel behind the mapping.
- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - routines in Activity.
- [Pause and resume posting](/docs/how-to/schedule/pause/) - duty switches, leave and stop.
- [Choose your rules of engagement](/docs/how-to/settings/choose-your-rules-of-engagement/) - the Posture screen in practice.
- [Settings and configuration](/docs/reference/configuration/) - every option the app edits.
- [Reviewed support packages](/docs/reference/support-packages/) - what a support package holds.
- [How Blowhorn works](/docs/explanation/how-it-works/) - app, engine, extension and store.
- [Install the app](/docs/how-to/set-up/install-the-app/) - get the app onto your computer.
- [The Chrome extension, at a glance](/docs/reference/use-the-chrome-extension/) - the side panel, its layout, and the toolbar button.
