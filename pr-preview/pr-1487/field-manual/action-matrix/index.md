# Platform action matrix

> One table, every platform. What Blowhorn can do, and how each platform&#39;s own rules grade it. Read the notes before you charge.

| Platform | Publish a post | Comment or reply | Amplify a post (repost, quote, like, upvote or react) | Accept invitations | Send connection requests | Invite connections to follow a Page | Follow accounts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LinkedIn | Use care: No bait, no recycled posts. [1] [2] | Risky: LinkedIn bans automated comments. [3] | Risky: Repost plus like from many profiles looks like a pod. [3] [4] | Safe: Flagged invitations are always skipped. [5] | Use care: Invitation limits; restrictions last about a week. [6] | Use care: Invitation limits; restrictions last about a week. [6] | Not supported |
| X | Use care: Never the same text from two accounts. [7] | Safe: Replies are what the ranking rewards most. [8] | Risky: Several owned accounts reposting one post is named in X&#39;s rules. [9] | Not supported | Not supported | Not supported | Use care: Capped at 400 a day, 15 per 15 minutes. [10] |
| Reddit | Use care: Mostly not promotion; subreddit rules first. [11] | Use care: Never the same comment twice. [11] | Risky: Upvotes from several accounts are vote manipulation. [12] | Not supported | Not supported | Not supported | Not supported |
| Hacker News | Use care: 2 link submissions a day at most, never edited. [10] [13] | Use care: Your own words only. [13] | Not supported | Not supported | Not supported | Not supported | Not supported |
| Slack | Use care: Each workspace sets its own rules. Hypothesis: one message per channel. | Use care: Each workspace sets its own rules. Hypothesis: one message per channel. | Not supported | Not supported | Not supported | Not supported | Not supported |
| Bluesky | Safe: Spam and repetition are the limits. [14] | Safe | Use care: No manipulated social signals. [14] | Not supported | Not supported | Not supported | Use care: Keep it human-sized. [14] |
| GitHub | Not supported | Not supported | Risky: All five reactions from many profiles; GitHub bans inauthentic interactions. [15] | Not supported | Not supported | Not supported | Risky: GitHub names automated following as rank abuse. [15] |
| YouTube | Use care: Your own video, private unless you choose, but YouTube bans automated access. Capped at 3 uploads a day. [10] | Use care: No high-volume or repetitive comments; only in a run you start. [16] | Risky: Likes from many profiles artificially increase a metric. [17] | Not supported | Not supported | Not supported | Not supported |
| Instagram | Coming soon | Coming soon | Not supported | Not supported | Not supported | Not supported | Not supported |
| TikTok | Coming soon | Not supported | Not supported | Not supported | Not supported | Not supported | Not supported |
| Facebook | Coming soon | Coming soon | Coming soon | Not supported | Not supported | Not supported | Not supported |
| Threads, Mastodon | Not supported | Not supported | Not supported | Not supported | Not supported | Not supported | Not supported |

- safe: The platform allows the action when a real person means it. It never means guaranteed: automation can still be blocked, and sessions can still break.
- care: Allowed with limits, or with wording rules the platform spells out. Read the note.
- risky: The platform&#39;s own rules name this behavior, or something close to it, as a reason to cut reach or restrict an account. Use it rarely, from one profile, or not at all.


## Beyond the API

Some of these actions have no official API at all. Hacker News has no write API: every submission and comment runs through your own signed-in browser. LinkedIn offers no self-serve API for invitations, accepts, or withdrawals: outreach there is browser-only too. Everywhere else, the difference is acting as you: your own session, your own accounts, no developer app and no brand-account abstraction between you and the platform.

## What a grade covers

A grade describes the action, not the tool. LinkedIn says it doesn't permit "browser extensions that... automate activity on LinkedIn's website" ([LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341387)). Blowhorn types at human pace and hands you every CAPTCHA, but it is a browser extension acting on LinkedIn, so every LinkedIn action carries that rule with it. Weigh that before you run anything there unattended.

