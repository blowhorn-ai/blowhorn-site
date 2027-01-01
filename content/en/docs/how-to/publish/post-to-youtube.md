---
title: "Post to YouTube"
description: "Upload a video, comment, reply or like through the YouTube Data API, preview Posts-tab posts, and collect analytics, with the behavior of each activity."
weight: 112
aliases: [/docs/how-to/post-to-youtube/]
---


Upload a video to YouTube, comment, reply or like, and collect analytics,
from a content activity, through the YouTube Data API under the profile's
own consent. Posts-tab posts are previewed only.

{{< major >}}No Studio this tour. A row that needs it halts the column before a single round goes out.{{< /major >}}

A real YouTube run goes through the YouTube Data API, with the profile's
own consent, and never through Google Chrome. Without that consent, a real
upload, comment, reply or like is refused by name before anything is
downloaded or sent. A Posts-tab post is refused in every real run, because
the Data API has no call for it. A dry run checks every activity, and
says which ones a real run would refuse.
The Data API path is experimental and has not been live-verified: no
upload, comment, reply, like or analytics read has had a live check yet.

| Activity | Dry run without the consent | Dry run with the consent | Real run without the consent | Real run with the consent |
|---|---|---|---|---|
| Upload a video | Checks it, then says a real run refuses it | Prints the plan | Refused | Data API upload (experimental) |
| Comment, reply or like | Checks it, then says a real run refuses it | Prints the plan | Refused | Data API call (experimental) |
| Posts-tab post | Checks it, then says a real run refuses it | Checks it, then says a real run refuses it | Refused | Refused |

What each activity does is also on the
[YouTube reference page](/docs/reference/platforms/youtube/).

## Before the first run

1. **Store the channel's address by ID**, shown at
   youtube.com/account_advanced. A handle address (`/@name`) is refused,
   because Blowhorn never guesses which channel a handle means.

   ```bash
   blowhorn profile set your-profile YT_CHANNEL_URL=https://www.youtube.com/channel/UC...
   ```

