---
title: "Update Blowhorn"
description: "Install a newer Blowhorn from the app, follow each step as it runs, and what to do if an update stalls."
weight: 190
---

Blowhorn tells you when a newer version is out and installs it for you. You
need no GitHub account, and your settings, data and background service are
kept.

## Start an update

When a newer release is out, the popover shows a card with the new
version and an **update** button. The Home screen (the **Update to
Blowhorn** card at the top of its results column), the Setup screen
(**update now**) and the This computer screen
offer the same update. Press any of them.

The app also checks each time you open it. If that check finds a newer
release, a prompt in the console window asks before anything is downloaded:
**Update now** starts it, **Later** skips that version.

You can check on demand instead of waiting: choose **Check for Updates…** in
the app's menu (the **Blowhorn** menu on a Mac, **File** on Windows). If you are up to date it
says so; if the check fails it says why; if a newer release is out, the
console window asks before anything is downloaded, exactly as above.

Whichever way the update starts, the download checks once more for the
newest release before downloading anything, so the version installed is
the latest one at that moment, even if the offer you clicked named an
older one. There is no second prompt for the newer version: the click
already said update. If that last check fails, nothing is downloaded;
try the update again.

Blowhorn may also tell you it is out of date itself: when the server's
minimum app version is newer than the build you run, a scheduled pass
claims nothing and `schedule status` names the cause `app_outdated`.
That is the same update, reached from the other side -- press **update**
here and the next pass claims again.

`/Applications/Blowhorn.app` is one app for every macOS user on the Mac.
While another user on this Mac has Blowhorn open, or has its background
service running after quitting it, the update says so and waits: it installs
once they quit it and their service stops. If `/Applications/Blowhorn.app`
belongs to another account on this Mac, or your account can't write to the
Applications folder, the update is not started and says why before anything
is downloaded: update from the account that owns it, or reinstall Blowhorn
from yours.

## What you see while it updates

In the console window the update covers the whole window, so you can see it
is working wherever you started it; nothing else can be done until Blowhorn
reopens. In the popover the same steps show under **Open console**. Each
step is named as it happens:

1. **downloading**, with a progress bar, the percent done, how many MB of the
   total have arrived, and about how long is left. The time left comes from
   how fast the download has been going over the last few seconds.
2. **installing**. The new app is put in place of the old one.
   If anything fails, your current version is put back.
3. **finishing setup**. Blowhorn runs `blowhorn setup --yes` to refresh its
   Google Chrome connection for the new version: the native host file
   (`com.blowhorn.chrome_extension.json`) and the small launcher it names,
   rewritten only if they are out of date. Nothing else changes: Chrome is not
   opened, and your Chrome profiles, other apps' hosts, sign-in and Blowhorn
   settings are left alone. If you installed `blowhorn-axi` globally, it is
   updated too.

   Blowhorn also checks the Chrome extension's version against
   the new one: if Chrome has not pulled the matching extension yet, the
   update still goes ahead, and the Service screen says so, with how to
   update the extension. A behind extension still runs. Only a check that
   cannot run at all stops the update, and your current version is put back.
   This usually takes a few seconds. If it fails, your current
   version is put back.
