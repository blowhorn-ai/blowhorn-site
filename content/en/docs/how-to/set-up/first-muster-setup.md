---
title: "Set up Blowhorn at first muster"
aliases: [/docs/how-to/set-up/first-run-setup/]
description: "What each step of the desktop app's first-muster setup does, and what it never does."
weight: 33
---


The guided setup opens by itself the first time you open Blowhorn, and every
time after that until you finish it. If you quit partway, or come back with
Home's **Finish setting up**, it checks what is already done and opens
straight on the first step that isn't, with one line saying so.

Once you are signed in, you can also leave it with **Finish later**: that
finishes setup only when everything setup needs is in place (you are signed
in, the engine answers, and the extension is ready). Short of that, the
wizard closes for this session and opens again the next time you open
Blowhorn, with the line beside Home's **Finish setting up** naming the next
step, such as **Next step: connect the Google Chrome extension**. The sign-in
screens don't offer it, since you still need to sign in, and neither do the
organization pick or the step that sets up your account.

It never asks whether to pick up first. If your sign-in ended, it asks you
to sign in once, then picks up the same way. If you are signed out when you
open Blowhorn, it starts at Sign in. Uninstalling removes that progress with
the sign-in, so the next open is a first muster.

If you set Blowhorn up before this setup existed and you are still signed
in, it doesn't open by itself. Updating alone never opens it again; it
reopens by itself, from the first step, only when a new version of Blowhorn
needs something your earlier setup did not do.

- **Sign in:** one screen does the welcoming and the signing in: Major
  Blowhorn says hello and tells you to sign in first. Choose **Continue in
  your browser**, whether or not you have a Blowhorn account yet.
  The first screen also has **Watch the intro**, a short video from the Blowhorn
  YouTube channel. It does not play by itself, and the app asks YouTube for nothing
  until you press it. Offline it shows "Watch when you're back online"
  instead. Video tips on Home work the same way: a poster and a play button
  online, and nothing is requested from YouTube until you press play.

  The button opens Blowhorn's sign-in page in your browser. If you are new,
  choose **Sign up** there. Either way, the browser brings you straight back
  to the app; if you sign up with an email address, that happens once you
  confirm it. Once you are signed in, setup goes straight on
  to setting up your account, with no **Next** to press; if your account
  belongs to more than one organization, it stops there for you to pick
  one.

  Point at an organization, or move to it with the keyboard, to see its
  description and its ID, which tell apart two organizations with the same
  name. **Back** from the next step still shows who you are signed in as,
  with **Not you? Sign out**.

  There is no extra page asking you to allow it. If the browser attempt
  fails, or you close it before finishing, **Cancel** on the waiting screen
  stops the wait right away - you never have to wait it out - and **Open it
  again** ends the old attempt and starts a fresh one. See [Create a
  Blowhorn account](/docs/how-to/set-up/create-an-account/).
- **Google Chrome first:** before the welcome, and again before setup
  picks up a computer that is already signed in, Blowhorn checks Google
  Chrome. While that check blocks, it is the only screen, and it moves on
  by itself once Google Chrome is usable.

  With no Google Chrome on this computer, the screen says Blowhorn works
  inside Google Chrome and asks you to install it. **Get Google Chrome**
  opens Google's download page. A Google Chrome older than Blowhorn needs
  says to update it to that version or newer, then relaunch it. **How to
  update** opens Google's update steps. A Google Chrome that has never been
  opened says to open it once so it can set itself up. **Open Google
  Chrome** opens it. If Google Chrome does not open, the screen says so:
  open it yourself, then come back to Blowhorn and setup carries on.
  Signing in does not need Google Chrome, so each of these screens also
  offers **Sign in** while you are signed out: a Chrome problem never
  keeps you out of your account.

  Google Chrome is found in your computer's Applications folder or in
  your own `~/Applications`. Each of these screens watches on its own,
  about every 15 seconds and again when you come back to Blowhorn's
  window, and carries on as soon as the check passes. There is no
  **Check again** and no **Back** on them. If Safari or another browser
  is your default, that note waits for Blowhorn's own window.
- **Blowhorn won't interrupt you:** one screen says Blowhorn is a Google
  Chrome extension. It is added to each Chrome profile you turn on in the
  next step, and it works in a Chrome window of its own, so you keep using
  your computer while it posts, likes and connects for you. **What's a Google
  Chrome profile?** explains the rest if you want it. If another browser,
  such as Safari, is your default, the screen says it stays your default:
  there is nothing to change. **Continue** moves on. The row of five steps
  across the top (Mission, Sign in, Browser, Profiles, First activity) shows
  where you are on every screen, and **Back** at the bottom left returns to
  the screen you came from, and moves the keyboard to its title. Blowhorn keeps
  the screens you have been through, so Back works the same after you quit and
  reopen the app. Going Back and then forward again with the same choices
  never saves them a second time or opens another window.
