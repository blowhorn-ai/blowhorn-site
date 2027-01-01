---
title: "Post content"
description: "Preview and publish queued posts across profiles and platforms."
weight: 70
aliases: [/docs/how-to/post-content/]
---


Publish the activities waiting in the content queue.

## Check what a run would pick up

Nothing is published, nothing is written back:

```bash
blowhorn post --check-queue
blowhorn post --check-queue --profile personal --platform linkedin
```

`--check-queue` is read-only: it opens no browser and reaches no platform.

## Publish the queue

```bash
blowhorn post --profile personal                       # every platform with pending activities
blowhorn post --platform linkedin --profile personal --headless   # unattended: a background window, never headless
blowhorn post --profile all --exclude personal,kanvas  # fan out, holding profiles back
```

`--profile all` leaves out the excluded profiles (`--exclude`, else
`BLOWHORN_EXCLUDE`, else `defaults.exclude`) and prints `Excluding
profiles: …` when it does. To post as one of them, name it:
`--profile personal`.

Rehearse first whenever the result matters. A dry run goes end to end
without publishing and without marking the activity done:

```bash
blowhorn post --profile personal --dry-run
```

On X and LinkedIn, a build that refuses a dry run when you add `--headed`
may describe the refusal as a publishing operation. It refused that window
mode before the rehearsal ran; it did not turn the rehearsal into a live
post. Keep `--dry-run` and remove only `--headed` to try the rehearsal in
the default window mode. A dry run still checks the profile's account.

A dry run still signs in where a real run would: on Hacker News it opens
the browser and signs in exactly as a real run does, then stops short of
the submit.

## Amplify or reply from the command line

On X and Reddit, `--amplify` with the post URL amplifies it for this run
(retweet, quote, or upvote), overriding the activity's `Amplify` column.
Replies ride on the activity's `Comment on` column with `Message Text`. The full
forms are [Amplify an existing post](/docs/how-to/publish/amplify-a-post/) and
[Reply to a post](/docs/how-to/publish/reply-to-a-post/). GitHub amplify and the one-off
Slack message need no activity at all; each has its own page.

## Slow a long unattended run down

```bash
blowhorn post --profile all --pace slow
```

`--pace` takes `fast`, `normal`, `slow`, or a numeric multiplier such as
`2.0`.

## Attaching an image or video to a post

An activity that fills `Image URL`, `GDrive Link`, or `Video URL` attaches that
file to the post. Three things are worth knowing when such a post fails:

- An activity whose text holds a URL and an attached image keeps the image.
  When that text also has a YouTube link, the attached image wins on every
  platform and takes the media slot. On LinkedIn, Blowhorn removes the link
  preview the composer draws into that slot, then attaches the image. On a
  platform that already attaches the file as the media, the file stays the
  attachment. An activity with a URL and no attached image keeps its preview.
  A picture built from the YouTube link is only for the desktop preview.
- A post never goes out without the image it asked for, on any platform. If
  the file cannot be downloaded or attached, the activity fails and stays
  pending for a later run, and the run goes on to the next activity. Re-run
  once the cause is understood rather than filling in `Date Promoted` to
  silence it.
- Blowhorn fetches the file itself before it opens the post. It accepts PNG,
  JPEG, GIF, WebP, and HEIC images and MP4, MOV, and WebM videos, judged by
  the file's contents rather than its name. It gives up on a host that goes
  silent for 30 seconds, and on a transfer that runs past 10 minutes. It
  refuses a file over 25 MiB for an image or 1024 MiB for a video. Those caps
  are Blowhorn's own; a platform may accept less. See
  [Messages and exit codes](/docs/reference/messages/) for the sentence each
  refusal prints.

To post a file with no link, upload it to your Google Drive first and name the
asset it returns:

```bash
blowhorn media upload ~/Pictures/launch-day.jpg
blowhorn content save --payload '{"Platform":"LinkedIn","Profile":"your-profile","Message Text":"Launch day.","mediaAssetIds":["<asset id>"]}'
```

