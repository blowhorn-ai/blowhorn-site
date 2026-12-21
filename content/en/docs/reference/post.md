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

`--dry-run --payload-stdin` is a dry fire of one post that is not saved:
the post's values (the fields `content save` takes, naming one Profile and
one Platform) arrive as JSON on stdin and take the same dry run, printing
each stage as it is reached (`Dry fire · signin · signed in to LinkedIn`).
It writes nothing to your Blowhorn account - no post, routine, ledger entry
or run record - and `--json` ends with the result. Hacker News is refused,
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
instead of being cut: past 274 characters on X, and past 300 on Bluesky.
On X each cut falls at the best break it finds: a paragraph, a line, the end
of a sentence, then a word. A thread is never split inside a tag.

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
