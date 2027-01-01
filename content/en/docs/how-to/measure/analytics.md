---
title: "Collect and read your analytics"
description: "Collect LinkedIn, X, Bluesky, GitHub and YouTube follower numbers and Slack reactions, replies and channel members, read the history, one activity's result and the HTML report."
weight: 160
aliases: [/docs/how-to/collect-analytics/]
---


Collect follower numbers from LinkedIn, X, Bluesky, GitHub and YouTube, then read them back as
dated series in the app or the command line.

Blowhorn collects LinkedIn pages, X profiles, Bluesky and GitHub accounts and
YouTube channels.

Bluesky is read through its API with the profile's own app password, the one
`follow` and `comment` use, so it needs no browser. The same run reads the posts
Blowhorn sent from that account, which then show their likes, replies, reposts,
quotes and bookmarks in Performance and Dispatches
(`blowhorn analytics posts --platform bluesky`); `analytics daily` shows the
day-to-day change as a derived figure.

Slack has no followers; Blowhorn reads the reactions and replies of the messages
it sent there instead, through Slack's official Web API with the workspace's
**app token** (`SLACK_BOT_TOKEN` or `SLACK_USER_TOKEN`), never a captured
browser session. The app needs the `reactions:read` permission (for
`reactions.get`) and `channels:history` (for `conversations.replies`, whose
`reply_count` is the message's replies); a workspace with no app token, or
without one of them, shows no figures and the run says which permission is
missing.

Each message is read once a day, its reactions as Reactions and its replies as
Comments in Performance and Dispatches
(`blowhorn analytics posts --platform slack`), and `analytics daily` shows the
day-to-day change as a derived figure. Slack may allow some apps one
`conversations.replies` call a minute: Blowhorn waits out the `Retry-After`
Slack names, for up to three minutes a run, and reads the messages not yet
reached on the next run.

New order and a schedule do not offer Collect analytics for Slack on its own
yet. Run `blowhorn analytics --platform slack`, or collect for all platforms,
which reads Slack too.

The same run reads the member count of each channel the profile has sent a message
to, once a day, with `conversations.info` and `include_num_members`. It needs the
`channels:read` permission for a public channel (`groups:read`, `im:read` or
`mpim:read` for a private channel, a direct message or a group message) and no paid
Slack plan. The count is a level of the channel, kept as a figure of the channel
itself; Slack gives only today's value, so each day's reading is the history and the
change per day is worked out from two readings.

Members are never counted as followers or added into a total across platforms. A
channel the app cannot read is skipped, the run names the missing permission, and the
other channels go on.

Hacker News is read through its public API, with no sign-in and no browser: run
`blowhorn analytics --platform hn --profile <name>` to read the points and
comments of the stories Blowhorn submitted, and the replies to its comments, as
they stand today. They show in Performance and Dispatches
(`blowhorn analytics posts --platform hn`), and `analytics daily` shows the
day-to-day change as a derived figure. The run also records the account's karma
for the day, read from the same API with the profile's `HN_USERNAME`; karma is
its own figure, never followers, and `analytics daily --platform hn` shows the
karma gained each day as `karma_gained`, the difference between two daily
readings. The first day has nothing to difference against.

Instagram is read through the Graph API with the profile's own Business or
Creator account credential (`IG_USER_ID` and `IG_ACCESS_TOKEN`), with no browser.
It is not on yet: the command answers only once the live check of Instagram's
insights has passed. When it does, `blowhorn analytics --platform instagram
--profile <name>` keeps the account's followers, views, reach, accounts engaged
and total interactions for the day, and for each of its 25 most recent posts the
views, reach, likes, comments, shares, saves and total interactions. Reach and
accounts engaged are counts of distinct accounts in one period, so Performance
never adds them across days. A figure Instagram does not answer, such as a post
too new for insights, is left empty, never recorded as zero.

GitHub is read through its REST and GraphQL APIs with the profile's own
`GH_TOKEN`, the one `follow` and `star` use, with no extra scope and no browser.
Each run records the profile's followers, following, public repositories and
sponsors, and the day's commit, pull request, review and issue contributions. It
also records contributions per day from the profile's contribution calendar. The
first run backfills every year GitHub lists, as far back as your plan's history
window allows; later runs read again from a week before the newest day already
kept.

The per-kind figures (commits, pull requests, reviews, issues) are the day of
the run, so a day that no run read has none. Private contributions count only as
GitHub shows them for the token, so a profile that hides them on its own page
does not count them either. A request GitHub refuses, such as a token missing
the `read:user` scope, fails only the profile's contributions row, with GitHub's
own reason, while its followers are still recorded.

A profile with no app connection is read with its `GH_PERSONAL_ACCESS_TOKEN`
instead, and the summary's **Read with** column says which token read each
profile ([the token's
setup](/docs/how-to/set-up/platform-accounts/#keep-a-personal-access-token-for-organizations-that-refuse-the-app)).

YouTube analytics are read-only metrics: Blowhorn never writes or changes
figures on YouTube. They are read through each profile's own OAuth consent.
Figures read with that consent are kept for up to two years, so a year can be
compared with the one before it, while Blowhorn can confirm the consent still
works and each video still exists at least every 30 days. A video that no longer
exists loses its readings, and a profile whose consent cannot be confirmed
within 30 days loses all of its readings. Titles and published dates are kept
for 30 days. This follows
[YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
III.E.4.

Taking one profile's consent back deletes that profile's stored YouTube figures
at once; other profiles' figures stay. See
[YouTube](/docs/reference/platforms/youtube/#how-long-youtube-figures-are-kept).

## Before you collect YouTube

A YouTube collection skips any profile without its own Data API consent.
Store your own Google Cloud OAuth client (type Desktop app) in the profile's
credential, then give the consent in your default browser:

```bash
blowhorn profile set ada YT_OAUTH_CLIENT_ID=1234-abc.apps.googleusercontent.com YT_OAUTH_CLIENT_SECRET=GOCSPX-...
blowhorn profile auth --platform youtube --profile ada
```

Creating the client and what the consent stores are in
[Give the YouTube Data API consent](/docs/how-to/set-up/platform-accounts/#give-the-youtube-data-api-consent).
In the desktop app, **Give consent** on the YouTube row of the profile's
**Browser** tab does the same.

Taking the consent back deletes that profile's YouTube figures at once, as
YouTube's policies require; other profiles' figures stay:

```bash
blowhorn profile auth --platform youtube --profile ada --revoke
```

See
[Take the YouTube Data API consent back](/docs/how-to/set-up/platform-accounts/#take-the-youtube-data-api-consent-back).

## Collect

```bash
blowhorn analytics --platform linkedin --profile ada --lookback 30
blowhorn analytics --platform x --profile all
blowhorn analytics --platform bluesky --profile ada
blowhorn analytics --platform slack --profile ada
blowhorn analytics --platform github --profile ada
blowhorn analytics --platform youtube --profile ada
```

LinkedIn exports honor `--lookback`. X, Bluesky and GitHub append a follower and
following trend row per profile, one a day for each. A second run on the same
day replaces that day's reading.

A GitHub profile with no token, or whose token signs in as another account than
the one the profile records, gets a failed row and no reading. So does a Bluesky
profile whose app password does not sign in, or signs in as another account than
the one the profile records. The other profiles are still read. That row's
status is a few words, such as `login failed` or `error: wrong account`; the
line above the summary gives the reason in full, and names both accounts when
the account is the wrong one
([the account check](/docs/how-to/set-up/platform-accounts/#blowhorn-checks-who-is-signed-in-before-it-acts)).

YouTube reads the 30 days ending yesterday, and a run that covers every platform
leaves out a profile with no YouTube, Bluesky, Slack or GitHub credential. Each
run prints a receipt of the LinkedIn and X rows it collected, and a summary of
the YouTube, Bluesky, Slack or GitHub figures it read. A scheduled Collect
analytics order may run on GitHub alone or on every platform. In the app,
Performance collects on demand with Collect now, in Details, and draws the
period you pick.

A YouTube profile that is not read in full gets a few words in the summary's
Status column: `skipped: no consent`, `held: API quota` or `held: rate limit`,
or `error:` and a short cause, such as `error: consent revoked`. The line
above the summary gives the reason in full, once, and the run's record keeps
it. A profile with no consent is skipped, and its run records nothing for it.

On X, Blowhorn
[checks who is signed in](/docs/how-to/set-up/platform-accounts/#blowhorn-checks-who-is-signed-in-before-it-acts)
before it reads a profile's counts. A profile that check stops gets a failed
row and no reading, and the other profiles are still read. That row's status
is a few words, such as `error: account not confirmed` or
`error: wrong account`. A profile whose counts cannot be read for another
reason, such as an access challenge, a profile X does not show or a browser
session that does not open, gets a few words too, such as
`error: access challenge`, `error: profile not found` or
`error: session did not open`. Either way the line above the summary gives
the reason in full, once, and the run's record keeps it. With `--json`, the
receipt's `status` for that profile is the same few words.

If the profile is not signed in to LinkedIn and the sign-in does not take, no
page is read and nothing is recorded; the run says so. See
[Recover a session](/docs/how-to/troubleshoot/sign-in-problems/#linkedin).

A run for every profile, `--profile all` or a list of names, leaves LinkedIn
out and says so, because a LinkedIn page's figures belong to one admin. Collect
LinkedIn with one profile.

## Measure GitHub repositories

Name the repositories to measure as `owner/repo`, comma separated, with `--page`:

```bash
blowhorn analytics --platform github --profile ada --page acme/widget,acme/gadget
```

Each run reads every named repository's visits, unique visitors, clones and unique
cloners for each day and records them in your Blowhorn account as days of the
repository. A later run without `--page` reads again the GitHub repositories your
account already holds. Under `--platform all`, a `--page` word that looks like
`owner/repo` names a repository and every other word names a LinkedIn page. In a
saved Collect analytics order, type the repositories in its page field.

GitHub keeps only the last 14 days of traffic. The first run recovers those 14
days, and every later run fills in any day it missed inside that span, so run it at
least every two weeks. A gap longer than 14 days is lost for good: those days show
as missing, never as zero. A day GitHub lists no clones for leaves the clones empty
instead of recording 0.

A unique count is one day's own number of distinct visitors or cloners, so it is
never added across days. Performance shows the figures on its **GitHub
repositories** card: visits and clones added over the days read, and the unique
counts of the newest day. They are not part of the totals above it.

Reading traffic needs a token with write access to the repository; see
[the GitHub token](/docs/how-to/set-up/platform-accounts/#github). A repository the token cannot read fails
only its own row, with the missing scope or permission read from GitHub's answer,
and the other repositories are read.

### Top referring sites and popular pages

For each repository whose traffic was read, the same run reads GitHub's top referring
sites and most viewed paths, at most 10 of each, and records each as a ranked list with
its views and unique visitors. Each list covers GitHub's last 14 days: the day it was read
and the 13 before. Reading the same window again replaces the stored list, so a daily run
never adds a window to itself, and a window with no visits records an empty list. The
lists need the same access as traffic. The **Referrers** and **Pages** columns of the
traffic summary show how many entries each list held.

### Stars and release downloads

The same run also reads each named repository's stars and release downloads, and
these need no write access: the token's own access to the repository is enough.

- **Stars.** The repository's star count is recorded each day it is read, and the
  stars it gained each day are recorded from GitHub's star history, which lists
  every week with a count for each day. The first run for a repository reads back
  two years; a later run reads from a week before the newest day it holds. Stars
  are a count of the repository's stars, never followers, and the people who starred
  are never listed (GitHub shows that list only to a repository's admins and
  collaborators).
- **Downloads.** Each run reads the repository's releases once and records the sum of
  every asset's downloads as the repository's total, and each release with its own
  downloads so far. A release is read daily for its first two weeks, weekly to three
  months, and monthly after. Draft releases are left out.

GitHub gives downloads only as a running total, so a day's downloads are not a
figure GitHub reports. `blowhorn analytics daily` works them out as the difference
between two readings of the total, and marks the row `derived`. The first reading
of a repository has none, and a fall in the total (a release or asset was deleted)
counts as 0 for that day. The `traffic` rows of `analytics daily` carry `stars`,
`stars_gained`, `release_downloads` and `downloads_gained` on the days they were read.

### Forks, issues, pull requests, commits and community health

The same run reads each named repository's activity, and none of it needs more than the
token's own access to the repository (Metadata read for a fine-grained token).

- **Forks and watchers.** The fork and watcher counts are recorded each day they are
  read. The forks gained each day come from GitHub's forks list, which gives every
  fork's creation date, so the first run reads back two years and a later run reads from
  a week before the newest day it holds. A day with no new fork is recorded as 0, and a
  deleted fork is never subtracted. The people who watch are never listed.
- **Issues and pull requests.** The open issues and open pull requests are recorded each
  day. Each run counts the issues opened and closed and the pull requests opened and
  merged on each of the last seven days, so a day that was still open at the last run is
  filled in. Open issues leave out pull requests.
- **Commits, contributors and community health.** The commits of each day come from
  GitHub's commit statistics (52 weeks, read back on the first run), the contributors
  are a count, and community health is GitHub's score as a fraction (0.85 is 85%).
  GitHub computes the commit and contributor statistics when they are asked for and
  answers that they are not ready yet; the row's **Waiting** column names them, and the
  next run reads them. Nothing waits for them.

GitHub's request limits are honored: a run waits for the hour's budget to reset when
GitHub says none is left, and pauses between repositories by the run's `--pace`. An
organization that has not approved the Blowhorn app is named in the failed row, and a
personal access token stored beside the app's connection reads that organization
instead; see [the GitHub token](/docs/how-to/set-up/platform-accounts/#github).

### On Windows

On the Windows preview, collect Bluesky, GitHub, YouTube, Slack and Hacker News with
`--platform` set to that platform, typed or in a scheduled Collect analytics order.
LinkedIn, X, `--platform all` and a bare `blowhorn analytics` that resolves to one of them
(no platform in your settings or environment means `all`) are refused there with "this
command is not available on Windows yet", and change nothing; collect those on a Mac. A
bare run with one of the five platforms set in your settings or environment runs. A
scheduled order for one of them waits for another computer.

Collecting has run on Windows only against local stand-ins, never a real account, so try
one platform first and tell us what you see. Reading what you already hold works on Windows
for every platform.

## Choose the LinkedIn pages

The LinkedIn pages a collection walks belong to your organization, not to a
fixed list. Manage them in the app on the LinkedIn pages tab of Performance's
Details - connect a page, rename it, switch one off, or remove it - or from
the command line.

To connect a page in the app:

1. Choose the LinkedIn admin profile on the tab, if it is not chosen yet.
   Blowhorn opens the page through that profile.
2. Under **Page address, name or id**, enter the page however you know it:
   its full address (`https://www.linkedin.com/company/acme`), just its
   public name (`acme`), or its numeric id (`12345678`). Choose **Company**
   or **Showcase** if the address does not say which.
3. Leave **Name (optional)** empty to use the name the page shows on
   LinkedIn, or type the name you want.
4. Select **Connect page**. Blowhorn opens the page, reads its id and name,
   and adds it to the list. The line under the form names the page it
   connected.

To call a page something else later, select **Rename** on its row, type the
new name and select **Save** (**Cancel** or Escape keeps the old one). The
figures collected before a rename stay under the old name in your history,
and the new name starts a new series.

From the command line:

```bash
blowhorn analytics pages
blowhorn analytics pages connect https://www.linkedin.com/company/acme/ --profile lee
blowhorn analytics pages connect acme --profile lee
blowhorn analytics pages connect 12345678 --name Acme
blowhorn analytics pages rename Acme --name "Acme Inc"
blowhorn analytics pages add AcmeBlog showcase https://www.linkedin.com/showcase/87654321/
blowhorn analytics pages remove AcmeBlog
```

`connect` takes a page's address, public name or numeric id, with `--kind
company` (the default) or `--kind showcase` when the address does not say.
With a numeric id and a `--name`, it writes the page at once and opens
nothing. Otherwise it opens the page in Chrome through the `--profile` you
name, which must be a profile signed in to LinkedIn, and reads the page's id
and the name the page shows; `--name` overrides that name. Connecting a page
that is already on the list writes nothing and says so. Add `--dry-run` to
see which address it would open without opening it.

`add` writes a page from a name, a kind (`company` or `showcase`) and the
page's numeric LinkedIn id, or a LinkedIn address that carries the id; given
a public name instead, it is refused with the `connect` line that would work.
Add `--disabled` to `add` or `connect` to list a page without collecting from
it, and add it again without the flag to collect from it again. Collection
walks the enabled pages and only those, so two organizations sharing one
install each collect their own pages. When your organization has no pages
yet, the tab says "No company page connected yet", and its **Connect page**
button takes you to the connect form, which is right below it.

An organization that has not configured any pages yet keeps collecting the
pages it collected before per-organization configuration. Run
`blowhorn analytics pages seed` once to write those pages into your
organization's list, then edit the list from there; seeding never overwrites
a list you have already made your own. With pages configured and every one
disabled, a collection says so in one line and collects nothing.

To collect from only some of the enabled pages for one run, name them with
`--page`, separated by commas. Each is a page name (any case), its numeric id
or its LinkedIn URL:

```bash
blowhorn analytics --platform linkedin --profile personal --page Layer5,Kanvas
```

A name that is not one of your organization's pages is refused before Chrome
opens, and the refusal lists the pages you do have. Without `--page`, every
enabled page is collected. The app's New order does not offer this choice yet:
a saved routine has nowhere to keep it.

## Read X post figures

> **Read this first.** X's developer guidelines name browser automation as
> grounds for permanent suspension of an account. This read drives your own
> signed-in Chrome on x.com, so it is off until you turn it on, and turning it
> on accepts that risk.

```bash
blowhorn config set defaults.x_post_figures true
blowhorn analytics --platform x
```

With the setting on, `analytics --platform x` also opens the posts Blowhorn
sent to X, after it reads the account's counts, and reads each one's views,
likes, replies, reposts, quotes and bookmarks. It reads at most 20 posts a
run. A post sent in the last 30 days is read daily for two weeks and weekly
after that; a post gets one closing reading at about 60 days and another at
about 90 days, and none after. It only navigates: it opens a post, and the
post's analytics view when a figure is not on the post itself, and clicks
nothing. Pauses between pages are random and follow `--pace`.

A figure the page did not show is left out, never written as zero. A sign-in
wall or a challenge stops the walk with what happened. The figures are
stored as history readings, so `analytics posts` and `analytics daily` read
them like Bluesky's.

## Read the history

```bash
blowhorn analytics history --since 30d
blowhorn analytics history --subject ada --json
```

`history` renders every LinkedIn page and every X, Bluesky and GitHub profile as one dated series
from your account, whichever computer collected it. `--since` takes days, weeks,
months, years or `all`, and filters which points print, never what the 30-day
figures compute from. When the history cannot be read (no organization is
selected, say), the table says why instead of showing an empty history.

Treat the 30-day net, growth rate and unfollowed figures as derived, not
measured: the output labels them so. LinkedIn measures new followers, so only
LinkedIn pages carry an unfollowed figure. X, Bluesky and GitHub measure nothing but the
total, so an X, Bluesky or GitHub profile has a net change and no unfollowed figure at all.

A LinkedIn page also carries its reception: the latest impressions and
reactions, the date they were read, and their 30-day change (derived, like
the follower figures).

## When your plan shows less than is kept

Your account keeps up to two years of history on every plan, and your plan decides how much of it
a read shows. On Free the history, daily, posts and rollup reads show the last 30 days. When a
read was narrowed, the table is followed by one line, for example "Your plan shows the last 30
days of history; everything back to 2025-03-02 is kept.", and the `--json` answer carries a
`historyWindow` object (`days`, `earliestShown`, `earliestKept`, `narrowed`). With `--json` the
line goes to stderr, so stdout stays one document. A `historyWindow` that is absent means no
limit.

## Take out everything kept

```bash
blowhorn analytics export
blowhorn analytics export --format json --output ~/blowhorn-takeout
blowhorn analytics export --table metricDaily --since 2025-01-01 --until 2025-12-31
```

`export` writes everything your account keeps, raw, to one file a table in a folder
(`blowhorn-analytics-export` by default): `subjects`, `daily`, `activities`, `activity-readings`
and `rollups`, as CSV or JSON. It is never narrowed, on any plan. `--dry-run` reads and counts and
writes nothing. The files are readable by you alone.

## Read the daily figures

```bash
blowhorn analytics daily --since 30d
blowhorn analytics daily --since 2026-08-01 --until 2026-08-31 --subject "Acme" --json
```

`daily` prints what each page received on each day: impressions, unique
impressions, clicks, reactions, comments, reposts and new followers, one row
per platform, page and day, oldest first. The figures come from the page's
analytics exports that a collection or an import recorded in your account,
whichever computer recorded them. `--since` takes days, weeks, months, years,
a day written `YYYY-MM-DD`, or `all`; `--until` takes a day and defaults to
today; `--subject` and `--platform` narrow to one page or one platform.

A figure the export left blank prints as `N/A` (`null` with `--json`), and a
day no export covers has no row. Add up the days for a period's total, except
unique impressions: they count distinct people on one day and are never
summed. The `--json` answer also says when each export was last recorded
(`freshness`), so you can tell how fresh the figures are.

Add `--months 24m` (or `2y`) to read the stored months before the first day
`--since` reads. Each month is the sum of the days it was built from, at its newest
closed revision, and a month that the days read already cover is left out. The
`--json` answer carries them as `months`, with `days_covered` and `days_expected`
for a month built from part of its days.

## Choose a longer range in Performance

Performance offers 30 days, 90 days, 6 months, 12 months and year to date. The
trend is cut by day, week or month on 30 and 90 days, and by month, quarter or
year on the longer ranges. Compare sets each bucket beside the period before
it; for 12 months that is the 12 months before, and for year to date it is the
same days of last year.

The app reads the recent days and the stored months, never two years of days, so
a 12-month view of 40 accounts is 480 monthly rows. A month you have closed
reads the same next year. A period built from part of its days, such as a month
collected for 20 of 28 days, says "20 of 28 days" beside its name in the table
and in the chart's tooltip. A whole period says nothing. Stored months carry
no unique impressions, so the Reach figure is left out of a long range's
total, never shown as zero.

On a plan with workspace analytics, the account picker beside the range also offers
**Workspace**, under **All accounts**. **Workspace** replaces the trend and cards with a
table, one row a period (weeks on 30 and 90 days, months on the longer ranges), with
every seat's profiles added together. A column is a figure that adds; a figure no
profile reported shows a dash, never zero. A period built from part of its days says "20
of 28 days", and a period the account can still restate is marked **Open**.

A figure that does not add, such as people reached, is named under the table as not
added. Pick an account or **All accounts** to return to the trend. The picker does not
offer **Workspace** on a plan without workspace analytics.

## See the whole workspace (Team)

```bash
blowhorn analytics workspace
blowhorn analytics workspace --since 6m --grain month --json
blowhorn analytics workspace --since 90d --grain week --platform linkedin
```

On a plan with workspace analytics, `workspace` prints one row a period (`--grain`
week, month, quarter or year; month by default) with every seat's profiles added
together, over the range `--since` and `--until` name. It is one read of your
account's totals for the whole range, not one read a profile. Each row says how
many profiles contributed and how many of the period's days were collected out of
the days it expects, such as "58 of 62 days", and whether the period is closed or
can still be restated.

A figure that does not add across profiles is never added. A distinct count, such as
the people one day reached, is the same person counted once per profile and once per
day, so `workspace` names it as not added instead of printing a sum. A figure no
profile reported is left out of the row, never printed as zero. `--json` carries the
rows as `periods`, the figures as `figures` and the ones left out as `not_added`.

Without workspace analytics on your plan the answer is "available: false" and the
plan's own sentence, and the exit code is 0. The command only reads; it never
changes what is stored.

## Read your posts and their latest figures

```bash
blowhorn analytics posts --since 90d
blowhorn analytics posts --since 2026-08-01 --until 2026-08-31 --subject "Acme" --json
```

`posts` prints every post made in the window, oldest first, each with its
latest figures: impressions, clicks, likes, comments, reposts and views. A
post is one Blowhorn sent from your content queue, or one your page's
analytics export lists that no queued post matches, such as a post written
on LinkedIn itself. Reposts and replies are not counted as posts.

A post's figures are running totals, so `posts` shows the latest reading on
or before `--until`, never a sum of readings: a past window shows the figures
as they stood then. A post with no reading yet prints `N/A` for every figure
(`null` with `--json`), never zero. Readings come from LinkedIn page exports and from the
Bluesky, YouTube and X reads; a post on another platform is listed with no figures. With `--json`,
each post also carries the page it is on, when it was sent, its link, its
picture and the content item and profile that sent it (both empty for a post
only the export lists, which has no send time).

`--since`, `--until`, `--subject` and `--platform` take the same values as
`daily`.

## Read one activity's result

```bash
blowhorn analytics activity 42
blowhorn analytics activity 42 --profile ada --json
```

`activity` takes a content activity number and answers, for each profile and
platform the activity is addressed to:

- **Delivery** (measured): whether it went out and when, the link to the live
  item, the computer and Google Chrome profile that ran it, and for a failed attempt
  the error and the fix to try next. An activity that is due but has not run
  yet reads as pending. One whose sending click was made but never read back
  reads as unconfirmed, with no link: check the platform before assuming it
  landed or that it did not.
- **Reception** (measured): the activity's own impressions, clicks, likes,
  comments, reposts and rates with the date they were read, compared with the
  median of the page's other activities, and every daily reading of them
  stored so far (`readings` in `--json`, oldest first), so you can see how the
  figures grew. LinkedIn page activities only today; anywhere else it says
  reception isn't collected, never zero. A delivered LinkedIn activity that no
  export reading matches yet says the same, with the reason that no figures
  match it.
- **Follower change** (derived): followers at the reading before the activity
  and the first reading a week after it. It is a correlation, not a cause.

In the app, the same result is on the activity itself. Under **Activity**,
the **Sent** filter shows each LinkedIn page post's latest impressions on its
row (a repost's row stays blank: those figures belong to the post it
reposted, and its Preview reads "Repost of `<name>`'s post", or just "Repost"
when the post's author is unknown). Open a sent post and its **Result** row leads with that figure;
click it to open the result in place, and **Back** to return to the post:

- Who posted it and when, then a chart of its impressions by the day they
  were read, with one plain sentence about how they grew. The **?** beside the
  chart's title says when and where the figures were read.
- **Figures** opens a panel where you can draw the chart as **Line** or
  **Area** and pick up to 3 of the figures that were reported (impressions,
  likes, comments, reposts, clicks). With two or three, each is drawn as a
  share of its own total, so the chart compares when each arrived, and the
  legend carries the totals. Your choice lasts while the result is open; it
  opens on impressions again next time.
- An engagement order (a repost) shows the figures of the post it reposted;
  the dialog's title names whose post it was, so the **Result** row reads just
  the figure. An activity whose figures are not collected (a reply, or any
  platform but LinkedIn pages for now) says so in one line, with the reason
  behind its **?**. A LinkedIn post with no reading yet says the figures
  arrive once analytics runs.
- The follower change shows once it exists, a week after it went out.
- **Export**, beside **Figures**, saves the chart as you see it. See
  [Export a chart](#export-a-chart).

Under **Activity › History**, picking one of the activity's runs shows its
result in place above its log, read when you pick it.

A computer that is not connected to a store yet says so in one sentence and
exits 3.

## Read several activities' results at once

```bash
blowhorn analytics activities 164 165 166
blowhorn analytics activities 164 165 166 --json
```

`activities` prints the same result `activity` does for each number, in the
order given, from one set of reads of your account rather than one per
activity. A number your queue no longer has is listed as not found instead of
failing the rest. This is what the app's New order **Debrief** shows in
Performance for the posts an order just wrote.

## Export a chart

Every chart in the app can be saved as a picture or as its data: an
activity's result trend, and on **Performance** the period trend, the
engagement chart, activity per profile and the follower health table.

1. Click **Export** at the right of the chart's title.
2. Choose **Download PNG** or **Download CSV**, then where to save it.

The PNG is the chart as it is shown: the figures you picked, Line or Area,
its axes and legend, in your light or dark theme, at twice the screen's pixel
density. **Export**, **Figures** and the help **?** are left out. Each
account or page photo the chart shows is in the picture too. If the app
can't copy a photo into the picture (its site doesn't allow it), that disc
shows its initials, as it does on screen when a photo doesn't load. A disc
with no initials to show stops the export: you see "Couldn't export the
chart." with the reason behind its **?**.

The CSV is the data behind the chart, one row per reading, oldest first, in
UTF-8 with commas. Its first column is the period: `date` (yyyy-mm-dd) for a
daily chart, `month` (yyyy-mm) for the monthly bars, then `platform` or
`profile` for the activity charts. Then one column per figure with its raw
total. A trend with two or three figures adds one `{figure}_share_pct` column
each, the share of that figure's own total, as the chart draws it (a day above
the latest reading is over 100).

A day with no reading is an empty cell, never 0. The health table exports
every row's monthly followers in one file, one row per profile or page and
month. The Performance trend exports one row per bucket: `date`, the metric
(`impressions`, `engagement` or `followers`) and `previous`. A rate is the raw
fraction. The engagement dialog exports `date` and one column per series on
screen.

Files are named `blowhorn-{activity}-{figures or chart}-{date}`, where the
date is the day you export, and the activity part keeps its first 5 words, at most 40 characters:

```text
blowhorn-spring-workshop-post-impressions-likes-reposts-2026-12-08.csv
blowhorn-performance-followers-2026-12-08.png
```

## Import content exports

```bash
blowhorn analytics import-exports
blowhorn analytics import-exports data/analytics/layer5_content_20260719_033126.xls --dry-run --json
```

Each LinkedIn collection saves a page content export and imports its "All
posts" sheet into the store by itself. `import-exports` does the same for
exports already on disk: every `*_content_*.xls` under `data/analytics/` when
you name no paths. Each post is matched to the content activity whose promotion link
names it; a post with no matching activity is kept and marked unmatched. The output
verifies every file: activities read, matched, unmatched, skipped with the reason,
and stored. Importing the same export twice stores it once; `--dry-run` reads
and matches without storing.

A collection also stores the exports' daily series: the followers exports'
daily new followers and their location, job function, seniority, industry
and company-size breakdowns, and the content exports' daily impressions,
clicks, reactions, comments, reposts and engagement rate. The backfill for
exports already on disk is an operator step (`make store-ingest-linkedin-exports`);
it reads the same files and is safe to re-run. If your Blowhorn account
cannot take the readings during a collection, the collection says so in one
line with the reason; some readings may have landed, and the backfill run
later stores the rest without doubling any.

Three rules govern those daily figures.

- A day's organic and total new followers, and its organic and total reactions,
  comments, reposts and engagement rate, can be negative. LinkedIn subtracts an
  unfollow, a withdrawn reaction, a deleted comment or an undone repost on the
  day it happens, and Blowhorn stores each figure as LinkedIn reports it, never
  rounded up to zero or dropped. Every other figure (impressions, unique
  impressions, clicks, the sponsored and auto-invited figures, and the follower
  breakdowns) only ever counts up, so a negative one is refused.
- A blank cell in a later export leaves the stored figure
  alone -- an export that did not report a figure did not report a zero,
  and did not report that the figure became unknown -- while a blank on a
  day no export has reported reads back as no figure.
- Two rows for one day in one batch combine their figures rather than the last
  row winning outright.

## Read the HTML report

```bash
blowhorn report
blowhorn report --no-open
```

`report` builds `analytics_report.html` in your account's analytics folder
(`data/accounts/<user id>/analytics/`, or `data/machine/analytics/` when you
are signed out) and opens it; `--no-open` writes the file and leaves it
closed. Its figures are the
months the store holds, for every platform that has figures, one point a month.
A month with a closed revision shows that revision, and a month built from part of
its days says "19 of 31 days" in the table under the charts. When the store has no
months, the report says so in one line and still writes the rest. Collect first
when you want fresh numbers, or rebuild the months:

```bash
blowhorn analytics rollup --dry-run
blowhorn analytics rollup --subject Acme --since 2026-01-01
```

`analytics rollup` recomputes a subject's weeks, months, quarters and years from
its stored days and writes the ones that changed. A period the store has closed gets
a new revision beside it. `--dry-run` says what it would write and writes nothing.

## Related

- [Review what ran](/docs/how-to/measure/review-runs/) - per-computer operations from the same ledger
- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - collect on a schedule
- [Change your defaults](/docs/how-to/settings/defaults/) - pace, excluded profiles, logs
- [What the analytics numbers mean](/docs/explanation/analytics/) - measured versus trended
