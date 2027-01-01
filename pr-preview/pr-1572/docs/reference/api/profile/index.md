# Profile API reference

> The Profile operations Blowhorn defines, with their request fields and responses.

These are the Profile operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Profile

### POST /cli/profile/accounts

List, map or unmap a profile's social accounts. An account is a Blowhorn

List, map or unmap a profile's social accounts. An account is a Blowhorn
connection on one platform; a profile acts through the accounts mapped to it, one
per platform, whoever owns them, so a person may keep several profiles and a brand
profile reaches the accounts mapped to it. --map replaces the profile's account on
that platform; --unmap leaves the connection itself intact. --page records the
account's own page on the account already mapped for that platform, which is where
the profile's handle is read from: Chrome profile discovery finds a sign-in, never a
LinkedIn /in/ name.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile accounts`, one property per parameter.

**Schema:** `ProfileAccountsRequest`

- `account_page`: `string`
  Record this account page (x.com/<handle>, linkedin.com/in/<name>, github.com/<login>, reddit.com/user/<name> or bsky.app/profile/<handle>) on the account mapped for its platform
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `map_connection`: `string`
  Map this connection id to the profile, replacing its account on that platform
- `name`: `string` (required)
  Profile name
- `pace`: `string`
  Pace of the random delays between 'blowhorn profile accounts' browser steps: a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `unmap_connection`: `string`
  Unmap this connection id from the profile; the connection is left intact
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

A profile's social accounts: the connections in your Blowhorn account mapped to it (one per platform)
and the organization's other platform connections it could map. `change` names what `--map`,
`--unmap` or `--page` did, and is null for a plain listing. A `page` change carries the
account page recorded (`url`) and whether anything was sent (`outcome`).

**Schema:** `ProfileAccountsResponse`

- `available`: `array of ProfileAccount` (required)
- `available[].id`: `string` (required)
- `available[].name`: `string | null` (required)
- `available[].owner`: `string | null` (required)
- `available[].platform`: `string` (required)
- `available[].status`: `string | null` (required)
- `available[].url`: `string | null` (required)
- `change`: `one of null, object` (required)
- `mapped`: `array of ProfileAccount` (required)
- `mapped[].id`: `string` (required)
- `mapped[].name`: `string | null` (required)
- `mapped[].owner`: `string | null` (required)
- `mapped[].platform`: `string` (required)
- `mapped[].status`: `string | null` (required)
- `mapped[].url`: `string | null` (required)
- `ok`: `any` (required)
- `profile`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileAccountsResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileAccountsResponse

- `available`: `array of ProfileAccount` (required)
- `available[].id`: `string` (required)
- `available[].name`: `string | null` (required)
- `available[].owner`: `string | null` (required)
- `available[].platform`: `string` (required)
- `available[].status`: `string | null` (required)
- `available[].url`: `string | null` (required)
- `change`: `one of null, object` (required)
- `mapped`: `array of ProfileAccount` (required)
- `mapped[].id`: `string` (required)
- `mapped[].name`: `string | null` (required)
- `mapped[].owner`: `string | null` (required)
- `mapped[].platform`: `string` (required)
- `mapped[].status`: `string | null` (required)
- `mapped[].url`: `string | null` (required)
- `ok`: `any` (required)
- `profile`: `string` (required)

### POST /cli/profile/auth

Refresh authentication/session state for one or more platforms.

Refresh authentication/session state for one or more platforms.

Supported platforms and authentication mechanisms:

  linkedin  - Browser session. Signed in by hand under the default
              extension launch mode; the automated login (see
              below) uses LI_USERNAME / LI_PASSWORD in the store.

  x         - Browser session. Signed in by hand under the default
              extension launch mode; the automated login (see
              below) uses X_USERNAME / X_PASSWORD in the store.

  reddit    - Browser session. Signed in by hand under the default
              extension launch mode; the automated login (see
              below) uses RDDT_USERNAME / RDDT_PASSWORD in the store.

  slack     - Hybrid: session credentials (xoxc token + d cookie)
              captured through the run's browser driver (the
              extension by default), saved to the profile's Slack
              credential in the store, and
              reused for direct API calls. No Slack app install
              required. Use --workspace <host> to capture a new
              workspace; omit it to refresh every workspace listed
              under 'slack_workspaces' in that credential. Use
              --mode paste for the legacy OAuth-token flow.

  bluesky   - No browser. Logs in to Bluesky with a handle and app
              password -- the same login every post makes -- and
              stores the pair only when Bluesky accepts it, so a
              refused credential is never saved. For one named
              profile in a terminal it asks for both (the stored
              handle is the default; a blank app password keeps the
              stored one); --handle and --app-password-stdin supply
              them without a prompt. Otherwise the stored pair is
              logged in with and nothing is written. --from-chrome
              makes the app password for you instead, from the
              bsky.app sign-in in the profile's Chrome profile, so
              there is nothing to paste. That sign-in must use your
              main password (full access), not an app password. The
              new password is stored only when Bluesky accepts it and
              it can reach direct messages, and it is never shown.
              With --dry-run it checks the sign-in and sends nothing.

  youtube   - No Chrome. Runs the YouTube Data API's OAuth consent
              that analytics and the experimental API upload, edit,
              playlist, comment and like paths use, for exactly one named
              profile. Google's consent page opens in your default
              browser, where you sign in and choose the channel
              yourself; Blowhorn waits up to five minutes for
              Google's answer on 127.0.0.1 and keeps the refresh
              token and the scopes Google granted in the profile's
              YouTube credential, with the OAuth client that issued
              them. The client is your own Google Cloud OAuth client
              (type Desktop app), read from the credential's
              YT_OAUTH_CLIENT_ID / YT_OAUTH_CLIENT_SECRET or else
              from BLOWHORN_YOUTUBE_OAUTH_CLIENT_ID /
              BLOWHORN_YOUTUBE_OAUTH_CLIENT_SECRET; Blowhorn ships
              none and never stores a password. A refused or
              abandoned consent stores nothing, a scheduled run never
              opens it, and --all does not include it. --revoke takes
              the consent back at once: it revokes the refresh token
              at Google, deletes that profile's stored YouTube
              analytics readings and clears YT_OAUTH_REFRESH_TOKEN /
              YT_OAUTH_SCOPES, keeping the OAuth client so a new
              consent needs no setup. Signing in to
              YouTube in Chrome for browser uploads is
              'blowhorn chrome open-profile <profile> --sign-in youtube'.

How LinkedIn, X and Reddit sign in depends on the launch mode:

  extension (the default) - a sign-in by hand that types nothing. The
              platform's signed-in page opens in your mapped Chrome
              profile, and a session that is already signed in is
              confirmed as it stands. Otherwise the sign-in page opens
              once and the run waits for you to sign in there.

  cdp (--chrome-launch cdp, or auto when your Chrome is ready to
              attach) - an automated login with the stored username
              and password, with fallback to manual browser entry.

  persistent (--chrome-launch persistent, or auto when your Chrome is
              not ready) - refused for profile auth, and nothing is
              signed in. Use the extension or cdp instead.

Use --profile all to refresh every profile in your organization after
applying any --exclude filters. The profiles are read from the store; a
store that cannot be reached is the named cause and exit 3.

With --headless nothing waits for a person, and Chrome is still never run
headless. Under the extension, LinkedIn, X and Reddit each answer that a
manual sign-in is needed, and nothing is signed in. With cdp only the
automated credential login is attempted and the manual browser
fallback is skipped.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile auth`, one property per parameter.

