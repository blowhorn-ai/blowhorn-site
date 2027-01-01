# Auth API reference

> The Auth operations Blowhorn defines, with their request fields and responses.

These are the Auth operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Auth

### POST /cli/auth/anonymous-usage-stats

Show or set whether your account shares anonymous usage data for product improvement.

Show or set whether your account shares anonymous usage data for product improvement.

Reads and writes anonymousUsageStats in your Blowhorn account's preferences (GET /api/identity/users/profile, PUT /api/identity/users/preferences with that one field, so no other preference changes). It belongs to the account, so every computer you use Blowhorn on follows it. Not set reads as on. Usage data is anonymous counts of what Blowhorn does; it never carries a post's text, a message, a credential or the contents of a page Blowhorn drives. Failure reports are a separate setting in the desktop app. With no flag it reads your account and always exits 0: signed out or unreachable, it reports the setting last read for this account (or on) and says why. --on and --off save the setting and exit 1 when your account cannot be written. --dry-run reads and sends nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth anonymous-usage-stats`, one property per parameter.

**Schema:** `AuthAnonymousUsageStatsRequest`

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
  Accepted by 'blowhorn auth anonymous-usage-stats' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth anonymous-usage-stats' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `usage_off`: `boolean`
  Stop sharing anonymous usage data (saved to your account).
  Default: false
- `usage_on`: `boolean`
  Share anonymous usage data for product improvement (saved to your account).
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What auth anonymous-usage-stats prints with --json: whether your account shares anonymous usage data for product improvement, the anonymousUsageStats preference as stored, and where the value came from. Not set reads as on. With --on or --off, written says the setting was saved to your Blowhorn account; a write that fails prints ok false and the reason. With --dry-run and --on or --off, nothing is sent: written is false, dry_run is true and would_set is the value that would have been written.

**Schema:** `AuthAnonymousUsageStatsResponse`

**Variant:** object

- `account`: `boolean | null` (required)
  The anonymousUsageStats account preference, or null when it is not set.
- `account_error`: `string | null` (required)
  Why your account could not be read; account is then the value last read for this account, or null.
- `anonymousUsageStats`: `boolean` (required)
  Whether usage data may be shared. True unless the account says false.
- `dry_run`: `any`
  Present only with --dry-run and --on or --off; nothing was sent.
- `ok`: `any` (required)
- `source`: `string` (required)
  account when the account holds a value, default when it is not set (or could not be read and nothing was cached).
  Allowed values: ["account","default"]
- `would_set`: `boolean`
  Present only with --dry-run; the anonymousUsageStats value --on or --off would have written.
- `written`: `boolean` (required)

**Variant:** object

- `error`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthAnonymousUsageStatsResponse`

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

**Variant:** AuthAnonymousUsageStatsResponse


### POST /cli/auth/login

Sign in to Blowhorn at https://cloud.blowhorn.ai in your browser.

Sign in to Blowhorn at https://cloud.blowhorn.ai in your browser.

Opens https://cloud.blowhorn.ai, where you sign in or create an account and allow the Blowhorn app, then returns here and keeps the token in the macOS Keychain (elsewhere a file only you can read beside cloud.yaml). It uses Blowhorn's native client sign-in: the browser answers on 127.0.0.1 with a one-time code this command redeems with a PKCE verifier; there is no client secret, and the token is never printed. After sign-in it reads your plan once; an account without a Blowhorn plan is sent straight to https://cloud.blowhorn.ai to start the beta. --no-browser prints the sign-in address instead of opening it; --json opens no browser either, its first line names the address to open (the desktop app runs --no-browser --json and opens it itself). --dry-run names where it would sign in and opens, waits for and saves nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth login`, one property per parameter.

**Schema:** `AuthLoginRequest`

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
- `no_browser`: `boolean`
  Print the sign-in address and wait for the answer on 127.0.0.1 without opening a browser (--json implies it).
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn auth login' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth login' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `sign_up`: `boolean`
  Open https://cloud.blowhorn.ai to create a new account instead of signing in; it comes back the same way.
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What auth login prints on success. With --json and a real sign-in, stdout is a JSON Lines stream, not a single JSON document: a one-line {"event":"authorize"} object (not covered here) comes first, so the desktop app, which runs --no-browser, can open the browser when it appears, then this payload as the second line. A consumer must read stdout line by line, one JSON object per line. --dry-run prints the dry-run shape and opens or saves nothing.

**Schema:** `AuthLoginResponse`

**Variant:** object

- `display_name`: `string | null` (required)
- `entitled`: `boolean | null` (required)
  Whether the plan grants Blowhorn; null when the plan could not be read.
