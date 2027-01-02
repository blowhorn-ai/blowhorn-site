# LinkedIn


> What Blowhorn can do on LinkedIn, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on LinkedIn.

- **Reach:** Browser, through the extension.
- **Signs in with:** Chrome sign-in (`LI_CHROME_SESSION`, `LI_USERNAME`, `LI_PASSWORD`), kept in your Blowhorn account.

<!-- END generated opening -->

Posts to the feed from an activity; comments on a post when the activity's "Comment on"
holds its address; amplifies by reposting.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

No limits are recorded for LinkedIn.

<!-- END generated limits -->

## Supported actions


- **[Publish a post](#action-post)**: Publishes your message to your LinkedIn feed, to a group, or to a Page you manage, with an image or link preview when you add one.
- **[Comment or reply](#action-comment)**: Comments on the LinkedIn post you point it at. Anything that isn't a LinkedIn post address stays a normal post.
- **[Amplify a post (repost, quote, like, upvote or react)](#action-amplify)**: Reposts a post from each of your profiles. A post you already reposted is never reposted twice.
- **[Accept invitations](#action-accept)**: Accepts the invitations people sent you, one at a time. An invitation LinkedIn flags with its "Take care when connecting" warning is skipped, never accepted. Limits: At most 20 confirmed acceptances a run, unless you set --limit.
- **[Withdraw stale invitations](#action-withdraw)**: Withdraws invitations you sent that have waited 21 days or more, to free room for new ones. Shows a preview until you add --apply. Limits: At most 20 confirmed withdrawals a run, unless you set --limit. LinkedIn blocks re-inviting a withdrawn person for up to three weeks.
- **[Collect performance statistics](#action-analytics)**: Reads your Page's analytics for a date range and saves them, so you can watch the trend. Limits: Read-only.
- **[Send connection requests](#action-connect)**: Sends a personal connection request to each person on a roster you keep, newest applicant first, and records each one so nobody is asked twice. Limits: At most --limit people are examined a run. A request that nothing confirms is held and never sent again by any run.
- **[Invite connections to follow a Page](#action-invite)**: Invites your connections to follow a LinkedIn Page you manage, from the Page's invitation dialog or a Connections.csv export. Shows a preview with --dry-run. Limits: Never attempts more invitations than the Page's monthly invite credits allow.


## LinkedIn feed posts

A feed post is confirmed on your own activity page: Blowhorn reads its newest item before it
presses Post and again afterwards, and marks the activity posted only when that item is a new one.
The activity's link is the post address that new item links to. LinkedIn's activity page does
not always show one, and an item that shares another post links to both, so a posted activity
can be recorded with no link; the run says why. When the newest item cannot be read, or is not a new one, the activity is
held as clicked with its outcome not read, and Post is not pressed again.

A feed post with an image or a video attaches it the way you would: Blowhorn presses the
composer's Media button, gives LinkedIn the file instead of opening your computer's file picker,
and presses Next in LinkedIn's media editor before it presses Post. If any of those steps does not
work, nothing is posted and the activity is not marked done, so the post is never sent without its
image or video.

## LinkedIn comments

An activity with "Comment on" set to a `linkedin.com` post address and a
"Message Text" becomes a comment on that post instead of a new post.
The same activity is also picked up by `blowhorn comment`. An activity whose
"Comment on" names anything else stays a normal post.

## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Field Manual: LinkedIn](https://blowhorn.ai/field-manual/linkedin/) - what the LinkedIn feed rewards and what it penalizes.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.