**Schema:** `ProfileAuthRequest`

- `all`: `boolean`
  Refresh every platform 'blowhorn profile auth' can log in to (linkedin, x, reddit, slack). Supersedes --platform: when --all is set the platform is ignored, whether you typed it or inherited it from BLOWHORN_PLATFORM or defaults.platform
  Default: false
- `app_password_stdin`: `boolean`
  Bluesky only, one named profile: read the app password from the first line of stdin, so it never reaches argv, the daily log or a prompt. A blank line is refused and nothing is written
  Default: false
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `from_chrome`: `boolean`
  Bluesky only, one named profile: turn Bluesky on by making an app password from the bsky.app sign-in in the profile's Chrome profile, so there is nothing to paste. That sign-in must use your main password (full access). With --dry-run it checks the sign-in and sends nothing. The password is never shown
  Default: false
- `handle`: `string`
  Bluesky only, one named profile: the handle to log in as (alice.bsky.social; a leading @ is dropped). Stored with the app password only when Bluesky accepts the login; omit it to use the stored handle
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `mode`: `string`
  Slack only: 'session' (default) captures xoxc/d via browser; 'paste' prompts for a User OAuth Token (xoxp-…) - requires app install.
- `pace`: `string`
  Pace of the random delays between 'blowhorn profile auth' browser steps: a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `revoke`: `boolean`
  YouTube only, one named profile: take the Data API consent back instead of giving it. Revokes the refresh token at Google, then deletes that profile's stored YouTube readings and clears YT_OAUTH_REFRESH_TOKEN and YT_OAUTH_SCOPES; the OAuth client stays. With no consent held nothing is sent to Google and the readings are still deleted, so running it twice is harmless
  Default: false
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  Slack only: capture session credentials for this workspace domain (e.g. 'mesheryio.slack.com'). Opens a browser window; sign in to Slack, and the xoxc token + d cookie are extracted. If omitted, all workspaces listed under 'slack_workspaces' in the profile's Slack credential in the store are refreshed.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints, per profile and platform, whether sign-in was refreshed (or would be, with `--dry-run`).
`ok` is false when any row failed, and the same document is printed on that path.
With `--from-chrome` the document also says what became of the Bluesky app password made from
bsky.app's sign-in in the profile's mapped Chrome profile (`ProfileAuthFromChrome`). No password
and no token is ever in it.

**Schema:** `ProfileAuthResponse`

**Variant:** ProfileAuthRows

- `dry_run`: `boolean` (required)
- `failed`: `array of ProfileAuthRow` (required)
- `failed[].detail`: `string`
  What was read or stored, never a secret.
