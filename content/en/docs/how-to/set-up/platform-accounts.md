---
title: "Sign a profile in to each platform"
description: "Browser sign-ins, tokens, and app passwords each profile needs before it can post."
weight: 65
---


One section per platform.

- LinkedIn, X, and Reddit sign in by hand in your Google Chrome.
- Bluesky takes a handle and an app password.
- GitHub connects with a one-time code, or takes a pasted token.
- Hacker News takes a username and password, or a confirmed Chrome session.
- Slack takes a captured session.
- YouTube takes the channel's address and, for a real run and analytics,
  your own OAuth consent.

Do the mapping first
([Map Blowhorn profiles to Chrome profiles](/docs/how-to/set-up/map-chrome-profiles/)):
every browser sign-in below opens in the profile's mapped Chrome.

## Blowhorn checks who is signed in before it acts

Before a profile's activity does anything on LinkedIn, X, Reddit, Hacker News,
GitHub or Bluesky, Blowhorn checks that the account signed in (or the token or app
password) is the account your Blowhorn profile records for that platform. If
it is someone else, Blowhorn stops and sends nothing. The run's result says
which account is signed in and which account the profile records. Once
Blowhorn has stored the platform's own user id for that account (in the
connection's metadata, beside the account page), a renamed handle still
counts as the same account.
A Hacker News account page is `https://news.ycombinator.com/user?id=<name>`:
the account is the `id`.

When nobody is signed in on LinkedIn, X, Reddit or Hacker News, Blowhorn
signs in first, the way that platform's activities always have (with the
login the profile stores, or by waiting for you when the run is not
headless). Then it makes the same check on whoever is signed in. It never
acts before that check passes.

It also stops when it cannot tell who is signed in (the sign-in did not
take, a challenge is in the way, or the page names no single account), and
when the profile records no account for the platform yet. To fix each:

- **A different account is signed in.** Sign that Chrome profile in as the
  account your Blowhorn profile records. If the profile should now act as the
  new account, unmap the old one with
  `blowhorn profile accounts <profile> --unmap <id>`, sign in as the new
  account, and run `blowhorn profile status --check-sessions`, which records it.
- **"Account switched during the run".** The account signed in changed after the
  run's first check, for example through the platform's account switcher or a
  sign-in in another tab. Blowhorn looks again right before it presses a publish
  control and stops that press when the member is not the one it checked at the
  start, naming the account now signed in, so no publish press is made and the
  post stays queued. If it cannot read the account at all, it stops with its own
  message saying so. Later rows in the same run stop too.

  Sign the Chrome profile back in as the account your Blowhorn profile records
  and run the activity again. On X, Instagram and Facebook the look reads the
  sign-in cookie and opens no page. On LinkedIn, Reddit and Hacker News,
  Blowhorn also opens the platform's own page once at the start of each post
  after the first, before it types anything, and stops the row there if another
  member (or nobody it can read) is signed in. That is one extra page load per
  post.

  The look right before the press only confirms: a page that names nobody, or
  only another handle, does not stop the run, and the run says it was not
  rechecked.
