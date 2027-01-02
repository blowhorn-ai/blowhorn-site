# YouTube


> What Blowhorn can do on YouTube, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on YouTube.

- **Reach:** Data API, with your own consent.
- **Signs in with:** Google consent (YouTube Data API) (`YT_CHANNEL_URL`, `YT_OAUTH_REFRESH_TOKEN`, `YT_OAUTH_SCOPES`, `YT_OAUTH_CLIENT_ID`, `YT_OAUTH_CLIENT_SECRET`); Chrome sign-in (`YT_CHANNEL_URL`), kept in your Blowhorn account.

<!-- END generated opening -->

The desktop app still offers **Turn on YouTube** on a profile's **Browser**
tab (and in the guided setup's list of Google Chrome profiles, once
Blowhorn is added to that profile), and `blowhorn chrome open-profile
<profile> --sign-in youtube` still opens a Blowhorn page in that Chrome profile where you choose **Allow
YouTube**, then **Allow** when Chrome asks, then sign in to YouTube. That
lets the extension reach YouTube in that Chrome profile. No YouTube run of
this version uses that permission, so a run works without it.

The button is on one Google Chrome profile only: the Chrome profile mapped
for YouTube, else the profile's only one, else its default. When a profile
has several Chrome profiles and none of those picks one, or the one they
pick is no longer in Google Chrome (a deleted Chrome profile), no Chrome
profile has the button.

