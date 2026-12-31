---
title: "Reply to Instagram messages"
description: "See which Instagram message threads are waiting for you, read one, and send a text reply inside Instagram's 24-hour window, through Meta's Graph API."
weight: 141
---

`blowhorn messages` reads an Instagram account's direct-message threads and
sends one text reply to the person who last wrote. It talks to Meta's
Conversations API and opens no browser. Blowhorn keeps no message: Meta is the
store, so every read is live, and no message text is written to a log or to
your account.

It never sends a first message, never replies on its own, and sends text only.

These commands have been proven only against a local stand-in for Meta, not
yet checked against a live Instagram account, so Meta's real answers may differ
from what this page describes.

## Before you start

- Store the account's `IG_USER_ID` and Unified Login `IG_ACCESS_TOKEN` as
  described in [Instagram](/docs/how-to/set-up/platform-accounts/#instagram).
- The token needs the `instagram_basic` and `instagram_manage_messages`
  permissions, and **Allow access to messages** must be turned on in the
  Instagram app (Settings, Messages and story replies, Message controls).
- Name one profile with `--profile`. `all` and lists are refused: a reply is
  one person's answer.

If Meta refuses a call for a missing permission, Blowhorn shows Meta's words
and how to reconnect: connect the Instagram account again so the token carries
both permissions, then store the new token with
`blowhorn profile set ada IG_ACCESS_TOKEN=...`.

## Answer from the app

Open **Activity** and click **Replies**, beside **Findings**. Pick the profile
if you have more than one; a profile with no Instagram account is refused by
name. The list has three tabs:

- **Waiting**: they wrote last and the 24 hours are not up. Each row shows who
  wrote, the first line of their latest message and the time left, least time
  first.
- **Answered**: you wrote last.
- **Closed**: nothing from them in the last 24 hours, so Instagram refuses a
  reply. The row shows who wrote and nothing more.

**Reply** on a waiting row opens a box under it. **Send** stays off while the
box is empty, over 1,000 bytes, or once the 24 hours are up, and a reply goes
out once per press. If Instagram does not confirm a send, the row says so and
it is not sent again: check the conversation in Instagram. **Open in
Instagram** opens your Instagram message inbox, since Meta's conversation id is
not a web address.

The list is read from Instagram when you open Replies and when you press
**Refresh**, never on a timer, and takes about 20 seconds for 20 threads.
Blowhorn keeps no message: closing Replies drops the list. When messages
waited at the last read, **Home** says so under **Needs you**; that count comes
from your last read of Replies, since Home reads nothing itself.

## See what is waiting

```bash
blowhorn messages list --profile ada
```

Each thread is `waiting` (they wrote last and the 24-hour window is open),
`answered` (you wrote last) or `closed` (nothing from them in the last 24
hours, so a reply is refused). Waiting threads show the time left. Meta allows
2 reads a second, so a list of 20 threads takes about 20 seconds.

To see who wrote and the first line of their latest message, as the app does,
add `--preview`. The person and first line are shown on your screen only and
are never saved or logged; a closed thread shows the person alone.

```bash
blowhorn messages list --profile ada --preview
```

To count only, with no thread id, name or text:

```bash
blowhorn messages list --profile ada --waiting
```

It prints how many threads wait and the shortest time left, which is the read
a routine check makes.

## Read one thread

```bash
blowhorn messages list --profile ada --thread aWdfZAG1l
```

This shows the thread's 20 newest messages, the most Meta returns details for.
The text appears on your screen only; it is never saved or logged, with or
without `--json`. In the plain view, control characters and line breaks in a
message show as spaces, so one message cannot pass for several lines.

## Send a reply

Check it first. A dry run reads the thread and says whether a reply would go
out, sending nothing:

```bash
blowhorn messages reply --profile ada --thread aWdfZAG1l --text "Thanks, we ship Friday." --dry-run
```

Then send it, with the text on the line or from standard input:

```bash
blowhorn messages reply --profile ada --thread aWdfZAG1l --text "Thanks, we ship Friday."
echo "Thanks, we ship Friday." | blowhorn messages reply --profile ada --thread aWdfZAG1l --text-stdin
```

A reply is refused, with nothing sent, when:

- the text is empty or longer than 1000 bytes;
- none of the thread's 20 newest messages is from the other person (never a
  first message);
- their last message is 24 hours old or more.

Blowhorn reads the thread before it sends, so the refusals above cost reads
but no send. Instagram's own refusal is shown in its words and the send is
never retried. A send that went out with no answer read ends `sent, outcome
not read`, exits 1 and is never sent again: check the thread in Instagram.

## Where it runs

The calls are made by the engine's API code, so they can run from your
Blowhorn account or from a computer through the same **Where it runs**
setting every platform shares. Until the account runner ships, they run on the
computer where you type the command.

## Related

- [Instagram setup](/docs/how-to/set-up/platform-accounts/#instagram)
- [`blowhorn messages` reference](/docs/reference/cli/messages/)
