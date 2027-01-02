# Hacker News


> What Blowhorn can do on Hacker News, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on Hacker News.

- **Reach:** Browser, through the extension.
- **Signs in with:** Chrome sign-in (`HN_CHROME_SESSION`, `HN_USERNAME`, `HN_PASSWORD`); None (Hacker News' public read API) (`HN_USERNAME`), kept in your Blowhorn account.

<!-- END generated opening -->

Submits link and text posts and comments from activities. Titles hold 80
characters; a longer title fails the activity rather than truncating,
because a submission cannot be edited after it lands. The check runs before
Chrome opens, so a refused row never starts a browser. At most 2 link
submissions per profile per UTC day count; only link submissions are
recorded, so only they count toward the cap. Blowhorn never votes:
there is nothing to configure and no way to turn it on.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for Hacker News.

| Limit | Value |
|---|---|
| Title | 80 |
| Tags per post | 0 |

<!-- END generated limits -->

## Supported actions


- **[Publish a post](#action-post)**: Submits a link or a text post. Titles hold up to 80 characters; a longer title is refused, never cut short, because a submission can't be edited once it's up. Limits: At most 2 link submissions per profile per UTC day; only link submissions are recorded, so only they count toward the cap. Preview first with --dry-run, because every submission is permanent. Blowhorn never votes.
- **[Comment or reply](#action-comment)**: Comments on the Hacker News item your post is addressed to, under your name.
- **[Collect performance statistics](#action-analytics)**: Reads the points and comments of your stories, the replies to your comments and your account's karma from Hacker News's public read API, once a day, with no sign-in and no page visit. Karma gained per day is the difference between two daily readings and is marked derived. Limits: Read-only. Hacker News gives only the current karma, so the history starts the day the first reading is made. Karma is never shown as followers and is in no cross-platform total.


## Points, comments, replies and karma

`blowhorn analytics --platform hn --profile <name>` reads the stories and comments
Blowhorn sent from that profile (the item addresses recorded as their Promotion Links)
through Hacker News's official read API (`hacker-news.firebaseio.com/v0`). It needs no
sign-in and opens no browser; it uses only the profile's `HN_USERNAME`.

| Item | What is recorded, once a day |
|---|---|
| A story | Points (the score) and comments (the API's `descendants`) |
| A comment | Replies, counting its children that are neither deleted nor dead; its likes stay empty |

An item is recorded only when the API names the profile's own account as its author:
a link that Hacker News redirected onto somebody else's story, and a comment's thread
link that is not your own item, are skipped and said. A deleted or dead item gives no
reading, and an item the API cannot answer is counted as not read; a figure the API
leaves out is empty, never zero. Daily figures are the difference between two readings,
marked derived.

### Karma

The same run reads the account's karma from the API's user record
(`/v0/user/<name>.json`) and records it once a day as a level. The name is the
profile's `HN_USERNAME`, never the profile's own name, and the read needs no sign-in,
visits no page and votes on nothing. A user the API does not answer gives no reading
for that day, never zero.

Hacker News gives only the current value, so each day's reading is the history:
the first reading is the starting point, and karma gained per day is the
difference between two readings, shown in `blowhorn analytics daily` as
`karma_gained` on a row marked derived. A fall in karma counts as 0 that day.
Hacker News offers no followers; karma is its own figure, never shown as followers
and never added into a cross-platform total.

## Hacker News submissions and comments

A link activity needs the URL; a text post needs the title and text. An activity
with "Comment on" set becomes a comment on that item. Every submission
is permanent and every comment lands under your name, so preview each
new activity with `--dry-run` first. Submissions HN rate-limits fail the
activity; see [Messages and exit codes](/docs/reference/messages/).

## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Post to Hacker News](/docs/how-to/publish/post-to-hacker-news/) - the strictest platform, worked.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Field Manual: Hacker News](https://blowhorn.ai/field-manual/hacker-news/) - what the Hacker News feed rewards and what it penalizes.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.
- [Developer distribution](https://blowhorn.ai/solutions/developer-distribution/) - Hacker News beside the other developer channels, for a launch.