- `failed[].platform`: `string` (required)
- `failed[].profile`: `string` (required)
- `failed[].status`: `string` (required)
  A short outcome such as ok, would refresh, revoked (a YouTube consent taken back with --revoke) or a failure with its reason in parentheses.
- `ok`: `boolean` (required)
- `rows`: `array of ProfileAuthRow` (required)
- `rows[].detail`: `string`
  What was read or stored, never a secret.
- `rows[].platform`: `string` (required)
- `rows[].profile`: `string` (required)
- `rows[].status`: `string` (required)
  A short outcome such as ok, would refresh, revoked (a YouTube consent taken back with --revoke) or a failure with its reason in parentheses.

**Variant:** ProfileAuthFromChrome

- `dry_run`: `boolean` (required)
- `failed`: `array of ProfileAuthRow` (required)
- `failed[].detail`: `string`
  What was read or stored, never a secret.
- `failed[].platform`: `string` (required)
- `failed[].profile`: `string` (required)
- `failed[].status`: `string` (required)
  A short outcome such as ok, would refresh, revoked (a YouTube consent taken back with --revoke) or a failure with its reason in parentheses.
- `handle`: `string | null` (required)
  The Bluesky account the profile is for, without a leading @; null when none is known.
- `name`: `string`
  The app password's name on the account, once one was asked for.
- `ok`: `boolean` (required)
- `outcome`: `BlueskyFromSessionOutcome` (required)
  What became of a Bluesky app password made from bsky.app's sign-in in a Chrome profile.
  `created`: an app password with direct message access was made, signed in with, checked
  against direct messages and stored. `refused`: nothing is kept (Bluesky refused, or the new
  password did not sign in, reach direct messages or store, and was deleted again).
  `created_not_read`: the answer to making it was lost; `reason` says what the check after it
  found. `not_eligible`: refused before anything was sent (no Chrome profile to read, bsky.app
  signed out, signed in with an app password or as another account, or its sign-in needs
  bsky.app opened once). `would_create`: a dry run that passed every check.
  Allowed values: ["created","refused","created_not_read","not_eligible","would_create"]
- `reason`: `string`
  Why nothing was kept, and what to do next, in Blowhorn's own words; never the server's.
- `rows`: `array of ProfileAuthRow` (required)
- `rows[].detail`: `string`
  What was read or stored, never a secret.
- `rows[].platform`: `string` (required)
- `rows[].profile`: `string` (required)
- `rows[].status`: `string` (required)
  A short outcome such as ok, would refresh, revoked (a YouTube consent taken back with --revoke) or a failure with its reason in parentheses.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileAuthResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileAuthResponse


### POST /cli/profile/create

Create a profile in your organization on Blowhorn.

Create a profile in your organization on Blowhorn.
It reads a JSON document on stdin (--payload-stdin) holding the fields a person sets:
name (required), description and userId. userId is the organization member the
profile represents, as `blowhorn org members` lists them; leave it out for a brand.
Blowhorn adds the organization, and you own the profile. The name must be
handle-shaped (lowercase letters, digits, '-' or '_') and not one another profile
uses. Any other key is refused, every refusal comes before anything is sent, and
--dry-run makes the same checks and sends nothing. No folder is created and no email
is looked up.

#### Request body

**Required.**

**Content type:** `application/json`

The JSON document `profile create --payload-stdin` and `profile update --payload-stdin`
read: the v1beta3 `ProfilePayload` fields a person sets. Blowhorn adds `organizationId`;
`owner` and `metadata` are never taken from this document. Any other key is refused. On
an update the document is the whole of these fields: a `description` left out is cleared
and a `userId` left out makes the profile a brand.

**Schema:** `ProfilePayloadStdinRequest`

- `description`: `string`
  What the profile is for. Blank is the same as left out.
- `name`: `string` (required)
  The profile's name, handle-shaped: lowercase letters, digits, `-` or `_`, starting with a
  letter or digit, at most 64 characters, never `all`, and not a name another visible profile uses. Trimmed and
  lowercased before it is checked.
- `userId`: `string (uuid) | null`
  The member of the organization the profile represents, as `org members` lists them. Null or left out for a brand.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `profile create --payload-stdin` did: the person-set fields it sent (or, with
--dry-run, would send) to `createProfile`, and the profile Blowhorn answered with.
`profile` is null on a dry run, which sends nothing.

**Schema:** `ProfileCreateResponse`

- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `payload`: `object` (required)
  The document after it was trimmed and normalized; a blank description or userId is left out.
- `payload.description`: `string`
- `payload.name`: `string` (required)
- `payload.userId`: `string`
- `profile`: `one of null, ProfileListItem` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileCreateResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileCreateResponse

- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `payload`: `object` (required)
  The document after it was trimmed and normalized; a blank description or userId is left out.
- `payload.description`: `string`
- `payload.name`: `string` (required)
- `payload.userId`: `string`
- `profile`: `one of null, ProfileListItem` (required)

### POST /cli/profile/current

Show the active profile after resolving CLI, env, and config defaults.

Show the active profile after resolving CLI, env, and config defaults.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile current`, one property per parameter.

**Schema:** `ProfileCurrentRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn profile current' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile current' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The profile this run resolved, the same name `blowhorn profile current` prints as a line.

