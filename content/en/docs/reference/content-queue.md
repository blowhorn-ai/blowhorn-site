---
title: "Content queue columns and activity states"
description: "Every content column, what each platform reads from an activity, and what each activity state means."
weight: 213
---


The queue is the set of content activities `blowhorn post` publishes. Each
activity is one message; each run publishes the activities that are still owed to
the profiles in scope. Columns may arrive in any order, and extra
columns beside them are preserved on write.

## Columns

| Column | Means | Read by |
|---|---|---|
| Platform | Where the activity goes: `linkedin`, `x`, `reddit`, `hn`, `slack`, `bluesky`, `github`, or `youtube` (`twitter` reads as `x`, `bsky` as `bluesky`; `Venue` is the old spelling) | Every run, as the platform gate |
| Profile | Which profile publishes it; blank or naming nothing resolvable is refused, never widened to everybody | The profile match |
| Destination | Where on the platform: a subreddit as `r/<name>` for Reddit; the channel, person, or thread for Slack's "Amplify" use | Reddit, Slack |
| Message Text | The message itself | Every platform that publishes |
| Title | The title where the platform needs one: Hacker News submissions, and YouTube uploads | Hacker News, YouTube |
| Encoded Post | The pre-encoded form, when the activity carries one | The post path |
| Approved? | `yes` or `true` selects the activity; anything else leaves it out | `get_posts_to_process` |
| Approved by | Who approved the activity and when, as `<who> at <when>`; empty until then. Written by `blowhorn content approve` alone - a payload naming it is refused | The approval record |
| Promote On | When the activity becomes due; unparseable is refused, never guessed | The due check |
| Date Promoted | When each profile published it; clear it to try the activity again | The done bookkeeping |
| Promotion Link | Where the published post landed, when a read-back showed it | Reporting |
| GDrive Link | Drive attachment source for activities that carry one | The post path |
| Image URL | Image attached to the post | Platforms that take images |
| Video URL | Video attached to the post | Platforms that take video |
| Amplify | Address of existing content to amplify instead of publishing: a post URL for repost, retweet, quote, or upvote; an issue or pull request for GitHub reactions; a Slack channel, person, or thread as the send target | The amplify path per platform |
| Comment on | Address to comment on instead of publishing: a LinkedIn, Reddit, or Bluesky post or comment address with a Message Text | `post` and `comment` |