- `notice`: `string | null` (required)
  Set when this organization has more computers registered than its plan allows.
- `ok`: `boolean` (required)
- `organization_id`: `string | null` (required)
- `previous_revoked`: `boolean | null`
  Whether the Blowhorn API token this sign-in replaced was revoked; null when none was kept. Also false when its id or issuing server is unknown (see previous_token_id_unknown).
- `previous_token_id_unknown`: `boolean`
  True when a token was kept but Blowhorn never learned its id or issuing server, so it could not be revoked and may remain in your Blowhorn account's token list.
- `signed_in`: `boolean` (required)
- `start_url`: `string | null` (required)
  Blowhorn address to start the beta, set only when entitled is false.
- `token_store`: `string` (required)
  Where the token was kept. The token itself is never printed.
  Allowed values: ["keychain","file"]
- `update_prompt`: `string | null` (required)
  Set when this build has to be updated before it can register this computer.

**Variant:** object

- `authorize_url`: `string` (required)
  Blowhorn's native client consent page sign-in continues to.
- `dry_run`: `boolean` (required)
- `login_url`: `string` (required)
  The page the browser opens first - Blowhorn's sign-in page, or its sign-up page with --sign-up.
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthLoginResponse`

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

**Variant:** AuthLoginResponse


### POST /cli/auth/logout

Sign out of Blowhorn and clear the local entitlement attestation cache.

Sign out of Blowhorn and clear the local entitlement attestation cache.

Removes the token 'blowhorn auth login' saved (Keychain item ai.blowhorn.cloud-token), the account it wrote to cloud.yaml (organization_id, display_name and the account facts), the process cache and the Keychain attestation item (ai.blowhorn.entitlement.v2). Unset BLOWHORN_CLOUD_TOKEN in the shell if it was exported.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth logout`, one property per parameter.

**Schema:** `AuthLogoutRequest`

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
  Accepted by 'blowhorn auth logout' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth logout' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Confirms the saved Blowhorn token, account and entitlement cache were removed (or, with --dry-run, would be), and whether the token was revoked; or why sign-out failed.

**Schema:** `AuthLogoutResponse`

**Variant:** object

- `message`: `string` (required)
- `ok`: `any` (required)
- `revoked`: `boolean | null` (required)
  True when Blowhorn revoked the saved Blowhorn API token. False when it was kept but not revoked: Blowhorn refused, or does not know its id or issuing server, so it may remain in your Blowhorn account's token list (the message says which). Null when no token was kept, and on --dry-run, which revokes nothing.

**Variant:** object

- `error`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthLogoutResponse`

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

**Variant:** AuthLogoutResponse


### POST /cli/auth/share-activity-publicly

Show or set whether your completed runs can appear in the public activity feed.

Show or set whether your completed runs can appear in the public activity feed.

Reads and writes shareActivityPublicly in your Blowhorn account's preferences (GET /api/identity/users/profile, PUT /api/identity/users/preferences with that one field, so no other preference changes). It belongs to the account, so every computer you use Blowhorn on follows it. On, your completed runs can appear in the public activity feed on blowhorn.ai, linked to your profile only when your profile is public. Off, they stay visible only inside your org. Not set reads as on. With no flag it reads your account and always exits 0: signed out or unreachable, it reports on and says why. --on and --off save the setting and exit 1 when your account cannot be written. --dry-run reads and sends nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth share-activity-publicly`, one property per parameter.

**Schema:** `AuthShareActivityPubliclyRequest`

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
  Accepted by 'blowhorn auth share-activity-publicly' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth share-activity-publicly' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `share_off`: `boolean`
  Keep your activity private to your org (saved to your account).
  Default: false
- `share_on`: `boolean`
  Share your activity publicly (saved to your account).
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What auth share-activity-publicly prints with --json: whether your completed runs can appear in the public activity feed, the shareActivityPublicly preference as stored, and where the value came from. Not set reads as on. With --on or --off, written says the setting was saved to your Blowhorn account; a write that fails prints ok false and the reason. With --dry-run and --on or --off, nothing is sent: written is false, dry_run is true and would_set is the value that would have been written.

**Schema:** `AuthShareActivityPubliclyResponse`

**Variant:** object

- `account`: `boolean | null` (required)
  The shareActivityPublicly account preference, or null when it is not set.
- `account_error`: `string | null` (required)
  Why your account could not be read; account is then null.
- `dry_run`: `any`
  Present only with --dry-run and --on or --off; nothing was sent.
- `ok`: `any` (required)
- `shareActivityPublicly`: `boolean` (required)
  Whether completed runs may appear in the public activity feed. True unless the account says false.