**Schema:** `ProfileCurrentResponse`

- `ok`: `any` (required)
- `profile`: `string` (required)
  The resolved profile name.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileCurrentResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileCurrentResponse

- `ok`: `any` (required)
- `profile`: `string` (required)
  The resolved profile name.

### POST /cli/profile/delete

Delete a profile in your organization, named by its name or its id: Blowhorn asks

Delete a profile in your organization, named by its name or its id: Blowhorn asks
your Blowhorn account to delete it, its accounts are unlinked, and the accounts
themselves are kept. Nothing on this computer is moved or removed. A profile your
organization does not list is refused. Needs the store: unreachable is exit 3 and
nothing is deleted. Requires --yes; --dry-run asks nothing and deletes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile delete`, one property per parameter.

**Schema:** `ProfileDeleteRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  The profile's name, or its id as profile list prints it
- `pace`: `string`
  Accepted by 'blowhorn profile delete' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile delete' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `yes`: `boolean`
  Confirm the delete; without it the command refuses and exits 1
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints whether the profile was deleted in your organization (`deleteProfile`): its accounts are
unlinked and the accounts themselves kept. `name` is the deleted profile's name, also when it was
named by its id. Nothing on this computer is moved or removed. With `--dry-run` nothing is asked
and nothing is deleted.

**Schema:** `ProfileDeleteResponse`

- `deleted`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `name`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileDeleteResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileDeleteResponse

- `deleted`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `name`: `string` (required)
- `ok`: `any` (required)

### POST /cli/profile/get

Print one profile as your Blowhorn account holds it: its id, description and the

Print one profile as your Blowhorn account holds it: its id, description and the
person it represents, the accounts mapped to it, and which fields each platform's
credential holds, every one shown as {"set": true}. No credential value is ever
printed, in JSON or in the table. A store that cannot be reached is the named
cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile get`, one property per parameter.

**Schema:** `ProfileGetRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  Profile name
- `pace`: `string`
  Accepted by 'blowhorn profile get' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile get' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

One profile as Blowhorn holds it: the profile, the accounts mapped to it, and which fields
each platform's credential holds. A credential field is only ever `{"set": true}`; its value is
never printed.

**Schema:** `ProfileGetResponse`

- `accounts`: `one of null, array of ProfileAccount` (required)
  The accounts mapped to the profile; null when they could not be read.
- `accounts_error`: `string | null` (required)
  Why the accounts could not be read; null when they were.
- `credentials`: `one of null, object` (required)
  Platform to the credential fields it holds, each `{"set": true}`; null when the credentials could not be read.
- `credentials_read`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `credentials_read.available`: `boolean` (required)
- `credentials_read.error`: `string | null` (required)
- `ok`: `any` (required)
- `profile`: `ProfileListItem` (required)
  One v1beta3 profile as Blowhorn prints it: its identity, the fields a person sets, and the
  person it represents, read from the organization's members. `person` is null for a brand
  (no `userId`) and for a represented user who is not a member Blowhorn can read.
- `profile.description`: `string` (required)
- `profile.id`: `string` (required)
  The Cloud profile id, Blowhorn's identity for the profile.
- `profile.name`: `string` (required)
  The profile's name, what `--profile` takes.
- `profile.owner`: `string | null` (required)
- `profile.ownerDisplay`: `object`
  How the profile's owner (`owner`) is shown: the organization member's name (first and last,
  never the email) and photo (`User.avatarUrl`). Left out when `owner` names nobody the members
  list holds.
- `profile.ownerDisplay.name`: `string` (required)
- `profile.ownerDisplay.photoUrl`: `string | null` (required)
- `profile.person`: `one of null, object` (required)
- `profile.userId`: `string | null` (required)
  The member the profile represents; null for a brand.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileGetResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileGetResponse

- `accounts`: `one of null, array of ProfileAccount` (required)
  The accounts mapped to the profile; null when they could not be read.
- `accounts_error`: `string | null` (required)
  Why the accounts could not be read; null when they were.
- `credentials`: `one of null, object` (required)
  Platform to the credential fields it holds, each `{"set": true}`; null when the credentials could not be read.
- `credentials_read`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `credentials_read.available`: `boolean` (required)
- `credentials_read.error`: `string | null` (required)
- `ok`: `any` (required)
- `profile`: `ProfileListItem` (required)
  One v1beta3 profile as Blowhorn prints it: its identity, the fields a person sets, and the
  person it represents, read from the organization's members. `person` is null for a brand
  (no `userId`) and for a represented user who is not a member Blowhorn can read.
- `profile.description`: `string` (required)
- `profile.id`: `string` (required)
  The Cloud profile id, Blowhorn's identity for the profile.
- `profile.name`: `string` (required)
  The profile's name, what `--profile` takes.
- `profile.owner`: `string | null` (required)
- `profile.ownerDisplay`: `object`
  How the profile's owner (`owner`) is shown: the organization member's name (first and last,
  never the email) and photo (`User.avatarUrl`). Left out when `owner` names nobody the members
  list holds.