To keep your own copy of a file that has a link, fetch the link:

```bash
blowhorn media fetch https://example.com/launch-day.jpg --activity <activity id>
```

Blowhorn downloads the link over http or https, checks that it is an image or video by its
contents, and keeps a copy in your Google Drive, then answers the ready asset id to use in
`mediaAssetIds`. A Google Drive share link works, large files included. A Google Docs, Sheets
or Slides link is refused by name. When the Drive file is private the answer is `needs_pick`
with the file id: allow it with one click in Google's file picker, then fetch again.

With no Google Drive connected the link is only checked, and the post uses the link. You do not
have to run this yourself: `content save` copies an activity's media links, and a post run
copies any that another client saved without a copy, so posting does not depend on the link
still working. A dry run keeps no copy. For another activity of the same order, copy the asset
instead of fetching again:

```bash
blowhorn media copy <asset id> --activity <other activity id>
```

To use a file that is already in Google Drive, pick it instead of uploading it:

```bash
blowhorn media import
```

This opens Google's file picker in your browser and waits for you to choose
(10 minutes by default; `--wait SECONDS` changes it, `--my-drive-only` leaves
out shared drives, and `--no-browser` prints the picker address instead of
opening it). It answers one ready asset id per file, to use in `mediaAssetIds`
as above. If some files cannot be taken, they are listed under `failed` and the
command still succeeds as long as one file imported.

`blowhorn media quota` lists the file types, sizes and Google Drive connections an
upload may use. Blowhorn sends the file exactly as you give it, so a photo or video
keeps any location data it carries. See [`media`](/docs/reference/cli/media/).

The Chrome extension's side panel does the same for you: drop a file or an image link in its **Media** well ([the Media well](/docs/reference/use-the-chrome-extension/)).

Blowhorn checks an item's files three times before they post, and keeps them until
they do:

- **When you save it.** `content save` refuses an item whose file is not ready,
  has expired, was rejected, does not exist, is a type or size the platform does
  not take, or is more files than one post takes. Nothing is saved, and the refusal
  names the file and a code such as `media_asset_expired` (the codes are in
  [the content queue reference](/docs/reference/content-queue/)).
- **24 hours and 15 minutes before `Promote On`.** The background service checks
  again. A file that has since expired or been removed fails that item alone: the run
  record gets a failed `media check` line naming the activity and the code, and the
  item stays in the queue. Each window is reported once. The desktop app, while it is
  open and **needs you** notifications are on, also shows a notification that names
  the activity and what is wrong with the file. An example: "Activity 12 failed its
  media check: a file has expired. Upload it again." Fix or replace the item's file
  before `Promote On`.
- **Retention.** The service extends the files of an item that has not posted yet
  before they lapse, to a day past `Promote On` or as far as your organization
  keeps a file, so a post scheduled months ahead still has its file. It reads each
  file at most once an hour and extends it once, however many items name it.

An item that has already posted is not checked again.

In New order, a media link you paste is fetched and copied while the order is
still a draft, and **Deploy** waits until it is ready. See
[Use the desktop app](/docs/reference/use-the-desktop-app/).

## Related

- [Manage the content queue](/docs/how-to/publish/manage-the-content-worksheet/) - adding and
  editing the activities a run reads.
- [Amplify an existing post](/docs/how-to/publish/amplify-a-post/) - reposts, retweets,
  upvotes, GitHub reactions.
- [Reply to a post](/docs/how-to/publish/reply-to-a-post/) - comments and replies.
- [Send a Slack message](/docs/how-to/publish/send-a-slack-message/) - the one-off message
  that needs no activity.
- [`blowhorn post` reference](/docs/reference/post/) - what
  "pending" means, and what a run writes back.
- [You're in control](/docs/explanation/youre-in-control/) - what stops a run going wrong