- `source`: `string` (required)
  account when the account holds a value, default when it is not set (or could not be read).
  Allowed values: ["account","default"]
- `would_set`: `boolean`
  Present only with --dry-run; the shareActivityPublicly value --on or --off would have written.
- `written`: `boolean` (required)

**Variant:** object

- `error`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthShareActivityPubliclyResponse`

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

**Variant:** AuthShareActivityPubliclyResponse


### POST /cli/auth/sign-up

Create a Blowhorn account from the command line, with no browser.

Create a Blowhorn account from the command line, with no browser.

Asks Blowhorn for a sign-up challenge, sends your details, and emails a six-digit code to the address you give. When the code arrives (check the inbox and the spam folder), the same command with --signup-id and --code verifies it and keeps the API token in the macOS Keychain (elsewhere a file only you can read beside cloud.yaml), the same way 'blowhorn auth login' does. The token, your password and the sign-up verifier are never printed. --password-stdin reads the password from stdin (preferred for agents); --password is also accepted. --json prints one object and never prompts. --resend asks Blowhorn to email a new code for a sign-up started on this computer. --dry-run names what would be sent and sends, waits for and saves nothing. To create an account in your browser instead, use 'blowhorn auth login --sign-up'.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth sign-up`, one property per parameter.

**Schema:** `AuthSignUpRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `client_name`: `string`
  Name of this client, recorded on the sign-up and on the minted API token (default: blowhorn).
- `code`: `string`
  The six-digit verification code from the email.
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `email`: `string`
  Email address of the new account. The verification code is sent here.
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `first_name`: `string`
  Given name of the new user.
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `last_name`: `string`
  Family name of the new user.
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn auth sign-up' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `password`: `string`
  Password of the new account. Prefer --password-stdin so the password is not in the process list.
- `password_stdin`: `boolean`
  Read the password from stdin (one line).
  Default: false
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `resend`: `boolean`
  Email a new verification code for a sign-up started on this computer.
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn auth sign-up' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `signup_id`: `string`
  Id of a sign-up started on this computer, for --code or --resend.
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What auth sign-up prints. The API token, the password and the PKCE verifier are never included. --json prints one object.

**Schema:** `AuthSignUpResponse`

**Variant:** object

- `action`: `string`
  Allowed values: ["create","verify","resend"]
- `clientName`: `string`
- `dry_run`: `boolean` (required)
- `email`: `string`
- `firstName`: `string`
- `lastName`: `string`
- `ok`: `boolean` (required)
- `signupId`: `string`

**Variant:** object

- `clientName`: `string`
- `createdAt`: `string`
- `email`: `string` (required)
- `expiresAt`: `string`
- `ok`: `boolean` (required)
- `pending_verification`: `boolean`
- `resent`: `boolean`
- `signupId`: `string (uuid)` (required)
- `status`: `string` (required)
- `updatedAt`: `string`
- `verification`: `object`

**Variant:** object

- `display_name`: `string | null`
- `entitled`: `boolean | null`
- `notice`: `string | null`
- `ok`: `boolean` (required)
- `organization_id`: `string | null`
- `previous_revoked`: `boolean | null`
- `previous_token_id_unknown`: `boolean`
- `signed_in`: `boolean` (required)
- `signupId`: `string (uuid)` (required)
- `start_url`: `string | null`
- `token_store`: `string` (required)
  Where the token was kept. The token itself is never printed.
  Allowed values: ["keychain","file"]
- `update_prompt`: `string | null`

**Variant:** object

- `code`: `string` (required)
  A unique machine-readable reason, either a contract AccountSignupError.code or a client code.
- `error`: `string` (required)
  The sentence shown to the caller.
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthSignUpResponse`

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

**Variant:** AuthSignUpResponse


### POST /cli/auth/status

Show whether Blowhorn credentials and an entitlement attestation are present.

Show whether Blowhorn credentials and an entitlement attestation are present.

Reports token configured (never the token value), organization id, api_base, enforcement mode (BLOWHORN_ENTITLEMENT), and a summary of the last Feature read. Live, it first re-reads the signed-in account from Blowhorn (name, photo, organizations, plan) into cloud.yaml and follows the organization your Blowhorn session in the browser has selected; BLOWHORN_CLOUD_ORGANIZATION still wins when set, and the plan read and shown is that organization's. --offline answers from presence checks only: it reads no saved secret, so macOS shows no Keychain prompt, and it makes no network request (the desktop app runs it at launch). Exits 3 when this computer is not signed in: no token, a token Blowhorn refused, or Blowhorn could not be reached. --offline exits 3 only when no token is configured.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth status`, one property per parameter.