Each says so in plain words ("Choose which Chrome profile to use for
YouTube", or "The Google Chrome profile this person used for YouTube is no longer in
Chrome. Pick another.") and offers **Use this Google Chrome profile**, which chooses it
for YouTube (see [Google Chrome](/docs/reference/chrome/)).

A profile with no Chrome profile on this computer at all reads "This person
isn't set up to use a Chrome profile on this computer yet." and offers
**Choose a Google Chrome profile**, which takes you to the list of Chrome profiles
on the same tab. When the one they pick has been renamed or signed in to
another account since it was linked, that Chrome profile reads "This Chrome
profile changed since it was linked." and offers **Confirm** instead of the
button. The desktop app never asks you to run a command.

A profile's YouTube activities are eligible once it has `YT_CHANNEL_URL` in
its credential, set to the channel's address by ID
(`https://www.youtube.com/channel/UC...`, shown at
youtube.com/account_advanced). A real run also needs the
[Data API consent](#the-data-api-consent). In the desktop app it is the
**Channel address** field on the same **YouTube** row of the profile's
**Browser** tab. Once it is set, the profile's **Accounts** tab lists YouTube
by its channel ID, with **Channel set** (nothing checks a YouTube sign-in
from there), and choosing that row opens the field to change it. From
Terminal it is `blowhorn profile set <profile>
YT_CHANNEL_URL=https://www.youtube.com/channel/UC...` ([Connect platform
accounts](/docs/how-to/set-up/platform-accounts/)).

A handle address (`/@name`) is refused by both, with the reason and nothing
saved, because Blowhorn never guesses which channel a handle means. A handle
address saved before that refusal reads **Needs channel ID** on **Accounts**,
and the field shows why until you replace it.
`blowhorn profile status --json` reports the channel as YouTube's account
(its `username`); YouTube is not a column of the status table and
`--check-sessions` does not check it.

## Live checks

No YouTube path of this version has had a live check. Uploads, comments,
replies and likes through the Data API are experimental and have not been
live-verified, and neither have analytics, the consent, its refresh or its
revocation. A failure on the Data API never falls back to Google Chrome.

Worked examples for each activity are in
[Post to YouTube](/docs/how-to/publish/post-to-youtube/).

## What Blowhorn does on YouTube

- **Uploads a video** with `blowhorn post --platform youtube`, through the
  Data API, when the profile has the [Data API consent](#the-data-api-consent).
  Set the activity's `Video URL`, `Title` and `Message Text` (the
  description). The upload is resumable, under your own OAuth client; see
  [Data API uploads](#data-api-uploads). Without the consent, a real run
  is refused, and a dry run checks the upload, then says the real run
  refuses it and counts it as failed
  ([What a real run refuses](#what-a-real-run-refuses)).
- **Visibility** is the activity's `Visibility` setting: `private` (the
  default), `unlisted` or `public`. Any other value is refused. The
  visibility is sent with the upload, read back from YouTube's answer, and
  a different one is reported, not undone.

  **Short** set to `yes` marks a Short; the video must be 3 minutes or less
  and vertical or square (not wider than it is tall). That length and shape
  are measured only once the file is on disk, so a plan-only `--dry-run`
  does not catch a Short that is too long or too wide. A real run refuses
  it once the file is downloaded, before any byte is sent. See [YouTube
  settings](/docs/reference/content-queue/#youtube-settings).
- **Comments, replies and likes**, through the Data API, when the profile
  has the consent. `Comment on` set to a video address is a comment, and
  set to a comment's address (its `&lc=` link) is a reply. `Amplify` set
  to a video address with no `Message Text` is a like. A comment or reply
  with an `@name` in it is refused before anything is sent. A reply to a
  reply is refused. Without the consent, a real run is refused, and a dry
  run checks each comment, reply or like, then says the real run refuses
  it and counts it as failed.
- **Previews posts on the Posts tab.** `Community` set to `yes` makes the
  activity a post on your channel's Posts tab instead of an upload. A real
  run is refused, because the Data API has no call for a Posts-tab post;
  a dry run checks the post, then says the real run refuses it and counts
  it as failed. A title, a video,
  `Comment on`, `Amplify` or an `@` tag on a post row is refused by name.
  YouTube states no text length, so none is checked. At most one image
  (`Image URL`) may be attached. That image is the post's picture. It is
  not a custom thumbnail for a video, and Blowhorn does not call
  `thumbnails.set` for a Posts-tab post.
- **Analytics.** `blowhorn analytics --platform youtube` reads your
  channel's and videos' figures through the YouTube Analytics and Data APIs, using the
  profile's own OAuth consent (its `YT_OAUTH_*` keys; see
  [The Data API consent](#the-data-api-consent)). These are read-only
  metrics: Blowhorn never writes or changes figures on YouTube.

  Each run reads your channel's views, watch time, likes, comments, shares and
  subscribers gained and lost for every day since the last run, and reads the
  last three days again because YouTube revises them. A day a run missed is
  read on the next run, up to 90 days back. Each video you sent from your
  queue also gets its watch time and shares, matched to the post by the
  video's id in its promotion link. A figure YouTube does not return is
  left empty, never shown as zero. Subscribers gained and lost are stored as
  YouTube reports them, and the net is their difference.

  A profile without a consent is skipped. `--platform all` reads YouTube for
  every profile with a YouTube credential and leaves the others out; naming
  `--platform youtube` for a profile with no credential says what is missing.
  How long figures are kept, and what happens when you take the consent back,
  is in [How long YouTube figures are
  kept](#how-long-youtube-figures-are-kept).

## What a real run refuses

Before a real `blowhorn post` run, scheduled or started by you, downloads
a video or sends anything, it reads every pending YouTube activity of every profile in the run. The first
one that needs the signed-in YouTube page refuses the whole run: it exits 1,
prints nothing on standard output, and sends nothing, for any activity or
profile.

| The pending activity | What the run prints on standard error |
|---|---|
| An upload, from a profile without the Data API consent | `blowhorn: post cannot run this: a real YouTube upload without a consent, which Studio's upload dialog makes` |
| A comment, reply or like, from a profile without the consent | `blowhorn: post cannot run this: a real YouTube comment, reply or like without a consent, which the watch page makes` |
| A Posts-tab post, with or without the consent | `blowhorn: post cannot run this: a real YouTube post on the Posts tab, which the signed-in page makes` |

A dry fire of one unsaved YouTube order (`post --dry-run --payload-stdin`,
and **Dry fire** in the desktop app's New order) is refused too, with or
without the consent: `post cannot run this: a dry fire on a platform whose
walk is not modelled (YouTube's upload dialog)`. A plan-only `--dry-run`
of the saved queue is not refused: it checks each row, then prints, for
each row a real run refuses, the line it refuses it with and what to do,
and counts that row as failed. For an upload without the consent:

```text
YouTube: a real run refuses this row, and the whole run with it, before anything is sent: a real YouTube upload without a consent, which Studio's upload dialog makes. Give the profile the YouTube Data API consent first: blowhorn profile auth --platform youtube --profile your-profile
```

## The Data API consent

Analytics, and uploads, comments, replies and likes through the Data API,
read the profile's own OAuth consent from its YouTube credential.
Without it, analytics skips the profile and a real upload, comment, reply
or like is refused. Uploads through the Data API are experimental and not
live-verified:

| Key | What it holds |
|---|---|
| `YT_OAUTH_CLIENT_ID`, `YT_OAUTH_CLIENT_SECRET` | Your own Google Cloud OAuth client, type Desktop app. Blowhorn ships none. When the credential holds none, the consent reads `BLOWHORN_YOUTUBE_OAUTH_CLIENT_ID` and `BLOWHORN_YOUTUBE_OAUTH_CLIENT_SECRET` and stores them here. In the desktop app, type them on the YouTube row of the profile's **Browser** tab; neither is shown back. |
| `YT_OAUTH_REFRESH_TOKEN` | Written by the consent. The access token it refreshes is kept in memory for the run and never stored. |
| `YT_OAUTH_SCOPES` | The access Google granted, written by the consent. |

`blowhorn profile auth --platform youtube --profile <profile>` gives the
consent, for exactly one named profile. It opens Google's consent page
in your default browser and waits up to five minutes for the answer on
127.0.0.1. It asks for upload (`youtube.upload`), editing and playlists
(`youtube`), comments, replies and likes (`youtube.force-ssl`), Data API
reads (`youtube.readonly`) and analytics (`yt-analytics.readonly`).

Google's page always starts with its account chooser (`prompt=consent
select_account`), because a consent is given to the one channel chosen
there and no authorization parameter can name a channel. Before the page
opens, the command prints the channel the profile records (its YouTube
account's channel page, else `YT_CHANNEL_URL`). Before the consent is
stored, it reads `channels.list?mine=true` with the new access token (one
quota unit): a consent for another channel, or for a Google account with
no channel, is refused, naming the channels it reached and the recorded
one, and nothing is stored.

A read that fails, or a profile that records no channel id, keeps the
consent, and every upload's identity check still compares the channel
before anything is sent. YouTube Studio's channel permissions give no API
access: only the channel's owner, or an owner or manager of its Brand
Account, can choose it on Google's page.

A refused or abandoned consent stores nothing, and a scheduled run never
opens one. Once Google sends the browser back, the tab waits until the
consent is kept and then says **Consent given**, or says that the
consent did not finish and nothing was stored. If the write to your
Blowhorn account failed in a way that leaves its outcome unknown, the
consent may be stored or not: the tab says Blowhorn could not confirm
that it was stored, and giving the consent again settles it.

A kept consent's tab closes itself in Google Chrome with the Blowhorn
extension installed, and offers **Return to Blowhorn** everywhere else;
the desktop app comes forward by itself when it started the consent. The
steps, including creating the OAuth client, are in
[Give the YouTube Data API consent](/docs/how-to/set-up/platform-accounts/#give-the-youtube-data-api-consent).

When Google no longer accepts the consent, the next YouTube run that
tries to refresh it deletes only that profile's stored YouTube figures,
forgets the consent, and asks you to give it again. Other profiles'
figures, read under consents that still hold, stay. Details are in
[Taking the Data API consent back](#taking-the-data-api-consent-back).

## Taking the Data API consent back

`blowhorn profile auth --platform youtube --profile <profile> --revoke` takes
the consent back at once: it revokes the refresh token at Google, deletes the
YouTube figures Blowhorn kept for that profile and clears
`YT_OAUTH_REFRESH_TOKEN` and `YT_OAUTH_SCOPES`, keeping the OAuth client. A
revocation Google does not answer, or refuses, deletes and clears nothing.
With no consent held it sends nothing to Google and still deletes the
figures, so a second run is harmless. The steps are in
[Take the YouTube Data API consent back](/docs/how-to/set-up/platform-accounts/#take-the-youtube-data-api-consent-back).
The desktop app gives and takes back the same consent under **Data API
consent** on the YouTube row of a profile's **Browser** tab.

Removing Blowhorn's access at
[myaccount.google.com/permissions](https://myaccount.google.com/permissions),
or Google expiring the consent, works too: the next YouTube run that tries
to refresh the token then deletes the YouTube figures Blowhorn kept for that
profile, forgets the consent, and asks you to give it again. Other profiles
in the organization are not touched.

[YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
set the deadlines (last updated 2026-11-06, read 2026-11-20):

- **III.D, revocation in the client.** When Blowhorn revokes the consent
  itself, it must delete Authorized Data accessed or stored pursuant to
  that consent as soon as possible and within 7 calendar days, and it
  must revoke the token immediately. `--revoke` does both at once.
- **III.E.4, revocation through Google's security settings page**
  (III.A.2.i). When you remove access at Google's page, Blowhorn must
  delete API data related to that user accessed or stored pursuant to
  that consent within 30 calendar days. It does this on the next run that
  sees the revocation.

If the store is down or refuses the delete, the consent is kept, so
`--revoke` or the next run can try the deletion again. Blowhorn never
forgets the consent first and leaves readings behind. None of the consent,
refresh or revocation path has been live-checked against Google.

## How long YouTube figures are kept

A YouTube reading read with the profile's own consent is kept for up to
two years (730 days), under
[YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
III.E.4.b. That holds only while Blowhorn confirms, at least every 30 days,
that the consent still works and that each stored video still exists:

| What happened | What is deleted |
|---|---|
| A reading is older than two years | That reading |
| A profile has no reading from a confirmed collection in the last 30 days | Every reading of that profile |
| A stored video has no reading from a confirmed collection in the last 30 days | Every reading of that video |
| YouTube no longer lists a stored video | Every reading of that video, at once |
| A reading came from a file you supplied, not from YouTube | That reading, once it is 30 days old |
| A reading is older than 30 days | Its title and published date; its figures stay |
| Google revokes the consent, or you take it back | Every reading of that profile, at once |

A collection reads each stored video again once its newest reading is 14 days
old, whether or not the video is among the last 30 days' top videos, so a
failed run still leaves time to try again before the 30 days end. A collection
applies these rules first, before it reads anything. The scheduler also
applies them on its first real pass of each calendar day, across every profile
in the organization, so they hold when nobody collects. A store refusal is
tried again on the next pass.

## What Blowhorn does not do on YouTube

- **No Google Chrome.** A YouTube run never opens YouTube Studio, the
  Posts tab or a watch page, so it makes no Studio upload and no Posts-tab
  post, and it never falls back to Chrome when the Data API fails.
- **A scheduled run never comments, replies or likes.** YouTube treats
  automated engagement as spam, so with the consent those activities wait
  for a run you start yourself. Without the consent, the scheduled run is
  refused whole, as [What a real run refuses](#what-a-real-run-refuses)
  says.
- **No cards or end screens** on an upload, and no likes on comments.
- **One channel per profile**: the one `YT_CHANNEL_URL` names. If the
  consent was given for another channel, the upload is refused with
  nothing sent.

Every profile has daily ceilings of its own on YouTube: 3 uploads, 2 Posts-tab
posts, 10 comments, 10 replies and 20 likes a day, counted across every run
that day. They are Blowhorn's own. Subscribes have no ceiling of Blowhorn's:
YouTube's own limit of 75 a day holds them, and the Posture ceiling of 20
outreach a day applies below it. The table, the pages checked, and how they
differ from Posture are under [Per-profile daily
ceilings](#per-profile-daily-ceilings). An activity past its ceiling waits for
the next day.

A dry run counts its planned rows against those ceilings for the rest of the
same run, so it holds what the real run would; it does not stamp the activity,
so the count does not carry into tomorrow.

A dry run does not spend the Data API project's unit budget, because
nothing is sent.

## Data API uploads

An upload through the Data API is experimental and has not been
live-verified. It is a resumable upload under your own OAuth client. The file
is sent in chunks (8 MiB by default, in 256 KiB units). A dropped connection
is resumed on the next run of the same row (same file, channel and metadata)
from the last byte YouTube confirmed, never from a byte it did not. After six
failures in a row with no progress, with exponential backoff capped at 64
seconds, the row is held and the session is kept. Set
`BLOWHORN_YOUTUBE_UPLOAD_MAX_ATTEMPTS` and
`BLOWHORN_YOUTUBE_UPLOAD_MAX_BACKOFF_S` to change those bounds.

If the last chunk went out and nothing could be read after it, or YouTube
answers the upload as done with no video id, the activity is recorded as
sent, outcome not read. Before any byte is sent, the path reads the channel
the consent was given for and refuses a mismatch with `YT_CHANNEL_URL`. This
protocol is implemented and has not been live-checked.

YouTube may lock uploads from an API project that has not passed
Google's audit to private. Until `BLOWHORN_YOUTUBE_API_PROJECT_UNVERIFIED`
is set to `false`, the project is treated as unaudited and a `public` or
`unlisted` upload says before it starts that it may land private. Every
upload reads the visibility back from YouTube's answer and reports one
other than the row asked for; the upload has already happened, so it is
not undone.

## Data API project quota

The Data API project's quota is a separate budget from the
[per-profile daily ceilings](#per-profile-daily-ceilings) and from
Posture. It is shared by every profile in a run.
Google changes the quota model, so no unit cost and no daily figure is
hard-coded. Read on 2026-11-24, the
[quota calculator](https://developers.google.com/youtube/v3/determine_quota_cost)
and the [getting started](https://developers.google.com/youtube/v3/getting-started)
quota section say a project gets a default of 100 `search.list` calls,
100 `videos.insert` calls, and 10,000 units a day for every other
endpoint. The two methods have their own buckets, at 1 unit per call.
The other costs named there include `comments.insert` 50,
`commentThreads.insert` 50, `videos.rate` 50, `subscriptions.insert` 50
and `thumbnails.set` 50. Daily quotas reset at midnight Pacific Time.

Optionally set `BLOWHORN_YOUTUBE_API_QUOTA_COSTS` (`method=units` pairs,
comma separated) and `BLOWHORN_YOUTUBE_API_DAILY_UNITS`. A call whose
configured cost would take the run past the configured daily units is
not made, and the row is held.

That is one pool. A cost you set for `videos.insert` is counted in it, which
mixes Google's separate upload bucket into the shared units. Blowhorn does
not split the buckets and does not hard-code 100 or 10,000. `search.list` is
not called. `BLOWHORN_YOUTUBE_API_DAILY_UPLOADS` is an optional per-run
upload count you set, not Google's 100-call `videos.insert` bucket. With
nothing configured, nothing is pre-counted and the API's own answer decides.
`quotaExceeded`, `uploadLimitExceeded`, `rateLimitExceeded` and any 429 hold
the row and halt the API path for the rest of the run, never fail it and
never retry it.

After a video upload answers with a video id, Blowhorn can set a custom
thumbnail from the activity's `Image URL`. This runs only for a video
upload: `Video URL` holds the video, and `Image URL` holds a different
attached picture. A Posts-tab post, a comment, a reply, a like, and every
other platform are left alone. A picture built from a YouTube link in the
text (the desktop preview's `i.ytimg.com` thumbnail) is never uploaded.

YouTube Help asks for a JPG, GIF, or PNG that stays under 2 MB for a video
([Add a custom thumbnail](https://support.google.com/youtube/answer/72431)).
Blowhorn sends the file only when its contents are one of those and it is
under 2,000,000 bytes. The call is
[`thumbnails.set`](https://developers.google.com/youtube/v3/docs/thumbnails/set).
That page, read 2026-11-24, also allows JPEG and PNG up to 50 MB and says
the quota impact is approximately 50 units. Blowhorn keeps the Help page's
stricter size. The 50 units are not a built-in number: set
`thumbnails.set=50` in `BLOWHORN_YOUTUBE_API_QUOTA_COSTS` when the run
should count them. A GIF is sent as a GIF. If YouTube refuses it, the
video stays and the report says the thumbnail was not set.

If the thumbnail cannot be set (the file, the type, the size, the quota
skip, or YouTube's answer), the video upload still stands. The report
names the miss and says the video stays. Set the thumbnail in YouTube
Studio. The video is not deleted and is not uploaded again. A quota or
rate answer from the thumbnail call still stops further Data API work for
the rest of the run. A thumbnail whose configured cost would take the
run past the daily units is skipped without that halt, and the video
stays recorded as uploaded. This call has not been live-checked.

The engine can also edit a video's title, description or visibility, delete
a video, and add a video to a playlist through the Data API. Blowhorn does
not yet expose a command or a queue action for those calls.

## Subscribe

`blowhorn subscribe --platform youtube --profile <name> --target <channel>`
subscribes the profile's channel to a channel you chose. It takes one of two
routes, picked once from what the profile holds: the Data API with the consent
the profile already holds, or the profile's signed-in Chrome (see "The Chrome
route" below). The Data API consent must carry the
`youtube` or `youtube.force-ssl` scope; without one the run is refused and
names `blowhorn profile auth --platform youtube --profile <name>`. A
handle (`@name`) is resolved by asking YouTube, and the channel is shown before
anything is sent. A channel address or an ID (`UC...`) is used as typed.

Each target is one channel. For each, the run:

1. Reads which channel the consent is for and refuses unless it is the
   profile's own.
2. Refuses the profile's own channel, a target that is not a channel and a
   repeat of an earlier target, before sending anything.
3. Reads whether the subscribe is already in place. If it is, nothing is sent
   and nothing counts against the cap.
4. Sends the subscribe once. It is never sent again on a guess: an answer that
   was not read is reported as sent, outcome not read, and counts against the cap.

`--dry-run` stops after the read. Subscribes are spaced by a random pause of 30
to 90 seconds, scaled by `--pace`. The run holds at your
`defaults.caps.youtube.outreach_per_day` (1 to 20), below the 75 a day YouTube
itself allows,
and a subscribe is outreach, so the Posture gate allows it only under Weapons
free (or once with `--ignore-risk`, which lifts that gate and never the daily
caps). A scheduled YouTube subscribe does not exist yet, and a profile on the
Chrome route waits for a run you start. The how-to is
[Subscribe to YouTube channels](/docs/how-to/publish/subscribe-to-youtube-channels/).
The route and the API answers it reads have not been checked against a live
account.

### The Chrome route

A profile with `YT_CHANNEL_URL`, no consent that can subscribe and a mapped
Chrome profile subscribes through that Chrome, in the extension's tab. The
shared sign-in check runs before any click: it reads which channel the Chrome is
signed in as and halts the run, with nothing clicked, when it is not the
profile's own or cannot be read.

Then, for each channel ID or address (a handle is refused), the run opens the
channel page, reads the Subscribe button, presses it once and reads the button
again: Subscribed is a confirmed subscribe, and anything else is reported as
clicked, outcome not read and never pressed again. The same caps hold as on the
Data API route. `--dry-run` plans each channel and opens nothing. The page
selectors are unverified: no YouTube page has been captured, so a page that
reads differently stops the target with nothing clicked.

## Held activities in the run summary

A held activity is not sent and stays pending for a later run. The run
prints why under the activity, `Holding Activity N for a later run
(<reason>).`, and the POST SUMMARY's Status column counts the held
activities by the same reason, for example `1 held (daily cap), 2 held
(rate limit)`.

| Status reads | What held the activity |
|---|---|
| `held (daily cap)` | A per-profile daily ceiling below, or your own `defaults.caps.youtube` cap, outreach included for a subscribe. |
| `held (API quota)` | The Data API project's quota is spent (`quotaExceeded`), or the run reached the units set in `BLOWHORN_YOUTUBE_API_DAILY_UNITS`. |
| `held (rate limit)` | YouTube answered too many requests too quickly (`rateLimitExceeded`, `userRateLimitExceeded` or HTTP 429). |
| `held (upload limit)` | The channel reached the number of videos YouTube lets it upload (`uploadLimitExceeded`), or the run started the uploads set in `BLOWHORN_YOUTUBE_API_DAILY_UPLOADS`. |
| `held (upload to resume)` | A Data API upload stopped after six failures in a row with no progress (`BLOWHORN_YOUTUBE_UPLOAD_MAX_ATTEMPTS`). Its session is kept, and the next run of the same row resumes it. |
| `held (needs a run you start)` | A scheduled run reached a comment, reply or like, which runs only in a run you start yourself. |

A quota, rate-limit or upload-limit answer halts the Data API for the
rest of the run. Every later Data API activity in that run is held for
the same reason as the first.

## Studio draft records from an earlier version

An earlier version of Blowhorn uploaded through YouTube Studio in Google
Chrome. When a Studio walk stopped after the file was attached, Studio kept
the upload as a private draft, and Blowhorn recorded that draft for the row
on this computer (owner-only, next to the Data API upload sessions, and not
in your Blowhorn account). This version makes no Studio upload, so it
records no draft and holds no activity for one.

`blowhorn post --resolve-studio-draft` still clears such a record, once you
have deleted or finished the draft in YouTube Studio. It clears the record
for each pending YouTube upload the post would run. It does not open
Chrome, upload a file, or mark the activity done. A Data API upload of the
row leaves the record where it is and still resumes its own session. A
plan-only `--dry-run` does not download the file, so it cannot see the
record.

## Per-profile daily ceilings

These are the ceilings the YouTube activities hold at, per profile, per
day. Each one is Blowhorn's own, and unverified. YouTube publishes no
per-account daily integer for any of them (its subscribe limit is a published
fact, under the table). The pages checked on
2026-11-24 are the [Spam Policy](https://support.google.com/youtube/answer/2801973),
[fake engagement](https://support.google.com/youtube/answer/3399767),
[feature access](https://support.google.com/youtube/answer/9890437) and
[upload errors](https://support.google.com/youtube/answer/10383400).
Feature access says only "limited daily limit" or "higher daily limit".
The upload-error page says a channel can upload only so many videos in
24 hours and that the limit may vary. Neither page states a number.
Review these by 2027-02-22.

| Activity | Ceiling a day |
|---|---|
| Upload | 3 |
| Posts-tab post | 2 |
| Comment | 10 |
| Reply | 10 |
| Like | 20 |

Posture reads a different table, the Risk Profile ceilings: 3 posts a
day and 1 an hour, 60 reactions a day and 15 an hour, 20 comments a day
and 5 an hour, 20 outreach a day and 5 an hour. A preset takes a
quarter, a half, or all of those, and a daily cap you set can only
lower them. YouTube stays experimental there, so outreach stays off
under Safety on and Weapons tight and is on under Weapons free.

Uploads are the only activity whose daily ceiling matches that gate. Likes,
comments, replies, Posts-tab posts and subscribes do not. The YouTube activities hold
at the table above. A scheduled YouTube activity is also counted as a post on
the Risk Profile gate (3 a day, 1 an hour).

Two of your own daily caps also hold YouTube runs: `defaults.caps.youtube.comment_per_day`
(comments and replies together) and `defaults.caps.youtube.reaction_per_day` (likes). A
run that reaches the cap you set holds the next comment, reply or like for a later
run, and says "daily cap (N comment a day, your cap)". A cap can only lower the
ceilings above. `defaults.caps.youtube.outreach_per_day` holds `blowhorn subscribe`
the same way, from 1 to 20, and YouTube's published 75 subscribes a day is
the hard stop above it. YouTube's help page "Fix a problem with your YouTube
subscriptions" says "You can only subscribe to 75 channels per day" and that a
channel's limit grows with its size (read 2026-12-31, unverified, reviewed by
2027-06-29).

YouTube does publish a few numbers that are not these ceilings. Custom
thumbnails have a daily limit with no integer
([Add custom thumbnails](https://support.google.com/youtube/answer/72431),
read 2026-11-24). Live streaming allows 10 active streams per channel
and 3 active streams per stream key at the same time
([Get started with live streaming](https://support.google.com/youtube/answer/2474026),
read 2026-11-24). A daily limit on creating live streams exists and has
no integer
([Avoid live-streaming restrictions](https://support.google.com/youtube/answer/2853834),
read 2026-11-24). Blowhorn does not upload custom thumbnails or live
streams as these activities.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for YouTube.

| Limit | Value |
|---|---|
| Description | 5000 |
| Description, byte cap | 5000 (utf8-bytes) |
| Title | 100 |
| Video | 256000000000 bytes |
| Short length | 180 s |
| Custom thumbnail | 2000000 bytes |
| Outreach per day | 75 |

<!-- END generated limits -->

## Supported actions


- **[Publish a post](#action-post)**: Uploads a video through YouTube's Data API, with its title, description and visibility (private unless you choose unlisted or public), or as a Short. A Posts-tab post is refused, never sent. Limits: At most 3 uploads per profile a day. A Short longer than 3 minutes or wider than it is tall is refused before anything is sent. A profile without the Data API consent is refused.
- **[Comment or reply](#action-comment)**: Comments on the YouTube video you point it at, or replies to the YouTube comment you point it at, by the comment's own link, through YouTube's Data API. Limits: At most 10 comments and 10 replies a day per profile. A comment or reply with an @name in it is refused, and so is a reply to a reply. A scheduled run never comments or replies; it waits for a run you start.
- **[Amplify a post (repost, quote, like, upvote or react)](#action-amplify)**: Likes a video from each of your profiles, through YouTube's Data API. Limits: At most 20 likes a day per profile. A scheduled run never likes; it waits for a run you start.
- **[Subscribe to a channel](#action-subscribe)**: Subscribes your channel to the YouTube channel you name, by its address, ID or handle, through YouTube's Data API with the profile's consent. A subscribe that is already in place sends nothing. Limits: At most 20 subscribes a day per profile under Weapons free (YouTube itself allows 75), and fewer if your Daily Caps outreach slider is lower. Held under the default posture; it runs under Weapons free or once with --ignore-risk. Never your own channel, and a repeat in one run is refused. Subscribes are spaced 30 to 90 seconds apart.
- **[Collect performance statistics](#action-analytics)**: Reads your channel's and videos' figures through the YouTube Analytics and Data APIs, with the profile's own OAuth consent. Limits: Read-only. A profile without the consent is skipped. YouTube figures are kept for up to two years while the consent holds, and the consent is checked every 30 days.


## Related

- [Post to YouTube](/docs/how-to/publish/post-to-youtube/) - worked examples for each activity.
- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column and setting each platform reads.
- [Chrome](/docs/reference/chrome/) - `chrome open-profile` and the extension.
- [Set up your platform accounts](/docs/how-to/set-up/platform-accounts/#youtube) - the channel ID and the Data API consent, step by step.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.

