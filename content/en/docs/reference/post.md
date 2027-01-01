---
title: "Posting: pending activities and platform behavior"
description: "What 'pending' means for a queue activity, the one-click rule, and how posting behaves on each platform. Every flag and example is in the CLI reference."
weight: 216
---


Publishes the queue's pending activities and amplifies existing content.
This page covers what the command reference cannot say: what counts
as pending, the one-click rule, and how posting behaves on each
platform. Every flag and example for the command is in
[`blowhorn post` in the CLI reference](/docs/reference/cli/post/); the steps live
in the how-to guides under Related.

## What "pending" means

An activity is pending when "Approved?" says `yes` or `true`, "Date Promoted"
is empty, "Promote On" is due or blank, and the profile and platform
resolve. `--check-queue` lists the pending activities without publishing
anything, opening no browser and hitting no API. `--dry-run` walks the
whole run, printing what would go out, and marks nothing done. Its summary
is a simulation, not a publishing result: simulated rows are counted under
`Simulated`, never `Succeeded`, the status reads `simulation completed -
publishing not validated`, and the stages under the summary say which were
validated (queue validation, and authentication where a sign-in or
credential check ran) and which were skipped (compose editor interaction,
text input and post submission; the editor stages are not applicable on an
API platform). A dry run that simulates cleanly therefore does not prove
the editor or typing would work on the real run. A dry run whose profile the account check refuses (signed in as another account, or no account confirmed) ends with exit 1 and says the reason whole above the summary table, so a script can tell it from a passing rehearsal. A live run the account check stops exits 1 too, under `--profile all` as well: nothing is sent for the refused profile or activity, and with `-v` the summary reads `failed: the account check refused the post`. The `comment` queue does the same, reading `failed: the account check refused the comment`. Neither exits 1 for this when the same run sent or clicked something your account could not record, so that a retried job does not send it twice.

With `--json`, a run that publishes or simulates publishing prints one JSON
object alone on stdout and sends its lines and tables to stderr, so a
script can parse stdout whole. A dry run and a real run print the same
fields, and `dry_run` tells them apart:

```bash
blowhorn post --profile company --platform bluesky --dry-run --json
```

```json
{"ok": true, "dry_run": true, "platform": "bluesky", "status": "completed",
 "pending": [{"activity": 2, "profile": "company", "platform": "bluesky", "destination": "",
              "scheduled": "2026-11-20 00:00:00", "amplify": "", "preview": "Release day."}],
 "results": [{"profile": "company", "platform": "bluesky", "total": 1, "succeeded": 1, "failed": 0,
              "held": 0, "unread": 0, "status": "simulation completed - publishing not validated"}]}
```

`pending` lists the posts found due and `results` holds one entry per
profile, the two tables as data. On a dry run `succeeded` counts posts
simulated, never published. A run that exits 1 prints the same fields with
`ok: false` and an `error` sentence. GitHub's `--amplify` adds `already`
(the reactions the target already carried) to each result, and `--message`
adds the sent message's `link`.

`--check-queue` and `--resolve-studio-draft` publish nothing, and with
`--json` each prints its own object alone on stdout, its lines on stderr:

```bash
blowhorn post --check-queue --profile all --platform bluesky --json
```

```json
{"ok": true, "check_queue": true, "platform": "bluesky", "status": "completed",
 "pending": [{"activity": 2, "profile": "company", "platform": "bluesky", "destination": "",
              "scheduled": "2026-11-20 00:00:00", "amplify": "", "preview": "Release day."}],
 "notices": []}
```

`pending` holds the rows a run would publish, the PENDING POSTS table as
data, and `notices` every other line the check prints, such as the
exclusions applied and each `WARNING:`. `--resolve-studio-draft --json`
prints `resolve_studio_draft: true`, a `resolved` entry for each pending
YouTube upload (its `activity`, `profile`, a `result` of `cleared`, `none`
or `not_cleared`, and the `detail` sentence) and `notices`. A line either
one refuses, or a store that does not answer, prints `ok: false` and
`error`, as a publishing run does.

`--dry-run --payload-stdin` is a dry fire of one post that is not saved:
the post's values (the fields `content save` takes, naming one Profile and
one Platform) arrive as JSON on stdin and take the same dry run, printing
each stage as it is reached (`Dry fire · signin · signed in to LinkedIn`).
It writes nothing to your Blowhorn account - no post, routine, ledger entry
or run record - and `--json` ends with the dry fire's own result, its stages. Hacker News is refused,
because its dry run signs in. The app's New order uses it for **Dry fire**.

A YouTube order is refused, with or without a Data API consent, and exits
1: `post cannot run this: a dry fire on a platform whose walk is not
modelled (YouTube's upload dialog)`. Save it and preview it with a
plan-only `--dry-run` instead.

```bash
echo '{"Platform": "LinkedIn", "Profile": "company", "Message Text": "Release day."}' \
  | blowhorn post --dry-run --payload-stdin --json
```

