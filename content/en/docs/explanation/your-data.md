---
title: "Where your data lives"
description: "What stays on your computer, what your account keeps in sync, and what the extension reads."
weight: 281
---


Three places hold Blowhorn's data, and each holds a different kind.
Nothing here is a step; for the sharing behind it see
[How Blowhorn works](/docs/explanation/how-it-works/).

On your computer: the app with the engine it carries, the engine's folder
(`~/Library/Application Support/Blowhorn/home`, or a contributor's checkout), and your
browser sessions. Browser sessions, meaning the cookies your browser keeps for
LinkedIn, X, Reddit and Hacker News, live in your Chrome profiles, where you made them.
Blowhorn reads them there and copies none of them elsewhere, with one exception: a
Slack workspace session you capture is kept in your account, below.

bsky.app keeps its sign-in in Chrome's storage instead of a cookie. When
Blowhorn looks for your accounts in a Chrome profile, it reads that one
stored sign-in in memory and keeps only who is signed in, whether the
sign-in is good, when it ends, and whether it was made with your own
password or an app password. The sign-in's tokens are never written,
logged, shown, or sent to your account.

Blowhorn's own Chrome trees and the background service's sockets live in `~/.blowhorn`.
That folder is yours alone: each Blowhorn run closes it to the other people who sign in
to the same computer, even when another tool made it open to them.

Every password, token and app password a run signs in with is a credential in your
account, never a file on your computer. Every action Blowhorn takes runs on one of your
computers; Blowhorn never signs in or acts for you from a server.

The daily logs, the run ledger copy, and the scheduler heartbeat live under the log
directory. The run ledger copy is also counted toward every limit, so keep it: without it
a computer cannot tell a lost run history from an empty one. The sign-in to your account lives in your computer's credential store (the Keychain on a Mac, Credential Manager on Windows), or in a 0600
`cloud-token` file beside `cloud.yaml` outside the engine's folder. A plan attestation,
once fetched, is kept in that credential store for the offline grace.

In your account: the content activities, the schedule, the
profiles and their snippets, the ledgers, the run history, and the analytics. Keeping them
in one account is what lets you install Blowhorn on any number of computers,
your own or your teammates', and run them as one. Every computer works from
the same queue, and the computers coordinate through it, so the same post
isn't sent from two of them, and your analytics cover every computer.

Your account holds platform credentials too: GitHub tokens, Hacker News
passwords, Slack tokens and captured sessions, and the LinkedIn, X, Reddit
and Bluesky passwords and app passwords, for every profile.

A Bluesky app password that Blowhorn makes for you can read and send direct messages as
well as post; it is kept only in the profile's Bluesky credential, and turning Bluesky
off does not delete it on Bluesky (delete it in bsky.app, Settings, Privacy and
security, App passwords). To make it, Blowhorn reads your bsky.app sign-in in memory
for a moment and never keeps it. It records which Google Chrome profile each Blowhorn
profile uses on each computer: the computer's name, the Chrome profile's folder and
display name, and the Google account signed in to that Chrome profile. A computer that
isn't signed in to your account runs nothing.

On the platforms: whatever Blowhorn published, amplified, or followed
as you, under your name, subject to each destination's own retention.
A published post is the platform's copy; Blowhorn keeps the link and
the outcome, not the content's master.

The extension acts only in the tab it opened on a supported site, and
reads cookies there only when the app asks, handing them to the Blowhorn
app on your computer.

It also reads the address of each tab, on your computer, to set its
toolbar icon. It hands the address of the tab you are on to the app when
the side panel or New Order / New Activity offers what fits that page.
It reads that page's title, selected text and image addresses when the
side panel offers to save it as a draft, and a post's author and title
when you use a snippet with placeholders on it.
[Chrome extension permissions](/docs/reference/extension-permissions/)
lists every read.

Every action Blowhorn takes is executed on one of your computers,
through your Chrome profile or a platform's API; your account keeps the
queue and results in sync and does not act for you from a server. The
one browser session the app keeps in your account is your Slack
workspace session, saved as that profile's Slack credential. It also
keeps the account number it reads from one cookie on X, Instagram and
Facebook, so it can tell when a Chrome profile is signed in to a
different account.

Platform credentials such as tokens and passwords are a different
matter: they live in your account, as the
[privacy page](https://blowhorn.ai/legal/privacy/) describes. What a run records, such as a new post's link and its
outcome, goes to your account as described above. The extension makes no
requests of its own to any server, sells nothing, and injects no ads.
The [privacy page at blowhorn.ai](https://blowhorn.ai/legal/privacy/) states the same promises; this page
follows it, and the privacy page wins on any difference.

What never belongs in a report, an issue, or a chat message:
credentials, session files, the sign-in (`cloud.yaml`, the `cloud-token` file), and anything
from your Chrome profile directories. A refusal sentence and an exit
code are enough to diagnose with.

## How long your analytics history is kept

Your account keeps each analytics reading for the current month and the 24 months before it,
on every plan. That is the cap, and no plan raises it.

What your plan shows is a separate matter. Free shows the last 30 days in Performance and in
the commands that read history; the 14-day Solo trial shows everything kept and narrows to the
plan's window when it ends. Where a view is narrowed, Performance says so, with how far back
your history is kept, and `blowhorn analytics` prints one line saying the same. Narrowing hides
nothing from you for good: `blowhorn analytics export` takes out everything kept, raw, as CSV or
JSON, on every plan.

Five things remove a reading:

1. Age: a reading older than the current month and the 24 before it, removed monthly.
2. You delete it: a profile's figures, or all analytics, removed at once.
3. You close your account: everything, within 30 days of closure.
4. A platform's terms require it, such as withdrawn consent or a post deleted on the platform:
   what the terms name, as the terms say.
5. An Enterprise retention rule your organization sets: what the rule names, never longer than
   the cap.

A lapsed or downgraded plan is none of these.

## Failure reports

When Blowhorn hits a failure, it queues a failure report on your
computer. A failure is a command that fails, a scheduled pass that
cannot run, the background service that keeps exiting, a lost account
connection or a crash. While **Send failure reports** is on, the report
goes to Blowhorn at once, in the background, even when the app is
closed.

Only a failure that is a break, or that is blocked until you act (you
are signed out, a setting is missing), is reported. A command Blowhorn
refuses on purpose (a mistyped option, a run you cancelled, a limit, a
pause or your plan) is not. A lost account connection is reported when
it has a named cause, or after three skipped passes in a row.

The first report of a failure each day goes at once; if it happens again
that day, one total for the day follows after the day ends, sent by the
next scheduled pass or failure report (the app need not be open).
Nothing is shown when it leaves, and the failure you were looking at
never waits on it.

Failures in the Chrome extension and in terminal or MCP commands go the
same way. A report from a terminal or MCP command, or from a step the
extension took, names where it happened (the extension or the command line). It
carries only a short description of the context: the command's name,
the platform's name, the exit code, whether the extension or Chrome's
debugging connection drove it, the extension's version and Chrome's major
version. A step the extension could not complete (an element not found, a
timeout, a click something covered, a page that did not load) is reported
as that kind of failure and never with the selector, the address or the
page's text.

States only the extension can see (the app is not installed,
the link to it dropped during a run, Chrome refused the debugger, or the
extension raised an error) are handed to the app as one reason from a fixed
list. The extension's version and Chrome's major version go with it. The app
reports these states through the same switch, and the extension itself never
contacts a server.

A problem report you send from the side panel is separate from that switch:
nothing goes until you read the report and press **Send report**. It holds the
activity's title and platform, the failed step, the site and kind of page with
every handle, name and id replaced by `*`, the versions, the run's steps with
their outcomes, the extension's own errors and your note. It goes to the Blowhorn
team as a support case with no name or email. See [Report a problem from
Chrome](/docs/how-to/manage/report-a-problem-from-chrome/).

The app reports the failures the engine cannot see for itself, through
the same switch and the same queue:

- the engine would not start, ran past its time limit or gave an answer
  the app could not read
- a window crashed, stopped responding or could not load
- an unhandled error in the app or one of its screens
- an update or sign-in that failed to run
- setup that finished but could not be saved

A command the engine answered with a failure is the engine's own report,
so the app never sends a second one. Each report carries a failure name,
a code, the part of Blowhorn it happened in and one cleaned sentence
(for an unhandled error, only its type, such as TypeError; never its
message, a stack, a file path, text you typed or a profile name). The
app shows nothing when one is queued or sent.

`blowhorn diagnostics show` prints the reports kept on your computer:
the ones still queued and the ones already sent or set aside, with the
time each was sent. A sent report is anonymous: it carries no account
name, no email, and no post text.

A report carries exactly these fields:

- a report id
- when the failure happened and when it was first seen that day
- how many times it happened that day
- the app (its kind, version, build and channel)
- your operating system (name, version and architecture)
- the failure (its surface, its cause name, its code, a redacted
  one-sentence message, how many scheduler ticks it skipped, and, from
  the extension and the command line, a context of the command's name, a
  platform's name, an exit code, and the extension's and Chrome's versions)
- the schema contract versions this build speaks
- a report id for your computer: a random id Blowhorn makes the first
  time it queues a report, used for failure reports only, so repeats from
  one computer can be counted together. It is never your account's id, the
  id your computer is registered under when you sign in, or a hardware id,
  and it is the same whichever account is signed in, or none. It is made
  only while failure reports are on, and left out when it cannot be kept

It never carries a config file, a log, browser data, a platform account name, a profile
name, a path, a token, or an email. Host names in the message are reduced to "cloud" or
"custom" before anything is queued.

Cloud keeps a sent report for 90 days, then deletes it. A report stays
in your computer's failure queue after Cloud accepts it, marked sent, so
a support package you choose to send lists it; the sender never posts
the same report twice.

If Cloud cannot be reached or answers with an error, the report stays
queued and is tried again with a growing delay (an hour, doubling, at
most a day apart), and again at the next failure, the next time the app
starts and on each pass of the background service. The sender sets
aside, and never retries, a report Cloud refuses as malformed or too
large, a report Cloud keeps refusing after a few tries, and a report
older than the 90 days Cloud keeps one; one such report never holds back
a newer one. Failure reports go this way on their own. A support request you write is sent
only when you submit it.

While Send failure reports is on, Blowhorn can also send a platform-drift capture. It
does that when a Reddit post cannot find the title field, the body editor or the Post
button. It also does it when Reddit does not land on the post page after Post is clicked
and the new post cannot be found in the subreddit's newest posts, or when the posted
title is not read back.

The capture is a support
case marked platform-drift. It includes the command, the platform, the
selector ladder, the site and the path pattern of each page address, the
HTTP status, and the Blowhorn, extension, Chrome and operating system
versions, plus a scrubbed copy of the page. In that copy, known email, token
and cookie patterns are removed, the values set on input fields are blanked,
and link addresses lose their query strings and are reduced to a path
pattern. Other page text and
attributes, including names, addresses and short text you typed, can remain.
The same switch turns these captures off. At most five are queued per day,
and the same fingerprint is not queued again within 24 hours.

You can turn reports off: Settings has a "Send failure reports" switch
in the Privacy card, beside Usage sharing,
and `blowhorn config set defaults.diagnostics.enabled false` does the
same from the command line; they are one setting, and off wins. Off means
nothing is queued or sent, and the reports still waiting to be sent are
deleted (reports Cloud already took are not affected, and are removed
there after 90 days). If the setting cannot be read, for example because
your settings file has a typo, nothing is sent and nothing is deleted until
it can. A build without a Blowhorn client key, such as one
you built from source, sends nothing.

The contact support dialog, at a failure line, sends a separate
message only when you submit it: a category, your message, and your
email only if you typed one in, plus the report id only if you left
"include the failure report" checked. Your message is cleaned the way a
report's is before it is queued: tokens, passwords, emails, paths, quoted
names and host names are removed. Every sentence you wrote stays, up to
2000 characters; only a failure report's message is cut to one sentence.

## Anonymous usage data

Separately from failure reports, your Blowhorn account has a setting for
anonymous usage data, **Share anonymous usage data for product
improvement**. It is on until you turn it off, and it is kept in your
account rather than on one computer, so every computer you use Blowhorn on
follows it.

When sharing is on, the app counts how often each help page or web link is
opened from it, and sends those counts to Blowhorn about once a day. A count
names the page - a Blowhorn help page, or just the site's host name for any
other link - and the day, never the full address, a path, a query, a platform
profile or post, or anything you post or send.

Each batch also carries a random install ID, made on your computer only for
this, so Blowhorn can tell how many computers opened a link rather than how
many clicks there were. It is not derived from your account, your hardware or
any other ID, and it is not made while sharing is off.

With the setting off, nothing is counted, anything counted but not yet sent is
deleted, and nothing is sent. Sign-in, update and system pages the app opens
for itself are not counted. To change it, see
[Turn anonymous usage data on or off](/docs/how-to/settings/share-usage-data/).

## Public activity

Your account also has one setting for whether completed runs can appear in
the public activity feed on blowhorn.ai: **Share my activity publicly**. It
is on until you turn it off. On, a completed run can appear in that feed,
linked to your profile only when your profile is public. Off, your activity
stays visible only inside your org. The setting is kept in your account, so
every computer you use Blowhorn on follows it. To change it, see
[Share your activity publicly or keep it in your org](/docs/how-to/settings/share-activity/).

## Related

- [Get help](/docs/reference/support/) - report a problem without secrets.
- [The Blowhorn app, screen by screen](/docs/reference/use-the-desktop-app/#activity) - run logs in Activity's History.
- [Profile reference](/docs/reference/profiles/) - which secrets live where.
- [Chrome extension permissions](/docs/reference/extension-permissions/) - what the extension may read.