2. **Give the Data API consent.** A real upload, comment, reply or like,
   and analytics, need it. The consent uses your own Google Cloud OAuth
   client (type Desktop app); Blowhorn ships none. The steps are in
   [Give the YouTube Data API consent](/docs/how-to/set-up/platform-accounts/#give-the-youtube-data-api-consent).

   ```bash
   blowhorn profile auth --platform youtube --profile your-profile
   ```

A YouTube run opens no Google Chrome, so it needs no Chrome profile
mapping, no extension and no YouTube sign-in in Chrome. **Turn on
YouTube** on a profile's **Browser** tab, and `blowhorn chrome
open-profile <profile> --sign-in youtube`, still let the extension reach
YouTube in that Chrome profile, but no YouTube run of this version uses
that permission.

If the profile has no YouTube credential, `blowhorn post --profile
your-profile --platform youtube` exits non-zero and says the profile has
no credential for youtube, so nothing can be selected for posting, and
to add one with `blowhorn profile set your-profile <KEY>=<value>`. That
message does not name `YT_CHANNEL_URL`. Set the key as shown above. A
handle address is refused by name, with the ID form to use.

## When a real run is refused

Before a real run downloads a video or sends anything, scheduled or started
by you, Blowhorn reads every
pending YouTube activity of every profile in the run. If one of them needs
the signed-in YouTube page, the whole run is refused: it exits 1, sends
nothing for any activity or profile, prints no PENDING POSTS table, and
names the first such activity's kind.

| The pending activity | What the run prints on standard error |
|---|---|
| An upload, from a profile without the Data API consent | `blowhorn: post cannot run this: a real YouTube upload without a consent, which Studio's upload dialog makes` |
| A comment, reply or like, from a profile without the consent | `blowhorn: post cannot run this: a real YouTube comment, reply or like without a consent, which the watch page makes` |
| A Posts-tab post, with or without the consent | `blowhorn: post cannot run this: a real YouTube post on the Posts tab, which the signed-in page makes` |

To get the rest of the queue posted:

1. Give the profile the Data API consent, if the run named an upload, a
   comment, a reply or a like.
2. Take each Posts-tab post out of the queue: set its `Approved?` to `no`,
   or delete it with `blowhorn content delete <activity> --yes`. Post it on your
   channel's Posts tab in YouTube yourself.
3. Run `blowhorn post --platform youtube` again.

## Upload a video

Set `Video URL`, `Title` and `Message Text` (the description). Leave
`Comment on`, `Amplify` and `Community` blank. A blank `Visibility` is
private.

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Title":"Launch day","Message Text":"What we shipped and why it matters.","Video URL":"https://example.com/launch.mp4","Approved?":"yes"}'
```

Then preview, and publish:

```bash
blowhorn post --platform youtube --profile your-profile --dry-run
blowhorn post --platform youtube --profile your-profile
```

The real run needs the profile's Data API consent; without it the run is
refused, as [When a real run is refused](#when-a-real-run-is-refused)
says. A dry run without the consent checks the title, description,
visibility and daily ceiling, then says the real run's refusal and what
to do, and counts the activity as failed:

```text
YouTube: a real run refuses this row, and the whole run with it, before anything is sent: a real YouTube upload without a consent, which Studio's upload dialog makes. Give the profile the YouTube Data API consent first: blowhorn profile auth --platform youtube --profile your-profile
```

The title may be at most 100 characters and the description at most
5,000 characters and 5,000 UTF-8 bytes (a Chinese or Japanese character
takes 3 bytes). A longer value is refused before the file is fetched, not
shortened. `<` and `>` are refused in both. Before any byte is sent, the
run reads the channel the consent was given for, and refuses the
activity, with nothing sent, when it is not the channel `YT_CHANNEL_URL`
names.

The upload is experimental and has not been live-verified. It is sent as
a resumable upload under your own OAuth client. The file goes in chunks
(8 MiB by default, in 256 KiB units). If the connection drops, the next run of the same row
(same file, channel and metadata) resumes from the last byte YouTube
confirmed, never from a byte it did not.

After six failures in a row with no progress (with exponential backoff
capped at 64 seconds), the row is held and the session is kept for the
next run. If the last chunk went out and nothing could be read after it,
the activity is recorded as sent, outcome not read, and is not blindly
retried. A quota, `uploadLimitExceeded`, rate-limit or 429 answer holds
the row instead of failing it, and stops further Data API work for the
rest of the run. This path has not been live-checked.

The run summary names why each row was held, such as `1 held (rate
limit)` or `1 held (upload to resume)`. The [YouTube
reference](/docs/reference/platforms/youtube/#held-activities-in-the-run-summary)
lists every reason.

The visibility is sent with the upload and read back from YouTube's
answer; a different visibility, or none, is reported but does not undo the upload, which
has already happened. YouTube may lock uploads from an API project that
has not passed Google's audit to private, so a `public` or `unlisted`
upload says so before it starts. Set
`BLOWHORN_YOUTUBE_API_PROJECT_UNVERIFIED=false` once your project has
passed the audit to stop that warning.

Each profile may upload 3 videos a day, counted across every run that
day. That ceiling is Blowhorn's own. YouTube publishes no daily upload
count (read 2026-11-24; the pages are on the
[YouTube reference](/docs/reference/platforms/youtube/#per-profile-daily-ceilings)).
An activity past that ceiling waits for the next day. A dry run
counts its planned rows against that ceiling for the rest of the same
run, so it holds what the real run would; it does not stamp the
activity, so the count does not carry into tomorrow.

### A Studio draft record from an earlier version

An earlier version of Blowhorn uploaded through YouTube Studio in Google
Chrome, and recorded on this computer a private draft Studio kept when a
walk stopped after the file was attached. This version makes no Studio
upload, so it records no draft and holds no activity for one. If you
deleted or finished such a draft in YouTube Studio, clear the record left
for it:

```bash
blowhorn post --resolve-studio-draft --platform youtube --profile your-profile
```

That clears the record for each pending YouTube upload the same post
would run. It does not open Chrome, upload a file, or mark the activity
done. A Data API upload of the row leaves the record where it is.

## Set a custom thumbnail

On a video upload, set `Image URL` to a picture as well as `Video URL`
to the video. Through the Data API, Blowhorn uploads that picture as the
video's custom thumbnail after the upload answers with a video id. The
video itself still comes from `Video URL`.

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Title":"Launch day","Message Text":"What we shipped and why it matters.","Video URL":"https://example.com/launch.mp4","Image URL":"https://example.com/launch-thumb.jpg","Approved?":"yes"}'
```

YouTube Help asks for a JPG, GIF, or PNG under 2 MB for a video
([Add a custom thumbnail](https://support.google.com/youtube/answer/72431)).
Blowhorn sends the picture only when the file is one of those and under
2,000,000 bytes. The Data API call is
[`thumbnails.set`](https://developers.google.com/youtube/v3/docs/thumbnails/set).
That page also allows a larger JPEG or PNG, up to 50 MB, and says the
call costs about 50 quota units. Blowhorn keeps the Help page's stricter
limit. The 50 units are counted only when you set `thumbnails.set=50` in
`BLOWHORN_YOUTUBE_API_QUOTA_COSTS`.

If the thumbnail cannot be set, the video upload still stands. The report
says the thumbnail was not set and that the video stays. Set the
thumbnail in YouTube Studio. Blowhorn does not delete the video and does
not upload it again.

A dry run without the consent says nothing about the thumbnail: it says
the upload is refused, as [Upload a video](#upload-a-video) shows.

`Image URL` on a Posts-tab post is the post's image, not a video
thumbnail. A comment, a reply, or a like does not get one either. A
picture Blowhorn builds from a YouTube link in the text, for the desktop
preview, is never uploaded.

## Choose visibility

Set `Visibility` to `private` (the default), `unlisted` or `public`. Any
other value is refused. These settings belong only to YouTube: a
LinkedIn, X or other activity that sets `Visibility`, `Short` or
`Community` is refused by name (leave the setting blank).

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Title":"Launch day","Message Text":"What we shipped and why it matters.","Video URL":"https://example.com/launch.mp4","Visibility":"unlisted","Approved?":"yes"}'
```

The visibility is read back from YouTube's answer after the upload, and
a `public` or `unlisted` upload may land private on an unaudited API
project, as described above.

## Upload a Short

Set `Short` to `yes`. The video must be 3 minutes or less, and vertical
or square (not wider than it is tall). A row that fails either check is
refused once the file has been downloaded, before any byte is sent. A
plan-only `--dry-run` does not download the file, so it does not measure
length or shape and will not catch a Short that is too long or too wide.

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Title":"Launch in 30 seconds","Message Text":"A quick look at what shipped.","Video URL":"https://example.com/short.mp4","Short":"yes","Approved?":"yes"}'
```

A blank `Short` means the video is not a Short. Use `yes` or `no`; a JSON
`true` or `false` is stored as `yes` or `no`. The string `"true"` is
refused.

## Post on the Posts tab

Set `Community` to `yes` and put the text in `Message Text`. Optionally
set `Image URL` to one image. That image is the post's picture. It is not
a custom thumbnail for a video. Leave `Title`, `Video URL`, `Comment on`
and `Amplify` blank: any of those, or an `@` tag in the text, is refused
by name. YouTube states no text length, so Blowhorn does not check one.

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Message Text":"The launch stream starts at 15:00 CT.","Community":"yes","Approved?":"yes"}'
```

A dry run checks the post, then says a real run refuses it and that you
post it on the Posts tab yourself, and counts it as failed. A real run
refuses it, with or without the Data API consent, because the Data API
has no call for a Posts-tab post and this version does not open the
signed-in page: `post cannot run this: a real YouTube post on the Posts
tab, which the signed-in page makes`. Nothing in that run is sent, for any activity or profile.
Post it on your channel's Posts tab in YouTube yourself, and take it out
of the queue as [When a real run is refused](#when-a-real-run-is-refused)
says.

## Comment, reply or like

A comment puts the video's address in `Comment on` and the text in
`Message Text`. A reply uses the comment's own address, the watch URL
with `&lc=`. A like puts the video's address in `Amplify` and leaves
`Message Text` blank.

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Comment on":"https://www.youtube.com/watch?v=VIDEO_ID","Message Text":"The 2:15 mark is the part we would start with.","Approved?":"yes"}'
```

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Comment on":"https://www.youtube.com/watch?v=VIDEO_ID&lc=COMMENT_ID","Message Text":"Agreed; that is the cut we kept.","Approved?":"yes"}'
```

```bash
blowhorn content save --payload '{"Platform":"YouTube","Profile":"your-profile","Amplify":"https://www.youtube.com/watch?v=VIDEO_ID","Approved?":"yes"}'
```

A real comment, reply or like goes through the Data API and needs the
profile's consent. Without it the run is refused before anything is sent:
`post cannot run this: a real YouTube comment, reply or like without a
consent, which the watch page makes`.

An `@name` in a comment or reply is refused before anything is sent. A
reply to a reply is refused. A like that carries text is refused. With
the consent, a scheduled run holds every comment, reply and like for a run
you start yourself: YouTube treats automated engagement as spam, and the
run summary reads `held (needs a run you start)` for each one. Without
the consent, a scheduled run is refused like any other real run.

Each profile may send 10 comments, 10 replies and 20 likes a day, and
may publish 2 Posts-tab posts. Those ceilings are Blowhorn's own.
YouTube publishes no daily count for any of them (read 2026-11-24; the
pages are on the [YouTube
reference](/docs/reference/platforms/youtube/#per-profile-daily-ceilings)).
They are not the Risk Profile ceilings Posture uses, and they are not
the Data API project quota. Subscribes are different: YouTube publishes 75
a day, and the Posture limit of 20 under Weapons free holds below it (see
[Subscribe to YouTube channels](/docs/how-to/publish/subscribe-to-youtube-channels/)).

A dry run counts its planned rows against those ceilings for the rest of
the same run, so it holds what the real run would; it does not stamp the
activity. A dry run without the consent checks each comment, reply or
like, then says a real run refuses it, and counts it as failed rather
than against the ceiling. A Data API quota, rate-limit or 429 answer
holds the row and stops further API work for the rest of the run.

The project's quota budget is shared by every profile in the run,
because the quota belongs to your API project, not to one profile.
Posture does not set that budget. Set `BLOWHORN_YOUTUBE_API_QUOTA_COSTS`
and `BLOWHORN_YOUTUBE_API_DAILY_UNITS` if you want a count before the
API answers. Google gives `videos.insert` its own bucket of 100 calls a
day, separate from the 10,000 units for other methods (quota calculator,
read 2026-11-24). Blowhorn's configured unit pool does not split that
bucket out, and it does not hard-code either number.

## Collect analytics

```bash
blowhorn analytics --platform youtube --profile your-profile
```

Analytics are read-only metrics, collected through the profile's own
Data API consent (your own OAuth client). A profile without a consent is
skipped. Blowhorn never writes or changes figures on YouTube.

Figures read with the consent are kept for up to two years while Blowhorn
confirms at least every 30 days that the consent works and each video still
exists, under
[YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
III.E.4.b. A collection applies the keeping rules first, before it reads
anything. The scheduler also applies them on its first real pass of each
calendar day, across every profile in the organization, so figures are
deleted on time when nobody collects.

If you take the consent back, only that profile's stored YouTube
figures are deleted. Other profiles' figures stay. How to take the
consent back, and what happens if the store is down, is in
[Give the YouTube Data API consent](/docs/how-to/set-up/platform-accounts/#give-the-youtube-data-api-consent).
The steps and the history commands are in
[Collect and read your analytics](/docs/how-to/measure/analytics/).

## Preview without publishing

A plan-only dry run validates every pending row. It opens no Google
Chrome and sends nothing to the API, with or without the Data API
consent:

```bash
blowhorn post --platform youtube --profile your-profile --dry-run
```

With the consent, the dry run prints the plan of each upload, comment,
reply and like. An activity a real run would refuse is checked first: an
upload, comment, reply or like without the consent, and every Posts-tab
post. The dry run then prints the sentence the real run refuses it with
and what to do, and counts it as failed in the POST SUMMARY. One such
activity makes a real run refuse the whole queue, so the dry run says
that too.

A dry fire of one unsaved YouTube order (`blowhorn post --dry-run
--payload-stdin`, and **Dry fire** in the desktop app's New order) is
refused, with or without the consent: `post cannot run this: a dry fire on
a platform whose walk is not modelled (YouTube's upload dialog)`. Save the
activity and use the plan-only dry run above instead.

A dry run still counts planned YouTube rows against the profile's daily
ceilings for the rest of that run, as described above. It does not spend
the Data API project's unit budget, because nothing is sent.

## Related

- [YouTube](/docs/reference/platforms/youtube/) - what each activity
  does, the Data API consent, ceilings and limits.
- [Set up your platform accounts](/docs/how-to/set-up/platform-accounts/#youtube) -
  the channel ID and the Data API consent, step by step.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run
  for every platform.
- [Content queue columns and activity states](/docs/reference/content-queue/#youtube-settings) -
  Visibility, Short and Community.
- [Collect and read your analytics](/docs/how-to/measure/analytics/) - history and
  the HTML report.