An activity can also carry media assets (`mediaAssetIds`): files uploaded
to your account, by `blowhorn media upload` (see [`media`](/docs/reference/cli/media/)), an AI app or another client,
instead of a link. When it does, the assets win: see [Media assets on a post](#media-assets-on-a-post).
`content save` takes the ids in its payload, `{"mediaAssetIds": ["<asset id>"]}`: up to 20
distinct ids, an empty list clears them, and an update that leaves the key out keeps the
stored list.

A media link you save is kept as Blowhorn's own copy. When an activity has a media link (`Image
URL`, `Video URL` or `GDrive Link`), no media asset yet and a Google Drive connected, `content
save` fetches the link, checks it, keeps a copy of the file in your Google Drive and writes the
copy's id into `mediaAssetIds`. The link column stays as you typed it.

A link that cannot be kept refuses the save by name: a Google Docs, Sheets or Slides link, a file
that is no image or video, a file over the size limit, or a private Google Drive file Blowhorn may
not read yet. A post run does the same for an activity another client saved with a link and no
asset; a dry run (`--dry-run`) keeps no copy and writes nothing. With no Google Drive connected
nothing is copied and the activity posts from its link as before.

Location data in the file stays as you supplied it. The commands are [`media fetch`](/docs/reference/cli/media/)
and `media copy`.

An activity with "Comment on" set can only ever be a comment. An activity with an
"Amplify" GitHub target can only ever be reactions. Timestamps in
content values read `%Y-%m-%d %H:%M:%S`.

## Media assets on a post

An activity that names media assets posts those files, not its links.

- **Where the copies live.** Each copy is a file in your own Google Drive, in a `Blowhorn`
  folder: `Blowhorn/drafts/` while no activity names it, then
  `Blowhorn/activity/<activity id>/media/`. An order to several platforms makes one activity,
  and one copy, per platform (`blowhorn media copy <asset id> --activity <activity id>`). Your
  original is never touched, and a new version of the media is a new copy: no versions are kept.

- **Precedence.** When `mediaAssetIds` names any asset, `Image URL`,
  `Video URL` and `GDrive Link` are not used for that post, and the run
  says so. The stored activity is not changed.
- **When.** Each asset is read and downloaded just before the activity is
  posted, a dry run included, through a download address that lasts
  minutes and is never stored or printed. The file goes to a private folder
  of the run, is checked against the size, type and checksum recorded at
  upload, and is attached exactly as a linked file is. The folder is removed
  when the run ends.
- **Retention.** An asset that an unposted activity names does not expire
  before the post, so it has no expiry time. An asset no activity names is
  kept for the window `blowhorn media quota` prints, then reads as expired.
- **Platforms.** One file per post on X, LinkedIn, Bluesky, Instagram,
  TikTok and YouTube; an image lands where the platform takes an image and a
  video where it takes a video. Reddit, Hacker News, Slack, GitHub and
  Facebook attach no file.
- **A row that cannot post its media fails alone.** The run goes on with the
  other activities, the activity stays queued, and it never posts as text
  alone. The run prints `Activity <n> cannot post its media: <reason>
  [<code>]` and keeps the same line in its run record's note.

| Code | Meaning | What to do |
|---|---|---|
| `media_asset_count` | More files than one post on the platform takes (or any file where it takes none) | Name one asset, or post to a platform that takes media |
| `media_asset_missing` | No asset of the organization has the id (deleted) | Upload the file again and update the activity |
| `media_asset_not_ready` | The upload was never completed | Complete the upload, then run again |
| `media_asset_rejected` | The upload did not match its declared size, type or checksum | Upload the file again |
| `media_asset_expired` | The asset's retention ended | Upload the file again |
| `media_asset_unsupported_type` | A file type the platform's post does not attach | Upload a type the platform takes |
| `media_asset_too_large` | Larger than the platform's recorded limit or Blowhorn's own cap (25 MiB for an image, 1 GiB for a video) | Upload a smaller file |
| `media_asset_mismatch` | The downloaded file is not the one uploaded | Upload the file again |
| `media_asset_unavailable` | Your account or the file's storage did not answer, the download was refused because the asset stopped being ready, or the download grant was malformed | Run again later; if it repeats, check the asset's status |

## YouTube settings

A YouTube activity carries three settings beside its columns. Every other
platform refuses these settings by name. What each does on YouTube is on
the [YouTube page](/docs/reference/platforms/youtube/).

| Setting | Takes | Blank means |
|---|---|---|
| Visibility | `private`, `unlisted`, or `public` | `private` |
| Short | `yes` or `no` (JSON `true` and `false` are written as `yes` and `no`; the string `"true"` is refused) | Not a Short |
| Community | `yes` or `no`: `yes` makes the activity a post on the channel's Posts tab instead of an upload, which a real run refuses ([What a real run refuses](/docs/reference/platforms/youtube/#what-a-real-run-refuses)) | An upload |

A payload may spell a setting's name in any case. A setting shows in an
activity's values only once it's set; clearing it to blank removes it. A
value that is not in the table is refused, for example `Visibility` set
to `members`.

These settings are rejected on a non-YouTube activity. This payload is
refused:

```bash
blowhorn content save --payload '{"Platform":"LinkedIn","Profile":"your-profile","Message Text":"Hello from the launch.","Visibility":"private","Approved?":"yes"}'
```

The refusal names the setting: `Visibility is a YouTube setting; a
LinkedIn activity does not take it (leave it blank)`. The same sentence
is used for `Short` and `Community`, and for any other non-YouTube
platform.

### Instagram settings

An Instagram activity carries three settings beside its columns. Every other
platform refuses them by name. They apply to the Graph API route, which
publishes from a Business or Creator account ([Instagram](/docs/reference/platforms/instagram/)).

| Setting | Takes | Blank means |
|---|---|---|
| Kind | `image`, `carousel`, `reel` or `story` | A carousel when Media URLs is set, else an image when Image URL is set, else a reel from Video URL |
| Alt Text | Up to 1,000 characters for an image; for a carousel, one line per item in the order of Media URLs, a blank line leaving that item without | No alt text. A reel and a story take none |
| Media URLs | A carousel's public `https` addresses, one per line, 2 to 20, each a `.jpg`, `.jpeg`, `.mp4` or `.mov` | Not a carousel |

A reel uses Video URL, an image uses Image URL, and a story uses one of the two. A payload
may spell a setting's name in any case; `Kind` is stored lower-case and the other two keep
their case. Setting one on a non-Instagram activity is refused with `Kind is an Instagram
setting; a LinkedIn activity does not take it (leave it blank)`.

## Approval

`Approved?` is the gate, and `draft` is what an unapproved activity reads
as. Whoever writes an activity sets its `Approved?`, except on a plan that
includes approval before publishing (a Team plan feature no plan includes
yet). There, an account that does not hold the Decide Content Item
Approvals permission has its activities stored with `Approved?` unset,
whatever the payload asked (see [Approval before
publishing](/docs/reference/configuration/#approval-before-publishing)). A held activity
waits like any other draft. A run never picks it up:
`get_posts_to_process` reads `yes` and `true` as approved and everything
else - `no`, blank, anything - as not approved.

`blowhorn content approve <activity>` sets `Approved?` and writes the
`Approved by` record. The desktop app's Content screen runs the same
verb from the approve control beside a waiting activity, so the record is
the same either way. The record names the approver's signed-in
identity from the cloud session cache when there is one, else the local
user name, with the time. The desktop app shows an email there as the
display name of the profile whose person has that email, and shows no name
when no profile matches; the stored record is unchanged.

The record is a record, not a claim: no payload
can set it, editing an approved activity keeps it, un-approving an
activity clears it, and approving an already-approved or missing activity
is refused. On a plan that includes approval before publishing, so is an
account that does not hold the permission.

### Two gates

An activity is posted only when both of these say yes:

1. **Marked ready.** Its `Approved?` is `yes` (what `content approve` and
   the approve control set). An activity that is not is a `draft`.
2. **Not held for approval.** Your Blowhorn account holds an activity for
   approval when it was written under a policy that requires approval -
   for example, a write by anyone without the Decide Content Item
   Approvals permission, an AI app included, when your plan includes
   approval before publishing. Until someone with the right to decide approves it (in the
   desktop app's **Held for approval** list, or with `blowhorn approvals
   approve`; see [Approve held posts](/docs/how-to/publish/approve-ai-app-posts/)),
   a marked-ready activity reads as `held` and no run picks it up.
   Approving lifts the hold only: a draft stays a draft. An
   activity your account never held, and any activity read from an
   account that does not report holds, is held by nothing.

Activities you write yourself, on this computer or in the desktop app, are
never held by this second gate unless your account holds them: a draft
stays a draft and a marked-ready activity posts on its schedule, as before.
The `Approved?` column always shows the first gate; it never reads the
account's hold. A run's own write-back (`Date Promoted`, `Promotion Link`)
sends the activity back exactly as stored with only those values changed.

## Activity states

| State | Means |
|---|---|
| pending | Eligible by the activity's own fields; whether a profile picks it up is per-profile |
| scheduled | Due in the future under "Promote On" |
| partial | Landed for some profiles, still owed to others |
| done | Published and recorded, with "Date Promoted" stamped |
| unread | Clicked, outcome not read: the sending control was clicked and no confirmation was read back. Not pending again, and not done. "Date Promoted" carries `clicked, outcome not read` and no promotion link is written |
| draft | Not marked ready: `Approved?` is not `yes` |
| held | Marked ready, and held for approval in your Blowhorn account; posted once it is approved there |
| invalid | Refused: an unresolvable profile, a blank profile, an unparseable date, an overlong HN title. A stored "Promote On" that cannot be read as a time makes only that activity invalid - `content list --json` gives the reason in its `problem` and the rest of the queue is read and posted as usual. Fix it with `content save --activity N` and a good time, or delete it; `content approve` refuses it until then |
| unsupported | Names a platform no command in scope acts on |

Clearing an unread activity's "Date Promoted" tries the activity again. Neither a
retry nor a drop is a run's to decide: the run records, you decide.

## Threads

Activities that answer one another form a thread: one root, then its replies in order. The Activity screen groups each thread under its root, with a `thread · N` line you can expand and collapse. The root carries no thread fields; a reply names the root, the activity it answers, and its position from 1. The fields are set when the activity is created and never change afterwards. See [Content item contract](/docs/reference/content-item-contract/).

A post run publishes a reply as a reply to its parent's post, on the link recorded for the posting profile, never as a post of its own. Until the parent has that link, the reply is held: nothing is sent, the run prints the reason and counts it under Held ("held (waiting for its parent)" in the summary), and it stays queued for a later run. The reason says whether the parent has not posted for this profile yet, was clicked with its outcome never read, or is not in your content.

A parent posted earlier in the same run counts, so a root and its replies due together go out in order. A dry run (`--dry-run`) records no link, so it shows such a reply held even when its parent would post in the same run.

## Related

- [Manage the content queue](/docs/how-to/publish/manage-the-content-worksheet/) - add, edit, and approve activities.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the run that reads the activities.
- [Post to Hacker News](/docs/how-to/publish/post-to-hacker-news/) - titles, caps, permanence.
- [Platforms](/docs/reference/platforms/) - what each platform does with an activity.
- [Messages and exit codes](/docs/reference/messages/) - what each refusal sentence means.
- [How Blowhorn avoids repeat posts](/docs/explanation/never-twice/) - why unread is not done.
