# Instagram


> What Blowhorn can do on Instagram, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Instagram is coming soon. Blowhorn does not run there yet, so what follows is what is planned.

- **Planned reach:** Browser, through the extension.
- **Planned:** publish a post, comment or reply, amplify a post (repost, quote, like, upvote or react), and collect performance statistics.

<!-- END generated opening -->

## What works today

- **Posting a photo with a caption.** Blowhorn opens the composer in your Chrome, adds the image,
  steps through Next, types the caption and presses Share. It never types your password:
  you sign in to Instagram yourself, once, in that Chrome.
- **A daily cap of 2 posts** per profile. A third post waits for the next day.
- **Live posting is off for now.** It waits for an update to the Blowhorn extension and for the
  first post to be watched by hand. Until then a dry run
  (`blowhorn post --platform instagram --dry-run`) rehearses the post, and a live run skips
  Instagram rows rather than posting.
- **After pressing Share, Blowhorn does not read the result.** It reports the post as clicked,
  outcome not read, never as posted, so check the account before running it again.
- **Stops on a wall.** A sign-in wall, a security check or a captcha ends the post before
  anything is sent, and the run is recorded as restricted. The pause after a challenge then holds
  the profile's next Instagram run for 72 hours (cautious), 24 (standard) or 12 (brisk); the hold
  names the reason and the time it can run again
  ([Pause after a challenge](/docs/reference/configuration/#pause-after-a-challenge)). A page that shows no
  signed-in Instagram and no named wall only refuses the post and starts no pause.

- **Liking and commenting on other people's posts are built, and switched off.** The two actions
  work on a practice copy of Instagram, not on your account: no command runs them yet, so nothing
  is liked or commented on. They will count against Blowhorn's own daily caps of 60 likes and 20
  comments.

  An "Action Blocked" notice from Instagram stops Instagram work for that profile for the rest of
  that run. Once a command records the run as restricted, it also holds the profile's next
  Instagram run for the same pause as a security check. Both actions need the Blowhorn extension in Google Chrome. They go live only
  after a first like and comment between two test accounts, undone, has been watched by hand.

Following is not available yet.

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

The limits Blowhorn knows for Instagram.

| Limit | Value |
|---|---|
| Post | 2200 |
| Hashtags per post | 30 |
| Tags per post | 20 |

<!-- END generated limits -->

## Turn Instagram on in the extension

The Blowhorn extension reaches Instagram only in a Chrome profile that
allowed it ([sites you turn on](/docs/reference/extension-permissions/#sites-you-turn-on)).
Run `blowhorn chrome open-profile <profile> --sign-in instagram`, choose
**Allow Instagram** on the page it opens, then **Allow** when Chrome asks.
The page goes on to Instagram's sign-in page. Until you allow it, an
Instagram action stops before it opens anything and names this command.

## Supported actions


- **Publish a post** (coming soon): Planned: publishes a photo with a caption.
- **Comment or reply** (coming soon): Planned: replies to comments on your own posts, and comments on other people's posts.
- **Amplify a post (repost, quote, like, upvote or react)** (coming soon): Planned: likes a post from each of your profiles.
- **Collect performance statistics** (coming soon): Planned: reads recent posts, per-post insights and your follower count.


## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Refresh the Instagram access token](/docs/how-to/set-up/platform-accounts/#refresh-the-instagram-access-token) -
  the token a Business or Creator account uses for the Graph API.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.