- **Profiles:** Blowhorn shows what it found in each Chrome
  profile: the Google account, and the platform accounts signed in or
  saved there. Mark each Chrome profile and each account **in use** or
  **not in use**. For a profile that isn't in Blowhorn yet, confirm the
  name it will be created under. The profiles you mark in use are the ones
  the next step installs into, and a profile you mark not in use is left
  alone. Chrome's main profile is not listed here, since Blowhorn never
  works in it, even when the Blowhorn extension is installed there (from
  the Chrome Web Store or by Chrome sync); a line under the list names it
  and says so. A main profile an earlier setup already mapped is listed
  and keeps its switch. A profile without the extension is listed too:
  the extension is added to it in the next step.

  If the main profile is the only one you have, the screen
  reads **Blowhorn needs a Google Chrome profile of its own**. Choose
  **Create Blowhorn's Google Chrome profile**, and Google Chrome is asked to open a new window
  in a profile of Blowhorn's own (Chrome should make the profile the
  first time, and open the same one after). The window opens on the
  sign-in page of the first account setup found, or LinkedIn's when it
  found none, never a blank tab. Blowhorn posts from this profile, using
  the accounts you sign in to there. Your main profile is left
  untouched. Before you create it, the screen draws your window beside an
  empty, dashed one where Blowhorn's will open. Sign in there once to
  LinkedIn, X and the rest.

  Until an account is signed in on Blowhorn's profile, a message above the
  list says: in Blowhorn's Google Chrome window, sign in to the accounts
  Blowhorn posts from, and Major says "Report for duty in the new window."
  Under the message is a checklist: **Blowhorn profile created** (Done), then a
  row for each platform Blowhorn posts to, each **Waiting** with a spinner
  until it is read signed in on that profile, then **Signed in**. **Open the window again**
  reopens the last sign-in page Blowhorn opened, or the window itself. If
  that window does not open, Blowhorn says why beside the button. The app
  looks again about every 15 seconds, and when you come back to its window,
  and the message goes once an account is signed in there. You can add the
  rest later, any time.

  Each Chrome profile lists only the accounts Blowhorn found signed in.
  The platforms it found none on fold into one row, **Sign in to another
  platform**, with how many it holds; choose it to open the list. A platform
  with no account signed in has **Set up** there. Its **Open in Google Chrome** opens that Chrome profile on the platform's
  sign-in page, before you confirm too, and saves nothing. Sign in there,
  then come back: the app notices the sign-in by itself (it looks when you
  return to its window and about every 15 seconds), or choose **Discover**.
  If none of the profiles you turned on is signed in to an account yet, a
  note beside **Confirm** says so. You can still confirm and add accounts
  later from Profiles.

  Rather add a profile yourself? The steps are under **What's a Google
  Chrome profile?** on that screen.

  On **Confirm**, Blowhorn creates the profiles you marked in use, saves the
  handles (and a GitHub token or Bluesky app password once **Check** has
  signed in with it), and maps each of those Chrome profiles. A profile you
  mark not in use is recorded that way: its mapping on this computer is
  removed, and a run of every profile skips it. A profile you had already
  excluded stays excluded. Marking it in use again removes that skip only
  when this screen added it.

  The Blowhorn profile and its saved sign-in stay. An account you mark not
  in use is skipped on this computer, and its saved sign-in stays too.
  Nothing is created or installed until you confirm. See [Map Chrome
  profiles](/docs/how-to/set-up/map-chrome-profiles/).
