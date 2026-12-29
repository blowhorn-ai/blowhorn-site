# Blowhorn for Codex

> Codex follows AGENTS.md and asks before it acts outside its lane. Point it at Blowhorn and keep your finger on approve.

## How it works

1. Install Blowhorn for Mac and the Blowhorn browser extension.
2. Rules in AGENTS.md, approvals in Codex: Codex reads AGENTS.md from your repo. Blowhorn needs the network and your browser, so sandboxed Codex asks before running it. That&#39;s a feature: approve reads, think twice before publishing.
3. Say what you want. Codex turns it into blowhorn commands, and you approve what publishes.

`AGENTS.md`

```markdown
## Social posting

Tool: blowhorn (on PATH). JSON output: add --json.
1. Read: blowhorn schedule list --json, blowhorn content list --pending --json
2. Propose changes as a payload and show me
3. Write with --expected-fingerprint so you never overwrite a newer edit
4. Stop switch: blowhorn schedule pause --all --reason &#34;&lt;why&gt;&#34;
```

## Try saying

- "Read the last 30 days of operations grouped by host and tell me which computer is doing the work."
- "Schedule a daily report row at 08:00 for all profiles. Show the payload before you run it."
- "Validate every schedule row and fix the ones that fail, one upsert per row."

## Commands

```bash
blowhorn analytics operations --group-by host --since 30d --json
blowhorn schedule upsert --payload &#39;{&#34;Command&#34;:&#34;report&#34;,&#34;Profile&#34;:&#34;all&#34;,&#34;Run At&#34;:&#34;2026-10-13 08:00:00&#34;,&#34;Recurrence&#34;:&#34;daily&#34;}&#39; --json
blowhorn schedule validate --json
```

## Where it pays off

- **Unattended checks**: codex exec runs a task without the interactive UI, which suits a morning &#34;what is due, what failed&#34; pass.
- **Safe edits**: Every schedule and content write takes --expected-fingerprint, so a Codex edit is rejected if you changed the row first.
- **Fleet health**: analytics operations --group-by host shows which computer ran what, so Codex can spot the one that went quiet.

## What Codex can do on each platform

### LinkedIn

Browser, through the extension. [LinkedIn docs](https://blowhorn.ai/docs/reference/platforms/linkedin/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-post)**: Publishes your message to your LinkedIn feed, to a group, or to a Page you manage, with an image or link preview when you add one.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-comment)**: Comments on the LinkedIn post you point it at. Anything that isn&#39;t a LinkedIn post address stays a normal post.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-amplify)**: Reposts a post from each of your profiles. A post you already reposted is never reposted twice.
- **[Accept invitations](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-accept)**: Accepts the invitations people sent you, one at a time. An invitation LinkedIn flags with its &#34;Take care when connecting&#34; warning is skipped, never accepted. Limits: At most 20 confirmed acceptances a run, unless you set --limit.
- **[Withdraw stale invitations](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-withdraw)**: Withdraws invitations you sent that have waited 21 days or more, to free room for new ones. Shows a preview until you add --apply. Limits: At most 20 confirmed withdrawals a run, unless you set --limit. LinkedIn blocks re-inviting a withdrawn person for up to three weeks.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-analytics)**: Reads your Page&#39;s analytics for a date range and saves them, so you can watch the trend. Limits: Read-only.
- **[Send connection requests](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-connect)**: Sends a personal connection request to each person on a roster you keep, newest applicant first, and records each one so nobody is asked twice. Limits: At most --limit people are examined a run. A request that nothing confirms is held and never sent again by any run.
- **[Invite connections to follow a Page](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-invite)**: Invites your connections to follow a LinkedIn Page you manage, from the Page&#39;s invitation dialog or a Connections.csv export. Shows a preview with --dry-run. Limits: Never attempts more invitations than the Page&#39;s monthly invite credits allow.

### X

