---
title: "Bluesky"
linkTitle: "Bluesky"
description: "What Blowhorn can do on Bluesky, and how each action behaves there."
weight: 230
---

<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on Bluesky.

- **Reach:** API, never the browser.
- **Signs in with:** Bluesky app password (`BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD`), kept in your Blowhorn account.

<!-- END generated opening -->

Posts up to 300 characters per post; longer messages split into
threads. Reposts for amplify activities. Follows with `blowhorn follow`,
unfollows one account with `blowhorn unfollow`, searches posts with
`blowhorn find`. `blowhorn analytics --platform bluesky` signs in with the
profile's app password, reads its follower and following counts once and
records them as one dated reading in your Blowhorn account. Per-post
figures (likes, reposts, replies) are not collected yet.

Bluesky publishes a limit of 1,666 records an hour and 11,666 a day per
account, every post, like, repost, reply and follow counted together.
Blowhorn counts them together too and never goes past it
([the one hard stop](/docs/how-to/settings/choose-your-rules-of-engagement/#a-limit-the-platform-publishes-is-the-one-hard-stop)).

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for Bluesky.

| Limit | Value |
|---|---|
| Post | 300 (graphemes) |
| Reply | 300 (graphemes) |
| Comment | 300 (graphemes) |
| Image | 1000000 bytes |
| Posts, Reactions, Comments, Shares, Outreach per hour | 1666 |
| Posts, Reactions, Comments, Shares, Outreach per day | 11666 |

<!-- END generated limits -->

## Supported actions

{{< supported-actions "bluesky" >}}

## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Field Manual: Bluesky](https://blowhorn.ai/field-manual/bluesky/) - what the Bluesky feed rewards and what it penalizes.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.