- **Getting ready:** Blowhorn finds your Chrome profiles, then says what it
  installs - the Chrome extension in the profiles you marked in use, plus a
  helper, the `blowhorn`, `blowhorn-axi` and `blowhorn-mcp` commands for the whole
  computer - and waits for your **Continue** before writing anything. It
  adds its extension only to the profiles you marked in use on Confirm
  troops, one at a time: Chrome opens Blowhorn's page in each, and you click
  **Enable now** (or **Add to Chrome**) there. There is no administrator
  prompt and no profile you left out is touched.

  Each step shows as it runs, and the disabled **Next** carries the time
  left; **Continue** stays on screen while the install runs, reading
  **Installing…**, and if it takes longer than usual, **Start again** says
  so itself. A profile that already has the extension on needs nothing. One
  ready profile you chose is enough to go on. Once they are all ready, a
  checked list names what you now have, and each line opens the page here
  that introduces it.

  On Windows, once a profile is ready, this screen also says where to look
  if you don't see Blowhorn's icon by the clock. See
  [Keep the icon in sight](/docs/how-to/set-up/install-on-windows-preview/#keep-the-icon-in-sight).

  If Google Chrome is on this computer but has never
  been opened, setup stops on its own screen before the welcome, and
  again here if that changed, and asks you to open Google Chrome once.
  Chrome creates its profile list on that first open, and there is no
  list for Blowhorn to read before it. The same screen appears when you
  reopen Blowhorn already signed in, or come back to a setup you left.

  A chosen profile whose Blowhorn extension is behind the version this
  app needs stops on its own screen too, including when you reopen
  Blowhorn already signed in: **Update in** that profile
  opens the extension's store page there, and the app carries on once
  the extension is current. If that page does not open, Blowhorn says
  why in the lower-right corner and the screen keeps its one message.
  **Check again** stays on Getting ready for the install itself. When
  Getting ready holds, it says why and what clears it. If Blowhorn is on in
  Google Chrome but the helper file it talks through is missing, **Check
  again** adds it back. If the helper is out of date, **Check again**
  updates it and the line asks you to restart Google Chrome. If the helper
  is fine and Chrome has simply not connected, quit and reopen Google
  Chrome, then **Check again**. A profile's row says the same in a few
  words: **Helper file missing**, **Helper out of date** or **Not answering
  yet**. If a step
  does stop with something wrong, its screen says what stopped in one
  sentence, and **Copy details** keeps the details for support: the command
  that failed, the Blowhorn version, the exit code and the reason, with tokens,
  email addresses and your user folder's name left out. See
  [Install the Chrome extension](/docs/how-to/set-up/install-the-chrome-extension/).
- **First activity:** pick a platform to start with. Platforms with an
  account you signed in to come first, and the rest say they need an account
  first, also when you come back to setup at this step. Then add a sample
  activity for that platform: each one says what it does, when it runs and
  what it needs. **Add** saves it on or off as the Starts column of
  [Sample activities](/docs/reference/sample-activities/) says, and the line
  under **Add** says which: a sample that starts on, such as Weekly report or
  Accept invitations, runs on its schedule, and one that publishes or sends
  waits in Activity held, off, until you turn it on. **See every sample
  activity** opens the full list. Or choose **Start from New activity** to make your own with that
  platform already picked. **Skip for now** finishes guided setup, and Home
  won't ask for a first activity again. See
  [Sample activities](/docs/reference/sample-activities/).
- **Home:** you're done. Connect your platform accounts any time. See
  [Platform accounts](/docs/how-to/set-up/platform-accounts/).

## Leaving a Chrome profile out

A Chrome profile you leave unchecked on Confirm troops is not in use, and
guided setup leaves it alone: it gets no extension from this setup, no
Blowhorn profile and no mapping.

If you run guided setup again and leave out a profile that an earlier
setup already put the extension in, this setup cannot take the extension
out of that one profile, and it never removes an extension on its own.
The extension stays in that profile
until you remove it there yourself (in that profile, open
`chrome://extensions` and remove Blowhorn). This setup never adds it
again, never maps that profile, and its being ready there counts for
nothing here.

## The rest of the app stays limited until Getting ready

- **Limited until then:** the rail's places (Dashboard stays open), and the
  **+** New activity button, stay locked until you're signed in and the
  extension is ready. Home, and any place you already opened, stay on
  screen, and anything that would take you somewhere else - a rail item, the
  popover's buttons, a capture link - brings you back to Home instead.

  There is no separate training page. While the guided setup is open it
  fills the window, with no rail beside it; sign in from the sign-in step.
  The rail does not add another Sign in, and it hides this computer's status
  until you are signed in.

  After setup, if you are signed out, Home's **Finish setting up** opens the
  guided setup again. The popover shows **Welcome to Blowhorn** and one
  **Open Blowhorn** button, which opens the console, instead of a pause or
  an error; signed in with the extension not ready yet, it shows **Finish
  setting up** and the same one button. When you are signed in, the account
  button stays usable, so you can still sign out or open the docs.

  After setup, if Blowhorn can't check your sign-in or the Chrome extension,
  Home and the popover say so, for example **Couldn't check your sign-in**.
  You haven't been signed out, and there is nothing to set up again. Blowhorn
  keeps trying by itself; to try at once, choose **Try again** on Home.
- **It checks for real:** the lock reads your actual sign-in and extension
  state each time you come back to the window, so signing out later locks it
  again until you sign back in. The extension counts as ready once it's
  turned on in at least one Chrome profile, set to install by your
  organization's policy, or answering. Getting ready never adds the
  extension twice: once Chrome is set to add it, it writes nothing again.
- **Open it again any time:** choose **Guided setup** on Settings' **Setup**
  page.
- **Missing tools come first:** if Blowhorn's own tools aren't set up on this
  computer yet, the Setup screen shows first. See
  [Install the app](/docs/how-to/set-up/install-the-app/).

## Going back and forward is safe

- **Next checks first:** each step checks that its work is really done (you're
  signed in, the extension is ready in at least one Chrome profile you marked
  in use, your choices are saved) before it lets you go on. If it isn't, the
  step says why, right under the button.
- **Back never redoes harmful work:** going back and forward again skips what's
  already done. The extension is never added twice, sign-in is not repeated
  while you're signed in, and a sample activity is never added to your
  list twice.
- **Re-checking is fine:** finding profiles again and changing a choice are
  safe to repeat.
- **No pop-ups:** every status and every reason shows on the step itself,
  including when your progress couldn't be saved.
