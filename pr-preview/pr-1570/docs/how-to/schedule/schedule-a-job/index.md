# Schedule a job


> Run posts and other commands on a schedule, from Activity › Routines or the command line.



Put a command on a schedule so it runs on its own, with or without the app open.

## From the app

Open **Activity** in the rail and switch to its **Routines** view. It opens on a week calendar; switch to "day",
"month" or "list" above it, and the screen remembers your choice. Clicking a
day in the month opens that day, and the day view becomes the one it
remembers.

To add one, press the round **+** button in the lower right (or `⌘N` or `Ctrl+N`) and under When to
march choose **Repeat it?** and a standing order, or click a free time in the day or
week calendar to start one at that time. A standing order opens the routine editor on
the profiles you picked, and runs on one platform, so pick only one under Dispatch to.
(The rest of that window, New order, queues a one-off post or runs an action such as an
invite once; see [Use the desktop
app](/docs/reference/use-the-desktop-app/#new-order).)

The routine editor has the command, the browser route, and the exact call, for a case
those choices do not cover. A command that only runs in one place, such as accept on
LinkedIn, can only be saved for that place. One you saved on "all" before keeps running
there. When you edit it, the editor picks that place for you and says so, and saving
stores it. `blowhorn schedule save` does the same when your change names no platform,
and prints one line saying it did.

Before you save it, **Dry fire** in the editor rehearses the routine as you have it and
stops before acting, so nothing is sent or changed. Closing the editor stops it. It works
for every command the editor offers, with two limits:

- A routine that posts to Hacker News is refused, one on "all" platforms included:
  rehearsing it would sign in to Hacker News.
- On Windows, the editor offers Dry fire only for a command that Windows runs, which for
  now is the report. For any other command the button is not shown.

Some routines are rehearsed in Google Chrome, signed in as the profile: posts for
LinkedIn, X or Reddit, accept, withdraw, and an invite that reads your LinkedIn
connections.

A follow routine for GitHub lists who it would follow. One for Bluesky, X or "all"
platforms checks the routine and its profiles and lists no one.

To move a job, drag its next time to another time. Only the next one moves, and
only to a time still ahead; the dashed times after it follow on their own. From
the keyboard, open the job and choose "edit", then change "when".

A job that has finished (it ran once, or gave up after its retries) has no
next time. To run it again, open it, choose "edit" and give it a new "when":
it is scheduled again on the same activity, with its full set of retries, and its
last run stays in its history.

For a repeating job, giving up stops the whole series: when a run uses its
last retry, the job is marked failed and the later runs in the series do not
happen - it does not try again tomorrow. That is deliberate. Repeated failures
usually mean a broken sign-in or a platform checkpoint, and trying again every
day risks the account. `blowhorn schedule why <activity>` says when a series
has stopped; give the job a new time, as above, to restart the series with a
fresh set of retries.

If you have no routines yet, the screen offers "Add sample routines…" instead. It shows
each starter routine with its character, what it does and when it runs. Tick the ones
you want, then press the button that counts them, such as "Add 2 routines". A starter
routine can be ticked only once the platform it needs is connected to its profile; until
then it is grayed out and says which connection to make, such as "Connect LinkedIn to turn this on". When
Blowhorn can't read your connections, it says so instead and nothing can be ticked
until a later read sees them. Starter
routines are added to what you have, and they never replace or edit routines you
already set up.

A starter routine that was added is grayed out for the rest of that
visit, so adding again never makes a second copy. If an add stops partway, the dialog
says how many were added and why the next one was not; the ones
that landed stay added and the rest can be ticked again. Once you have routines, the
"Add sample routines…" button stays in the Routines header, so you can add starter
routines later; a starter routine you already have is grayed out there too. The
"Invite connections to your page" starter routine invites to a preset company page; to invite to another
page, open the routine after adding it and change its page.

Open a job (click it, or focus it and press Enter) and its details appear in a
dialog, a box over the screen. Open its **What**, **When** or **Rules** row to
change it in place, or choose **Do it now** to run it without waiting for its
time. The pill beside its title puts it **On hold** or back **In effect**; the switch on its row in the list does the same. With **Dry fire** on, a run rehearses the routine and claims nothing. When the account is not connected, the preview says the activity is blocked and why, in the same words a real run would meet.

## From the command line

List what is scheduled and whether each activity is due:

```bash
blowhorn schedule list
blowhorn schedule list --due-only

# The first 50 activities. With --json the answer says whether more remain.
blowhorn schedule list --limit 50 --json
```

Check every activity against the supported schema before it costs you a pass:

```bash
blowhorn schedule validate
```

Seed an empty schedule with the starter set. It refuses a schedule that already
holds activities unless you pass `--replace`, which deletes them all first:

```bash
blowhorn schedule bootstrap --dry-run
blowhorn schedule bootstrap
```

Run one pass by hand, or force one activity now:

```bash
blowhorn schedule tick --profile all
blowhorn schedule trigger-now 4
blowhorn schedule trigger-now 4 --ignore-risk
```

If the background service is in the middle of a pass, `trigger-now` waits for
the pass to end and then runs your activity, so a press is never lost to it.

`trigger-now` names a Risk Profile hold, including while the profile is warming
up, and does not run until you confirm or pass `--ignore-risk`. A limit the
platform publishes still applies.

Read or write a single activity. Activity numbers are stable: they are assigned when a
activity is created and never reused, so a number you noted keeps meaning the same
activity:

```bash
blowhorn schedule get 4
blowhorn schedule save --payload '{"Command": "post", "Profile": "all", "Recurrence": "daily"}'
blowhorn schedule delete 4
```

`save` and `delete` accept the fingerprint `schedule get` returns, and refuse
a stale edit rather than writing over someone else's change.

To move a job, change its `Run At`. Its next run moves with it unless the same
payload sets `Next Run At` itself.

An activity that has completed or given up has no next run in `schedule list`.
Giving it a new time - a `Run At` that changes, or a `Next Run At` - runs it
again: the same write sets its `Status` back to `scheduled` and its `Retry
Count` to 0, so it gets its full `Max Retries` again, and keeps its `Last Run
At`, `Last Error` and `Last Log Path`. Raising `Max Retries` alone does not run
it again, and a payload that sets `Status` itself decides the status instead.

```bash
blowhorn schedule save --activity 4 --payload '{"Run At": "2026-10-20 09:00:00"}'
```

## Start an activity now

To run an activity at once instead of waiting for a pass, start it:

```bash
blowhorn schedule start post --profile work --platform linkedin
```

The command names the activity (`post`, `connect`, `follow`, and the rest of
[what a job can run](#what-a-job-can-run)) and takes the rest of the row as a
`--payload`, as `schedule save` does. It saves the activity so it shows in your
history like any other, then starts it right away. With the background service
running, the service starts it and the command answers as soon as the job is
running; the job's outcome is recorded when it ends. Without the service, the
command runs the activity itself and ends when it does.

If this computer already runs an activity for the same platform and profile,
or as many activities as its limit allows, the start waits in line: the answer
says its place, and the activity starts the moment that one ends. A start for
another platform or profile does not wait for it, and a scheduled activity for
the same platform and profile waits for the start's job and runs on the next
scheduler pass.

A pause (this computer, all computers or the activity), a stop, quiet hours or
a Risk Profile hold refuses the start with its reason, as it would a scheduled
run, and a start has no override. A start also needs a recent scheduler pass
on this computer: right after the service starts, wait a minute and try again
if it says the run history is not warm yet.

In the app, **Now** in New order (for an action such as Follow) and **Do it
now** in an activity's details start the activity this way. A line for it
appears at once, reading **Starting** with the computer's name. It changes to
**Next in line** with its place and the reason it waits when the computer is
busy, then to **Running**, and ends as **Done**, **Didn't finish** or **Didn't
start** (with the reason). The line follows the background service, so it
changes the moment the service does, and **Dismiss** removes a line that has
ended.

A start that had to wait also sends a system notification when it begins or is
held; a start that began at once does not. **Do it anyway**, for an activity
held by a pause or a Risk Profile hold, still runs through the pass, because a
start has no override.

To post one content item at once, give `post` the item's id (the `item_id`
that `blowhorn content save --json` answers):

```bash
blowhorn schedule start post --content-item 0b6f7d52-5c1e-4f0a-9e0b-3c6a1d2e4f10 --profile work --platform linkedin
```

The start posts that item and nothing else of the queue, signed for its own
profile and platform; a profile or platform that is not the item's is refused.
The item must be ready: marked ready, not waiting for
[approval before publishing](/docs/reference/configuration/#approval-before-publishing),
and not posted yet. An item that waits for approval is refused with that reason
and nothing is saved, and it posts once someone who may approve it does. The
pauses, the stop, quiet hours and the Risk Profile hold apply as they do to any
start. The item stays in your content queue and the run is recorded in your
schedule and your run history as every post is.

In the app, **Now** on a post, reply or amplify in New order saves the item and
then starts it this way, so it goes out at once instead of waiting for the
platform's next post routine. Where your posts wait for approval, or when the
item is dated for later, nothing starts and the item waits as before. If the
start is refused (a pause, quiet hours, a Risk Profile limit), the item stays in
the queue and the line for it says why.

`--dry-run` checks that the activity can be saved and says what a start would
do, and saves and runs nothing. It does not tell you whether a pause or limit
would hold the start; a real start does.

## What a job can run

A job runs one Blowhorn command with its own profiles, platforms and
parameters. `post`, `comment`, `follow`, `accept`, `withdraw`, `analytics`,
`report` and `watch` are schedulable. `find` is not:
it prints search results and changes nothing. A scheduled `watch` keeps what
each run finds and lists only what is new: see
[Watch keywords](/docs/how-to/grow/watch-keywords/).

`Recurrence` takes `once`, `hourly`, `daily`, `weekly`, `monthly`, or
`every:<minutes>` for a minute count. A job whose profile is `all` runs for
every profile except the excluded ones; name a profile in the activity to include an
excluded one for that job only.

Each job runs the same command you would type for that activity (`blowhorn report
--profile all --platform all ...`), and its log, under `<log-dir>/scheduler/` as
`schedule-activity<N>-<date>-<time>.log`, reads like that command's own output.
A `follow` job on every platform is the one exception: that line cannot be typed by hand, so the job runs Bluesky,
GitHub and X in turn, each for the profiles that have an account there, and fails with the reason in its log (and as
`Last Error`) when none of its profiles has one.
`schedule get <N>` names the last run's log as `Last Log Path` on the computer
that ran it, for about two weeks after the run. It is blank anywhere else, and
once that log has been deleted. An older log is still in that folder.
Each pass also records its heartbeat so `blowhorn schedule status` can report
it, and appends one line per pass to the run ledger. When the pass cannot reach your account it claims nothing,
exits 3, and says so in one line.

One activity can run under its own rules of engagement while the rest run under the
profile's choice: see [One activity on its own rules of engagement](/docs/how-to/settings/choose-your-rules-of-engagement/#one-activity-on-its-own-rules-of-engagement).

## Related

- [Pause and resume posting](/docs/how-to/schedule/pause/) - stop every claim without stopping the service
- [Find out why a job did not run](/docs/how-to/schedule/why-not-run/) - read one activity's state in one command
- [Keep posting when the app is closed](/docs/how-to/schedule/background-service/) - the background service that runs the passes
- [Change your defaults](/docs/how-to/settings/defaults/) - pace, excluded profiles, logs
- [You're in control](/docs/explanation/youre-in-control/) - the limits every scheduled job runs under