- `profile.ownerDisplay.name`: `string` (required)
- `profile.ownerDisplay.photoUrl`: `string | null` (required)
- `profile.person`: `one of null, object` (required)
- `profile.userId`: `string | null` (required)
  The member the profile represents; null for a brand.

### POST /cli/profile/list

List the profiles your organization holds in your Blowhorn account: each profile's name, description, and the person it represents (none for a brand). This is the list every command selects profiles from; a folder on this computer does not add a profile to it. One read of the profiles and one of your organization's members; a store that cannot be reached is the named cause and exit 3.

List the profiles your organization holds in your Blowhorn account: each profile's name, description, and the person it represents (none for a brand). This is the list every command selects profiles from; a folder on this computer does not add a profile to it. One read of the profiles and one of your organization's members; a store that cannot be reached is the named cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile list`, one property per parameter.

**Schema:** `ProfileListRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn profile list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The organization's profiles as Blowhorn lists them (`getProfiles`), the list every
command selects profiles from. Each item is the v1beta3 profile's identity and the person it
represents, read from the organization's members in one pass.

**Schema:** `ProfileListResponse`

- `count`: `integer` (required)
- `ok`: `any` (required)
- `profiles`: `array of ProfileListItem` (required)
- `profiles[].description`: `string` (required)
- `profiles[].id`: `string` (required)
  The Cloud profile id, Blowhorn's identity for the profile.
- `profiles[].name`: `string` (required)
  The profile's name, what `--profile` takes.
- `profiles[].owner`: `string | null` (required)
- `profiles[].ownerDisplay`: `object`
  How the profile's owner (`owner`) is shown: the organization member's name (first and last,
  never the email) and photo (`User.avatarUrl`). Left out when `owner` names nobody the members
  list holds.
- `profiles[].ownerDisplay.name`: `string` (required)
- `profiles[].ownerDisplay.photoUrl`: `string | null` (required)
- `profiles[].person`: `one of null, object` (required)
- `profiles[].userId`: `string | null` (required)
  The member the profile represents; null for a brand.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileListResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileListResponse

- `count`: `integer` (required)
- `ok`: `any` (required)
- `profiles`: `array of ProfileListItem` (required)
- `profiles[].description`: `string` (required)
- `profiles[].id`: `string` (required)
  The Cloud profile id, Blowhorn's identity for the profile.
- `profiles[].name`: `string` (required)
  The profile's name, what `--profile` takes.
- `profiles[].owner`: `string | null` (required)
- `profiles[].ownerDisplay`: `object`
  How the profile's owner (`owner`) is shown: the organization member's name (first and last,
  never the email) and photo (`User.avatarUrl`). Left out when `owner` names nobody the members
  list holds.
- `profiles[].ownerDisplay.name`: `string` (required)
- `profiles[].ownerDisplay.photoUrl`: `string | null` (required)
- `profiles[].person`: `one of null, object` (required)
- `profiles[].userId`: `string | null` (required)
  The member the profile represents; null for a brand.

### POST /cli/profile/set

Store KEY=VALUE pairs on a profile: its platform credentials and its run settings.

Store KEY=VALUE pairs on a profile: its platform credentials and its run settings.
A platform key (LI_*, X_*, RDDT_*, HN_*, SLACK_*, BLUESKY_*, GH_*, YT_*, IG_*, FB_*,
TIKTOK_*, slack_workspaces and the <WORKSPACE>_SLACK_* session keys) is stored in that
platform's credential in the store, where runs read it. A run setting (Risk Profile,
Risk Profile By Platform, Daily Caps, Quiet Hours, Quiet Hours Time Zone) is stored in
the profile's settings in your Blowhorn account, and a value a run could not read is
refused. A blank value clears a key. Any other key is refused, and every refusal comes
before anything is sent. Nothing is written to a file. The output names the keys that
changed and never echoes a value.
Replacing a credential an API check judges (GH_TOKEN, the Bluesky handle or app
password, a Slack token or captured session) sets that platform back to not
checked in profile status until the next check, because each such check records
which credential it judged. A browser platform's check is about its saved session
and stays.