- **The signed-in page names no username.** On Reddit, Blowhorn reads the name
  only from the page's own account markup and opens no account address. On
  LinkedIn, it asks the platform's own account address (`/in/me/`) for it in the
  same session. If there is still no name, the run stops as "account not
  confirmed" rather than "wrong account", and the stop message says what came
  back empty (for LinkedIn, a feed card that named no single member and an
  `/in/me/` address that did not land on a member's page). A Reddit page whose
  own readings name different accounts stops the same way. Run
  `blowhorn profile status --check-sessions` and try again.
- **Nobody was signed in, and the sign-in did not take.** Sign in by hand in
  the profile's mapped Chrome profile (below), then run the activity again.
  When the platform answered the sign-in with a CAPTCHA, checkpoint or
  restriction page, its reason follows the colon, and the next run on that
  profile and platform is held for the
  [pause after a challenge](/docs/reference/configuration/#pause-after-a-challenge).
  Answer the challenge by hand in that Chrome profile; Blowhorn never solves one.
- **No account is recorded.** Run `blowhorn profile status --check-sessions`
  while signed in, which records the account name where none is stored. It
  never replaces an account that is already recorded. The first successful
  run that can read the platform's user id stores that id too, so a later
  rename of the handle does not look like a different account.

On YouTube the account is the channel the Data API consent was given for.
If your YouTube credential (`YT_CHANNEL_URL`) names no channel, or the
consent is for a different channel than the credential names, Blowhorn
refuses the upload and sends nothing. Set the credential to your channel's
`youtube.com/channel/UC...` address and give the consent as the Google
account that owns that channel.

The profile's YouTube account records the channel too, and an upload is
refused the same way when it records none ("records no YouTube account") or
a different channel. A check asks the Data API which channel the consent is
for and records it on the account when the account names none yet:

```bash
blowhorn profile status --profile ada --check-platform youtube
```

Or record the channel page yourself:

```bash
blowhorn profile accounts ada --page https://www.youtube.com/channel/UC...
```

A handle page (`https://www.youtube.com/@name`) is accepted as well. The
channel a consent names is known by its ID, so an upload through a handle
page is refused until a check records that handle's channel ID beside it.
A check never replaces a channel the account already records: a different
one is reported, and nothing is written. If the channel the check reports is
the right one, for example a channel with no handle of its own, record its
page with `--page https://www.youtube.com/channel/<channel ID>` as above.

## LinkedIn, X, Reddit

Blowhorn never asks for these passwords. The account is your own sign-in,
in the Chrome profile your Blowhorn profile is mapped to.

In the desktop app, open **Profiles**, open the profile, and go to its **Browser**
tab. Pick the Google Chrome profile on the left and find LinkedIn on the right. Choose
**Set up**: it says which Chrome profile to use ("Open the Work Chrome profile and
sign in to LinkedIn there"). Choose **Open in Google Chrome** to open that Chrome profile on
LinkedIn's sign-in page, sign in there, then choose **Discover** at the top of the
list.

Once Blowhorn sees the sign-in, it records it as the profile's account in your Blowhorn
account, and the row says it found you signed in. Home's **Connect a social account** button
opens the same steps for your own profile. Home offers it only once Blowhorn has read your
accounts and found none connected, with a line saying you're signed in to Blowhorn and a
social account is what's missing; while your accounts can't be read, Home offers no button
rather than guess.

The set-up steps hold only that guidance and **Open in Google Chrome**: they have no fields to
fill in and never ask for a password. An account Blowhorn should sign in to for you with a
stored username and password is set up from Terminal only (below).

**Discover** reads **Checking…** while Blowhorn reads your Chrome
profiles, then says what it found:

- the platforms it found in each Chrome
  profile, which are new since your last check and which are no longer
  signed in (Blowhorn then marks that account disconnected)
- **Nothing new found**
- or why it couldn't read Chrome

Setup's Confirm troops step and the **Browser** tab of any profile answer the
same way. Chrome saves a new sign-in to disk
about 30 seconds after you sign in, so if you signed in a moment ago and
see **Nothing new found**, wait a little and check again.

From Terminal, the same two steps:

```bash
blowhorn chrome open-profile ada --sign-in linkedin   # sign in in the Chrome window that opens
blowhorn chrome discover                              # records the sign-in as ada's account
```

Each keeps a persistent Chrome session. Refresh it with `profile auth`. An
account discovery recorded before any credential was stored for it is still
an account `profile auth` signs in to, and discovering again keeps that same
account rather than recording a new one each time.

Under the default extension launch mode this is a sign-in by hand: a session
that is already signed in is confirmed as it stands; otherwise the sign-in
page opens, nothing is typed, and you finish signing in.

With `--chrome-launch cdp`, and a username and password stored in the
profile's credential in your account (`LI_USERNAME` and `LI_PASSWORD`,
`X_USERNAME` and `X_PASSWORD`, `RDDT_USERNAME` and `RDDT_PASSWORD`, written
with `blowhorn profile set`; the app never asks for them), the login is
attempted for you; otherwise the browser opens and you sign in by hand. The
`persistent` launch mode, including `auto` when your Chrome is not ready to
attach, is refused for `profile auth` and signs nothing in.

```bash
blowhorn profile auth --platform linkedin --profile ada
blowhorn profile auth --platform x --profile ada
blowhorn profile auth --platform reddit --profile ada
```

With `--headless` the browser still opens as a background window and the
manual sign-in is skipped: only the `cdp` launch mode
attempts the automated login. A
CAPTCHA or second-factor challenge always hands back to you: unattended
runs never wait for a person.

LinkedIn, X, Reddit and Hacker News can also work from a **confirmed
Chrome session** instead of a stored password or typed username. When
setup's Confirm step found you signed in to one of them in a Chrome
profile and you confirmed it, the profile holds a session key naming that
Chrome profile (`LI_CHROME_SESSION`, `X_CHROME_SESSION`,
`RDDT_CHROME_SESSION`, `HN_CHROME_SESSION`), and runs use the session in
the mapped Chrome profile.

Setup does not ask for your username: the session is the account, and a
background session check reads the account name off the signed-in page and
records it when the profile has none yet. If that session signs out, sign in
again in Chrome; there is no password for Blowhorn to fall back to unless you
store one too.

### Record your LinkedIn page

Blowhorn finds your LinkedIn sign-in, which is an email, never your
`/in/` name. Without that name it cannot tell your own posts from anyone
else's, so it skips any `Amplify` row on LinkedIn for the profile and says
why. A session check (`blowhorn profile status --check-sessions`, which
the app runs in the background) reads the name off your signed-in LinkedIn
feed, or opens your own profile page (`linkedin.com/in/me/`) when the feed
does not show it, and records it when the profile has none yet; it never
replaces a page you recorded. To record the page yourself, once, on the LinkedIn account
already mapped to the profile:

```bash
blowhorn profile accounts ada --page https://www.linkedin.com/in/ada-example
```

The same session check reads your X handle and Reddit username off their
signed-in pages when a saved login did not name them; recording your
`https://x.com/<handle>` page yourself is the fallback when the read has
not landed yet.

## Bluesky

Log in with a handle and an app password. The pair is stored only when
Bluesky accepts it, so a refused credential is never saved.

```bash
blowhorn profile auth --platform bluesky --profile ada
```

In a terminal it asks for both (the stored handle is the default; a blank
app password keeps the stored one). Supply them without a prompt with
`--handle` and `--app-password-stdin`. Otherwise the stored pair is logged
in with and nothing is written. Make the app password in your Bluesky
account settings with "Allow access to your direct messages" turned on; your
main password never goes here. Blowhorn sends direct messages as the account,
so a password without that access is refused, though Bluesky accepts it. An
app password made before Blowhorn needed direct messages often lacks it: make
a new one. To have Blowhorn make the app password from your bsky.app sign-in
in Chrome instead, see [Turn on Bluesky](/docs/how-to/set-up/turn-on-bluesky/).

Check an app password without storing it with `profile verify`. It answers
`rejected` with the code `ErrCredentialNoDirectMessages` for one that signs in
but can't reach direct messages:

```bash
printf '%s\n' "$APP_PASSWORD" | blowhorn profile verify --platform bluesky --handle ada.bsky.social --app-password-stdin --json
```

## GitHub

### Connect with a one-time code

Nothing to paste. In the desktop app, open the profile and press
**Connect GitHub** on the GitHub row. From the command line:

```bash
blowhorn profile auth --platform github --profile ada
```

Blowhorn prints a short code and opens github.com/login/device. Enter the
code there and approve Blowhorn. The command waits up to 15 minutes, then
stores the access token and the login in the profile's GitHub credential.
It asks for `user:follow` and `public_repo`. Add `--private-repos` to ask for
private repositories too (`repo` replaces `public_repo`).

GitHub's access tokens last 8 hours. A command that uses the token (follow,
star, amplify, find, source, analytics and the squatter sweep) renews it itself, with no
secret of yours, shortly before it runs out, for the profiles it acts on; a
status read or another platform's run never does. The refresh lasts 6 months
of use. If GitHub refuses a renewal (you removed the app's access, or the
6 months passed), the run says so; connect again.

A session check (the Profiles screen's timed check, or `blowhorn profile status --check-sessions`) never renews a token. For a profile connected with a code whose access token has lapsed but can still be renewed, it reports GitHub as connected and renewing when next used, without asking GitHub.

Two computers can share one profile. Each renewal is written back only if the
stored connection is still the one that computer read, and your Blowhorn
account refuses the write otherwise. A computer that lost the race uses the
newer token the other one stored, and never overwrites it. If GitHub refuses
the second computer's refresh because the first one already used it, that run
reads the stored token again too; it only stops, asking you to run it again or
connect again, when no newer token is stored.

To disconnect, press **Disconnect** in the app or run:

```bash
blowhorn profile auth --platform github --profile ada --revoke
```

That deletes the stored token here. GitHub keeps the app's authorization until
you remove it at <https://github.com/settings/applications>.

`--profile all` and `--all` are refused: one code connects one profile. Add
`--dry-run` to see what would happen without asking GitHub for a code.

### Paste a token instead

In the app, the GitHub row's **Sign in** or **Change token** panel checks a pasted token against GitHub, then
stores it as the profile's read-only personal access token, `GH_PERSONAL_ACCESS_TOKEN`; **Remove token**
on the row deletes it alone. It lands in the
profile's GitHub credential in your account and never replaces a connection you made with a code. From the
command line:

```bash
blowhorn profile set ada GH_PERSONAL_ACCESS_TOKEN=<token>
```

Blowhorn reads your figures with it where an organization has not approved the app, and never
follows or reacts with it, and a profile holding only this token is never chosen to follow, star or react. A token you paste is never renewed. To use a token as the profile's
main GitHub token instead, store it as `GH_TOKEN`: it replaces a connection you made with a code
(Blowhorn drops its refresh token and dates), so the pasted token stays in force, and the
summary's **Read with** column calls it a pasted token.

Then validate it without following or reacting to anything:

```bash
blowhorn profile status --profile ada --check-platform github
```

The check reports the login the token signs in as and its scopes. A
classic token needs `user:follow` to follow and `repo` to react; a
fine-grained token needs read and write on Followers to follow, and on
Issues (and Pull requests for PR targets) to react.

### Which access each GitHub figure needs

Blowhorn collects GitHub figures for a profile in three groups. Blowhorn is
adding most of them; until each one ships, it reads only the follower and
following counts.

- **Counts for a person or a public repository.** Followers, following,
  public repositories, contributions per day, sponsors, a repository's stars,
  forks, watchers, open issues and pull requests, commits, contributors,
  community health, release downloads, and reactions on Blowhorn's comments.
  Any token reads these for public repositories. A classic token needs no
  scope for them.
- **Traffic on a repository you can push to.** Views, clones, unique
  visitors, top referrers and popular pages. GitHub shows these only to
  someone with push access to the repository, and keeps them for 14 days, so
  Blowhorn collects them every day. A classic token needs `public_repo`; a
  fine-grained token needs Administration read on the repository.
- **Who starred or watches a repository.** GitHub shows those names only to
  admins, so Blowhorn reads the counts instead.

Private repositories stay behind `--private-repos`, which asks for the `repo`
scope, as they do today.

### Keep a personal access token for organizations that refuse the app

Some organizations do not approve the Blowhorn GitHub app. Keep a personal
access token beside the app's connection and Blowhorn reads those
organizations with it. In the desktop app, open the profile's GitHub row and
use **Add token** (or **Change token**). From the command line:

```bash
blowhorn profile set ada GH_PERSONAL_ACCESS_TOKEN=<token>
```

The token is stored under its own key in the profile's GitHub credential, so
connecting or disconnecting the app never changes it, and pasting `GH_TOKEN`
never replaces it. Remove it on its own with a blank value:

```bash
blowhorn profile set ada GH_PERSONAL_ACCESS_TOKEN=
```

A token pasted under the app's key (by the setup wizard, or in an earlier
version of the row's panel) cannot renew itself. When it expires, use **Disconnect** on the profile's GitHub row to remove
it, then connect the app again or add a personal access token.

Blowhorn chooses the token for each read:

1. The app's token reads first.
2. The personal access token reads a repository or organization only when
   GitHub's answer to the app proves the app is refused there. That
   means the organization requires single sign-on the app's token lacks, its OAuth app
   access restrictions have not approved the app, or the app's token lacks the scope
   the endpoint needs. A rate limit or a missing repository is not such proof.
   An organization that restricts the app refuses it only for private
   repositories: the app still reads that organization's public repositories,
   traffic included, and the token takes over once a private one is refused.
   Later reads of that organization go straight to the token for the rest of
   the run.
3. The personal access token reads when the profile has no app connection:
   analytics, `source` and the status check use it. `find` still reads with
   the app's token alone.

A read that falls back is still only a read. Follow, star, post and every other
write use the app's token, and a profile with only a personal access token
sends none of them.

Both tokens must sign in as the account the profile records. A token for another
account is never saved: `profile set` (for `GH_TOKEN` or
`GH_PERSONAL_ACCESS_TOKEN`), the setup wizard and the GitHub row each ask GitHub
which account the pasted token belongs to. They refuse it when it is not the
profile's, with a message naming both accounts. (The row shows that message
beside the field, and offers no way to keep the token as the other account).

A profile that records no GitHub account yet has nothing to compare with: name
the account with the token to have it checked, for example `blowhorn profile set
ada GH_USERNAME=ada GH_PERSONAL_ACCESS_TOKEN=<token>`. Without one, the token is
saved and every run asks you to record the account first. A token that was
stored before this check, or whose owner changed, is stopped by the same check
on every run: analytics, `source`, follow, star and amplify read or send nothing
for the profile, and `profile status --check-platform github` reports the
mismatch as an error so it shows up in setup.

A token the check cannot read at all, such as an expired one, is skipped with a
note while the app is connected. `blowhorn analytics --platform github` shows
which token read each profile in its summary's **Read with** column.

Setup names, for each organization the account belongs to, whether the app or
the token reads it. Run it after storing the token:

```bash
blowhorn profile status --profile ada --check-platform github
```

The token needs:

- **Classic token:** `public_repo`, or `repo` for private repositories.
- **Fine-grained token:** Metadata read, and Administration read on a
  repository for its traffic.

Reading a repository's visits and clones is the one read that needs more than
the account's own token: GitHub gives its traffic only to people with write
access to the repository ("for repositories that you have write access to" on
GitHub's traffic page). The token's account must have that access, and the
fine-grained permission GitHub names for both traffic calls is Administration
(read).

GitHub's page names no classic scope for them, so a classic token is judged by
what the answer says: Blowhorn reads the refusal's own
`x-accepted-oauth-scopes` and `x-oauth-scopes` headers, and a token that lacks
the accepted scope is reported as missing it, with the scopes it holds. A
fine-grained token carries no scope header, so Blowhorn reports the permission
GitHub names in `x-accepted-github-permissions`; with neither header it
reports GitHub's status and message as they are, since GitHub answers 404 for
a repository the token cannot see as well as for one that does not exist.

A repository the token cannot read fails its own row only.

Stars and release downloads need no more than the token's own access to the
repository. GitHub's pages for "Get stargazer count" and "Get repository star
history" name the fine-grained permission Metadata (read), and "List releases"
names Contents (read); for a public repository all three work without any token
permission. Blowhorn never lists stargazers, which GitHub limits to admins and
collaborators.

Blowhorn stores the token sealed in your Blowhorn account, like every other
credential, and never prints it.

## Hacker News

Store the login with `profile set`. The password is read from your
account; the username is only needed when you sign in with a password:

```bash
blowhorn profile set ada HN_USERNAME=<account> HN_PASSWORD=<password>
```

Or work from a **confirmed Chrome session**: if setup's Confirm step
found you signed in to Hacker News in a Chrome profile and you confirmed
it, the profile holds `HN_CHROME_SESSION` naming that Chrome profile
instead of a password, and runs use that session. Setup does not ask for
your username: a background session check reads it off the signed-in
page's header and records it when the profile has none yet. If the
session signs out, sign back in in Chrome, or store a password as above.

Check it landed, with the password shown only as set or not set:

```bash
blowhorn profile get ada
```

## Slack

Capture your signed-in web session into the profile's Slack credential in
your account, naming the workspace:

```bash
blowhorn profile auth --platform slack --profile ada --workspace acme.slack.com
```

The workspace opens in a tab of the profile's own Chrome. If you are not signed
in, sign in to Slack there; Blowhorn waits up to five minutes. It checks the
session with Slack and stores it under the workspace's name (`ACME_SLACK_XOXC_TOKEN`,
`ACME_SLACK_D_COOKIE` and the rest). No Slack app install is needed.

Omit `--workspace` to refresh every workspace already listed under
`slack_workspaces` in that credential.

When Slack signs you out, a post you run yourself captures the session again
the same way, once per run, and then sends. A scheduled post does not open
Chrome: it fails and names the `blowhorn profile auth` command to run.

## YouTube

A YouTube run goes through the YouTube Data API and opens no Google Chrome.
A profile needs two things: its channel's address, below, and, for any
real upload, comment, reply or like, the
[Data API consent](#give-the-youtube-data-api-consent). Without the
consent, a real run of those is refused with nothing sent, and a dry run
says so for each one. A Posts-tab post is refused in every real run, because the
Data API has no call for it
([What a real run refuses](/docs/reference/platforms/youtube/#what-a-real-run-refuses)).

The desktop app also offers **Turn on YouTube** on a profile's **Browser**
tab, and `blowhorn chrome open-profile ada --sign-in youtube` does the same
from Terminal: they let the extension reach YouTube in that Chrome profile,
and open YouTube there for you to sign in. No YouTube run of this version
uses that permission or sign-in, so you can skip it.

Give the profile its channel: the channel's address by ID, like
`https://www.youtube.com/channel/UC...`. YouTube shows the ID at
[youtube.com/account_advanced](https://www.youtube.com/account_advanced)
while you are signed in to the channel.

In the desktop app, paste it into **Channel address** on the same
**YouTube** row of the profile's **Browser** tab (**Find your channel ID**
opens that YouTube page). It saves when you leave the field. To change it
later, choose the profile's **YouTube** row on its **Accounts** tab, which
opens that field; empty the field to remove the channel. From Terminal:

```bash
blowhorn profile set ada YT_CHANNEL_URL=https://www.youtube.com/channel/UC...
```

A handle address (`https://www.youtube.com/@name`) is refused with the
reason, in the app and by `profile set`, and nothing is saved: it names no
channel ID, and Blowhorn never guesses which channel a handle means. A
profile that already holds a handle address reads **Needs channel ID** on its
**Accounts** tab; choose that row and paste the address by ID. Until the
profile has a channel, its YouTube activities are not eligible.

### Give the YouTube Data API consent

Analytics, and every real upload, comment, reply and like, need the
profile's own OAuth consent: without it, analytics skips the profile and a
real run of the others is refused with nothing sent. Uploads, comments, replies and likes through the Data
API are experimental and have not been live-verified. The consent is
given to your own Google Cloud OAuth client: Blowhorn ships none.

1. In the [Google Cloud console](https://console.cloud.google.com/), in a
   project of your own, enable the **YouTube Data API v3** and the
   **YouTube Analytics API**.
2. Set up the project's OAuth consent screen. While its publishing status
   is "Testing", add the Google account that owns the channel as a test
   user; Google then expires the consent after 7 days, so publish the app
   to keep it.
3. Create an OAuth client ID of type **Desktop app**, and store its ID and
   secret in the profile's credential:

   ```bash
   blowhorn profile set ada YT_OAUTH_CLIENT_ID=1234-abc.apps.googleusercontent.com YT_OAUTH_CLIENT_SECRET=GOCSPX-...
   ```

   In the desktop app, type them into **Client ID** and **Client secret**
   under **Google OAuth client**, on the YouTube row of the profile's
   **Browser** tab. Each saves when you leave its field, and neither is
   shown back: once both are stored the row reads **Stored in your Blowhorn
   account**, and **Change client** opens the fields again.

   Or set `BLOWHORN_YOUTUBE_OAUTH_CLIENT_ID` and
   `BLOWHORN_YOUTUBE_OAUTH_CLIENT_SECRET` in the environment for the next
   step; the consent stores them in the credential either way, because a
   consent refreshes only with the client that issued it.
4. Check that the client is found, opening nothing:

   ```bash
   blowhorn profile auth --platform youtube --profile ada --dry-run
   ```

5. Give the consent:

   ```bash
   blowhorn profile auth --platform youtube --profile ada
   ```

   Google's consent page opens in your default browser, starting with
   Google's account chooser. Choose the Google account, then the channel
   the profile records; the command prints that channel's address before
   the page opens. Allow access. Blowhorn waits up to five minutes for the
   answer on 127.0.0.1, then stores `YT_OAUTH_REFRESH_TOKEN` and
   `YT_OAUTH_SCOPES` in the profile's YouTube credential, with the client
   from step 3 when it came from the environment.

   A YouTube consent is given to one channel, and only Google's page
   chooses it. Before storing the consent, Blowhorn asks the Data API which
   channel it is for (one quota unit). When the profile records a channel
   and the consent is for another one, or for a Google account with no
   channel, nothing is stored: the run names the channel the consent
   reached and the one the profile records, so you can run the command
   again and choose the right one. When the profile records no channel yet,
   the consent is kept and the run names its channel, with the
   `blowhorn profile accounts --page` command that records it.

   If Google does not offer the channel you mean, the Google account you
   chose cannot reach it through the YouTube Data API. Sign in as the
   channel's owner, or as an owner or manager of its Brand Account. People
   added only under **Settings**, **Permissions** in YouTube Studio can
   manage the channel in Studio, but Google does not let them use it
   through the API.

   The browser tab then says **Consent given**. If the consent ran in Google
   Chrome with the Blowhorn extension installed, the tab closes itself a
   moment later. Anywhere else it stays open: close it, or choose **Return
   to Blowhorn** to bring the app forward.

   If you refuse, close the page or let the five minutes pass, nothing is
   stored; run the command again. A consent that was refused, or that could
   not be kept, says so on the tab. If storing the consent in your Blowhorn
   account failed, the tab says Blowhorn could not confirm that it was
   stored: it may be held, so run the command again.

   If your Blowhorn account does not accept YouTube connections yet,
   the summary says so and nothing is stored, and running the command again
   does not help until it does. In the rare case Blowhorn also cannot remove
   the credential it saved for that account, the summary names that
   credential instead; delete it from the Credentials page of your Blowhorn
   account. If Google grants only some of the access
   asked for, the summary names what is missing, and the calls that need it
   are refused.

In the desktop app, the same consent is **Give consent** under **Data API
consent** on the YouTube row of the profile's **Browser** tab. It runs the
command above, so Google's page opens in your default browser the same way.
Once the consent is kept, the app comes forward by itself, as it does after
you sign in to Blowhorn, and the row says what Google granted; when nothing
was stored, the row says why.

When the profile has no OAuth client, the row says so and Google's page does
not open: add the client ID and secret from step 3 on the same row, then
choose **Give consent** again. The client fields show only while no consent
is given, because a consent refreshes only with the client that issued it;
to change the client later, take the consent back first. Once a consent is
given, **Give again** runs the same consent and replaces the one stored, for
example to grant the access Google left out; it deletes nothing.

The consent is given for one profile at a time, and a scheduled run never
opens it.

### Take the YouTube Data API consent back

To stop Blowhorn using a profile's YouTube consent and delete what it read
with it:

1. Preview what would go, sending and deleting nothing:

   ```bash
   blowhorn profile auth --platform youtube --profile ada --revoke --dry-run
   ```

2. Take the consent back:

   ```bash
   blowhorn profile auth --platform youtube --profile ada --revoke
   ```

   Blowhorn revokes the refresh token at Google, deletes the YouTube channel
   and video figures it kept for that profile, and clears
   `YT_OAUTH_REFRESH_TOKEN` and `YT_OAUTH_SCOPES`. The summary counts the
   figures deleted. Other profiles' figures stay, and so does the OAuth
   client, so giving the consent again needs no setup.

In the desktop app, choose **Take back** under **Data API consent** on the
YouTube row of the profile's **Browser** tab, then **Take back consent**.

If Google cannot be reached or refuses, nothing is deleted or cleared; run
the command again. If the profile holds no consent, nothing is sent to
Google and any figures still kept for it are deleted, so running the command
twice is harmless. Removing Blowhorn's access at
[myaccount.google.com/permissions](https://myaccount.google.com/permissions)
also works: the next YouTube run that tries to refresh the token then
deletes the figures and forgets the consent.

[YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
set the deadlines (last updated 2026-11-06, read 2026-11-20). When Blowhorn
revokes the consent itself, III.D requires deletion as soon as possible and
within 7 calendar days, and the token to be revoked immediately; the command
above does both at once. When you revoke through Google's security settings
page, III.E.4 (via III.A.2.i) allows 30 calendar days to delete API data
accessed or stored pursuant to that consent; Blowhorn does this on the next
run that sees the revocation.

If the store is down or refuses the delete, the consent is kept, so the
command or the next run can try the deletion again. Blowhorn never forgets
the consent first and leaves readings behind. None of the consent, refresh or
revocation path has been live-checked against Google.

The daily check that deletes YouTube figures no longer allowed to be kept is
separate, and runs across the organization; see
[How long YouTube figures are kept](/docs/reference/platforms/youtube/#how-long-youtube-figures-are-kept).

## Instagram

Blowhorn posts to Instagram in your signed-in Google Chrome. A Business or
Creator account can instead publish through Instagram's Graph API with an
access token from Meta's Unified Login, which needs no browser and no
Facebook Page. Publishing is still being built: until it passes its live
check, Blowhorn publishes nothing to Instagram with the token, and the check
below runs only as a preview. The messages commands do use the token: a
`messages reply` sends a real reply (see [Reply to Instagram
messages](/docs/how-to/grow/reply-to-instagram-messages/)).

Store the account's numeric ID and its access token in the profile's
credential:

```bash
blowhorn profile set ada IG_USER_ID=17841400000000000 IG_ACCESS_TOKEN=EAAB...
```

A token made under Meta's older Instagram Login does not work here. The
account ID is the same number under both.

### Messages

To read message threads and reply, the token also needs the
`instagram_basic` and `instagram_manage_messages` permissions, and **Allow
access to messages** must be on in the Instagram app. If Meta refuses a
message call for a missing permission, connect the Instagram account again
with both permissions and store the new token with `profile set`. See
[Reply to Instagram messages](/docs/how-to/grow/reply-to-instagram-messages/).

### Comments

To read and answer comments on your own posts, the token needs the
`instagram_basic` and `instagram_manage_comments` permissions, plus
`instagram_manage_messages` for a private message to a commenter. If Meta
refuses a call for a missing permission, connect the Instagram account again
and store the new token with `profile set`. See
[Reply to Instagram comments](/docs/how-to/grow/reply-to-instagram-comments/).

### Check the Instagram access token

A Unified Login token has no expiry date, so there is nothing to renew.
It stops working when the account's owner removes Blowhorn from their
business portfolio's connected apps, or moves the Instagram account to
another business portfolio. To find out whether a stored token still
reaches its account:

1. See which profiles hold a token to check, sending nothing:

   ```bash
   blowhorn profile auth --platform instagram --profile ada --dry-run
   ```

2. Check it:

   ```bash
   blowhorn profile auth --platform instagram --profile ada
   ```

   Blowhorn sends the stored token to Meta once, reads which Instagram
   accounts it reaches, and confirms that `IG_USER_ID` is one of them.
   The summary names the account. Nothing is stored, and the token is
   never shown.

If the token no longer works, the summary gives Meta's reason. If it
reaches other accounts but not the one in `IG_USER_ID`, the summary says
so: correct `IG_USER_ID`, or connect the account again and store the new
token with `profile set`. If Meta says to slow down, Blowhorn stops for
the rest of that run and skips the profiles it had not reached yet.

`--profile all` checks every profile that holds `IG_ACCESS_TOKEN`;
`profile auth --all` leaves Instagram out. Until the Graph path passes its
live check, step 2 sends nothing and answers:

```text
blowhorn: profile auth cannot run this: a profile auth that signs in or stores a credential, before its live check is approved
```

### Like and unlike through Facebook Login

Instagram's like API (`POST` and `DELETE /<account id>/likes`) is served only
to Facebook Login, for a Business or Creator account linked to a Facebook
Page. It needs the `instagram_basic` and `instagram_manage_engagement`
permissions, and the second one reaches your own Meta app only after Meta's
App Review. Store the account's numeric ID and the token that connection
issues beside any Unified Login token:

```bash
blowhorn profile set ada IG_USER_ID=17841400000000000 IG_FB_ACCESS_TOKEN=EAAG...
```

Then like a post or comment by its Graph ID, and take it back with `--undo`:

```bash
blowhorn like --platform instagram --profile ada --target 17895695668004550 --dry-run
blowhorn like --platform instagram --profile ada --target 17895695668004550
blowhorn like --platform instagram --profile ada --comment-id 17999999999999999 --undo
```

Blowhorn sends one call per like. If Meta's answer cannot be read, the row
says `sent, outcome not read` and the like is never repeated. If Meta refuses
a post or comment, the run prints Meta's own words. Meta does not serve
Stories or private accounts, and more than 50 requests in 5 seconds locks the
account out for an hour, so Blowhorn paces its likes and stops the run on a
throttle answer. Your Risk Profile's caps (60 likes a day on Instagram) hold
every like.

A profile without this connection likes through your signed-in Chrome
instead: name the post by its Instagram address
(`--target https://www.instagram.com/p/<code>/`). That route cannot unlike,
and until its live check passes it needs `BLOWHORN_RUST_LIVE_LIKE=1`.

## Related

- [Map Blowhorn profiles to Chrome profiles](/docs/how-to/set-up/map-chrome-profiles/) - the
  mapping every browser sign-in opens in.
- [Post content](/docs/how-to/publish/post-content/) - publish once every platform
  is signed in.
- [Profile reference](/docs/reference/profiles/) - where each credential
  is stored.
- [Eligibility](/docs/explanation/eligibility/) - a credential is
  permission.
- [Requirements](/docs/reference/requirements/) - what each computer needs
