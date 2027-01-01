# Instagram


> What Blowhorn can do on Instagram, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Instagram is coming soon. Blowhorn does not run there yet, so what follows is what is planned.

- **Planned reach:** Instagram's API first, the extension where no API serves the action.
- **Planned:** publish a post, comment or reply, amplify a post (repost, quote, like, upvote or react), collect performance statistics, follow accounts, unfollow accounts, and reply to a direct message.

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

- **Following and unfollowing named accounts run through the extension, with
  unverified buttons.** `blowhorn follow --platform instagram --target <handle>`
  and `blowhorn unfollow --platform instagram --target <handle>` press the
  Follow, or the Following and then Unfollow, controls on the account's profile
  page, once. Meta's API has no follow call, so both need the Blowhorn extension
  in Google Chrome. Only named accounts are acted on: a positive `--limit` (a
  sweep of an account's followers) is refused by name, as it is for Bluesky.
  Blowhorn reads the page first: an account that already shows Following or
  Requested is never pressed, and a pending request is not withdrawn.

  If nothing is read after the press, the line says it clicked and the outcome
  was not read. Follows and unfollows share one outreach count: 10 a day
  (`own_caps`), and an hour's share of the outreach ceiling: 2 an hour under the
  standard Risk Profile preset, 5 under brisk. Under the cautious Risk Profile
  preset follow stays off; standard and brisk run it. An "Action Blocked"
  notice, a sign-in wall or a security check stops the run and holds the
  profile's next Instagram run, as above.

  The buttons' selectors are unverified: only the Follow button's name and role
  were read on a real page. The walk was tried on a practice copy of Instagram,
  never on the live site. Nothing switches it off: allow Instagram in the
  Blowhorn extension's site access and the commands run on your account.

- **A Business or Creator account can publish more than one photo, through Meta's Graph API, with no
  Chrome.** One row can be an image, a carousel of 2 to 20 images and videos, a Reel or a Story, and
  an image can carry alt text of up to 1,000 characters (a carousel's images, one line each).

  Meta fetches the media itself, so every address must be a public `https` address: a `.jpg` or
  `.jpeg` for an image and a `.mp4` or `.mov` for a video; a file on your computer or an uploaded
  file cannot be published this way. A Story takes no caption. Before each publish Blowhorn reads
  the account's own posting quota from Meta and stops when it is spent; your cap of 2 posts a day
  holds first and counts every kind.

  A dry run (`blowhorn post --platform instagram --dry-run`) says which kind it would publish and
  checks the row; a live run skips the row, because the Graph path is not switched on until a first
  photo has been watched by hand. How to set the kind is under [Instagram
  settings](/docs/reference/content-queue/#instagram-settings).

- **Comments through the Graph API.** `blowhorn comments` reads the comments on your own posts, replies, adds a top-level comment, hides, unhides and deletes one, and sends one private message to a commenter within 7 days. No browser, and nothing is kept: see [Reply to Instagram comments](/docs/how-to/grow/reply-to-instagram-comments/).
- **Messages through the Graph API.** `blowhorn messages list` shows which threads are waiting for a reply, with the time left in Instagram's 24-hour window, and `blowhorn messages reply` sends one text reply inside it. No browser, and nothing is kept: see [Reply to Instagram messages](/docs/how-to/grow/reply-to-instagram-messages/).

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
- **Follow accounts** (coming soon): Planned: follows the accounts you name, through the extension, since Instagram's API cannot follow.
- **Unfollow accounts** (coming soon): Planned: unfollows the accounts you name, through the extension, since Instagram's API cannot unfollow.
- **Reply to a direct message** (coming soon): Planned: lists your message threads and sends a text reply within 24 hours of the other person's last message.


## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Refresh the Instagram access token](/docs/how-to/set-up/platform-accounts/#refresh-the-instagram-access-token) -
  the token a Business or Creator account uses for the Graph API.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.