A profile is created with profile create, and who it represents changes with
profile update.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile set`, one property per parameter.

**Schema:** `ProfileSetRequest`

- `assignments`: `array of string`
  KEY=VALUE pairs to write (slack_workspaces takes a comma-delimited list)
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  Profile name
- `pace`: `string`
  Accepted by 'blowhorn profile set' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile set' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints which keys `profile set` stored (names only, never values): platform credential keys in
the store, and run settings in the profile's `metadata`. With `--dry-run` it prints only the
plan.

**Schema:** `ProfileSetResponse`

**Variant:** ProfileSetDryRun

- `dry_run`: `any` (required)
- `keys`: `array of string` (required)
- `name`: `string` (required)
- `ok`: `any` (required)

**Variant:** ProfileSetWritten

- `changed_keys`: `array of string` (required)
  The keys whose stored value changed.
- `name`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileSetResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileSetResponse


### POST /cli/profile/status

Report what each profile in your organization is set up for: the platforms it holds

Report what each profile in your organization is set up for: the platforms it holds
an account for (credential key names only -- values are never printed), the browser
session directory and its last-modified time, whether another blowhorn process holds
its lock, the last recorded session check, and whether the profile is excluded by
default. The profiles are your organization's list in your Blowhorn account, read
once; a store that cannot be reached is the named cause and exit 3. No browser and
no platform network by default: accounts are read from the store's credentials,
once for every profile, with the person each profile represents. A credential read
the store fails leaves every account unknown and is named on a Credentials: line,
not fatal, and a check made then skips every platform and keeps its last results.
With --json each platform also carries account_status: the status of the
profile's account in your Blowhorn account (connected, disconnected, ...), read
once for every profile, or null when none is mapped.

--check-sessions runs a read-only probe per configured platform (LinkedIn, X and
Reddit open the saved session in a background window and look for the signed-in
page; GitHub,
Bluesky and Slack call their APIs) and records the result in the profile's
session_status.json under data/accounts/<user id>/cache/profiles/ (signed out:
data/machine/cache/profiles/), and records a LinkedIn, X or Reddit sign-in it
finds (or one that ended) on the profile's account in your Blowhorn
account. It never logs in, never types a
credential, and reports 'busy' instead of waiting when a session is in use.
--check-platform runs that same probe for one platform only and leaves every
other platform's recorded result alone; --check-platform github checks the
profile's GitHub token in the store against GitHub (the login it signs in as,
its scopes and what they lack) with no browser at all.
--roster additionally reads the profiles roster from the store to show which
platforms each profile has a handle for; a store that cannot be reached is
the named cause and exit 3, and a roster that reads empty or cannot be read
is reported on a Roster: line, not fatal.
--chrome additionally reads this machine's Chrome profile mappings from the
store, once, and Chrome's own profile list, and adds a Chrome column: the
mapped Chrome profile directory and whether the name and account recorded
when it was mapped still match (drift, missing, unknown). A mapping is
identity, never permission. A Chrome profile list that cannot be read is
reported on a Chrome: line, not fatal.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile status`, one property per parameter.

**Schema:** `ProfileStatusRequest`

- `check_platform`: `string`
  Run the --check-sessions probe for this one platform only (implies --check-sessions) and leave the other platforms' recorded results as they are. One of: linkedin, x, reddit, hn, slack, bluesky, github; github, bluesky and slack are API calls and open no browser. Unlike --platform it is never read from BLOWHORN_PLATFORM or defaults.platform, so a default cannot narrow a check nobody asked to narrow
- `check_sessions`: `boolean`
  Probe each configured platform's saved session read-only (in a background browser window unless --headed) and record the result in the profile's session_status.json under data/accounts/<user id>/cache/profiles/ (data/machine/cache/profiles/ when signed out); never logs in, and reports 'busy' instead of waiting for a session another blowhorn process is using
  Default: false
- `chrome`: `boolean`
  Read this machine's Chrome profile mappings from the store and Chrome's profile list, and add a Chrome column: the mapped directory and whether its recorded name and account still match. Opens no browser; a store that cannot be reached is the named cause and exit 3
  Default: false
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn profile status' browser steps: a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `roster`: `boolean`
  Also read the profiles roster from the store and report which platforms each profile has a handle for. Needs the store: a store that cannot be reached is the named cause and exit 3; a roster that reads empty or cannot be read is reported on a Roster: line, not fatal
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the status board: for each profile its identity, roster membership, per-platform credential,
browser-session, last-check and Cloud account facts. A check records each LinkedIn, X and Reddit
verdict on the profile's Cloud account (connected, or disconnected when the sign-in ended). With `--check-sessions` or `--check-platform` it probes first.

**Schema:** `ProfileStatusResponse`

- `account_errors`: `array of string` (required)
  One sentence per checked sign-in the store refused to record; empty without a check.
- `accounts`: `AvailabilityStatus` (required)
  Whether each profile's accounts in your Blowhorn account were read; false with no error for a store that keeps no accounts.
- `accounts.available`: `boolean` (required)
- `accounts.error`: `string | null` (required)
- `checked_platforms`: `array of string` (required)
  The platforms this run probed; empty for a read without a check.
- `checked_sessions`: `boolean` (required)
- `chrome`: `object` (required)
- `chrome.available`: `boolean` (required)
- `chrome.error`: `string | null` (required)
- `chrome.host`: `string | null` (required)
- `count`: `integer` (required)
- `credentials`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `credentials.available`: `boolean` (required)
- `credentials.error`: `string | null` (required)
- `excluded_by_default`: `array of string` (required)
- `generated_at`: `string` (required)
- `ok`: `any` (required)
- `people`: `AvailabilityStatus` (required)
  Whether the people the profiles represent were read, one read for every profile.
- `people.available`: `boolean` (required)
- `people.error`: `string | null` (required)
- `profiles`: `array of ProfileStatusEntry` (required)
- `profiles[].chrome`: `one of ProfileChromeEntry, null` (required)
  The Chrome mapping, only with `--chrome`; null for an unmapped profile or when nothing was read.
- `profiles[].display_name`: `string` (required)
  The full name of the member the profile represents; empty for a brand, or when the people could not be read.
