---
title: "Subscribe to YouTube channels"
description: "Subscribe your YouTube channel to channels you chose, through the YouTube Data API or your signed-in Chrome, with a dry run first and a daily cap that holds each one."
weight: 113
---


Subscribe the YouTube channel of a profile to channels you chose. It takes no
list of sources: you name each channel. Blowhorn picks one of two routes from
what the profile holds, and a failure on one route never tries the other:

- **Data API** when the profile has a YouTube consent that can subscribe. No
  Chrome window opens.
- **Your signed-in Chrome** when the profile has no such consent, has its
  channel address (`YT_CHANNEL_URL`) and is mapped to a Chrome profile that is
  signed in to YouTube, with YouTube turned on for the Blowhorn extension.
  Blowhorn first reads which channel that Chrome is signed in as, and stops
  with nothing clicked when it is not the profile's own or cannot be read.

Both routes are experimental. No subscribe has had a live check yet, and the
Chrome route's page selectors are unverified.

## Before you start

- For the Data API route, the profile has a YouTube consent that carries a
  write scope. Run `blowhorn profile auth --platform youtube --profile <name>`
  and allow the `youtube` or `youtube.force-ssl` access.
- For the Chrome route, the profile has `YT_CHANNEL_URL`, a Chrome mapping
  (`blowhorn chrome confirm`) and YouTube turned on for the extension. A run
  without the consent or these names the missing piece and the consent command.
- The profile's Risk Profile allows outreach, because a subscribe is outreach.
  Weapons free allows it. Safety on and Weapons tight hold it for a later run,
  or you can run once with `--ignore-risk`.

## Preview, then subscribe

1. Preview one channel. A dry run reads the channel and whether you already
   subscribe, and sends nothing:

   ```bash
   blowhorn subscribe --platform youtube --profile <name> --target UCabcdefghijklmnopqrstuv --dry-run
   ```

2. Subscribe for real, once the preview names what you expect:

   ```bash
   blowhorn subscribe --platform youtube --profile <name> --target UCabcdefghijklmnopqrstuv
   ```

A target is a channel address (`youtube.com/channel/UC...`), a channel ID
(`UC...`) or a handle (`@name`); the Chrome route takes an address or an ID
only, since YouTube resolves a handle through the Data API alone. Repeat `--target` or separate several with a
comma. A handle is resolved by asking YouTube, and the run prints the channel
it found before anything is sent. Add `--json` for one document with a result
for each target.

## What each target ends as

| Result | Meaning |
|---|---|
| subscribed | YouTube confirmed the subscribe. |
| already subscribed | You already subscribe. Nothing was sent and nothing counts against the cap. |
| sent, outcome not read | The call went out but its answer was not read. It is never sent again, and it counts against the cap. |
| clicked, outcome not read | Chrome route: the Subscribe button was pressed once and the page then showed nothing that confirms it. It is never pressed again, and it counts against the cap. |
| held | A daily cap or the Data API quota stopped the run. The rest of the targets wait for a later run. |
| refused | Your own channel, a target that is not a channel, a repeat of an earlier target, or an answer from YouTube that refuses it. The run exits 1. |

## The daily cap

Your `defaults.caps.youtube.outreach_per_day` (the outreach slider in Daily
Caps, 1 to 20) holds each subscribe, and YouTube's own limit of 75 subscribes a
day is the hard stop above it. `--ignore-risk` lifts the Posture gate for the
run and never these caps.

Between two subscribes the run waits a random 30 to 90 seconds, scaled by
`--pace`. A scheduled run subscribes through the Data API only; a profile on
the Chrome route waits for a run you start. With `--dry-run` the Chrome route
opens nothing at all.

See [YouTube](/docs/reference/platforms/youtube/#subscribe) for the details
and [`blowhorn subscribe`](/docs/reference/cli/subscribe/) for every flag.