**Schema:** `AuthStatusRequest`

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
- `offline`: `boolean`
  Check only whether a token and a saved plan are present; read no secret and make no request.
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn auth status' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth status' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Blowhorn sign-in and entitlement state. The token itself is never printed, only whether one is configured. With --offline every field comes from presence checks: no saved secret is read (so macOS shows no Keychain prompt), no request is made, and attestation is null.

**Schema:** `AuthStatusResponse`

- `account`: `object | null` (required)
  Who is signed in, for the desktop app's account button and menu. Read from cloud.yaml, where sign-in caches it and a live auth status refreshes it from Blowhorn's own answers, each checked against the meshery/schemas construct Blowhorn consumes (schemas/meshery/consumed.yaml): User and its Preference from GET /api/identity/users/profile, AvailableOrganization from GET /api/identity/orgs, and the organization's Subscription and its Plan from /api/entitlement. So --offline answers it with no secret read and no request. Null when no token is configured. A field Blowhorn did not answer is null. The organization is the one organization_id names: the session's active organization (Preference.selectedOrganizationId when the account is still a member, else the first listed, the same choice the browser session makes), unless BLOWHORN_CLOUD_ORGANIZATION names another.
- `account.avatar_url`: `string | null` (required)
  User.avatarUrl (meshery/schemas v1beta2 user), the profile photo in your Blowhorn account.
- `account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `account.organization_count`: `integer | null` (required)
  How many live organizations the account belongs to, as GET /api/identity/orgs last counted them; more than one offers Switch organization.
- `account.organization_name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization) of the organization this status reports.
- `account.organizations`: `array of object` (required)
  The account's live organizations (GET /api/identity/orgs, soft-deleted ones left out, up to Blowhorn's page of 100), in Blowhorn's order; Switch organization offers these.
- `account.organizations[].description`: `string | null` (required)
  AvailableOrganization.description (meshery/schemas v1beta2 organization), null when Cloud gave none; shown on hover beside the id to tell two organizations of the same name apart.
- `account.organizations[].id`: `string` (required)
  AvailableOrganization.id (meshery/schemas v1beta2 organization).
- `account.organizations[].name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization).
- `account.plan_name`: `string | null` (required)
  Plan.name (meshery/schemas v1beta3 plan, the PlanName enum) of the organization this status reports, exactly as Blowhorn names it, and Free when Blowhorn answered with no current subscription (every organization is on Free unless one names another plan). Null only when it has never been read for that organization; the app then shows the organization alone.
  Allowed values: ["Free","Team Designer","Team Operator","Enterprise",null]
- `api_base`: `string | null` (required)
- `attestation`: `object | null` (required)
  The cached plan attestation, or null when none has been read.
- `attestation.age_seconds`: `integer` (required)
- `attestation.features`: `object` (required)
- `attestation.features.browser_automation`: `boolean` (required)
- `attestation.features.max_devices_per_seat`: `integer | null` (required)
- `attestation.features.max_profiles`: `integer | null` (required)
  Null means unlimited.
- `attestation.features.platforms`: `array of string` (required)
- `attestation.features.scheduler`: `boolean` (required)
- `attestation.fetched_at`: `string` (required)
  ISO 8601 UTC instant the plan was fetched.
- `attestation.fresh`: `boolean` (required)
- `attestation.organization_id`: `string | null` (required)
- `attestation_present`: `boolean` (required)
  Whether a saved plan is held. With --offline, from the Keychain item's attributes only; live, whether attestation is non-null.
- `checked`: `string` (required)
  presence for --offline (attributes only: no secret read, no request); live when the saved plan was read and, when due, refreshed from Blowhorn.
  Allowed values: ["presence","live"]
- `cloud_yaml`: `string | null` (required)
  Path of the cloud.yaml in use, if any.
- `display_name`: `string | null` (required)
- `enforcement`: `string` (required)
  The entitlement enforcement mode, or "invalid (<reason>)" when the setting does not parse.
- `fetch_error`: `string | null` (required)
- `ok`: `boolean` (required)
  False when this computer is not signed in. True when a token is configured and, live, Blowhorn accepted it.
- `organization_id`: `string | null` (required)
- `permission_keys`: `array of string`
  Live only: the ids of the permission keys the signed-in session holds in its selected organization, the one organization_id names (GET /api/identity/orgs/{organization_id}/users/keys), which the desktop app matches an activity's permission key against. Empty when no token is configured, when no organization is selected or when the read fails: a gate fails closed. Absent from the --offline payload, which makes no request.
- `previous_account`: `object | null` (required)
  Who was signed in on this computer before the session ended, for the desktop app's returning sign-in screen, which greets that person by name. Read from cloud.yaml, where sign-out removes the account: a name still there with no token configured means the token was lost, removed or has timed out, never that the person signed out. Only the name and email, never the photo or the organizations. Null while a token is configured (account answers then), after a sign-out, and when cloud.yaml names nobody. Answered by --offline too: no secret read, no request.
- `previous_account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `previous_account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `previous_account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `ready_to_fetch`: `boolean` (required)
- `sign_in_problem`: `string`
  Why this computer is not signed in, present only when signed_in is false. no token means none is configured. token refused means Blowhorn answered 401 or 403. unreachable means Blowhorn could not be reached. api base refused means the address the token would go to is one it must never be sent to (plain http to another computer, no host): nothing was sent, and the sentence says which setting to change. --offline reports only no token.
  Allowed values: ["no token","token refused","unreachable","api base refused"]
