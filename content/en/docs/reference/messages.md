---
title: "Messages and exit codes"
description: "Every refusal sentence keyed by its first words, with the cause, the fix, and the exit code."
weight: 219
---


What a failed run prints, why, and what fixes it. Entries are keyed by
the sentence's first words. Exits: 0 ran clean; 1 the run failed; 2 the
invocation was wrong; 3 your account was unreachable. A run cancelled
at a safe point (between passes, or by Stop in the side panel) exits 75.

## Your account

A run that needs your account and cannot reach it prints the cause's own
wording, then `error: store unavailable`, and exits 3. There is no
traceback. Check the connection and run again; nothing was published
and nothing was marked done.

`Not signed in to Blowhorn. Sign in to continue.` (or `Blowhorn refused the
sign-in. Sign in again to continue.` when a sign-in expired or was revoked)
means this computer has no usable sign-in. The run adds
``Run `blowhorn auth login` to sign in.``, ends with `error: not signed in
(blowhorn-engine-1015)`, and exits 3. Run `blowhorn auth login`, or sign in
from the app, and run again. With `--json` the answer is `{"ok": false,
"error": ..., "code": "blowhorn-engine-1015"}`.

## This computer is not registered

`error: this computer is not registered` (exit 3) means the scheduler has work
due but this computer has no registration with your Blowhorn account in the
selected organization, so it cannot claim anything. The scheduler registers the
computer by itself before each pass; this appears only when that registration
did not go through. Sign out and back in in the Blowhorn app, or run
`blowhorn auth login`, then the next pass claims work. Nothing was started.

Any other store error prints its own sentence and exits 1. A ledger
write your account refuses names the person and stops the run before its
next platform action, so the run halts rather than acting without
recording.

A value your account would not take, such as a title, message or note
over its length limit or a link without `http://` or `https://`, is
refused before anything is sent. The sentence names the value and its
limit (`Comment on must be a link that starts with http:// or https://
and has no spaces. Nothing was sent.`) and the command exits 1. Change
the value and run again.

## Eligibility and plans

A profile you named that is eligible for nothing in scope stops the run
with the reason and exits 1. `--profile all` skips such profiles
quietly instead. A run the organization's plan does not cover exits 1;
an unknown `BLOWHORN_ENTITLEMENT` value is refused by name rather than
read as off. Dry runs are never refused: they publish nothing. See
[Plans and limits](/docs/reference/plans/).

## Chrome and the extension

`another blowhorn run holds the Chrome extension bridge (pid ...)`: two runs want
the extension at once, and the message names the holding run's pid.
Wait for the other run or stop it; this run did nothing. A holding run
that stops sending its heartbeat is released automatically after
30 seconds.

`chrome refused the connection (Allow was declined ...)`: the attach
handshake did not complete. Keep a Google Chrome window open, approve the
Allow dialog, and run again. In a scheduled pass the Allow window is
short; prefer the extension default.

`extension_outdated` with two versions: the installed extension is older
than the run needs. Reload or update the extension and run again.