Posting is one click per run. A clicked control with no confirmation
read back is recorded as clicked, outcome not read, counted as neither
posted nor failed, and never retried by the run. It still counts toward
the Risk Profile's caps, since it may have gone out. See
[How Blowhorn avoids repeat posts](/docs/explanation/never-twice/).

A run checks your Risk Profile's caps again before each activity after
the first. An activity past a cap is not sent and stays pending, and the
summary's status names the cap that held it: `2 held (hourly cap)`,
`1 held (daily cap)`, or both. A reply waiting for its parent's post reads
`held (waiting for its parent)`. A YouTube activity can also be held for a
reason that is not a cap, such as a Data API rate limit or a scheduled run
that leaves an engagement for a run you start; the status names that reason
too. See
[Held activities in the run summary](/docs/reference/platforms/youtube/#held-activities-in-the-run-summary).

## Platform behavior

LinkedIn, X, Reddit and Hacker News drive your Google Chrome through the
extension. Slack, Bluesky, GitHub and YouTube post through their APIs, and
YouTube only with the profile's own Data API consent. A YouTube run opens
no browser: a plan-only `--dry-run` checks each upload, comment, reply,
like and Posts-tab post and says which ones a real run refuses, and a
real run sends uploads, comments, replies
and likes through the Data API. A real run refuses, before anything is
sent, an upload, comment, reply or like from a profile without the
consent, and every Posts-tab post
([YouTube](/docs/reference/platforms/youtube/#what-a-real-run-refuses)). Reddit
activities need their subreddit as `r/<name>` in "Destination" or "Amplify";
without one the activity is skipped. A "Comment on" activity addressed to a
LinkedIn or Reddit location becomes a comment under `post` as well as
under `comment`; X has no comment flow.

GitHub is amplify-only under `post`: `--platform github` needs an
`--amplify` issue or pull-request URL, or a GitHub activity's "Amplify"
column, and refuses without one.

### Long posts become threads

On X and Bluesky, a message too long for one post goes out as a thread
instead of being cut. Each platform counts as it does itself: X counts 280,
with a link as 23 whatever its length and an emoji or a Chinese, Japanese or
Korean character as 2; Bluesky counts 300 graphemes, the characters a person
sees, and also caps each post at 3,000 UTF-8 bytes. On X each cut falls at the
best break it finds: a paragraph, a line, the end of a sentence, then a word. A
thread is never split inside a tag.

### Posts over a limit fail before Chrome opens

Before `post` opens Chrome, it checks every pending activity against the
limits recorded for its platform (`blowhorn platforms capabilities` lists
them). An activity over a limit fails on its own with a note that gives the
count and the limit and carries the error code
[blowhorn-engine-1057](/docs/reference/error-codes/blowhorn-engine-1057/). Nothing is cut to
fit, and the rest of the queue goes on. When every activity is refused,
Chrome does not open.

- **Text and title.** A post's text, and the title on Hacker News, Reddit and
  YouTube, must fit. A reply or comment over its limit fails. A post to X or
  Bluesky is split into a thread instead of failing for its length; a Bluesky
  post fails only when a single character as Bluesky counts it is over 3,000
  UTF-8 bytes.
- **Uploaded files.** An activity naming more files than its platform takes,
  or a file it cannot post, fails the same way.
- **Only recorded limits count.** A limit the registry holds no value for, such
  as LinkedIn's, is never enforced. A limit past its review date is still
  enforced, and the note says it is overdue for a re-check.
- **Everywhere.** The same check runs for a dry run, a scheduled job, the Dry
  fire (`--payload-stdin`) and `--message` to Slack. `--check-queue` lists the
  pending activities that would fail. `--ignore-risk` does not skip it.

### Tags

A tag is written in each platform's own form in that platform's "Message
Text", and is never placed on a guess:

| Platform | A tag is | What Blowhorn does |
|---|---|---|
| LinkedIn | picked from LinkedIn's own list | Refuses any post, Page post, group post, repost with thoughts or comment whose text holds `@name`, naming the activity and the tag, before Chrome opens - a dry run too. Write the name without `@` to send it as plain text. |
| X | `@handle` | Types it as written. A tag that ends a line (only spaces or punctuation before the line break) is refused, because the line break could pick from X's suggestion list instead. A thread is never split inside a tag. |
| Bluesky | `@name.domain` | Looks each handle up before the first post goes out and sends the tag linked to that account. A handle that names no account refuses the activity, with nothing sent. |
| Reddit | `u/name` or `r/name` | Types it as written. |
| Slack | `<@U…>`, a member's id | Sends it as written. A plain `@name` is plain text. |

What each platform shows for a tag that went out has not been recorded yet.

## Related

- [`blowhorn post` in the CLI reference](/docs/reference/cli/post/) - every flag and example for this command.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the run in practice.
- [Content queue columns and activity states](/docs/reference/content-queue/) - what the activities hold.
- [Platforms](/docs/reference/platforms/) - per-platform actions and limits.
- [CLI reference](/docs/reference/cli/) - every command and flag.
- [How Blowhorn avoids repeat posts](/docs/explanation/never-twice/) - one click per run.
- [You're in control](/docs/explanation/youre-in-control/) - dry run, pace and the built-in limits.