- `signed_in`: `boolean` (required)
  Whether this computer is signed in to Blowhorn.
- `token_configured`: `boolean` (required)
  Whether a Blowhorn token is configured. The token is never printed.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthStatusResponse`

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

**Variant:** AuthStatusResponse

- `account`: `object | null` (required)
  Who is signed in, for the desktop app's account button and menu. Read from cloud.yaml, where sign-in caches it and a live auth status refreshes it from Blowhorn's own answers, each checked against the meshery/schemas construct Blowhorn consumes (schemas/meshery/consumed.yaml): User and its Preference from GET /api/identity/users/profile, AvailableOrganization from GET /api/identity/orgs, and the organization's Subscription and its Plan from /api/entitlement. So --offline answers it with no secret read and no request. Null when no token is configured. A field Blowhorn did not answer is null. The organization is the one organization_id names: the session's active organization (Preference.selectedOrganizationId when the account is still a member, else the first listed, the same choice the browser session makes), unless BLOWHORN_CLOUD_ORGANIZATION names another.
- `account.avatar_url`: `string | null` (required)
  User.avatarUrl (meshery/schemas v1beta2 user), the profile photo in your Blowhorn account.
- `account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `account.organization_count`: `integer | null` (required)
  How many live organizations the account belongs to, as GET /api/identity/orgs last counted them; more than one offers Switch organization.
- `account.organization_name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization) of the organization this status reports.
- `account.organizations`: `array of object` (required)
  The account's live organizations (GET /api/identity/orgs, soft-deleted ones left out, up to Blowhorn's page of 100), in Blowhorn's order; Switch organization offers these.
- `account.organizations[].description`: `string | null` (required)
  AvailableOrganization.description (meshery/schemas v1beta2 organization), null when Cloud gave none; shown on hover beside the id to tell two organizations of the same name apart.
- `account.organizations[].id`: `string` (required)
  AvailableOrganization.id (meshery/schemas v1beta2 organization).
- `account.organizations[].name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization).
- `account.plan_name`: `string | null` (required)
  Plan.name (meshery/schemas v1beta3 plan, the PlanName enum) of the organization this status reports, exactly as Blowhorn names it, and Free when Blowhorn answered with no current subscription (every organization is on Free unless one names another plan). Null only when it has never been read for that organization; the app then shows the organization alone.
  Allowed values: ["Free","Team Designer","Team Operator","Enterprise",null]
- `api_base`: `string | null` (required)
- `attestation`: `object | null` (required)
  The cached plan attestation, or null when none has been read.
- `attestation.age_seconds`: `integer` (required)
- `attestation.features`: `object` (required)
- `attestation.features.browser_automation`: `boolean` (required)
- `attestation.features.max_devices_per_seat`: `integer | null` (required)
- `attestation.features.max_profiles`: `integer | null` (required)
  Null means unlimited.
- `attestation.features.platforms`: `array of string` (required)
- `attestation.features.scheduler`: `boolean` (required)
- `attestation.fetched_at`: `string` (required)
  ISO 8601 UTC instant the plan was fetched.
- `attestation.fresh`: `boolean` (required)
- `attestation.organization_id`: `string | null` (required)
- `attestation_present`: `boolean` (required)
  Whether a saved plan is held. With --offline, from the Keychain item's attributes only; live, whether attestation is non-null.
- `checked`: `string` (required)
  presence for --offline (attributes only: no secret read, no request); live when the saved plan was read and, when due, refreshed from Blowhorn.
  Allowed values: ["presence","live"]
- `cloud_yaml`: `string | null` (required)
  Path of the cloud.yaml in use, if any.
- `display_name`: `string | null` (required)
- `enforcement`: `string` (required)
  The entitlement enforcement mode, or "invalid (<reason>)" when the setting does not parse.
