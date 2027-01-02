# Slack


> What Blowhorn can do on Slack, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on Slack.

- **Reach:** API, never the browser.
- **Signs in with:** Slack browser session (`SLACK_XOXC_TOKEN`, `SLACK_D_COOKIE`, `SLACK_TEAM_DOMAIN`); Slack user token (`SLACK_USER_TOKEN`); Slack bot token (`SLACK_BOT_TOKEN`), kept in your Blowhorn account.

<!-- END generated opening -->

Sends a message as you to a channel, a person, or a thread. One
profile sends. `blowhorn post --platform slack --message` sends one
ad-hoc message with no queue activity.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for Slack.

| Limit | Value |
|---|---|
| Post | 40000 |
| Reply | 40000 |

<!-- END generated limits -->

## Supported actions


- **[Publish a post](#action-post)**: Sends a message as you to a channel or to a person, as #channel, @user, a channel ID, or a channel link, or replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can't read is refused, never sent somewhere else.
- **[Comment or reply](#action-comment)**: Replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can't read is refused, never sent somewhere else.
- **[React to a message](#action-react)**: Adds an emoji reaction to a message. A reaction already there is left as-is. Take it back with --remove.
- **[Collect performance statistics](#action-analytics)**: Reads the reactions and replies of the messages Blowhorn sent, once a day, and the member count of each channel it posts to as a daily level of that channel, with the Slack app's own token. Limits: Read-only; needs no paid Slack plan. Slack gives only the current member count, so each day's reading is the history. Members are never followers. A channel the token cannot read is skipped on its own and the run names the permission Slack says is missing.


## Slack messages

Send from a queue activity or ad hoc. An activity sends to its own target; `--message`
with `--target` sends one message you type, with no activity read or marked
done, and `--target` redirects the run's queued Slack activities. The target
is a `#channel`, `@user`, channel id, channel link, or message link for
a thread reply; anything else is refused, never sent somewhere else.

A link counts only when it opens on your workspace's own `slack.com`
address, exactly as Slack's **Copy link** gives it
(`https://acme.slack.com/archives/C0123/p1776000000000100`). A link to
another site that only mentions `slack.com` is not a Slack link.
One profile sends a `post` run, named with `--profile`; the profile from
the defaults file does not count as named. `blowhorn slack send` can send
as several profiles (`--profile work,personal`); see the [CLI reference](/docs/reference/cli/).

## Reactions and replies

`blowhorn analytics --platform slack` reads the reactions and replies of the messages Blowhorn
sent from a profile, with the workspace's **app token** through the official Web API:
`reactions.get` for the reactions and `conversations.replies` for the thread's `reply_count`.
It never uses the captured browser session that `slack send` can use, so a profile that
has only that session shows no figures and the run says an app token is needed
(`SLACK_BOT_TOKEN` or `SLACK_USER_TOKEN`).

| Needs | For |
|---|---|
| `reactions:read` | `reactions.get`, the reactions on a message (shown as Reactions) |
| `channels:history` | `conversations.replies`, the replies in its thread (`groups:history`, `mpim:history` or `im:history` in other kinds of conversation) |

A token without one of them shows no figures for that workspace; the summary's Status names the
permission Slack says is missing. A message in a channel the app has not joined, and a message
since deleted, are skipped and counted, not read as zero. Each message is read once a day,
keyed `slack:message:<team id>:<channel>:<ts>` in your Blowhorn account; a thread reply gets
its reactions only.

Slack may allow some apps one `conversations.replies` call a minute: Blowhorn waits out Slack's
`Retry-After` for up to three minutes a run, then stops, and the messages not yet read go first
on the next run. `blowhorn analytics daily` works each day's change from two readings of a
message and marks it derived.

## Channel members

Each run also reads the member count of every channel a profile has sent a message to, with
`conversations.info` and `include_num_members`, and records it as that day's **Members** of the
channel, a level of the channel itself. It needs no paid Slack plan.

| Needs | For |
|---|---|
| `channels:read` | a public channel's member count |
| `groups:read`, `im:read` or `mpim:read` | a private channel, a direct message or a group message |

Slack gives only the current count, so Blowhorn's daily reading is the history, and the change from
one day to the next is worked out from two readings and marked derived. A channel is read once a run
however many profiles post to it, and one read again the same day replaces that day's reading.

A channel the token cannot read, for a missing permission or because the app cannot see it, is
skipped on its own: the summary's Status names the permission Slack says is missing, and the other
channels and the message figures still go on. Members are never recorded as followers, and they are
never added into a total across platforms. Slack has no followers, so Followers reads "not offered".

## From the command line

[`blowhorn slack`](/docs/reference/cli/slack/) has six verbs: `send`, `edit`, `delete`,
`react`, `whoami` and `profiles`. Each write is a dry run until `--confirm`, and
`edit` and `delete` change only a message that profile sent with Blowhorn. For
an AI agent, [`blowhorn-axi`](/docs/reference/cli/blowhorn-axi/) wraps the same writes:
your own session only, compact output with the next commands to run, and no
Slack reads.

## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Send a Slack message](/docs/how-to/publish/send-a-slack-message/) - Slack, worked.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.

