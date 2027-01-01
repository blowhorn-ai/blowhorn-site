---
title: "Fix the Chrome extension connection"
description: "Reconnect the extension, resolve version mismatch, and clear bridge and profile contention."
weight: 194
---


When a run says the extension is not connected, check its status. On Windows,
run `blowhorn chrome --help` first. If your installed build does not list
`extension-status`, [update the Windows preview](/docs/how-to/set-up/install-on-windows-preview/#update-and-remove).
Until then, use `chrome://extensions` to check whether Blowhorn is installed
and turned on in the Google Chrome profile you use.

If `extension-status` is listed, it opens no tab and contacts no platform:

```bash
blowhorn chrome extension-status
```

The report describes the native host manifest, install route and connection.
An answered hello confirms the extension is loaded in Google Chrome and
talking to Blowhorn. A registration or manifest alone does not confirm that.

## Extension not installed

The native host and the Chrome extension are separate. If Blowhorn is missing
from `chrome://extensions` in the Google Chrome profile you use, add it from
[the Chrome Web Store](/docs/how-to/set-up/install-the-chrome-extension/#from-the-chrome-web-store)
in that profile. If it is already listed but turned off, turn it on instead.

## Turned off, and Chrome asks you to accept permissions

Chrome's menu says Blowhorn is disabled and offers **Accept permissions**, and
pressing it leaves the extension off. `chrome://extensions` shows Blowhorn
turned off, and the Blowhorn app says that profile needs the extension.

Chrome does this by itself, most often on Windows, after it resets a
profile's protected settings on start ("Chrome detected that some of your
settings were corrupted by another program and reset them"). The reset drops
every extension in the profile. When the profile is signed in to a Google
account that syncs extensions, Chrome then adds Blowhorn again from the
account, and when the account last saw an older Blowhorn version it adds it
without its permissions. Blowhorn has not asked for anything new: the prompt
lists the permissions it always had
([Chrome extension permissions](/docs/reference/extension-permissions/)).

To turn it back on, in the Chrome profile that shows the prompt:

1. Open `chrome://extensions` and find Blowhorn.
2. Turn its switch on. Chrome lists the permissions under "The newest version
   of "Blowhorn" has been disabled because it requires more permissions."
   Press **Re-enable**.
3. If the switch goes back off, press **Remove** on Blowhorn, then add it
   again from
   [the Chrome Web Store](/docs/how-to/set-up/install-the-chrome-extension/#from-the-chrome-web-store)
   in that profile. An install you start yourself is given its permissions
   when you press **Add extension**.
4. Open the Blowhorn side panel and check that it says "You're all set".

Removing the extension clears what it kept in that profile; the side panel
connects it to the app again when you open it. Your
content, schedule and accounts are in your Blowhorn account and are not
touched. Other extensions the reset dropped come back the same way: add each
one again from the Chrome Web Store.

## Not connected

### Windows preview

If your build lists `extension-status`, run `blowhorn chrome extension-status
--json`. Check both `registered_manifest_path` and `manifest_state`. An empty
registration (`registered_manifest_path` is `null`) means Chrome has no
per-user registration to find the host, even when the manifest file on disk
is current.

If registration is absent or the manifest is missing or stale, run
`blowhorn chrome extension-install` from the same Windows account you use to
open Chrome, then check status again. The command registers the native host;
it does not add the extension to a profile. Do not switch to an administrator
account or use `--profile` or `--ensure` for Windows registration. If Chrome
reports the extension is on and status still shows no connection, close and
reopen Chrome from your Windows desktop, then check again.

### macOS

A run repairs a missing or stale native host on demand. If the Chrome profile
has no install route, the run registers the extension for that profile and
checks the connection again. Ahead of a run, check one mapped profile with
`blowhorn chrome extension-install --profile <name> --ensure`.

If the socket is still missing after the check and Chrome is running, reopen
Chrome in that profile or accept the install offer. When Chrome is closed,
[the run opens it on that profile](/docs/reference/chrome/#opening-chrome-when-it-is-closed).
While another run holds the bridge, wait for it to finish and check again.

## Version mismatch after an update

A Blowhorn upgrade does not reinstall the extension. When the extension is
older than the app accepts, its side panel says "This extension doesn't
work with your Blowhorn app yet." instead of "You're all set". To update it:

1. Click the Blowhorn icon in Chrome's toolbar to open the Blowhorn side panel.
2. Click **Upgrade**. The extension asks Chrome for the update and
   restarts itself once Chrome has downloaded it; the side panel closes when it
   does. If a run is at work, the update waits until that run finishes.
3. If the panel says Chrome checked a moment ago, wait a few minutes and
   click **Check for update** again.
4. If your build lists `extension-status`, run it again to check the connection.

If the panel says Chrome has no newer version, the Chrome Web Store has
not published one yet, or the extension was loaded unpacked. For a store
install, take the
[store update](/docs/how-to/set-up/install-the-chrome-extension/#from-the-chrome-web-store)
once it is published (never load it unpacked over a store install). For
an unpacked copy on macOS, run
`blowhorn chrome extension-install --profile <name> --ensure` and
relaunch Chrome. The ensure leaves a store install alone, since Chrome's
updater owns it, and never forces a store update.

When the profile is ready the panel also has **Check for update**, so you can take an update
before the app requires it.

After an update, the Service screen's Extension rows say the same thing: a
profile whose extension is behind the app reads "update available", and one
below the version Blowhorn needs reads "update needed". A behind extension
still runs, and never holds an app update back.

A profile whose extension is a whole major version behind the app (2.6.2
while the app is 3.0.17, for example) reads "a major version behind" and
is listed first, by name. While any profile is that far behind, a notice
above the rows counts those profiles and names the same way to update:
open Chrome in that profile and use **Upgrade** or **Check for update** in
the Blowhorn popup. The extension still runs there.

**Dismiss** puts the notice away for the profiles it counted; the rows
keep saying which ones they are, and the notice comes back if another
profile falls a major version behind or the app reaches its next major
version. Profiles that share a version a few releases behind are counted
on one line, with every profile under **Show all profiles**.

## "Update the Blowhorn app" when the app is current

Chrome starts the extension's native host once and keeps it until the
extension lets go. After you install or move the Blowhorn app, Chrome can
still be talking to the host the previous app started, and that host
cannot read the newer app's setup, so the panel asks you to update the
app. The extension handles this itself: when the host reads as outdated
and no run is at work, it lets go of that host and Chrome starts the one
the installed app names. The panel says it is checking for a moment and
then shows your real state. If a run is at work, the switch waits until
the run finishes.

If the panel still says to update the app:

1. Open the Blowhorn app and check its version against the latest
   release. If it is older, update it.
2. If it is current, close the panel, wait a minute, and open it again:
   the extension tries a fresh host again then, and waits longer
   between each later try.
3. If it still says so, quit and reopen Chrome.

## Bridge busy

```text
another blowhorn run holds the Chrome extension bridge (pid 1234)
```

One mapped profile runs in one process at a time. Another run is acting as
that profile: wait for it, or stop it -- the message names its pid. Your activities stay queued, and a scheduled
job tries again on its next run. A run that has hung stops sending its
heartbeat, and after 30 seconds without one the bridge is released on
its own, so a wedged run cannot hold the bridge indefinitely.

## Profile in use

When a run says the profile is in use by another Blowhorn process, the same
rule holds under any driver: wait for that run, or stop it. The profile is
skipped and its activities stay queued.

## Related

- [The Chrome extension, at a glance](/docs/reference/use-the-chrome-extension/) - the side panel and its layout.
- [Choose how Blowhorn reaches Chrome](/docs/how-to/settings/launch-mode/) - run under another mode instead
- [Troubleshooting](/docs/how-to/troubleshoot/troubleshooting/) - start from a symptom instead
- [Keep posting when the app is closed](/docs/how-to/schedule/background-service/) - stop a pass cleanly before retrying