- `fetch_error`: `string | null` (required)
- `ok`: `boolean` (required)
  False when this computer is not signed in. True when a token is configured and, live, Blowhorn accepted it.
- `organization_id`: `string | null` (required)
- `permission_keys`: `array of string`
  Live only: the ids of the permission keys the signed-in session holds in its selected organization, the one organization_id names (GET /api/identity/orgs/{organization_id}/users/keys), which the desktop app matches an activity's permission key against. Empty when no token is configured, when no organization is selected or when the read fails: a gate fails closed. Absent from the --offline payload, which makes no request.
- `previous_account`: `object | null` (required)
  Who was signed in on this computer before the session ended, for the desktop app's returning sign-in screen, which greets that person by name. Read from cloud.yaml, where sign-out removes the account: a name still there with no token configured means the token was lost, removed or has timed out, never that the person signed out. Only the name and email, never the photo or the organizations. Null while a token is configured (account answers then), after a sign-out, and when cloud.yaml names nobody. Answered by --offline too: no secret read, no request.
- `previous_account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `previous_account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `previous_account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `ready_to_fetch`: `boolean` (required)
- `sign_in_problem`: `string`
  Why this computer is not signed in, present only when signed_in is false. no token means none is configured. token refused means Blowhorn answered 401 or 403. unreachable means Blowhorn could not be reached. api base refused means the address the token would go to is one it must never be sent to (plain http to another computer, no host): nothing was sent, and the sentence says which setting to change. --offline reports only no token.
  Allowed values: ["no token","token refused","unreachable","api base refused"]
- `signed_in`: `boolean` (required)
  Whether this computer is signed in to Blowhorn.
- `token_configured`: `boolean` (required)
  Whether a Blowhorn token is configured. The token is never printed.

### POST /cli/auth/switch-organization

Switch the signed-in account to another of its organizations.

Switch the signed-in account to another of its organizations.

Makes ORGANIZATION_ID the organization the account's Blowhorn session has selected, with the same write Blowhorn's and Meshery's own organization switchers send (PUT /api/identity/users/preferences, selectedOrganizationId), so the browser and this computer follow it. ORGANIZATION_ID must be one of the account's organizations ('auth status --json' lists them as account.organizations). Then reports what 'auth status' reports, read live for the new organization. BLOWHORN_CLOUD_ORGANIZATION, when set, still names the organization this computer reports. --dry-run checks the id and sends nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn auth switch-organization`, one property per parameter.

**Schema:** `AuthSwitchOrganizationRequest`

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
- `organization_id`: `string` (required)
  The id of one of the account's organizations (auth status --json: account.organizations).
- `pace`: `string`
  Accepted by 'blowhorn auth switch-organization' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn auth': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn auth switch-organization' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What auth status reports, read live after the account's selected organization was switched in Blowhorn (or, with --dry-run, read offline with nothing sent). BLOWHORN_CLOUD_ORGANIZATION, when set, still names the organization this computer reports.

**Schema:** `AuthSwitchOrganizationResponse`

- `account`: `object | null` (required)
  Who is signed in, for the desktop app's account button and menu. Read from cloud.yaml, where sign-in caches it and a live auth status refreshes it from Blowhorn's own answers, each checked against the meshery/schemas construct Blowhorn consumes (schemas/meshery/consumed.yaml): User and its Preference from GET /api/identity/users/profile, AvailableOrganization from GET /api/identity/orgs, and the organization's Subscription and its Plan from /api/entitlement. So --offline answers it with no secret read and no request. Null when no token is configured. A field Blowhorn did not answer is null. The organization is the one organization_id names: the session's active organization (Preference.selectedOrganizationId when the account is still a member, else the first listed, the same choice the browser session makes), unless BLOWHORN_CLOUD_ORGANIZATION names another.
- `account.avatar_url`: `string | null` (required)
  User.avatarUrl (meshery/schemas v1beta2 user), the profile photo in your Blowhorn account.
- `account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `account.organization_count`: `integer | null` (required)
  How many live organizations the account belongs to, as GET /api/identity/orgs last counted them; more than one offers Switch organization.
- `account.organization_name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization) of the organization this status reports.
- `account.organizations`: `array of object` (required)
  The account's live organizations (GET /api/identity/orgs, soft-deleted ones left out, up to Blowhorn's page of 100), in Blowhorn's order; Switch organization offers these.
- `account.organizations[].description`: `string | null` (required)
  AvailableOrganization.description (meshery/schemas v1beta2 organization), null when Cloud gave none; shown on hover beside the id to tell two organizations of the same name apart.
- `account.organizations[].id`: `string` (required)
  AvailableOrganization.id (meshery/schemas v1beta2 organization).
