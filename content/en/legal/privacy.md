---
title: Privacy
heading: What Blowhorn stores, and where
description: What the Blowhorn website and the Blowhorn app store, where they store it, and what the app sends.
lead: Last updated 2 January 2027. This page covers this website, the Blowhorn app and its Chrome extension, AI apps that connect to Blowhorn through the hosted MCP server, and Google Drive connections used for media attachments. Your account is covered by the [account privacy policy](https://layer5.io/company/legal/privacy/) of Layer5, Inc., which makes Blowhorn.
layout: legal
weight: 10
aliases:
  - /privacy.html
lastmod: 2027-01-02
sitemap:
  changefreq: yearly
  priority: 0.3
---

## This website

blowhorn.ai is a static site served by GitHub Pages. Its fonts, images and styles are all served from this site. If you accept the cookie notice, it uses Google Analytics to count visits. Until you accept, Google Analytics doesn't load and nothing is sent to Google. The cookies the site itself sets are the analytics cookies described below, and only after you accept. The site's other requests to another host are the download page's release lookup, the home page's recent-activity card, the signup and support forms described below, and, if you press play on a YouTube film, the YouTube player described below. The newsletter form in the footer and the support form on the support page send nothing unless you submit them.

- GitHub serves the pages and keeps its own server logs. Those are covered by the [GitHub privacy statement](https://docs.github.com/site-policy/privacy-policies/github-privacy-statement).
- The download page asks GitHub's public API for the newest release from your browser. That request reaches GitHub like any other request your browser makes, with your IP address and the usual request headers. With JavaScript off, no request is made and the download button still works.
- The home page's recent-activity card asks the Blowhorn account service (cloud.blowhorn.ai) for recently completed public activity from your browser. The request sends no cookies and no account details. It reaches Blowhorn like any other request your browser makes, with your IP address and the usual request headers. When a person has made their activity public, the card also loads their profile picture from the platform the person uses (X, LinkedIn, Reddit, Bluesky, Slack or GitHub), from their Google account photo, or from Blowhorn's account service, with no referrer. If the request fails or nothing is public yet, the card shows labelled examples. With JavaScript off, no request is made.

### Google Analytics {#google-analytics}

Google Analytics 4 runs only if you choose Accept in the cookie notice.

- Before you choose: the site tells Google's tag that every kind of storage is denied (Google Consent Mode), and it doesn't load the tag at all. Nothing goes to Google and no cookie is set. Decline or the close button keeps it that way.
- If you accept: your browser loads Google's tag (gtag.js) from `www.googletagmanager.com` on each page. It sends Google which pages you view, how you arrived, and roughly where you are and what device and browser you use, along with your IP address and the usual request headers. It sets first-party cookies named `_ga` and `_ga_<id>` on blowhorn.ai so that repeat visits can be counted. Advertising storage stays denied.
- How it's used: Layer5 uses the reports only to improve this site, and doesn't combine them with your Blowhorn account. Google's handling is covered by the [Google privacy policy](https://policies.google.com/privacy) and [how Google uses information from sites that use its services](https://policies.google.com/technologies/partner-sites).
- If you accept, the site also keeps how you arrived (the campaign tags on the first page's address and the referring site's host, never the full address) in your browser's session storage (`blowhorn-docs-attribution`) and sends it with a few events on the MCP guides: a guide view, a code snippet copy and a click on an install or download link. Closing the tab or withdrawing consent removes it.
- Your choice is kept in your browser's local storage (`blowhorn-consent`), so the notice doesn't come back. To change it, use **Cookie preferences** on the [Trust Center page](/legal/#cookie-preferences). If you withdraw consent, the page reloads without the tag. You can also delete the `_ga` cookies in your browser settings.

### YouTube videos {#youtube-videos}

Some video pages and comparison pages can play a short film hosted on YouTube. The page itself does not load YouTube. A poster and a play button are served from this site. If you press play, your browser loads the player from `www.youtube-nocookie.com` (a Google service). YouTube may then set cookies and receive your IP address and the usual request headers. Google's handling is covered by the [Google privacy policy](https://policies.google.com/privacy). If a film is not up yet, the page shows a placeholder and does not contact YouTube. With JavaScript off, the player does not load; the video's own page still describes the film.

### Newsletter signup

The footer form signs you up for the Blowhorn newsletter. It is a plain HTML form with no script, and nothing leaves your browser until you press Subscribe.

- What is sent: the email address you type, the page you signed up from, and an empty bot-trap field. Like any site your browser contacts, the service also receives your IP address and the usual request headers.
- Who receives it: Layer5, which runs the signup service at `api.blowhorn.ai` (a Cloudflare Worker, not a third-party form service), which stores the signup in a Cloudflare D1 database, and which sends you the emails. No other company receives the signup.
- What it is for: the Blowhorn newsletter, and a confirmation email when you sign up. Signing up does not create a Blowhorn account and adds nothing to your account.
- Where you go: submitting takes you to the thanks page on blowhorn.ai.
- How long it is kept: until you unsubscribe. Unsubscribed rows are deleted after 90 days.
- Leaving the list: every newsletter email has an unsubscribe link. To ask for deletion sooner, write to security@blowhorn.ai.

### Coming-soon lists and the Blowhorn newsletter

The coming-soon pages and the newsletter page use the same signup service as the footer form above. The only difference is what they ask for.

- What is sent: the email address you type, and, on a coming-soon page, the optional remark about what you want from the feature. The forms also send the page you signed up from, so a ship email can name the feature.
- Who receives it: Layer5, which runs the signup service and sends these emails. No other company receives the signup.
- What it is for: an email when the feature you signed up for ships, or the Blowhorn newsletter. The Windows notify list and the newsletter also send a confirmation email when you sign up. Signing up for one list never adds you to the other, and neither creates a Blowhorn account.
- How long it is kept: until you unsubscribe. Unsubscribed rows are deleted after 90 days.
- Leaving a list: every email from a list, the confirmation included, carries an unsubscribe link. To ask for deletion sooner, write to security@blowhorn.ai.

### Support form

The form on the [support page](/support/) sends a message to the Blowhorn team. Nothing leaves your browser through this form until you press Send message. A local script shows the contact fields only when you request a response. The script also keeps a random submission ID and a fingerprint of the submitted form fields in session storage to recognize retries. The thanks page clears those values. The form also works without the script.

- What is sent: your reason for reaching out, message, response preference, generated subject and case number, optional submission ID, optional diagnostic summary and reference, the page you sent it from, and an empty bot-trap field. If you request a response, your email and optional name are sent too. Choosing anonymous discards the name and email fields before storage and forwarding; do not put identifying information in the message or diagnostics if you want to remain anonymous. Like any site your browser contacts, the service also receives your IP address and the usual request headers.
- Who receives it: Layer5, which runs the signup service at `api.blowhorn.ai` (a Cloudflare Worker, not a third-party form service), which stores the message in a Cloudflare D1 database and forwards a copy to the Blowhorn support queue. No other company receives the message.
- What it is for: answering your message. Sending the form does not create a Blowhorn account and never adds you to a list.
- Where you go: submitting takes you to a thanks page on blowhorn.ai.
- To ask for deletion, write to security@blowhorn.ai.

## The Blowhorn app

### On your computer {#on-your-machine}

- Every action Blowhorn takes is executed on one of your computers. On LinkedIn, X, Reddit, Hacker News, YouTube, Instagram, Facebook and TikTok, it acts through your Chrome profile. On Bluesky, GitHub and Slack, it calls the platform's API from your computer. On YouTube, a profile you give the YouTube Data API consent also reads its analytics, and uploads, comments, replies and likes, through Google's YouTube Data and Analytics APIs from your computer.
- Publishing to Instagram, Facebook and TikTok is not switched on yet: a run skips a post queued for them and publishes nothing there. For an Instagram Business or Creator account whose access token you store, Blowhorn calls Instagram's Graph API from your computer instead of Chrome. Today it does so only to exchange that token for a new one, when you run `blowhorn profile auth --platform instagram`.
- Your Blowhorn account keeps the queue and results in sync across your computers and coordinates them. It does not sign in, post or act for you from a server.
- Configuration lives in `.blowhorn.yaml` inside the installation. The sign-in to your Blowhorn account lives in your macOS Keychain, or in a `cloud-token` file beside `cloud.yaml`, readable only by your user account. A `~/.config/blowhorn/store.yaml` file left by an older version is no longer read.
- Blowhorn keeps no platform password, token or app password in a file on your computer. Each one a run signs in with is a credential in [your Blowhorn account](#in-your-blowhorn-account), written there by the `blowhorn profile set` command. A password left in an older version's local profile file is never read.
- The app keeps its cached copy of your organization's plan features in your macOS Keychain.
- Run logs are written to the `data/logs/` directory of the installation. The menu-bar app keeps its preferences and state under `~/Library/Application Support/Blowhorn/`.

### In Chrome, through the Blowhorn extension

The extension works only for the Blowhorn app on your computer, over Chrome's native messaging. It acts only on the sites Blowhorn supports, only in the Chrome profiles you install it in, and only when the app asks. It reaches YouTube and Instagram only in a Chrome profile where you allowed that site, and you can take that back in Chrome at any time. TikTok is not among its sites yet. Everything it reads goes to that app and nowhere else: it reports to no server of its own.

- Personal information: the names, usernames and profile addresses on the pages it reads for the app, and your numeric account ID on X, Instagram and Facebook. The app reads that ID from one cookie on the site and keeps it in [your Blowhorn account](#in-your-blowhorn-account), to tell which account a Chrome profile uses.
- Sign-in information: a supported site's cookies, read when the app checks that you are signed in there or reuses a sign-in you already have. For Slack that is your workspace session and token, which the app keeps in your account (below). It also types the site username and password the app gives it into a sign-in form when a profile is signed out there.
- Your communications: the posts, comments and invitation notes the app asks it to enter and send as you, and the posts, comments and invitations it reads on those sites.
- Tab addresses: the address of every open tab, on any site, read on your computer to set its toolbar button. The address and title of the tab you are on go to the app when it asks and while the side panel is open, so the panel can offer what fits that page.
- Activity in its own tab: the method, address and status of the requests Blowhorn's tab makes while the app watches for one, the element you clicked for Show me, and a count of the input events that tab received. It records no keystroke, click or pointer position in any other tab.
- Page content: the text, HTML, images and links of the pages it reads for the app, including to tell when an action has finished; a screenshot of its own tab; and the title, selected text and image addresses of a page you save to Blowhorn. When you ask a site for an export, today the LinkedIn Page analytics export, it catches the file and hands it to the app.

It keeps these on your computer, in Chrome's local extension storage (`chrome.storage.local`), never synced:

- A pairing token the app sets, to tell your Chrome profiles apart.
- The app's language and voice.
- An activity log of up to 5,000 records over 14 days: the time, step, outcome, duration, site host, extension version and an error code. It never holds page content, typed text or a full address. You can clear it in the side panel.
- Up to 200 Show me hints: the step that failed, the page's origin and path, the time, and the role, label or first 200 characters of text of the element you clicked, with selectors that can hold a link address.

The log and the hints go only to the app, when it asks. The app adds the log to a support package only when you choose to send one. Until Chrome closes, the extension also keeps its own tab, tab group and window, and the address and title it last gave the app, in Chrome's session storage.

#### Limited Use of Chrome extension data {#limited-use}

The use of information received through the Blowhorn Chrome extension adheres to the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the [Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use) requirements. The extension uses what it reads only to carry out the actions you ask the Blowhorn app to take, and it hands that information to the app and nowhere else.

<div id="in-your-organizations-store-on-layer5-cloud"></div>

### In your Blowhorn account {#in-your-blowhorn-account}

Keeping this in your account is what lets you install Blowhorn on any number of computers, your own or your teammates', and run them as one. Every computer works from the same queue, and the computers coordinate through it, so the same post isn't sent from two of them. Your analytics cover every computer. Your content still goes out as long as one of those computers is awake. Your account holds:

- The content queue, schedule, profiles, run history and analytics. Every row is scoped to your organization's id. YouTube figures follow the rules under [YouTube data](#youtube-data): they are kept for up to two years while your consent is active, and deleted within 7 days after you revoke the consent or ask for them to be deleted.
- Platform credentials, in your organization's credentials table: GitHub tokens, Hacker News passwords, Slack tokens and workspace sessions, and, for YouTube, the channel's address and the Data API consent you gave Google (your own OAuth client's ID and secret, the refresh token and the access granted). The access token that consent refreshes stays in memory for the run and is never stored. It also holds the LinkedIn, X and Reddit passwords and the Bluesky app passwords a run signs in with. Blowhorn reads these credentials when it checks which profile may act on which platform. Every run signs in with the stored value; for Slack that is the workspace session captured from your Chrome, or a Slack app token you enter.
- For Instagram, Facebook and TikTok, the credential holds no password, because you sign in to those sites yourself in Chrome. It names the account: your Instagram username, your Facebook profile's address or your TikTok username. If you store them, it also holds an Instagram Business or Creator account's ID and access token, and a Facebook Page's ID and access token.
- A credential can also name the account it belongs to (a username, a handle, a profile or channel address, or the numeric account ID the extension reads on X, Instagram and Facebook) and, for a sign-in you confirmed in Chrome instead of a password, that Chrome profile's folder.
- API keys, if you store them with `blowhorn profile set`: an X app's key and secret with its access token and secret; a Reddit app's client ID and secret, redirect address, user agent and refresh token; and a Slack app's ID, client ID and secret, signing secret and verification token. No Blowhorn command sends the X, Reddit or Facebook Page values to those platforms today.
- Which Chrome profile each Blowhorn profile uses on each computer: the computer's name, the Chrome profile's folder and display name, and the Google account signed in to that Chrome profile.
- The handling of that data is governed by the [account privacy policy](https://layer5.io/company/legal/privacy/).

### Analytics history {#analytics-history}

Blowhorn keeps each analytics reading from the day you connect a platform, for up to two years, on every plan. Your plan decides how much of that history you see, not how much is kept. A plan that lapses or is downgraded deletes nothing: your history stays, and you see all of it again the day your account upgrades.

You can take out everything Blowhorn keeps for you at any time, with `blowhorn analytics export`, as CSV or JSON.

A reading is removed only when one of these happens:

1. It is older than two years. Blowhorn removes readings a whole month at a time, so a reading is removed between 24 and 25 months after it was taken.
2. You delete it: a profile's figures, or all analytics, at once.
3. You close your account: everything, within 30 days of closure.
4. A platform's terms require it, such as a withdrawn consent or a post deleted on the platform. For YouTube, a withdrawn consent deletes the stored figures within 7 days, as described under [YouTube data](#youtube-data).
5. An Enterprise retention rule your organization sets: what the rule names, and never longer than two years.

### What the app sends

- Posts, video uploads, comments, reactions and invitations to the platforms a profile is configured for, when an approved row is due or when you run a command. Nothing is published from a dry run.
- A version check that lists the releases on the Blowhorn release channel, hosted on GitHub. The check needs no GitHub credentials. When a GitHub token is already in the app's environment (`GH_TOKEN` or `GITHUB_TOKEN`), the app sends it with that request, only so GitHub's limit on anonymous requests doesn't apply. Updating downloads the disk image published with the newest release, installs the Blowhorn app from it into `/Applications` and relaunches. When a release has no disk image, the update button opens that release page in your browser and the app downloads nothing itself.
- A request to your account for your organization's plan features, sent with your account token and your organization's id. The app caches the answer in your Keychain.
- Link-click counts, when usage data is on, described under [Usage data](#usage-data). The app carries no third-party analytics or crash-reporting library. The usage data and failure reports below are sent by the app itself.

### YouTube data {#youtube-data}

Blowhorn uses YouTube API Services. Its use of information received from those services follows the [Google privacy policy](https://policies.google.com/privacy) and the [YouTube Terms of Service](https://www.youtube.com/t/terms).

- What it reads, with your consent: your channel's and videos' statistics and analytics, read through the YouTube Data API and the YouTube Analytics API. Blowhorn reads them with read-only access (`youtube.readonly` and `yt-analytics.readonly`) and never writes or changes figures on YouTube.
- How it keeps them: stored YouTube figures are kept for up to two years while your consent is active, and are shown only in your Blowhorn organization.
- How often it checks your consent: at least every 30 days, Blowhorn checks with Google that the consent still holds. When Google no longer accepts it, Blowhorn deletes the stored YouTube figures and asks you to give the consent again.
- How to take the consent back: in Google's security settings, under third-party access, at [myaccount.google.com/permissions](https://myaccount.google.com/permissions), remove Blowhorn's access. You can also take it back in the app with `blowhorn profile auth --platform youtube --revoke`, which deletes the stored figures at once.
- How deletion works: within 7 days after you revoke the consent, or after you ask us to delete your YouTube figures by writing to security@blowhorn.ai, Blowhorn deletes every stored YouTube figure for that consent.

### Usage data {#usage-data}

When you open a link from the app, such as a documentation page or a website, the app counts the click. The counts go to Blowhorn's own Cloud, not to a third party. No sign-in is needed, so the counts are not tied to your account or organization.

- What is sent, field by field:
  - `link_id`: which link was opened. For a Blowhorn documentation page it is the page's name, such as `docs:<page>`. For any other link it is only the host name, such as `host:example.com`.
  - `surface`: where in the app the link was opened.
  - `day`: the day of the click, with repeats of the same link from the same place counted together for that day.
  - `count`: how many times it was opened that day.
  - `installId`: a random id for this install, never a hardware id. It stays the same for one computer, is not tied to any account, and lets Blowhorn count how many computers opened a link.
- What is never sent: the rest of the link (its path, query and fragment), platform paths and account names, your email address, posts, content, config files, logs and Chrome data.
- Turning it off: usage data is on by default. Turn it off with the usage-data setting, "Share usage data". When off, no click is counted or sent.

### Failure reports {#failure-reports}

When something fails in Blowhorn, and "Send failure reports" is on, the app sends a small failure report to Blowhorn at once, in the background, with no prompt and nothing shown to you. The report helps fix the problem. It is anonymous: it works while signed out, and it carries no account name, no email address and no post text.

- Which failures send a report: a failure where Blowhorn broke, and a failure where Blowhorn is blocked until you act, such as a sign-in that expired. A refusal Blowhorn makes on purpose, such as a limit you set, sends nothing.
- Failures in the Chrome extension: the desktop app reports them, never the extension. The extension reports to no server of its own.
- Repeats: the first time a failure happens, its report is sent at once. After that, one report a day carries how many more times it happened, without their times.
- What is sent, field by field:
  - `diagnosticId`: an id generated for this one report.
  - `occurredAt`: when the failure happened.
  - `firstSeenAt`: when the failure was first seen.
  - `count`: how many times the same failure occurred, counted together per day.
  - `client`: the app itself: kind `blowhorn-desktop`, version, buildSha and channel.
  - `os`: the operating system name, version and architecture.
  - `failure`: where the failure happened (`surface`: tray, popover, console, service, extension or cli), the cause, the code, the message, and how many ticks were skipped (`ticksSkipped`). It can also carry where it failed, from a closed list: the command, platform, driver, route, exit code, extension version and the major version of Chrome.
  - `compat`: `requiresSchema` and `contractVersion`.
  - `installId` (optional): a random id made for failure reports only, and only while "Send failure reports" is on. It is never a hardware id, never the id of your Blowhorn account or installation, and does not come from signing in. It is left out when unavailable.
- The failure message is redacted before sending, and is at most 500 characters. Paths, usernames, email addresses, profile names, post text and tokens are removed, and hosts are reduced to "cloud" or "custom".
- What is never sent: your email address, posts, account names, content, config files, logs and Chrome data.
- How long reports are kept: Blowhorn keeps failure reports for 90 days.
- Support follow-up: if you contact support about a failure, you may type in an email address for a follow-up. That address is sent only when you type it in. The automatic report itself contains no email address.
- Turning it off: failure reports are on by default. Turn them off in Settings, in the Privacy card, under "Send failure reports". When off, no report is sent, and any report still waiting on your computer is deleted, not sent.

## AI apps connecting to Blowhorn {#ai-apps}

You can connect an AI app, such as Claude or another assistant that works with the Model Context Protocol (MCP), to your Blowhorn account, so it can read and prepare your Blowhorn work on your behalf. The connection is one you start: Blowhorn gives an AI app no access until you sign in to your Blowhorn account and allow it, or until you give that app a Blowhorn API token.

- Where it connects: AI apps connect to the hosted MCP server at `mcp.blowhorn.ai`, described [below](#hosted-mcp).
- How it signs in: with OAuth 2.1. Your Blowhorn account shows a consent page that names the app and lists the access it asks for, one box per kind of access, all ticked at first. You can untick access you do not want to grant, and the app gets only what you leave ticked. An app can instead send a Blowhorn API token that you create on the Tokens page of your Blowhorn account and give to the app yourself.
- What the app can do: within the access you granted, the hosted tools read your account, profiles, connections, queue, schedules, approval requests, activity and uploaded media, and they can add or change queued items, schedules and uploads. No hosted tool publishes a post, approves a held post, makes a purchase, sends a message, shares or deletes. A post an AI app queues still goes out only from your own computer, on your schedule.
- What the app receives: the answer to each tool it calls, which can include the content of your queued posts and details of your account and organization. Blowhorn does not control what the AI app or its provider then does with what it receives. That provider's own terms and privacy policy apply to its handling.
- What your Blowhorn account records: each tool call is recorded as an activity event in your organization's activity. The event names the tool, the outcome, how long the call took and the request id, and it includes the arguments the app sent, with the value under any key named like a secret (such as a token, password, secret, cookie or credential) replaced by `[redacted]`. A call to an unknown tool, or one with invalid arguments, records only the names of the arguments.
- Ending access: delete an API token from the Tokens page of your Blowhorn account to stop that token. Removing the connector in the AI app stops that app from using the connection it holds. To ask about access an AI app was given through OAuth, write to security@blowhorn.ai.

### The hosted MCP server {#hosted-mcp}

`mcp.blowhorn.ai` is the public address AI apps use to reach your Blowhorn account over MCP. Layer5 runs it on Cloudflare. It forwards each MCP request to your Blowhorn account service (`cloud.blowhorn.ai`) and returns that service's answer. Your Blowhorn account service checks the OAuth token or API token and decides what each call may do.

- What passes through: the MCP request and its answer, including the arguments an app sends and the results it gets back. The hosted server sends the request on as the bytes it received and streams the answer back. It does not keep a copy of either.
- Tokens: the hosted server does not check, exchange or store a token. To apply a rate limit per caller, it uses a hash of the token, never the token itself. The rate limit per caller address uses the caller's IP address.
- Logs: the hosted server's logs hold only its own operational lines, such as a failed forward or a rate limit. They hold no request body, no answer and no credential. Cloudflare's per-request invocation logs are turned off for it.

## Google Drive media attachments {#google-drive}

You can connect one or more Google Drive accounts to your Blowhorn account, so a post can carry an image or video with no link. A connection belongs to you, not to a profile. Google's answer goes to your Blowhorn account: Blowhorn on your computer never sees a Google password or token.

- Access you grant: Blowhorn asks Google for `drive.file`, `openid` and `email`, and a caller cannot ask for wider access. `drive.file` lets Blowhorn open only the files you pick in Google's file picker and the files Blowhorn itself creates or copies in your Drive. It does not grant access to the rest of your Google Drive. `openid` and `email` identify the Google account, and the connection is listed by that account's email address.
- What your Blowhorn account keeps: the Google refresh token and access token, the scopes Google granted and when the access token expires, encrypted, and the Google account id and email address on the connection. An identity token from Google is not stored.
- Uploads: an image or video you upload goes straight to your own Google Drive. Its bytes never pass through your Blowhorn account service.
- Imports: when you pick files already in your Drive with Google's file picker, your Blowhorn account copies each chosen file inside your Drive, so a later edit or removal of the original never changes the post.
- Where files are kept: in your own My Drive, in `Blowhorn/activity/<content item id>/` when the file is for a content item, or in `Blowhorn/` when it is not. Your Blowhorn account keeps a record of each file, such as its name, type, size, checksum, status and Drive file id, but not the file's bytes.
- When a file is read back: to show or post a file, your Blowhorn account service reads it from your Drive through a signed address that is valid for 15 minutes, and passes the bytes on. It does not store them.
- Location data: a file is kept exactly as you supplied it, so any location data in it stays.
- How long a file can be used: by default 30 days after it is ready, and at most 90 days. The files of a queued item that has not posted yet are extended before they lapse, to a day past its scheduled time or as far as your organization keeps a file.
- After that: when a file's time ends, or when you delete its record in Blowhorn, the file stays in your Google Drive, and you can remove it there yourself. An upload that fails its check against the size, type or checksum you declared is moved to your Drive's trash, because Blowhorn created that file and it never became usable.
- Disconnecting: disconnecting a Google Drive connection removes the connection and its stored tokens from your Blowhorn account. When it is the last connection that holds that Google account, your Blowhorn account also asks Google to revoke Blowhorn's access. You can also remove Blowhorn's access yourself in your Google account, at [myaccount.google.com/permissions](https://myaccount.google.com/permissions). Deleting your Blowhorn account disconnects every Google Drive connection it holds.

## Frequently Asked Questions {#questions}

Open an issue on the [site repository](https://github.com/blowhorn-ai/blowhorn-site/issues) for anything about this page, or use the contact channels in the account [privacy policy](https://layer5.io/company/legal/privacy/).
