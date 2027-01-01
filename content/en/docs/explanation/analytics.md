---
title: "What the analytics numbers mean"
description: "Measured versus trended counts, what each tile counts, and how fresh the numbers are."
weight: 289
---

Analytics counts what the platforms showed, not what Blowhorn hoped.
Every number is either measured, read off the platform during
collection, or trended, appended to the profile's history so growth
reads across runs. Nothing is estimated and no reach is promised.

LinkedIn tiles count the page: total followers, new followers over 30 days,
impressions, and reactions, each read from the page's own analytics export
during collection. LinkedIn collects for one profile at a time; a run asked for
all profiles says so and collects none for LinkedIn.

X, Bluesky and GitHub each add one follower and following reading per run
instead of tiles: two counts and a date, kept in your Blowhorn account so growth
reads across runs. X's reading also grows the CSV history beside the exports.

Bluesky's reading comes through Bluesky's API with the profile's app password,
with no browser, and a profile that cannot sign in gets no reading rather than a
zero one. It also reads the likes, replies, reposts, quotes and bookmarks of the
posts Blowhorn sent from that account, 25 posts to a request, and views where
Bluesky reports them. Reposts are skipped, and a figure Bluesky does not report
stays empty, never zero. Bluesky gives running totals, so the daily table shows
a day as the difference between two readings of a post and marks it derived; a
post's first reading shows no figure for that day.

Slack has no follower count, so its account figures are not offered and a
channel's member count is never shown as followers. Blowhorn reads the reactions
and the thread's reply count of each message it sent, once a message a day. It
uses the workspace's app token only (a bot or user token a Slack app was issued,
never a captured browser session), and names the missing permission
(`reactions:read` or `channels:history`) when the token lacks one. Its daily
table works the same difference rule as Bluesky's.

GitHub's reading comes through GitHub's REST API with the profile's own token,
in one request, with no browser; the history starts at the first reading, so
nothing before it is guessed, and a difference between two readings is the net
change, never new followers. Stars, traffic and downloads are not read.

Hacker News is read through its official public API, with no sign-in and no
browser: the points and comments of the stories Blowhorn submitted from a
profile, and the replies to the comments it wrote, one reading per item per day.
An item is recorded only when the API names the profile's own Hacker News
account as its author, so a story Hacker News already held, or someone else's
thread, is never counted as yours. Each run also reads the account's karma as a
level.

Hacker News has no followers and Blowhorn never shows karma as followers or adds
it into a cross-platform total. It gives only the current value, so the daily
readings are the history, and the daily table works a day's points, comments and
karma gained out as the difference between two readings and marks it derived.

`blowhorn analytics` collects into `data/analytics/` in the engine's folder
(`~/Library/Application Support/Blowhorn/home` for the app, or a contributor's
checkout) and records the readings beside the exports, so a later
collection reads as change, not as a fresh claim. The exports also land
in the store on import - the daily series as well as the summary
readings - and `blowhorn report` builds `analytics_report.html` from
the stored months. When the store has none, the report says so and still
writes the rest. Stale figures give a stale report. The analytics
screen states each number's freshness in its header for the same
reason: a count without a date is decoration. Performance shows the period
you pick, and a figure that was not taken says "not collected yet".

Whoever writes the days also computes the periods they fall in. In the same pass
that stores a subject's days, Blowhorn rewrites that subject's open weeks,
months, quarters and years, each stored with how many of its days it was built
from out of how many it should have had. A month with 19 of 31 days says so, in
the report and in the store, and its sums cover only those days.

A platform restates past days, so a period closes about five weeks after it
ends. After that a changed day never rewrites it: Blowhorn stores a new revision
beside it, and the report cites the closed one. A figure a platform gives for a
window, such as YouTube's 30-day totals or LinkedIn's window highlights, is
stored as reported, with its own window, and never summed into a month.
`blowhorn analytics rollup` rebuilds the periods on demand.

On a Team plan the account adds those stored periods across every seat of the
workspace, and Blowhorn reads the totals once for a range: `analytics workspace`
and Performance's Workspace scope. The sum covers only what was collected, so
each row carries its days covered out of days expected. A figure that is not the
sum of its parts, such as the distinct people reached, is named and never added,
and a figure no profile reported is absent, not zero.

A page's daily figures are measured the same way. Each row of the page's
content export is one day: that day's impressions, clicks, reactions, comments
and reposts, and the new-follower export adds the day's new followers. These
are a day's own figures, so a period's total is the sum of its days, and
Performance draws its impressions trend, its engagement and clicks figures and
its "where it lands" card from them.

They already count every post on the page, so a page with daily figures does
not also take its posts' own readings; an account with none still takes those.
Unique impressions are different: they count distinct people on one day, the
same person can be counted again the next day, and adding days would overstate
the audience. Nothing sums them: Performance shows them as **Reach**, the
average of the days that were read, and with several accounts in view the
average for one account.

Reactions, comments, reposts and new followers are net of what was withdrawn
that day, so a day can be below zero. A day no export covers has no row, and a
cell the export left blank has no figure: neither is ever shown as zero. The
engagement and click rates use only the days that have both sides, and a rate
that nets out below zero reads 0%.

A post's own figures are measured differently again. Each export is a
reading of every post's running totals, so a post's figures for a period are
its latest reading, never the sum of its readings, and a past period shows a
post as it stood then. Performance ranks the top post and the best time to
post on those latest readings.

It counts as a post everything the page published in the period, including a
post the export lists that was never queued in Blowhorn: that post has
figures but no send time, so it can be the top post but takes no part in the
best time. A post with no reading yet is still a post, and has no figures
rather than zero ones.

A dry run prints the tile shapes with no values, proving the shape of
the read without touching a platform. Bluesky and GitHub page-style tiles do not
exist: each gives the follower and following totals, and asking the
tiles for more would be inventing numbers the platform never showed.
Two totals give a net change, never how many followed and how many left.

An activity's result keeps the same line. Its delivery is measured: the
recorded promotion stamp and link, and the run that ended just after the
stamp, which names the computer and Chrome profile.

Its reception is measured too, read from the "All posts" sheet of the page's
content export and dated by that export. Each export adds a reading rather
than replacing the last, so an activity's figures are a daily series: the
latest is its current figures, and the series is what its trend chart in the
app draws. A day with no export has no reading, never a zero one, and no
figure is collected just to draw the chart.

A post the export lists but no content activity links to is kept and marked
unmatched rather than dropped. The comparison to the page median and the
follower change around the activity are derived, and labelled so: the
follower change is the readings before and a week after, which shows
correlation, not cause. Where nothing was collected, the result says so and
why, instead of showing a zero.

## Related

- [Collect and read your analytics](/docs/how-to/measure/analytics/) - collect now, read the report.
- [The Blowhorn app, screen by screen](/docs/reference/use-the-desktop-app/) - the Performance screen.
- [Platforms](/docs/reference/platforms/) - which platforms collect what.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - dry runs print shapes too.