- `account.organizations[].name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization).
- `account.plan_name`: `string | null` (required)
  Plan.name (meshery/schemas v1beta3 plan, the PlanName enum) of the organization this status reports, exactly as Blowhorn names it, and Free when Blowhorn answered with no current subscription (every organization is on Free unless one names another plan). Null only when it has never been read for that organization; the app then shows the organization alone.
  Allowed values: ["Free","Team Designer","Team Operator","Enterprise",null]
- `api_base`: `string | null` (required)
- `attestation`: `object | null` (required)
  The cached plan attestation, or null when none has been read.
- `attestation.age_seconds`: `integer` (required)
- `attestation.features`: `object` (required)
- `attestation.features.browser_automation`: `boolean` (required)
- `attestation.features.max_devices_per_seat`: `integer | null` (required)
- `attestation.features.max_profiles`: `integer | null` (required)
  Null means unlimited.
- `attestation.features.platforms`: `array of string` (required)
- `attestation.features.scheduler`: `boolean` (required)
- `attestation.fetched_at`: `string` (required)
  ISO 8601 UTC instant the plan was fetched.
- `attestation.fresh`: `boolean` (required)
- `attestation.organization_id`: `string | null` (required)
- `attestation_present`: `boolean` (required)
  Whether a saved plan is held. With --offline, from the Keychain item's attributes only; live, whether attestation is non-null.
- `checked`: `string` (required)
  presence for --offline (attributes only: no secret read, no request); live when the saved plan was read and, when due, refreshed from Blowhorn.
  Allowed values: ["presence","live"]
- `cloud_yaml`: `string | null` (required)
  Path of the cloud.yaml in use, if any.
- `display_name`: `string | null` (required)
- `enforcement`: `string` (required)
  The entitlement enforcement mode, or "invalid (<reason>)" when the setting does not parse.
- `fetch_error`: `string | null` (required)
- `ok`: `boolean` (required)
  False when this computer is not signed in. True when a token is configured and, live, Blowhorn accepted it.
- `organization_id`: `string | null` (required)
- `permission_keys`: `array of string`
  Live only: the ids of the permission keys the signed-in session holds in its selected organization, the one organization_id names (GET /api/identity/orgs/{organization_id}/users/keys), which the desktop app matches an activity's permission key against. Empty when no token is configured, when no organization is selected or when the read fails: a gate fails closed. Absent from the --offline payload, which makes no request.
- `previous_account`: `object | null` (required)
  Who was signed in on this computer before the session ended, for the desktop app's returning sign-in screen, which greets that person by name. Read from cloud.yaml, where sign-out removes the account: a name still there with no token configured means the token was lost, removed or has timed out, never that the person signed out. Only the name and email, never the photo or the organizations. Null while a token is configured (account answers then), after a sign-out, and when cloud.yaml names nobody. Answered by --offline too: no secret read, no request.
- `previous_account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `previous_account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `previous_account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `ready_to_fetch`: `boolean` (required)
- `sign_in_problem`: `string`
  Why this computer is not signed in, present only when signed_in is false. no token means none is configured. token refused means Blowhorn answered 401 or 403. unreachable means Blowhorn could not be reached. api base refused means the address the token would go to is one it must never be sent to (plain http to another computer, no host): nothing was sent, and the sentence says which setting to change. --offline reports only no token.
  Allowed values: ["no token","token refused","unreachable","api base refused"]
- `signed_in`: `boolean` (required)
  Whether this computer is signed in to Blowhorn.
- `token_configured`: `boolean` (required)
  Whether a Blowhorn token is configured. The token is never printed.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AuthSwitchOrganizationResponse`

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

**Variant:** AuthSwitchOrganizationResponse

- `account`: `object | null` (required)
  Who is signed in, for the desktop app's account button and menu. Read from cloud.yaml, where sign-in caches it and a live auth status refreshes it from Blowhorn's own answers, each checked against the meshery/schemas construct Blowhorn consumes (schemas/meshery/consumed.yaml): User and its Preference from GET /api/identity/users/profile, AvailableOrganization from GET /api/identity/orgs, and the organization's Subscription and its Plan from /api/entitlement. So --offline answers it with no secret read and no request. Null when no token is configured. A field Blowhorn did not answer is null. The organization is the one organization_id names: the session's active organization (Preference.selectedOrganizationId when the account is still a member, else the first listed, the same choice the browser session makes), unless BLOWHORN_CLOUD_ORGANIZATION names another.
- `account.avatar_url`: `string | null` (required)
  User.avatarUrl (meshery/schemas v1beta2 user), the profile photo in your Blowhorn account.
- `account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `account.organization_count`: `integer | null` (required)
  How many live organizations the account belongs to, as GET /api/identity/orgs last counted them; more than one offers Switch organization.