4. **relaunching**. Blowhorn closes and the new version opens. Before it
   closes, Blowhorn stops the background service, so the running service is
   never the old version's; the new version registers the service against
   itself as soon as it opens. A scheduled pass the old version started
   finishes on its own, and the new service waits for it before it starts
   its next one, so the service is never left off while that pass runs.

   If the update cannot relaunch, the current version stays open and
   registers the service again. If the new version does not start, your
   previous version is put back and says so
   ([If an update fails](#if-an-update-fails)). If Blowhorn asks what to do about work in
   progress before it closes and you choose **Stay open**, the new version
   stays installed and opens the next time you start Blowhorn, or when you
   press **update** again.

Installing and finishing setup have no bytes to count, so the bar
sweeps and Blowhorn says how long the step usually takes, for example
"usually about 20 seconds". Blowhorn times these steps on your computer each time
it updates and uses those timings next time. Until it has its own, it uses
timings measured on an Intel iMac: about 20 seconds to
copy the app and a few seconds to finish setup.

## Your data moves with the update

A new version may keep your data in a new place. When it does, the first
time the new version opens, it carries your profiles, settings, run history
and pause over before the background service starts. You need no Terminal,
and there is nothing for you to do. The old place is left exactly as it was.

If a scheduled pass is running when the new version opens, the carry waits
until the pass ends, and the background service keeps running meanwhile.
If the carry cannot finish, the service is put back as it was and the next launch
tries again. A notification says what was carried, and the Setup screen's
**This computer on duty** row and the Service screen carry the same line.

## If an update stalls

If the download stops moving for 30 seconds, or a step runs for well over
its usual time, Blowhorn says so and offers two buttons (in the console,
**Close** also hides the update window while the update keeps going):

- **Retry** stops the update and starts it again. Your current version stays
  installed until the new one takes its place. Once the new version is in
  Applications, Retry cannot stop the update: if finishing setup ends well,
  Blowhorn reopens on the new version, and if it fails, your current version
  is put back. Nothing is downloaded again.
- **Release page** opens the release on GitHub so you can update by hand.

On Windows nothing is installed until Blowhorn closes for the Windows
installer, so Retry starts the update again up to that point. Once Blowhorn
is stopping its background service to close, Retry cannot stop the update:
the installer runs and Blowhorn reopens on the new version, or on your
current version if the install fails
([Install the Windows preview](/docs/how-to/set-up/install-on-windows-preview/)).
Windows 3.0.30 cannot update itself in the app: install the next version by
running its installer by hand.

On Windows an update also has to leave your background service running the new
version. Blowhorn waits up to about a minute for a pass in flight to finish
before it stops the service (a pass still running then is ended). It shows the
update still moving while it waits. After the update it checks the service
itself and records the result, so a service that did not start is named on
**This computer** instead of reading as off duty without a reason ([Install the
Windows preview](/docs/how-to/set-up/install-on-windows-preview/)).

The info button after the two buttons says how long nothing has moved.

## If an update fails

Blowhorn says what went wrong and that your current version is still
installed, with **Retry** to start again and **Release page** to update by
hand. The release page opens only when you choose it.

If the new version is installed but Blowhorn could not reopen itself, it
says so and offers no release page. Quit Blowhorn and open it again to
start the new version.

On Windows the installer runs after Blowhorn closes, so a failure there is
shown the next time Blowhorn opens, saying whether your previous version was
restored. That time Blowhorn does not also ask whether to update: **Retry**
in the same window starts the update again, and **Close** leaves your
current version as it is. The next time you open Blowhorn it asks as usual
([Install the Windows preview](/docs/how-to/set-up/install-on-windows-preview/)).

A Mac update whose new version does not start is shown the same way. If the
new version has not started within 90 seconds of the relaunch, Blowhorn puts
your previous version back and opens it. That version shows the same window,
saying that your previous version was restored, and does not also ask whether
to update that time.
If your previous version cannot be put back, Blowhorn keeps the new version
where it was and opens it again, so you always have a Blowhorn to open.

### If an older Mac install reports a missing Python file

If the update fails during finishing setup and names `engine/bin/python`,
an older install is trying to use Python. The current Mac app includes its
own engine and doesn't need Python.

- **The message says the previous app was restored.** Quit Blowhorn, then
  [download, verify, and install the signed Mac app](/docs/how-to/set-up/install-the-app/).
  Replace the app in Applications without running an uninstaller. If the
  replacement still doesn't start, see
  [Fix Blowhorn when its engine won't start](/docs/how-to/troubleshoot/engine-wont-start/).
- **The message says rollback failed, or doesn't confirm restoration.**
  Keep the backup if the message names one. Before replacing anything,
  [contact support](https://blowhorn.ai/support/) with the exact message.

Your Blowhorn settings and data live outside the app. Don't delete the data
folder or your Google Chrome profiles to fix this update.

## Update by hand

On the release page, download the new version and install it over the old
copy: on a Mac, open `Blowhorn-<version>-mac-universal.dmg` and drag
Blowhorn to Applications; on Windows, run
`Blowhorn-<version>-x64-setup.exe`. The update in the app does this for you.
See [Install the app](/docs/how-to/set-up/install-the-app/) and
[Install the Windows preview](/docs/how-to/set-up/install-on-windows-preview/) for how
to check a download yourself.

## If you installed with Homebrew

The app does not update a command line installed with Homebrew. Run
`brew update`, then `brew upgrade blowhorn`. The Chrome extension keeps
connecting to the new version without running `blowhorn setup` again, unless
you upgrade from a release older than 3.0.30
([Install the command line with Homebrew](/docs/how-to/set-up/install-with-homebrew/#upgrade)).

## Related

- [Install the app](/docs/how-to/set-up/install-the-app/) - download, verify and open
  the signed app.
- [Fix Blowhorn when its engine won't start](/docs/how-to/troubleshoot/engine-wont-start/)
- [Uninstall Blowhorn](/docs/how-to/manage/uninstall/)
