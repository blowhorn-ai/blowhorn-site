# Blowhorn for Claude Code

> Claude Code already lives in your terminal. Give it the Blowhorn CLI and a skill, and it runs your launch while you review the diff.

## How it works

1. Install Blowhorn for Mac and the Blowhorn browser extension.
2. Teach it once with a skill: Claude Code loads project skills from .claude/skills/. Add one that lists the blowhorn commands, says reads take --json and writes pass the row fingerprint back. Allow read-only commands in .claude/settings.json and leave publishing on ask.
3. Say what you want. Claude Code turns it into blowhorn commands, and you approve what publishes.

`.claude/skills/blowhorn/SKILL.md`

```markdown
---
name: blowhorn
description: Schedule, queue and amplify social posts with the blowhorn CLI
---

Read before you write:
- blowhorn schedule list --json
- blowhorn content list --pending --json
- blowhorn schedule status --json

Write with the fingerprint you just read:
- blowhorn content save --payload '<json>' --activity N --expected-fingerprint <fp> --json

Preview anything that publishes with --dry-run first.
If anything looks wrong: blowhorn schedule pause --all --reason "<why>"
```

`.claude/settings.json`

```json
{
  "permissions": {
    "allow": [
      "Bash(blowhorn schedule list:*)",
      "Bash(blowhorn schedule status:*)",
      "Bash(blowhorn content list:*)",
      "Bash(blowhorn analytics:*)"
    ]
  }
}
```

## Try saying

- "Read my pending content queue and tell me which rows are owed to which profiles before Tuesday."
- "Add a LinkedIn row for your personal profile: announce the v2.4 release, approved, promote on 2026-11-10 09:00:00. Show me the payload first."
- "Our post just went live at this URL. Dry-run an amplify from every profile on this computer, then wait for my go."
- "Something is off with LinkedIn. Pause the whole fleet and tell me the reason you recorded."

## Commands

```bash
blowhorn content list --pending --json
blowhorn content save --payload '{"Platform":"linkedin","Profile":"personal","Message Text":"v2.4 is out","Approved?":"yes","Promote On":"2026-11-10 09:00:00"}' --json
blowhorn post --platform linkedin --profile all --amplify "<post-url>" --dry-run
blowhorn schedule pause --all --reason "LinkedIn challenge"
```

## Where it pays off

- **Release day from the PR**: Have Claude Code turn the changelog it just wrote into one queue row per platform, ready for approval.
- **Headless runs**: claude -p runs a prompt from a script, so a morning check of what's due lands in your terminal.
- **The weekly read-out**: Let it pull blowhorn analytics history --json and write Friday's summary for you.

## What Claude Code can do on each platform

### LinkedIn