- `profiles[].email`: `string` (required)
  The email of the member the profile represents; empty for a brand, or when the people could not be read.
- `profiles[].excluded_by_default`: `boolean` (required)
  True when the default exclude list leaves the profile out of `--profile all`.
- `profiles[].in_roster`: `boolean | null` (required)
  Null when the roster could not be read.
- `profiles[].last_check_at`: `string | null` (required)
- `profiles[].last_check_error`: `string | null` (required)
- `profiles[].name`: `string` (required)
- `profiles[].platforms`: `object` (required)
  Every platform a profile's status reports (engine/blowhorn/store/credentials.py STATUS_PLATFORMS) to its status; all eight are always present. youtube's account is the channel YT_CHANNEL_URL names, and no check reads it.
- `profiles[].platforms.bluesky`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.github`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.hn`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.linkedin`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.reddit`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.slack`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.x`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.youtube`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].roster_full_name`: `string` (required)
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileStatusResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileStatusResponse

- `account_errors`: `array of string` (required)
  One sentence per checked sign-in the store refused to record; empty without a check.
- `accounts`: `AvailabilityStatus` (required)
  Whether each profile's accounts in your Blowhorn account were read; false with no error for a store that keeps no accounts.
- `accounts.available`: `boolean` (required)
- `accounts.error`: `string | null` (required)
- `checked_platforms`: `array of string` (required)
  The platforms this run probed; empty for a read without a check.
- `checked_sessions`: `boolean` (required)
- `chrome`: `object` (required)
- `chrome.available`: `boolean` (required)
- `chrome.error`: `string | null` (required)
- `chrome.host`: `string | null` (required)
- `count`: `integer` (required)
- `credentials`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `credentials.available`: `boolean` (required)
- `credentials.error`: `string | null` (required)
- `excluded_by_default`: `array of string` (required)
- `generated_at`: `string` (required)
- `ok`: `any` (required)
- `people`: `AvailabilityStatus` (required)
  Whether the people the profiles represent were read, one read for every profile.
- `people.available`: `boolean` (required)
- `people.error`: `string | null` (required)
- `profiles`: `array of ProfileStatusEntry` (required)
- `profiles[].chrome`: `one of ProfileChromeEntry, null` (required)
  The Chrome mapping, only with `--chrome`; null for an unmapped profile or when nothing was read.
- `profiles[].display_name`: `string` (required)
  The full name of the member the profile represents; empty for a brand, or when the people could not be read.
- `profiles[].email`: `string` (required)
  The email of the member the profile represents; empty for a brand, or when the people could not be read.
- `profiles[].excluded_by_default`: `boolean` (required)
  True when the default exclude list leaves the profile out of `--profile all`.
- `profiles[].in_roster`: `boolean | null` (required)
  Null when the roster could not be read.
- `profiles[].last_check_at`: `string | null` (required)
- `profiles[].last_check_error`: `string | null` (required)
- `profiles[].name`: `string` (required)
- `profiles[].platforms`: `object` (required)
  Every platform a profile's status reports (engine/blowhorn/store/credentials.py STATUS_PLATFORMS) to its status; all eight are always present. youtube's account is the channel YT_CHANNEL_URL names, and no check reads it.
- `profiles[].platforms.bluesky`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.github`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.hn`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.linkedin`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.reddit`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.slack`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.x`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].platforms.youtube`: `ProfilePlatformStatus` (required)
  What `profile status` knows of one profile on one platform: whether it holds credentials (null when
  the store could not answer), the names of the credential keys present (never their values), the
  browser session on disk and whether a process holds it, roster membership, the last check, and the
  status of the profile's mapped account in your Blowhorn account.
- `profiles[].roster_full_name`: `string` (required)
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)

### POST /cli/profile/switch

Set a profile as the default profile in global config. The profile must be in your organization's list, read from the store; a store that cannot be reached is the named cause and exit 3.

Set a profile as the default profile in global config. The profile must be in your organization's list, read from the store; a store that cannot be reached is the named cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile switch`, one property per parameter.