YouTube's Terms of Service carry the same kind of rule: you may not "access the Service using any automated means (such as robots, botnets or scrapers)" ([YouTube Terms of Service](https://www.youtube.com/static?template=terms)). Blowhorn never comments, replies or likes on YouTube from a scheduled run, but every YouTube action is still software acting on YouTube.


## Notes and sources

1. LinkedIn: &#34;We&#39;re improving our systems to reduce repetitive, low-substance posts and engagement bait, such as &#39;comment to agree&#39; prompts&#34;. [LinkedIn Pressroom, 12 Mar 2026](https://news.linkedin.com/2026/ImprovingTheFeed)
2. LinkedIn: &#34;Don&#39;t do things to artificially increase engagement with your content&#34;. [Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies)
3. LinkedIn: automated comments &#34;aren&#39;t allowed on LinkedIn&#34;; an engagement pod &#34;is not allowed on LinkedIn&#34;. [LinkedIn Pressroom, 13 Mar 2026](https://news.linkedin.com/2026/authentic-content-and-conversations)
4. LinkedIn: &#34;don&#39;t agree with others ahead of time to like or re-share each other&#39;s content&#34;. [Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies)
5. [Why flagged invitations are skipped](/docs/explanation/invitation-safety/)
6. LinkedIn: &#34;This restriction typically lasts one week&#34;. [Invitation limit reached](https://www.linkedin.com/help/linkedin/answer/a550555)
7. X: &#34;You may not post duplicative or substantially similar posts on one account or over multiple accounts you operate&#34;. [X automation rules](https://help.x.com/en/rules-and-policies/x-automation)
8. X&#39;s published 2023 weights: reply 13.5, like 0.5. Weights scale predicted probabilities, not raw counts. [twitter/the-algorithm-ml](https://github.com/twitter/the-algorithm-ml/blob/main/projects/home/recap/README.md)
9. X: &#34;operating multiple accounts that interact with the same or substantially similar content... in order to inflate or manipulate the prominence of content&#34;. [X platform manipulation policy](https://help.x.com/en/rules-and-policies/platform-manipulation)
10. Blowhorn&#39;s built-in limits. These are Blowhorn&#39;s caps, not numbers the platform publishes. [Platforms](/docs/reference/platforms/)
11. Reddit: spam includes &#34;Repeatedly posting the same or similar comments in a thread, community or across communities&#34;; some communities use a 10% self-promotion rule. [Reddit Help](https://support.reddithelp.com/hc/en-us/articles/28012014962580-How-do-I-keep-spam-out-of-my-community)
12. Reddit prohibits &#34;Creating and employing multiple accounts, voting services, or any automation to manipulate vote counts&#34;. [Reddit Help](https://support.reddithelp.com/hc/en-us/articles/360043066412-Disrupting-Communities)
13. Hacker News: &#34;Don&#39;t solicit upvotes, comments, or submissions&#34; and &#34;Don&#39;t post generated text or AI-edited text&#34;. [HN guidelines](https://news.ycombinator.com/newsguidelines.html)
14. Bluesky: &#34;Do not artificially manipulate features or social signals to gain unearned reach&#34;. [Community Guidelines, 19 Sep 2025](https://bsky.social/about/support/community-guidelines)
15. GitHub does not allow &#34;inauthentic interactions, such as fake accounts and automated inauthentic activity; rank abuse, such as automated starring or following&#34;. [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)
16. YouTube&#39;s spam policy prohibits &#34;Using high-volume, repetitive, or deceptive comments, live chats, or other messages&#34;. [Spam policy](https://support.google.com/youtube/answer/2801973)
17. YouTube: &#34;YouTube doesn&#39;t allow anything that artificially increases the number of views, likes, comments, or other metrics either by using automatic systems or serving up videos to unsuspecting viewers&#34;. [Fake engagement policy](https://support.google.com/youtube/answer/3399767)