Browser, through the extension. [LinkedIn docs](https://blowhorn.ai/docs/reference/platforms/linkedin/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-post)**: Publishes your message to your LinkedIn feed, to a group, or to a Page you manage, with an image or link preview when you add one.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-comment)**: Comments on the LinkedIn post you point it at. Anything that isn't a LinkedIn post address stays a normal post.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-amplify)**: Reposts a post from each of your profiles. A post you already reposted is never reposted twice.
- **[Accept invitations](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-accept)**: Accepts the invitations people sent you, one at a time. An invitation LinkedIn flags with its "Take care when connecting" warning is skipped, never accepted. Limits: At most 20 confirmed acceptances a run, unless you set --limit.
- **[Withdraw stale invitations](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-withdraw)**: Withdraws invitations you sent that have waited 21 days or more, to free room for new ones. Shows a preview until you add --apply. Limits: At most 20 confirmed withdrawals a run, unless you set --limit. LinkedIn blocks re-inviting a withdrawn person for up to three weeks.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-analytics)**: Reads your Page's analytics for a date range and saves them, so you can watch the trend. Limits: Read-only.
- **[Send connection requests](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-connect)**: Sends a personal connection request to each person on a roster you keep, newest applicant first, and records each one so nobody is asked twice. Limits: At most --limit people are examined a run. A request that nothing confirms is held and never sent again by any run.
- **[Invite connections to follow a Page](https://blowhorn.ai/docs/reference/platforms/linkedin/#action-invite)**: Invites your connections to follow a LinkedIn Page you manage, from the Page's invitation dialog or a Connections.csv export. Shows a preview with --dry-run. Limits: Never attempts more invitations than the Page's monthly invite credits allow.

### X

Browser, through the extension. [X docs](https://blowhorn.ai/docs/reference/platforms/x/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/x/#action-post)**: Publishes your message, with an image if you add one. A message longer than 280 as X counts it goes out as a thread. Limits: X publishes 50 original posts a day for an account without a checkmark, and no setting in Blowhorn goes past it.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/x/#action-comment)**: Replies in a conversation when your post is addressed to it. Limits: X publishes 200 replies a day for an account without a checkmark, and no setting in Blowhorn goes past it.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/x/#action-amplify)**: Retweets or quotes a post from each of your profiles.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/x/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself, skipping anyone you already follow. Limits: At most 400 follows per profile a day, and 15 in any 15 minutes, counted from that profile's follow log on this computer.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/x/#action-analytics)**: Records your follower and following counts on each run, so you can watch the trend. Limits: Read-only.

### Reddit

Browser, through the extension. [Reddit docs](https://blowhorn.ai/docs/reference/platforms/reddit/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/reddit/#action-post)**: Publishes your post to the subreddit you name, as r/<name>. Limits: A post with no subreddit is skipped, never guessed.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/reddit/#action-comment)**: Comments on the Reddit post or comment you point it at.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/reddit/#action-amplify)**: Upvotes a post from each of your profiles.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/reddit/#action-find)**: Searches Reddit for the words you give it, in your own signed-in browser. Limits: Read-only. Needs the Read Reddit permission and reading turned on.
- **[Read the subreddits a profile belongs to](https://blowhorn.ai/docs/reference/platforms/reddit/#action-communities)**: Lists the subreddits each profile's Reddit account has joined. Limits: Read-only. The list is kept on this computer.

### Hacker News

Browser, through the extension. [Hacker News docs](https://blowhorn.ai/docs/reference/platforms/hacker-news/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/hacker-news/#action-post)**: Submits a link or a text post. Titles hold up to 80 characters; a longer title is refused, never cut short, because a submission can't be edited once it's up. Limits: At most 2 link submissions per profile per UTC day; only link submissions are recorded, so only they count toward the cap. Preview first with --dry-run, because every submission is permanent. Blowhorn never votes.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/hacker-news/#action-comment)**: Comments on the Hacker News item your post is addressed to, under your name.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/hacker-news/#action-analytics)**: Reads the points and comments of your stories, the replies to your comments and your account's karma from Hacker News's public read API, once a day, with no sign-in and no page visit. Karma gained per day is the difference between two daily readings and is marked derived. Limits: Read-only. Hacker News gives only the current karma, so the history starts the day the first reading is made. Karma is never shown as followers and is in no cross-platform total.

### Slack

API, never the browser. [Slack docs](https://blowhorn.ai/docs/reference/platforms/slack/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/slack/#action-post)**: Sends a message as you to a channel or to a person, as #channel, @user, a channel ID, or a channel link, or replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can't read is refused, never sent somewhere else.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/slack/#action-comment)**: Replies in a thread when you give it the link to the message. Shows a preview until you confirm. Limits: One profile sends per run. A target Blowhorn can't read is refused, never sent somewhere else.
- **[React to a message](https://blowhorn.ai/docs/reference/platforms/slack/#action-react)**: Adds an emoji reaction to a message. A reaction already there is left as-is. Take it back with --remove.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/slack/#action-analytics)**: Reads the reactions and replies of the messages Blowhorn sent, once a day, and the member count of each channel it posts to as a daily level of that channel, with the Slack app's own token. Limits: Read-only; needs no paid Slack plan. Slack gives only the current member count, so each day's reading is the history. Members are never followers. A channel the token cannot read is skipped on its own and the run names the permission Slack says is missing.

### Bluesky

API, never the browser. [Bluesky docs](https://blowhorn.ai/docs/reference/platforms/bluesky/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-post)**: Publishes your message. A message longer than 300 characters goes out as a thread.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-comment)**: Replies to the Bluesky post you point it at.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-amplify)**: Reposts a post from each of your profiles.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself.
- **[Unfollow accounts](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-unfollow)**: Unfollows one account.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-find)**: Searches Bluesky posts for the words you give it.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/bluesky/#action-analytics)**: Records your follower and following counts on each run, so you can watch the trend. Limits: Read-only.

### GitHub

API, never the browser. [GitHub docs](https://blowhorn.ai/docs/reference/platforms/github/)

- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/github/#action-amplify)**: Adds the five upbeat reactions (+1, laugh, hooray, heart, rocket) to an issue or pull request from each of your profiles. Running it again adds none of them twice. Limits: GitHub doesn't publish posts; it needs an issue or pull request link.
- **[Star a repository](https://blowhorn.ai/docs/reference/platforms/github/#action-star)**: Stars each named repository from every selected profile, over the REST API. A repository already starred is counted apart, never starred twice. Limits: GitHub only. Repositories are named on the command line; star cannot be scheduled.
- **[Follow accounts](https://blowhorn.ai/docs/reference/platforms/github/#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself.
- **[Find posts (find and watch)](https://blowhorn.ai/docs/reference/platforms/github/#action-find)**: Searches issues and pull requests by query, with repository, type, and state filters. Limits: Read-only. Issues and pull requests only, not repositories or code.
- **[List a repository's audience](https://blowhorn.ai/docs/reference/platforms/github/#action-source)**: Lists one audience of one or more repositories, stargazers unless you name another, and stores one row per login. Limits: GitHub shows the stargazers and watchers lists only to a repository's admins and collaborators.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/github/#action-analytics)**: Reads your account's follower and following counts through the GitHub API with the profile's own token, one reading a day, and records them in your Blowhorn account. For each repository you name as owner/repo, it also reads visits, unique visitors, clones and unique cloners per day, the repository's star count and the stars it gained each day (back two years on the first run), and the downloads of its releases, in total and for each release. It also reads its forks, watchers, open issues and pull requests, the issues and pull requests opened, closed and merged each day, the forks gained each day (back two years on the first run), the commits each day (back 52 weeks on the first run), its contributors and its community health. Limits: Read-only. Repository traffic needs a token with write access to the repository, and GitHub keeps only the last 14 days: a gap longer than that shows as missing days, never zero. Stars and release downloads need no more than the token's own access to the repository (Metadata and Contents read), never list stargazers, and stars are never shown as followers. GitHub gives downloads as a running total, so downloads per day are the difference between two readings, marked derived. GitHub computes commit and contributor statistics on demand and answers 202 until they are ready: that part shows as waiting and is read on the next run, never waited for. A profile with no token is skipped under all.
- **[Sweep stale issue assignees](https://blowhorn.ai/docs/reference/platforms/github/#action-squatters)**: Finds issues whose assignee has gone quiet, posts a polite fixed-template nudge, and after a grace period with no reply releases the assignment so someone else can pick the issue up. Limits: Never reassigns to another person and never closes an issue.

### YouTube

Data API, with your own consent. [YouTube docs](https://blowhorn.ai/docs/reference/platforms/youtube/)

- **[Publish a post](https://blowhorn.ai/docs/reference/platforms/youtube/#action-post)**: Uploads a video through YouTube's Data API, with its title, description and visibility (private unless you choose unlisted or public), or as a Short. A Posts-tab post is refused, never sent. Limits: At most 3 uploads per profile a day. A Short longer than 3 minutes or wider than it is tall is refused before anything is sent. A profile without the Data API consent is refused.
- **[Comment or reply](https://blowhorn.ai/docs/reference/platforms/youtube/#action-comment)**: Comments on the YouTube video you point it at, or replies to the YouTube comment you point it at, by the comment's own link, through YouTube's Data API. Limits: At most 10 comments and 10 replies a day per profile. A comment or reply with an @name in it is refused, and so is a reply to a reply. A scheduled run never comments or replies; it waits for a run you start.
- **[Amplify a post (repost, quote, like, upvote or react)](https://blowhorn.ai/docs/reference/platforms/youtube/#action-amplify)**: Likes a video from each of your profiles, through YouTube's Data API. Limits: At most 20 likes a day per profile. A scheduled run never likes; it waits for a run you start.
- **[Subscribe to a channel](https://blowhorn.ai/docs/reference/platforms/youtube/#action-subscribe)**: Subscribes your channel to the YouTube channel you name, by its address, ID or handle, through YouTube's Data API with the profile's consent. A subscribe that is already in place sends nothing. Limits: At most 20 subscribes a day per profile under Weapons free (YouTube itself allows 75), and fewer if your Daily Caps outreach slider is lower. Held under the default posture; it runs under Weapons free or once with --ignore-risk. Never your own channel, and a repeat in one run is refused. Subscribes are spaced 30 to 90 seconds apart.
- **[Collect performance statistics](https://blowhorn.ai/docs/reference/platforms/youtube/#action-analytics)**: Reads your channel's and videos' figures through the YouTube Analytics and Data APIs, with the profile's own OAuth consent. Limits: Read-only. A profile without the consent is skipped. YouTube figures are kept for up to two years while the consent holds, and the consent is checked every 30 days.

## Frequently Asked Questions {#questions}

**Does Blowhorn ship an MCP server for Claude Code?** Yes. Add the Blowhorn MCP server to Claude Code and it can find and use every Blowhorn action, with your limits and approval rules attached. Prefer the shell? The CLI speaks --json, so a skill and an allowlist work too.

**Can it publish without asking me?** Only if you allow it. Keep blowhorn post and schedule trigger-now off the allowlist and Claude Code asks every time.

**Does my agent see my social passwords?** No. Blowhorn posts through your own signed-in browser; the agent only runs commands and reads their output. Review what you allow it to run, as with any tool that acts on your accounts.

