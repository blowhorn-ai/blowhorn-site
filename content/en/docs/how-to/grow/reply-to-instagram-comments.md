---
title: "Reply to Instagram comments"
description: "Read the comments on your own Instagram posts, reply, hide, delete or message the commenter privately, through Meta's Graph API."
weight: 142
---

`blowhorn comments` reads the comments on your Instagram account's own posts
and lets you answer and moderate them. It talks to Meta's Graph API and opens
no browser. Blowhorn keeps no comment: Meta is the store, every read is live,
and no comment text is written to a log or to your account.

Nothing is sent by itself. Every reply and private message is written and sent
by you, one command or one press of **Send** at a time.

These commands have been proven only against a local stand-in for Meta, not
yet checked against a live Instagram account, so Meta's real answers may differ
from what this page describes.

## Before you start

- Store the account's `IG_USER_ID` and Unified Login `IG_ACCESS_TOKEN` as
  described in [Instagram](/docs/how-to/set-up/platform-accounts/#instagram).
- The token needs the `instagram_basic` and `instagram_manage_comments`
  permissions, and `instagram_manage_messages` as well for a private message.
- Name one profile with `--profile`. `all` and lists are refused.
- Only comments on your own posts can be read or moderated. Meta's API does not
  serve comments on anyone else's post.

If Meta refuses a call for a missing permission, Blowhorn shows Meta's words
and how to reconnect: connect the Instagram account again so the token carries
the permissions, then store the new token with
`blowhorn profile set ada IG_ACCESS_TOKEN=...`.

## Answer from the app

Open **Activity**, click **Replies**, and choose the **Comments** tab. It reads
the comments on your 10 newest posts that have any, with who wrote each, their
words, and **Hidden** on one you hid. Each row has:

- **Reply**: a public reply, which counts toward Blowhorn's limit of 10
  comments a day.
- **Message them**: one private message to the commenter, offered for 7 days
  after the comment.
- **Hide** or **Show**: hides the comment from everyone but its author, or
  brings it back.
- **Delete**: asks first, then deletes the comment. It cannot be undone.

Comments are read when the tab opens and when you press **Refresh**, and once
after each action, never on a timer. A call Instagram does not confirm is shown
as not confirmed and is never sent again: check Instagram.

## Read comments

```bash
blowhorn comments list --profile ada
blowhorn comments list --profile ada --media 17999999999999999
blowhorn comments list --profile ada --comment 17900000000000001
```

With no `--media` or `--comment` it reads your 10 newest posts. `--media` reads
one post and `--comment` reads one comment's replies; `--limit` bounds a read
and Meta serves at most 50. The comment ids it prints are what the other
commands take. The comments are shown on your screen only and are never saved
or logged, with or without `--json`.

## Reply, comment, hide and delete

```bash
blowhorn comments reply --profile ada --comment 17900000000000001 --text "Doors open at seven."
blowhorn comments post --profile ada --media 17999999999999999 --text "Tickets are on sale."
blowhorn comments hide --profile ada --comment 17900000000000001
blowhorn comments unhide --profile ada --comment 17900000000000001
blowhorn comments delete --profile ada --comment 17900000000000001 --confirm
```

The text can come from `--text-stdin` instead. `reply` and `post` count toward
Blowhorn's own limit of 10 comments a day for a profile; hide, unhide, delete
and private messages do not. That count is kept on the computer where you ran
the command, as dates and numbers only. `delete` without `--confirm` is a dry
run that sends nothing.

## Send a private message

```bash
blowhorn comments private-reply --profile ada --comment 17900000000000001 --text "Thanks, here is the link."
```

This sends one message to the person who wrote the comment, within 7 days of
the comment; an older comment is refused before anything is sent. Meta allows
750 of these an hour. Add `--dry-run` to check the window without sending.

Instagram's own refusal is shown in its words and the call is never retried. A
call that went out with no answer read ends `sent, outcome not read`, exits 1
and is never sent again.

## Where it runs

The calls are made by the engine's API code, so they can run from your
Blowhorn account or from a computer through the same **Where it runs**
setting every platform shares. Until the account runner ships, they run on the
computer where you type the command.

## Related

- [Reply to Instagram messages](/docs/how-to/grow/reply-to-instagram-messages/)
- [Instagram setup](/docs/how-to/set-up/platform-accounts/#instagram)
- [`blowhorn comments` reference](/docs/reference/cli/comments/)