**Schema:** `ProfileSwitchRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  Profile name to set as default
- `pace`: `string`
  Accepted by 'blowhorn profile switch' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile switch' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The profile `blowhorn profile switch` would make the default, or has made
the default. `dry_run` is true when `--dry-run` was given and nothing was written.

**Schema:** `ProfileSwitchResponse`

- `dry_run`: `boolean` (required)
  Whether this was a preview and nothing was written.
- `ok`: `any` (required)
- `profile`: `string` (required)
  The profile name to switch to, folded to lower case.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileSwitchResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileSwitchResponse

- `dry_run`: `boolean` (required)
  Whether this was a preview and nothing was written.
- `ok`: `any` (required)
- `profile`: `string` (required)
  The profile name to switch to, folded to lower case.

### POST /cli/profile/update

Replace the fields a person sets on one profile.

Replace the fields a person sets on one profile.
The profile is named by its name or its id, and the fields come from the JSON
document on stdin (--payload-stdin): name (required), description and userId. The
document is the whole of them: a description left out is cleared, and a userId left
out makes the profile a brand that represents nobody. The profile's run settings
(Risk Profile, caps, quiet hours) are read just before the write and sent back as
they are, and its owner is unchanged. The same refusals as `profile create` apply,
a rename onto another profile's name included; --dry-run sends nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The JSON document `profile create --payload-stdin` and `profile update --payload-stdin`
read: the v1beta3 `ProfilePayload` fields a person sets. Blowhorn adds `organizationId`;
`owner` and `metadata` are never taken from this document. Any other key is refused. On
an update the document is the whole of these fields: a `description` left out is cleared
and a `userId` left out makes the profile a brand.

**Schema:** `ProfilePayloadStdinRequest`

- `description`: `string`
  What the profile is for. Blank is the same as left out.
- `name`: `string` (required)
  The profile's name, handle-shaped: lowercase letters, digits, `-` or `_`, starting with a
  letter or digit, at most 64 characters, never `all`, and not a name another visible profile uses. Trimmed and
  lowercased before it is checked.
- `userId`: `string (uuid) | null`
  The member of the organization the profile represents, as `org members` lists them. Null or left out for a brand.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `profile update --payload-stdin` did: the person-set fields it sent (or, with
--dry-run, would send) to `updateProfile`, and the profile Blowhorn answered with.
`profile` is null on a dry run, which sends nothing.

**Schema:** `ProfileUpdateResponse`

- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `payload`: `object` (required)
  The document after it was trimmed and normalized; a blank description or userId is left out.
- `payload.description`: `string`
- `payload.name`: `string` (required)
- `payload.userId`: `string`
- `profile`: `one of null, ProfileListItem` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileUpdateResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileUpdateResponse

- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `payload`: `object` (required)
  The document after it was trimmed and normalized; a blank description or userId is left out.
- `payload.description`: `string`
- `payload.name`: `string` (required)
- `payload.userId`: `string`
- `profile`: `one of null, ProfileListItem` (required)

### POST /cli/profile/verify

Check a Bluesky app password or a GitHub token without storing it.

Check a Bluesky app password or a GitHub token without storing it.

This does not write to a profile. Bluesky is checked by logging in the same way a post does; GitHub is checked by asking GitHub who the token is for. The document reports the outcome (ok, wrong_account, rejected, or unreachable) and, when the platform accepted the secret, the handle it signed in as. Use --expected-handle to compare that handle to one you already have. With --dry-run the flags and the secret are validated and nothing is sent to the platform.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn profile verify`, one property per parameter.

**Schema:** `ProfileVerifyRequest`

- `app_password_stdin`: `boolean`
  Bluesky only: read the app password from the first line of stdin, so it never reaches argv, the daily log or a prompt. Required for a Bluesky check. A blank line is refused and nothing is written
  Default: false
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `expected_handle`: `string`
  Handle or login you expect this secret to sign in as (a leading @ is dropped). When the platform signs in as someone else, the outcome is wrong_account
- `handle`: `string`
  Bluesky only: the handle or email to log in as (alice.bsky.social; a leading @ is dropped). Required for a Bluesky check
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn profile verify' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn profile'. One of: bluesky, linkedin, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn profile verify' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `token_stdin`: `boolean`
  GitHub only: read the token from the first line of stdin, so it never reaches argv, the daily log or a prompt. Required for a GitHub check. A blank line is refused and nothing is written
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The result of checking a Bluesky app password or a GitHub token without
storing it, or a `--dry-run` preview that validates the flags and sends
nothing. `ok` is true only when `outcome` is `ok`, or when the call is a
dry run. For a completed check, `observed_handle` is the handle or login the
platform signed in as, and is present only when the platform accepted the
secret. `expected_handle` is present only when one was supplied. `code` is
the registered moniker for a completed check that is not `ok`. A Bluesky
app password that signs in as the expected account must also reach direct
messages: one that cannot is `rejected` with `ErrCredentialNoDirectMessages`.

**Schema:** `ProfileVerifyResponse`

**Variant:** ProfileVerifyCheck

- `code`: `string`
  Registered moniker when outcome is not ok.
  Allowed values: ["ErrCredentialRejected","ErrCredentialNoDirectMessages","ErrCredentialWrongAccount","ErrCredentialUnreachable"]
- `detail`: `string` (required)
  A short sentence a person can act on. Never the secret, never a command line.
- `expected_handle`: `string`
  Handle or login that was supplied for comparison, with no leading @.
- `observed_handle`: `string`
  Handle or login the platform signed in as, with no leading @.
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["ok","wrong_account","rejected","unreachable"]
- `platform`: `string` (required)
  Allowed values: ["bluesky","github"]

**Variant:** ProfileVerifyDryRun

- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `platform`: `string` (required)
  Allowed values: ["bluesky","github"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ProfileVerifyResponse`

**Variant:** Problem

- `code`: `string`
  A stable machine-readable cause, where the command names one. `blowhorn-engine-1028` is the
  front door's refusal of a command this build does not answer (the Windows engine today): a
  caller shows it as not available here and offers no retry.
- `details`: `any`
  Structured context for the cause, where the command has any.
- `error`: `string` (required)
  The cause, as one sentence a person can act on.
- `ok`: `any` (required)

**Variant:** ProfileVerifyResponse


