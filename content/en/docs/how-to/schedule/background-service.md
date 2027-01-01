---
title: "Keep posting when the app is closed"
description: "Run scheduled passes from the background service, and quit cleanly."
weight: 153
---


Scheduled passes keep running with no window open. One background service owns
the schedule: it runs a pass when an activity falls due, re-scans at least once
a minute, and starts with a pass as soon as it starts.

## Check the service

```bash
blowhorn service status
blowhorn service start
```

`service status` names the owner, whether the service is running, the last
pass and the pass in flight. `service start` loads the service if it is stopped
and asks a running one to look at the schedule now. In the app, the "this
computer" screen shows the same state.

The same screen shows whether the versions agree: an **Extension** row names
a Google Chrome profile whose extension is behind the app, and an **Engine** row
names an engine that is not this app's. A behind extension still runs, and
Chrome updates it on its own schedule; update it sooner from the Blowhorn
popup (**Upgrade**, or **Check for update**). An extension below the version
Blowhorn needs cannot run anything until it is updated.

While no pass is running, the service also tells your Blowhorn account that this
computer is still here, about once a minute, so the computer shows online there
between passes. It sends nothing while you are signed out.

When this install is signed in to a Blowhorn account, one pass runs at a time. A
second `blowhorn schedule tick` while that pass is running stops, and Blowhorn
says it is already running on this install. A `blowhorn schedule trigger-now`
(the app's **Run now**) never stops: it says the check is finishing, waits for
it, then runs its own activity. The pause, quiet-hours and Risk Profile holds
still apply, and an activity another computer or the pass already took is
refused by name.

The owner tells you who manages it: the desktop app registered it itself, or
the command line installed it from a file. When the app owns it, the app's
setting **Keep this computer on duty after quit** (on by default)
decides whether quitting stops it. Quitting with a pass in flight asks what to
do, in a small prompt in the Blowhorn window that lists what is running:

- **Finish, then stop** lets the service end the pass, then stops it.
- **Cancel and stop** ends the pass after the step in progress - the post being
  published, or a run that can't be interrupted safely - and the rest goes back
  to the queue. It resumes the next time Blowhorn or the service starts, and
  nothing is marked failed.
- **Stay open** (or closing the prompt) changes nothing.

However the app is quit - the menu, `⌘Q`, the Blowhorn icon's Quit, a quit
from another app, or a `SIGTERM`, `SIGINT` or `SIGHUP` - it stops the commands
it started, removes its icon and exits within a few seconds. A quit by
signal (logging out, for example) has nobody to answer the prompt, so with the
setting off and a pass in flight it takes **Finish, then stop**. With the
setting on, no quit of any kind touches the service.

On Windows the same setting covers the sign-in task the app set up. With it
off, quitting stops the service (as `blowhorn service stop` does, waiting a
short time at most) and asks the same question when a pass is in flight. The
next time you open Blowhorn it starts the service again, but only if quitting
the app stopped it: a service you stopped yourself with `blowhorn service stop`
stays stopped until you run `blowhorn service start`.

Windows reads each state of that task as it is. A running task reads **On duty** in the
rail and **Running** on This computer, with the pass in flight when there is one. A
task you stopped, or one that is set up but not running, reads **This computer is off
duty** with **Start the service**, which starts it again. A task that was never set up
reads the same with **Register the service**.

Blowhorn also starts a set-up task that has died while the app is open, at most once
every ten minutes; a task you stopped with `blowhorn service stop` stays stopped.
**Status can't be read** appears only when the engine itself could not read the task,
and then it names the reason.

## When the service keeps exiting

If This computer says the background service keeps exiting, the service starts,
stops at once, and your computer starts it again, so nothing scheduled goes out. The
**Service** row on the Status tab names the likely cause in one line. Choose **See
how to fix it** to open the Troubleshooting tab, where a card says why, read from
the service's own log:

- **The likely cause**, and what to do about it. A step Blowhorn can take for you
  is a button: **Register the service**, **Update Blowhorn**, **Open service log**
  or **Contact support**. When Blowhorn itself crashed, **Open service log** opens
  the error log that holds the full details. After you take one, the card reads the service again and
  says whether it now runs or still exits. That answer stays only while the service
  is in the state it describes; when the service changes again, the card shows the
  new state instead.
- **The last line the service logged**, and an **error code** such as
  `blowhorn-engine-1007` to quote to support.

Below that card, the Troubleshooting tab has the rest: how the service last exited,
who registered it, and the service log's last lines, with **Open log** and **Show in Finder** (**Show in File Explorer** on Windows).
If the log can't be opened, the screen says why.
From the command line, `blowhorn service status --json` carries the same facts
under `last_exit`, `logs` and `diagnosis`.

Blowhorn 1.100.0 through 2.0.1 had one such cause on every signed-in computer: the
service's control connection lived inside the account's log folder, whose path is
longer than macOS allows for one. Update Blowhorn, and the service starts on its
own.

## When the service is not running

If This computer says the background service is not running, the service stopped and nothing started it again, so nothing scheduled goes out. The screen says so in a card, not a banner: what is wrong, since when, the likely cause read from the service's own state, the last line it logged, and an **error code** to quote to support. For a service that keeps failing with no cause read, the likely cause says how its last run ended: with an error, or stopped by a signal. The rail's red line, "Blowhorn service is not running on this computer", opens it, and moves keyboard focus to the card's heading, so the next Tab reaches the card's first step.

The card lists the steps for that code, and each step Blowhorn can take is a button, so the fix offered matches the cause:

| State | Error code | Steps |
|---|---|---|
| Not registered | `blowhorn-desktop-1004` | **Register the service**, **Contact support** |
| Registered but stopped | `blowhorn-desktop-1005` | **Register the service**, **Open service log**, **Contact support** |
| Not running | `blowhorn-desktop-1006` | **Restart the service**, **Register the service**, **Open service log**, **Contact support** |
| Keeps failing, cause not read | `blowhorn-desktop-1007` | **Register the service**, **Open service log**, **Contact support** |

Four other states show their code and steps in the banner under the header: turned off in a Mac's System Settings (`blowhorn-desktop-1008`, **Open Login Items**), running from another copy of Blowhorn (`blowhorn-desktop-1009`, **Register the service**). The other two are passes stopped while the process is alive (`blowhorn-desktop-1010`, **Restart the service**, **Open service log**, **Contact support**), and a status that cannot be read (`blowhorn-desktop-1011`, **Read again**). [Error codes](/docs/reference/error-codes/) lists each code's causes in full.

After you take one, the screen reads the service again and says whether it now runs. The **On duty** switch follows the same state: it cannot read on while the screen says the service is not running.

A service the engine diagnosed as exiting gets the same card with its own code, such as `blowhorn-engine-1007`, and the cause in the diagnosis's words, with four quick buttons (**Restart the service**, **Re-register the service**, **Open service log**, **Report the issue**). The full card with its remediations stays on the Troubleshooting tab.

The app also checks on its own. At launch it confirms the service process is actually alive and on this app's version, not only that the system holds its registration, and starts it again when it finds it registered but dead. While Blowhorn runs, the schedule state arriving with the service dead starts it again, at most once every ten minutes while it stays dead. A registration that fails is tried again every two minutes, up to thirty times, and the failure is shown on This computer instead of sitting silent.

## When the service runs but passes say Blowhorn is unreachable

A pass that cannot reach your Blowhorn account is skipped and tried again on the next
pass; the service itself is fine. Each failed attempt writes one line to that pass's log
(and to the daily error log) saying why the connection failed:

- `dns`: this computer could not look up the address - check the network or VPN.
- `timeout`: the request got no answer in time.
- `tls`: the secure connection was refused or intercepted - a proxy or VPN is the usual cause.
- `refused` or `reset`: something closed the connection.
- `other`: none of the above; the line also names the error's type.

The Service log on the Troubleshooting tab shows what the service has written since it last
started. Its first line says when that was, which process it is and which version:
`service run: started at 2026-11-20 09:49:50 (pid 25304, Blowhorn 2.11.1)`. Every line below it
is from that run. **Open log** opens the whole file, which is never cleared, so it also holds
earlier runs and versions, each beginning with its own start line.

## A separate data folder

A run that sets `BLOWHORN_USER_DATA_DIR` (a test, a packaged check, or a second
copy of the app's data) does not register, re-register, or remove the shared
background service. Scheduling on this computer runs from the normal install.

That run also leaves `~/.zshrc`, `~/.local/bin`, the app's open-at-login item, the
`blowhorn://` link handler and the installed app in `/Applications` alone. It never
reads the account you signed in with in your login Keychain. It keeps its own
sign-in and Google Chrome folders inside its data folder, along with the files the
app writes for the Chrome side panel and the last schedule reads it shows while the
engine is slow. So it never changes what the side panel in your own Google Chrome
shows. Its icon reads `test`, and its tooltip says `Blowhorn (test)`.

It still reads the service's state, so Setup shows it, and when it quits it stops
any Chrome it started on a throwaway folder under the system temp directory.

The normal install registers the service only after it has written `engine.json`.
Until that file exists, it waits and tries again quietly, so the service does
not start, fail, and start again.

## Install it without the app

On a computer without the desktop app:

```bash
blowhorn service install
```

A checkout installs its own service under the label `ai.blowhorn.service.dev`, so
it never replaces the installed app's `ai.blowhorn.service`. The engine inside
Blowhorn.app cannot install one: `service install` and `service update` stop with
one line that names the fix, Open Blowhorn, then This computer, then Register the
service. A file-installed `ai.blowhorn.service` that a checkout wrote before this
label existed shows as legacy in `service status`; `service update` moves it to
`ai.blowhorn.service.dev`.

`service test` validates the schedule and previews a pass the way the service
would run it. `service stop` drains the pass in flight before it stops; the
definition stays, and `service start` loads it again. `service update` brings
a file-installed definition up to date with the checkout, and only reloads
when it differs.

A definition installed before the engine became a single binary still passes
`engine/blowhorn.py` as its first argument, puts the checkout's `venv/bin`
first on `PATH` and sets `PYTHONUNBUFFERED`. It keeps running, because the
wrapper it starts drops that argument, but `service status` reports it out of
date on `ProgramArguments` and `EnvironmentVariables`. Run `service update`
once to rewrite it. An attach Chrome agent from that time is rewritten the same
way by `blowhorn chrome attach-chrome install-agent --allow-other-users`.

Every verb takes `--dry-run` to print what it would do, and `--json` for the
shape the app reads.

## Cancel a pass in flight

```bash
blowhorn service cancel
```

Cancelling stops at the next safe point, never mid-post: the activity the pass was
on returns to the queue exactly as claimed, with no retry counted, and the
next pass takes it up again. The run ledger records the pass as cancelled,
never failed. The cancel asks the running service to stop its pass, however
the service was started, and quitting the app with a pass in flight offers it
as **Cancel and stop**.

## Related

- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - create the activities the passes run
- [Pause and resume posting](/docs/how-to/schedule/pause/) - hold claims without stopping the service
- [Find out why a job did not run](/docs/how-to/schedule/why-not-run/) - read one activity's state
- [Uninstall Blowhorn](/docs/how-to/manage/uninstall/) - remove the service for good
- [You're in control](/docs/explanation/youre-in-control/) - what an unattended run will and won't do
