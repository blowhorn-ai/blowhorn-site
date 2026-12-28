---
title: "Post to X when it will not confirm"
description: "What Blowhorn reads after Post on X, the classic-mode typing limit, and what to check."
weight: 193
aliases: [/docs/how-to/troubleshoot-x/]
---


Blowhorn posts to X through the browser, not the X API. It clicks Post once
per activity and never a second time in the same run. After the click it reads back
what it can: the page address for a `/status/` link, the sent banner's view
link, or the post's own words in the feed. None of those readings was ever
captured against the live service, so every one of them is a model, not a
fact.

## Before composing, Blowhorn can't confirm the signed-in account

A valid X session tells you somebody is signed in. It doesn't tell Blowhorn
that it's the account recorded for the activity's profile. If Blowhorn
can't read a username or a comparable account ID from the signed-in page,
it stops before opening the composer. Nothing is typed or published.

1. Open X yourself in the [mapped Chrome profile](/docs/how-to/set-up/map-chrome-profiles/).
   Check the username shown by X against the account named in the error.
2. If the signed-in account is different, sign in to the intended account
   in that Chrome profile before trying again. If it matches and Blowhorn
   still can't confirm it, [contact support](https://blowhorn.ai/support/)
   with the error and say which Chrome launch mode you used. Don't change
   a correctly recorded account just to retry. Leave the activity pending
   while you check.

## Under the extension's classic mode, nothing is typed

In [classic mode](/docs/reference/chrome/#extension-mode-classic-or-background), or with an older Blowhorn extension in Google Chrome, typing sets X's editor text without the input event X reads,
so X keeps an empty post and Post stays disabled. The run stops before
anything is typed or clicked:

```text
X post NOT sent: the Chrome extension driver's typing does not reach X's editor (it sets the text and fires no input event, so X keeps an empty post and Post stays disabled). Nothing was typed.
  Run this post with --chrome-launch persistent.
```

Nothing was clicked, so "not sent" is the true report here and the activity stays
pending. Run the post again with `--chrome-launch persistent`. A dry run stops
with the same line, so preview an activity under the driver you will post with.

## After the click, check the account

When the click lands but the read-back shows nothing, the activity is held as
`clicked, outcome not read` and no later run posts it again. Open the account
on x.com before the next pass: if the post is there, record it on the activity; if
it is not, clear `Date Promoted` only when you have looked and want a retry.
The full procedure is [Settle something Blowhorn could not
confirm](/docs/how-to/troubleshoot/clicked-not-confirmed/).

Long posts split into a thread at 280 as X counts it (a link is 23, an emoji or
a Japanese character 2), at sentence and paragraph
breaks, with media on the first post only.

## Related

- [Settle something Blowhorn could not confirm](/docs/how-to/troubleshoot/clicked-not-confirmed/) - the held-activity procedure
- [Fix a sign-in that stopped working](/docs/how-to/troubleshoot/sign-in-problems/) - expired X sessions
- [Choose how Blowhorn reaches Chrome](/docs/how-to/settings/launch-mode/) - run X under another mode
- [Troubleshooting](/docs/how-to/troubleshoot/troubleshooting/) - start from a symptom instead
