# Reply to a post


> Comment on LinkedIn, Reddit, and Bluesky activities, and reply on X.



Comment on a post from a content activity. Put the post's URL in `Comment on`
and the reply in `Message Text`, approve the activity, and run `blowhorn
comment`:

```bash
blowhorn content save --payload '{"Platform":"linkedin","Profile":"company","Comment on":"https://www.linkedin.com/feed/update/urn:li:activity:123/","Message Text":"Great post!","Approved?":"yes"}'
blowhorn comment --platform linkedin --profile company --dry-run
blowhorn comment --platform linkedin --profile company
```

`blowhorn comment` covers LinkedIn, Reddit, and Bluesky. It only ever
comments: an activity whose `Comment on` is not a post on the activity's own
platform, or whose `Message Text` is empty, is skipped and stays pending.

## Reply on X

X replies ride with `blowhorn post`, not `blowhorn comment`. Set the
tweet's URL in `Comment on` and the reply in `Message Text`, then run
`post` for that profile and platform:

```bash
blowhorn post --platform x --profile company
```

## Reply without an activity

`--target` with `--message` comments once, with no activity read or marked:

```bash
blowhorn comment --platform linkedin --profile company --target "https://www.linkedin.com/feed/update/urn:li:activity:123/" --message "Great post!"
```

Name one profile: ad-hoc mode refuses `--profile all`. For a Slack thread
reply, use `blowhorn post --target` with a Slack message link instead
([Send a Slack message](/docs/how-to/publish/send-a-slack-message/)).

## Save a comment you use often

A snippet is a ready-made comment. Each one belongs to one profile on one
platform: LinkedIn, Reddit or Bluesky. Snippets are kept in your Blowhorn
account, so the app and the side panel in Google Chrome show the same ones.

To use one while you look at a post:

1. Open the Blowhorn side panel on the post and choose the reply.
2. Click **Snippets**, then the one you want. It goes into the message, where
   you can still edit it. Nothing is posted yet.
3. Start the reply. It runs as the profile this Chrome profile is linked to.
   If the panel says to update the Blowhorn app, do that first.

Or press **Alt+Shift+V** (**Control+Shift+V** on a Mac) on the post. The side
panel opens with your snippets listed and the first one selected: press Enter
to use it, or Tab to move to another. To change the keys, open
`chrome://extensions/shortcuts`.

Add, change or delete snippets in the same list in the side panel, or in the
desktop app: open **Profiles**, click the profile, then **Snippets**.

A snippet can hold placeholders. Blowhorn fills them in from the post you have
open:

| Placeholder | Becomes |
|---|---|
| `@author` | Who wrote the post: their name on LinkedIn, their username on Reddit, their handle on Bluesky. On a link to a Reddit comment, Blowhorn leaves it for you to write over, because your reply goes to the person who commented |
| `@firstname` | The author's first name, on LinkedIn when the author is a person |
| `@title` | The post's title, on Reddit |
| `@community` | The community the post is in, on Reddit, such as r/golang |
| `@day` | Today's day of the week, such as Thursday |

Blowhorn never guesses. A placeholder it can't read from the page stays in the
message, and the reply can't start until you write over it.

From the command line:

```bash
blowhorn snippets list --profile company
blowhorn snippets save --profile company --platform linkedin --title "Thanks" --text "Thanks for sharing this, @firstname."
blowhorn snippets delete --profile company --platform linkedin --title "Thanks"
```

Change the words to suit each post. Platforms can treat the same comment
posted again and again as spam, and Blowhorn does not vary the text for you.

## Run one or the other over the same activities

`blowhorn post` also acts on `Comment on` activities, so a reply activity left
pending is picked up by whichever runs first. Queue reply activities and run
`comment`; or let the `post` run take them with everything else. Do not
run both over the same activities expecting each to take half.

`post` is not as strict as `comment`. It comments only when `Comment on`
is a post on the activity's own platform and `Message Text` is set; otherwise
it publishes the activity as an ordinary post. A mistyped `Comment on` URL, or
on LinkedIn any `Destination` at all, sends the reply text out as a
public post. Run reply activities through `comment` when you cannot vouch for
every URL.

Hacker News comments are activities too, but they publish through `post`, on
[Post to Hacker News](/docs/how-to/publish/post-to-hacker-news/). There, once `Comment on`
holds anything, the activity is a comment and never a submission.

## Related

- [Amplify an existing post](/docs/how-to/publish/amplify-a-post/) - reposts and reactions,
  the other use of a URL on an activity.
- [Post content](/docs/how-to/publish/post-content/) - running `blowhorn post` in general.
- [Post to Hacker News](/docs/how-to/publish/post-to-hacker-news/) - Hacker News comments.
- [Send a Slack message](/docs/how-to/publish/send-a-slack-message/) - Slack thread replies.