`error: chrome unavailable`, with `(blowhorn-engine-NNNN)` after it when
the case has a code: the run could not get a tab in Chrome at all, so
nothing was read, clicked or sent. Most often Chrome was not running,
Blowhorn opened it for the run, and the start did not get as far as the
extension; the same line ends a run when the extension does not answer.
The sentence above the summary says what happened and what to do, and the
code names the case; the codes are listed under
[Opening Chrome when it is closed](/docs/reference/chrome/#opening-chrome-when-it-is-closed).
Exit 1, and the run's record keeps the sentence as its error.

`error: chrome profile refused`: the same ending for one profile's own
cause: its Chrome profile mapping does not hold, or another Blowhorn run
is using that profile on the same site. The sentence above the summary
says which. Exit 1 for a run that named the profile; a run over every
profile skips it and goes on.

`analytics` and `profile auth` put a few words on the row instead. An X
`analytics` row's status reads `error: session did not open`, or
`error: session busy` when another Blowhorn run is using that profile on
X, and the run still completes. A `profile auth` row reads
`failed (chrome unavailable)` or `failed (chrome profile refused)` with
the sentence as its detail.

`in use by blowhorn process ... · waiting up to 60s for it to finish`: a
sign-in check (`profile status --check-sessions` or `--check-platform`)
found another Blowhorn run using that profile on the same site, most
often the desktop app's own timed check. It waits, then reads the
session as usual. One check waits a minute in all, however many
sessions are in use.

`not checked · still in use by blowhorn process ...`: the other run was
still going when the minute ended, so the check did not read that
session. This is not a failed check and says nothing about the sign-in:
the last recorded result is kept. Check again once that run finishes.

`Chrome didn't respond. Make sure Chrome is open with the Blowhorn extension, then try again.`:
a scheduled run's Chrome extension did not answer in time. Last Error shows
this sentence. The log keeps the raw timeout line. Open Chrome with the
Blowhorn extension and try the activity again.

`The Chrome profile for <profile> isn't connected to Blowhorn.`: the activity's
Chrome profile has no connected Blowhorn extension. Connect that profile, then
run again. This is separate from a timeout.

`error: page did not load`: Google Chrome was running. LinkedIn did not
finish loading in the Blowhorn tab, or its received list could not be
read. The sentence above the summary says which, and nothing was done.
Run the activity again. Exit 1.

A profile with no Chrome mapping on this computer, a mapped directory
Chrome no longer has, or an identity that drifted since binding is
refused by name before anything opens, with the command that re-maps
it. There is never a fallback to another profile.

## Sign-in

`X session expired ... redirected to login page` and `Reddit session
expired ... redirected to login page`: sign in again in that Chrome
profile, by hand, then run again. `X rejected the credentials for
@...`: the stored username or password is wrong; fix it and run again.
A CAPTCHA or second-factor challenge always hands back to you; an
unattended run never waits. For X, see
[Fix a sign-in that stopped working](/docs/how-to/troubleshoot/sign-in-problems/).

## The queue and the schedule

`title is ... characters; Hacker News allows 80 ...`: shorten the
title to 80 characters; the activity failed rather than truncating because a
submission cannot be edited after it lands. `Rate limited: HN said
...`: Hacker News throttled the run; the activity failed, wait before
retrying, and never retry to beat the limiter.

`Unsupported Recurrence '...'` and `Invalid recurrence interval
'...'`: the schedule activity's word is not one Blowhorn knows; use `once`,
`hourly`, `daily`, `weekly`, `monthly`, or `every:N`. See
[Job options and schedules](/docs/reference/jobs/).

`Could not download the media: ...`: the activity's `Image URL`, `GDrive
Link`, or `Video URL` could not be fetched, and the sentence says why. The
host:

- could not be reached after its retries;
- accepted the connection and sent nothing for 30 seconds;
- took longer than 10 minutes to send the file;
- broke off mid-transfer;
- answered with an HTTP error;
- sent a file over Blowhorn's cap (25 MiB for an image, 1024 MiB for a video);
- or sent something that is not a PNG, JPEG, GIF, WebP, HEIC, MP4, MOV, or
  WebM file (often a sign-in page: make the link public or download it
  yourself).

The activity fails and stays pending; nothing was published, and the run goes
on to the next activity. The caps are Blowhorn's own, not a platform's limit.

An activity `sent, outcome not read` (a Slack, Bluesky, YouTube or GitHub send) means an earlier
run, or another computer, already claimed that send in your account and its answer was never
recorded. Nothing is sent again; check the platform first. To send it again, clear "Date Promoted"
with `blowhorn content save`: that also lets go the earlier send, so the next run posts the
activity (a queued comment row too). A Bluesky follow is let go the same way by a completed `blowhorn unfollow` of that account.

An activity `clicked, outcome not read` is not an error: the sending control
was clicked and no confirmation was read back. Check the platform,
then clear "Date Promoted" to try again or leave it. See
[Content queue columns and activity states](/docs/reference/content-queue/).

## Failures inside Blowhorn

A failure Blowhorn has no specific sentence for still prints one sentence
and a `Details:` line, then exits 1. The `Details:` line names the file it
wrote, `blowhorn-errors.log`, under `accounts/<your account id>/` (or
`machine/` before sign-in) in Blowhorn's log directory:
`~/Library/Application Support/Blowhorn/home/data/logs/` on a Mac and
`%LOCALAPPDATA%\Blowhorn\home\data\logs\` on Windows. The log holds the
full error with anything that looks like a password, token or cookie
removed. Share that log when you report a problem. Add `--debug`, or set
`BLOWHORN_DEBUG=1`, to see the full error on the terminal as well.

`Blowhorn's browser engine didn't start, so nothing was done.`: the browser
engine bundled with Blowhorn exited before the run could use it. Nothing was
opened, sent or recorded. Update or reinstall Blowhorn and run again. See
[Fix Blowhorn when its engine won't start](/docs/how-to/troubleshoot/engine-wont-start/).
What the browser engine printed is in the error log, not on your terminal.

`Something went wrong inside Blowhorn.`: nothing more specific is known yet.
Run it again. If the same thing happens, share the log the `Details:` line
names.

## Related

- [Content queue columns and activity states](/docs/reference/content-queue/) - activity states including unread.
- [Job options and schedules](/docs/reference/jobs/) - recurrence words.
- [Plans and limits](/docs/reference/plans/) - plan refusals.
- [Fix a sign-in that stopped working](/docs/how-to/troubleshoot/sign-in-problems/) - expired sessions.
- [How Blowhorn paces itself](/docs/explanation/reliability-and-anti-bot-design/) - why a run stops instead of retrying.