- `account.organization_name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization) of the organization this status reports.
- `account.organizations`: `array of object` (required)
  The account's live organizations (GET /api/identity/orgs, soft-deleted ones left out, up to Blowhorn's page of 100), in Blowhorn's order; Switch organization offers these.
- `account.organizations[].description`: `string | null` (required)
  AvailableOrganization.description (meshery/schemas v1beta2 organization), null when Cloud gave none; shown on hover beside the id to tell two organizations of the same name apart.
- `account.organizations[].id`: `string` (required)
  AvailableOrganization.id (meshery/schemas v1beta2 organization).
- `account.organizations[].name`: `string | null` (required)
  AvailableOrganization.name (meshery/schemas v1beta2 organization).
- `account.plan_name`: `string | null` (required)
  Plan.name (meshery/schemas v1beta3 plan, the PlanName enum) of the organization this status reports, exactly as Blowhorn names it, and Free when Blowhorn answered with no current subscription (every organization is on Free unless one names another plan). Null only when it has never been read for that organization; the app then shows the organization alone.
  Allowed values: ["Free","Team Designer","Team Operator","Enterprise",null]
- `api_base`: `string | null` (required)
- `attestation`: `object | null` (required)
  The cached plan attestation, or null when none has been read.
- `attestation.age_seconds`: `integer` (required)
- `attestation.features`: `object` (required)
- `attestation.features.browser_automation`: `boolean` (required)
- `attestation.features.max_devices_per_seat`: `integer | null` (required)
- `attestation.features.max_profiles`: `integer | null` (required)
  Null means unlimited.
- `attestation.features.platforms`: `array of string` (required)
- `attestation.features.scheduler`: `boolean` (required)
- `attestation.fetched_at`: `string` (required)
  ISO 8601 UTC instant the plan was fetched.
- `attestation.fresh`: `boolean` (required)
- `attestation.organization_id`: `string | null` (required)
- `attestation_present`: `boolean` (required)
  Whether a saved plan is held. With --offline, from the Keychain item's attributes only; live, whether attestation is non-null.
- `checked`: `string` (required)
  presence for --offline (attributes only: no secret read, no request); live when the saved plan was read and, when due, refreshed from Blowhorn.
  Allowed values: ["presence","live"]
- `cloud_yaml`: `string | null` (required)
  Path of the cloud.yaml in use, if any.
- `display_name`: `string | null` (required)
- `enforcement`: `string` (required)
  The entitlement enforcement mode, or "invalid (<reason>)" when the setting does not parse.
- `fetch_error`: `string | null` (required)
- `ok`: `boolean` (required)
  False when this computer is not signed in. True when a token is configured and, live, Blowhorn accepted it.
- `organization_id`: `string | null` (required)
- `permission_keys`: `array of string`
  Live only: the ids of the permission keys the signed-in session holds in its selected organization, the one organization_id names (GET /api/identity/orgs/{organization_id}/users/keys), which the desktop app matches an activity's permission key against. Empty when no token is configured, when no organization is selected or when the read fails: a gate fails closed. Absent from the --offline payload, which makes no request.
- `previous_account`: `object | null` (required)
  Who was signed in on this computer before the session ended, for the desktop app's returning sign-in screen, which greets that person by name. Read from cloud.yaml, where sign-out removes the account: a name still there with no token configured means the token was lost, removed or has timed out, never that the person signed out. Only the name and email, never the photo or the organizations. Null while a token is configured (account answers then), after a sign-out, and when cloud.yaml names nobody. Answered by --offline too: no secret read, no request.
- `previous_account.email`: `string | null` (required)
  User.email (meshery/schemas v1beta2 user).
- `previous_account.first_name`: `string | null` (required)
  User.firstName (meshery/schemas v1beta2 user).
- `previous_account.last_name`: `string | null` (required)
  User.lastName (meshery/schemas v1beta2 user).
- `ready_to_fetch`: `boolean` (required)
- `sign_in_problem`: `string`
  Why this computer is not signed in, present only when signed_in is false. no token means none is configured. token refused means Blowhorn answered 401 or 403. unreachable means Blowhorn could not be reached. api base refused means the address the token would go to is one it must never be sent to (plain http to another computer, no host): nothing was sent, and the sentence says which setting to change. --offline reports only no token.
  Allowed values: ["no token","token refused","unreachable","api base refused"]
- `signed_in`: `boolean` (required)
  Whether this computer is signed in to Blowhorn.
- `token_configured`: `boolean` (required)
  Whether a Blowhorn token is configured. The token is never printed.