Browser, through the extension. [X docs](https://blowhorn.ai/docs/reference/platforms/x/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/x/#action-post)**: Publishes your message, with an image if you add one. A message longer than 280 as X counts it goes out as a thread. Limits: X publishes 50 original posts a day for an account without a checkmark, and no setting in Blowhorn goes past it.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/x/#action-comment)**: Replies in a conversation when your post is addressed to it. Limits: X publishes 200 replies a day for an account without a checkmark, and no setting in Blowhorn goes past it.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/x/#action-amplify)**: Retweets or quotes a post from each of your profiles.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/x/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target&#39;s followers, never the target itself, skipping anyone you already follow. Limits: At most 400 follows per profile a day, and 15 in any 15 minutes, counted from that profile&#39;s follow log on this computer.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/x/#action-analytics)**: Records your follower and following counts on each run, so you can watch the trend. Limits: Read-only.

### Reddit

Browser, through the extension. [Reddit docs](https://blowhorn.ai/docs/reference/platforms/reddit/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/reddit/#action-post)**: Publishes your post to the subreddit you name, as r/&lt;name&gt;. Limits: A post with no subreddit is skipped, never guessed.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/reddit/#action-comment)**: Comments on the Reddit post or comment you point it at.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/reddit/#action-amplify)**: Upvotes a post from each of your profiles.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/reddit/#action-find)**: Searches Reddit for the words you give it, in your own signed-in browser. Limits: Read-only. Needs the Read Reddit permission and reading turned on.
- **[Read the subreddits a profile belongs to](https://blowhorn.ai/docs/reference/platforms/reddit/#action-communities)**: Lists the subreddits each profile&#39;s Reddit account has joined. Limits: Read-only. The list is kept on this computer.

### Hacker News

Browser, through the extension. [Hacker News docs](https://blowhorn.ai/docs/reference/platforms/hacker-news/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/hacker-news/#action-post)**: Submits a link or a text post. Titles hold up to 80 characters; a longer title is refused, never cut short, because a submission can&#39;t be edited once it&#39;s up. Limits: At most 2 link submissions per profile per UTC day; only link submissions are recorded, so only they count toward the cap. Preview first with --dry-run, because every submission is permanent. Blowhorn never votes.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/hacker-news/#action-comment)**: Comments on the Hacker News item your post is addressed to, under your name.

### Slack

API, never the browser. [Slack docs](https://blowhorn.ai/docs/reference/platforms/slack/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/slack/#action-post)**: Sends a message as you to a channel or to a person, as #channel, @user, a channel ID, or a channel link, or replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can&#39;t read is refused, never sent somewhere else.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/slack/#action-comment)**: Replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can&#39;t read is refused, never sent somewhere else.
- **[React to a message](https://blowhorn.ai/docs/reference/platforms/slack/#action-react)**: Adds an emoji reaction to a message. A reaction already there is left as-is. Take it back with --remove.

### Bluesky

API, never the browser. [Bluesky docs](https://blowhorn.ai/docs/reference/platforms/bluesky/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-post)**: Publishes your message. A message longer than 300 characters goes out as a thread.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-comment)**: Replies to the Bluesky post you point it at.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-amplify)**: Reposts a post from each of your profiles.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target&#39;s followers, never the target itself.
- **[Unfollow accounts](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-unfollow)**: Unfollows one account.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-find)**: Searches Bluesky posts for the words you give it.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-analytics)**: Records your follower and following counts on each run, so you can watch the trend. Limits: Read-only.

### GitHub

API, never the browser. [GitHub docs](https://blowhorn.ai/docs/reference/platforms/github/)

- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/github/#action-amplify)**: Adds the five upbeat reactions (&#43;1, laugh, hooray, heart, rocket) to an issue or pull request from each of your profiles. Running it again adds none of them twice. Limits: GitHub doesn&#39;t publish posts; it needs an issue or pull request link.
- **[Star a repository](https://blowhorn.ai/docs/reference/platforms/github/#action-star)**: Stars each named repository from every selected profile, over the REST API. A repository already starred is counted apart, never starred twice. Limits: GitHub only. Repositories are named on the command line; star cannot be scheduled.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/github/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target&#39;s followers, never the target itself.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/github/#action-find)**: Searches issues and pull requests by query, with repository, type, and state filters. Limits: Read-only. Issues and pull requests only, not repositories or code.
- **[List a repository&#39;s audience](https://blowhorn.ai/docs/reference/platforms/github/#action-source)**: Lists one audience of one or more repositories, stargazers unless you name another, and stores one row per login. Limits: GitHub shows the stargazers and watchers lists only to a repository&#39;s admins and collaborators.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/github/#action-analytics)**: Reads your account&#39;s follower and following counts through the GitHub API with the profile&#39;s own token, one reading a day, and records them in your Blowhorn account. Limits: Read-only. Stars, traffic and downloads are not read yet. A profile with no token is skipped under all.
- **[Sweep stale issue assignees](https://blowhorn.ai/docs/reference/platforms/github/#action-squatters)**: Finds issues whose assignee has gone quiet, posts a polite fixed-template nudge, and after a grace period with no reply releases the assignment so someone else can pick the issue up. Limits: Never reassigns to another person and never closes an issue.

### YouTube

Data API, with your own consent. [YouTube docs](https://blowhorn.ai/docs/reference/platforms/youtube/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/youtube/#action-post)**: Uploads a video through YouTube&#39;s Data API, with its title, description and visibility (private unless you choose unlisted or public), or as a Short. A Posts-tab post is refused, never sent. Limits: At most 3 uploads per profile a day. A Short longer than 3 minutes or wider than it is tall is refused before anything is sent. A profile without the Data API consent is refused.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/youtube/#action-comment)**: Comments on the YouTube video you point it at, or replies to the YouTube comment you point it at, by the comment&#39;s own link, through YouTube&#39;s Data API. Limits: At most 10 comments and 10 replies a day per profile. A comment or reply with an @name in it is refused, and so is a reply to a reply. A scheduled run never comments or replies; it waits for a run you start.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/youtube/#action-amplify)**: Likes a video from each of your profiles, through YouTube&#39;s Data API. Limits: At most 20 likes a day per profile. A scheduled run never likes; it waits for a run you start.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/youtube/#action-analytics)**: Reads your channel&#39;s and videos&#39; figures through the YouTube Analytics and Data APIs, with the profile&#39;s own OAuth consent. Limits: Read-only. A profile without the consent is skipped. YouTube figures are kept for up to two years while the consent holds, and the consent is checked every 30 days.

## Frequently Asked Questions {#questions}

**Why does Codex ask before running blowhorn?** Blowhorn reaches the network and your browser. Approving it per command is the sensible default.

**Will two computers post the same row?** Rows are claimed with a lease, coordinated so the same post isn&#39;t sent from two computers.

**Does my agent see my social passwords?** No. Blowhorn posts through your own signed-in browser; the agent only runs commands and reads their output. Review what you allow it to run, as with any tool that acts on your accounts.

