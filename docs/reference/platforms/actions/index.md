# All actions

> Every action Blowhorn takes on each platform, in one table. Sort by action or platform, or filter.


Each action links to its usage on that platform's page. For the
at-a-glance grid, see the
[action matrix](/integrations/actions/).


| Action | Platform | What it does |
| --- | --- | --- |
| [Publish a post](/docs/reference/platforms/linkedin/#action-post) | LinkedIn | Publishes your message to your LinkedIn feed, to a group, or to a Page you manage, with an image or link preview when you add one. |
| [Publish a post](/docs/reference/platforms/x/#action-post) | X | Publishes your message, with an image if you add one. A message longer than 274 characters goes out as a thread. X publishes 50 original posts a day for an account without a checkmark, and no setting in Blowhorn goes past it. |
| [Publish a post](/docs/reference/platforms/reddit/#action-post) | Reddit | Publishes your post to the subreddit you name, as r/<name>. A post with no subreddit is skipped, never guessed. |
| [Publish a post](/docs/reference/platforms/hacker-news/#action-post) | Hacker News | Submits a link or a text post. Titles hold up to 80 characters; a longer title is refused, never cut short, because a submission can't be edited once it's up. At most 2 link submissions per profile per UTC day; only link submissions are recorded, so only they count toward the cap. Preview first with --dry-run, because every submission is permanent. Blowhorn never votes. |
| [Publish a post](/docs/reference/platforms/slack/#action-post) | Slack | Sends a message as you to a channel or to a person, as #channel, @user, a channel ID, or a channel link, or replies in a thread when you give it the link to the message. Shows a preview until you confirm. One profile sends per run. A target Blowhorn can't read is refused, never sent somewhere else. |
| [Publish a post](/docs/reference/platforms/bluesky/#action-post) | Bluesky | Publishes your message. A message longer than 300 characters goes out as a thread. |
| [Publish a post](/docs/reference/platforms/youtube/#action-post) | YouTube | Uploads a video through YouTube's Data API, with its title, description and visibility (private unless you choose unlisted or public), or as a Short. A Posts-tab post is refused, never sent. At most 3 uploads per profile a day. A Short longer than 3 minutes or wider than it is tall is refused before anything is sent. A profile without the Data API consent is refused. |
| [Comment or reply](/docs/reference/platforms/linkedin/#action-comment) | LinkedIn | Comments on the LinkedIn post you point it at. Anything that isn't a LinkedIn post address stays a normal post. |
| [Comment or reply](/docs/reference/platforms/x/#action-comment) | X | Replies in a conversation when your post is addressed to it. X publishes 200 replies a day for an account without a checkmark, and no setting in Blowhorn goes past it. |
| [Comment or reply](/docs/reference/platforms/reddit/#action-comment) | Reddit | Comments on the Reddit post or comment you point it at. |
| [Comment or reply](/docs/reference/platforms/hacker-news/#action-comment) | Hacker News | Comments on the Hacker News item your post is addressed to, under your name. |
| [Comment or reply](/docs/reference/platforms/bluesky/#action-comment) | Bluesky | Replies to the Bluesky post you point it at. |
| [Comment or reply](/docs/reference/platforms/youtube/#action-comment) | YouTube | Comments on the YouTube video you point it at, or replies to the YouTube comment you point it at, by the comment's own link, through YouTube's Data API. At most 10 comments and 10 replies a day per profile. A comment or reply with an @name in it is refused, and so is a reply to a reply. A scheduled run never comments or replies; it waits for a run you start. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/linkedin/#action-amplify) | LinkedIn | Reposts a post from each of your profiles. A post you already reposted is never reposted twice. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/x/#action-amplify) | X | Retweets or quotes a post from each of your profiles. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/reddit/#action-amplify) | Reddit | Upvotes a post from each of your profiles. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/bluesky/#action-amplify) | Bluesky | Reposts a post from each of your profiles. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/github/#action-amplify) | GitHub | Adds the five upbeat reactions (+1, laugh, hooray, heart, rocket) to an issue or pull request from each of your profiles. Running it again adds none of them twice. GitHub doesn't publish posts; it needs an issue or pull request link. |
| [Amplify a post (repost, quote, like, upvote or react)](/docs/reference/platforms/youtube/#action-amplify) | YouTube | Likes a video from each of your profiles, through YouTube's Data API. At most 20 likes a day per profile. A scheduled run never likes; it waits for a run you start. |
| [React to a message](/docs/reference/platforms/slack/#action-react) | Slack | Adds an emoji reaction to a message. A reaction already there is left as-is. Take it back with --remove. |
| [Star a repository](/docs/reference/platforms/github/#action-star) | GitHub | Stars each named repository from every selected profile, over the REST API. A repository already starred is counted apart, never starred twice. GitHub only. Repositories are named on the command line; star cannot be scheduled. |
| [Accept invitations](/docs/reference/platforms/linkedin/#action-accept) | LinkedIn | Accepts the invitations people sent you, one at a time. An invitation LinkedIn flags with its "Take care when connecting" warning is skipped, never accepted. At most 20 confirmed acceptances a run, unless you set --limit. |
| [Withdraw stale invitations](/docs/reference/platforms/linkedin/#action-withdraw) | LinkedIn | Withdraws invitations you sent that have waited 21 days or more, to free room for new ones. Shows a preview until you add --apply. At most 20 confirmed withdrawals a run, unless you set --limit. LinkedIn blocks re-inviting a withdrawn person for up to three weeks. |
| [Send connection requests](/docs/reference/platforms/linkedin/#action-connect) | LinkedIn | Sends a personal connection request to each person on a roster you keep, newest applicant first, and records each one so nobody is asked twice. At most --limit people are examined a run. A request that nothing confirms is held and never sent again by any run. |
| [Invite connections to follow a Page](/docs/reference/platforms/linkedin/#action-invite) | LinkedIn | Invites your connections to follow a LinkedIn Page you manage, from the Page's invitation dialog or a Connections.csv export. Shows a preview with --dry-run. Never attempts more invitations than the Page's monthly invite credits allow. |
| [Follow accounts](/docs/reference/platforms/x/#action-follow) | X | Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself, skipping anyone you already follow. At most 400 follows per profile a day, and 15 in any 15 minutes, counted from that profile's follow log on this computer. |
| [Follow accounts](/docs/reference/platforms/bluesky/#action-follow) | Bluesky | Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself. |
| [Follow accounts](/docs/reference/platforms/github/#action-follow) | GitHub | Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself. |
| [Unfollow accounts](/docs/reference/platforms/bluesky/#action-unfollow) | Bluesky | Unfollows one account. |
| [Sweep stale issue assignees](/docs/reference/platforms/github/#action-squatters) | GitHub | Finds issues whose assignee has gone quiet, posts a polite fixed-template nudge, and after a grace period with no reply releases the assignment so someone else can pick the issue up. Never reassigns to another person and never closes an issue. |
| [Collect performance statistics](/docs/reference/platforms/linkedin/#action-analytics) | LinkedIn | Reads your Page's analytics for a date range and saves them, so you can watch the trend. Read-only. |
| [Collect performance statistics](/docs/reference/platforms/x/#action-analytics) | X | Records your follower and following counts on each run, so you can watch the trend. Read-only. |
| [Collect performance statistics](/docs/reference/platforms/bluesky/#action-analytics) | Bluesky | Records your follower and following counts on each run, so you can watch the trend. Read-only. |
| [Collect performance statistics](/docs/reference/platforms/youtube/#action-analytics) | YouTube | Reads your channel's and videos' figures through the YouTube Analytics and Data APIs, with the profile's own OAuth consent. Read-only. A profile without the consent is skipped. YouTube figures are kept for 30 days. |
| [Find posts (find and watch)](/docs/reference/platforms/reddit/#action-find) | Reddit | Searches Reddit for the words you give it, in your own signed-in browser. Read-only. Needs the Read Reddit permission and reading turned on. |
| [Find posts (find and watch)](/docs/reference/platforms/bluesky/#action-find) | Bluesky | Searches Bluesky posts for the words you give it. |
| [Find posts (find and watch)](/docs/reference/platforms/github/#action-find) | GitHub | Searches issues and pull requests by query, with repository, type, and state filters. Read-only. Issues and pull requests only, not repositories or code. |
| [Read the subreddits a profile belongs to](/docs/reference/platforms/reddit/#action-communities) | Reddit | Lists the subreddits each profile's Reddit account has joined. Read-only. The list is kept on this computer. |
| [List a repository's audience](/docs/reference/platforms/github/#action-source) | GitHub | Lists one audience of one or more repositories, stargazers unless you name another, and stores one row per login. GitHub shows the stargazers and watchers lists only to a repository's admins and collaborators. |


