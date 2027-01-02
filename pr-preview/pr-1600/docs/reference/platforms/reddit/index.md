# Reddit


> What Blowhorn can do on Reddit, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on Reddit.

- **Reach:** Browser, through the extension.
- **Signs in with:** Chrome sign-in (`RDDT_CHROME_SESSION`, `RDDT_USERNAME`, `RDDT_PASSWORD`), kept in your Blowhorn account.

<!-- END generated opening -->

Posts to the subreddit the activity's "Destination" names as `r/<name>`; with
no subreddit the activity is skipped, never guessed. Comments when "Comment
on" holds a Reddit post or comment address. Amplifies with an upvote.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for Reddit.

| Limit | Value |
|---|---|
| Title | 300 |

<!-- END generated limits -->

## Supported actions


- **[Publish a post](#action-post)**: Publishes your post to the subreddit you name, as r/<name>. Limits: A post with no subreddit is skipped, never guessed.
- **[Comment or reply](#action-comment)**: Comments on the Reddit post or comment you point it at.
- **[Amplify a post (repost, quote, like, upvote or react)](#action-amplify)**: Upvotes a post from each of your profiles.
- **[Find posts (find and watch)](#action-find)**: Searches Reddit for the words you give it, in your own signed-in browser. Limits: Read-only. Needs the Read Reddit permission and reading turned on.
- **[Read the subreddits a profile belongs to](#action-communities)**: Lists the subreddits each profile's Reddit account has joined. Limits: Read-only. The list is kept on this computer.


## Reddit posts and comments

A title over 300 characters fails its activity before Chrome opens, with the
error code `blowhorn-engine-1057`. The title is the Title column, or the first
line of the message when that column is empty.

Posting needs the subreddit in "Destination" or, for an upvote, in
"Amplify". Commenting needs a Reddit address in "Comment on" plus a
"Message Text". Both `post` and `comment` act on comment activities; an activity
already marked done is never acted on twice.

## Reading Reddit

`blowhorn find --platform reddit` searches Reddit's own search page in the
Chrome profile mapped to your Blowhorn profile, signed in as you. Blowhorn does
not read Reddit through an API, a feed or a server of its own. A search is
read-only and never signs in for you. `blowhorn watch` reads Reddit the same
way to keep watching your keywords, and a scheduled watch reads it only when
that watch allows it.

Reading is off unless `defaults.reddit_reading` is on
([configuration](/docs/reference/configuration/)). One run loads at most 10 search pages and
one profile at most 50 Reddit pages a day on a computer, the two that check who
is signed in included, 4 to 12 seconds apart before the run's pace. Reading stops for the day when Reddit sends a read to its sign-in
page, asks for a human check, or answers 403 or 429. Removed and deleted posts
are never returned.

### Subreddits you have joined

`blowhorn communities --platform reddit --profile <name>` lists the subreddits your
Reddit account has joined, from a list kept on your computer, and opens no browser.
`--refresh` reads the list again from the Communities section of Reddit's home page in
the same Chrome profile and keeps it. It opens no page you would not open yourself: the
home page it has just checked your account on is read where it stands, so the list adds
no page to the same 50 pages a day. It needs `defaults.reddit_reading` on.

It is never run on a timer, so the list changes only when you ask. A list read as a
different Reddit account than the profile's is never shown, and a failed or held refresh
leaves the kept list as it was. A home page that names no joined subreddits keeps nothing
either, so an empty section never replaces a list you have.

The list says when it was read and as which Reddit account (`read_as` with `--json`: when
Reddit's page names the account by its user id alone, the username is the one your
profile records for that id). It also says that it may not name every joined subreddit:
whether that section names all of a long list is not yet confirmed (`complete` is `false`
with `--json`).

## Related

- [Find posts on Reddit](/docs/how-to/grow/find-on-reddit/) - turn reading on and search.
- [Watch keywords](/docs/how-to/grow/watch-keywords/) - keep searching and see only what is new.
- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Field Manual: Reddit](https://blowhorn.ai/field-manual/reddit/) - what the Reddit feed rewards and what it penalizes.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.
- [Developer distribution](https://blowhorn.ai/solutions/developer-distribution/) - Reddit beside the other developer channels, for a launch.

