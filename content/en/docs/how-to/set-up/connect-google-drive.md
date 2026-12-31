---
title: "Connect Google Drive"
description: "Connect a Google Drive account to your Blowhorn account, from the app or the command line, and rename or disconnect it."
weight: 67
---


Connect a Google Drive account to your Blowhorn account. The
connection belongs to you, not to a profile, and you can connect more than one
Google account. Google's answer goes to your Blowhorn account: Blowhorn on your
computer never sees a Google password or token.

## From the app

1. Open Settings from the account menu (or press `⌘,` or `Ctrl+,`), then choose **Connections**.
2. Choose **Connect**. Your browser opens a page that names the Blowhorn account
   and organization that will receive the Drive. The app asked Blowhorn for this
   link with its own sign-in, so the browser does not ask you to sign in to
   Blowhorn. The link works once and expires after about a minute.
3. Choose **Continue**, then choose your Google account and allow access.
4. Come back to the app. The card says **Connected as** your Google email as soon
   as the connection appears. It checks again every few seconds for five minutes,
   and whenever you come back to the window; **Check again** checks at once.
   Until you allow access in the browser, nothing is listed for the attempt.

If your browser showed a problem instead, choose **Connect** again. The `?`
beside the line lists what each problem means.

To change a connection's name, choose **Rename**. To remove it, choose
**Disconnect** and confirm: your Blowhorn account takes back Blowhorn's access
with Google and removes the connection.

A connection reads **needs a reconnect** only when a Google Drive that was
connected has lost its access, for example after you removed Blowhorn's access
in your Google account. Choose **Reconnect** and sign in to that Google account
again.

## Choose when Blowhorn removes its copies

Blowhorn keeps its own copy of the media in each post, in your Google Drive, so
a post can always use it. Under **Connections**, **Remove media after posting**
chooses when that copy is removed: **Right after it posts**, **30 days after it
posts** (the choice until you change it) or **Never**. The file you started
from is never touched, and nothing is removed before the post goes out. The
choice applies to your whole organization, and only an administrator can change
it. From the command line:

```bash
blowhorn media settings
blowhorn media settings --remove-after never
```

## From the command line

Open the one-time connect page in your browser and wait up to five minutes for the
new connection:

```bash
blowhorn storage connect gdrive --wait 300
```

`--no-browser` prints the address instead of opening it. List, rename and
disconnect your connections by id:

```bash
blowhorn storage list
blowhorn storage rename <id> "Work Drive"
blowhorn storage disconnect <id> --yes
```

`--dry-run` shows what a rename or disconnect would do and changes nothing.
Every command takes `--json`. See [`blowhorn storage`](/docs/reference/cli/storage/).

## When it does not connect

- **The page says the link expired or was used:** choose **Connect** again for a
  new link. Each link works once, for about a minute.
- **Your browser asks you to sign in to Blowhorn, or shows a sign-in error:**
  Blowhorn has not yet turned on one-time links for your account's server, so the
  app opened the Google Drive page that needs a browser sign-in. Sign in there as
  the same person who is signed in to the app, then connect again. An attempt
  started as one person cannot finish as another.
- **Google Drive connections are not available yet:** your Blowhorn account cannot
  connect Google Drive yet. Try again later.
- **No organization chosen:** a connection takes the organization chosen in your
  Blowhorn account on the web, not the one in the app. Choose your organization
  there, then connect again. This comes up only when the app is set to a Blowhorn
  address other than the default `cloud.blowhorn.ai`.
