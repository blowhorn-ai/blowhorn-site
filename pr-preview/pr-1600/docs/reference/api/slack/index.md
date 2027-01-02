# Slack API reference

> The Slack operations Blowhorn defines, with their request fields and responses.

These are the Slack operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Slack

### POST /cli/slack/delete

Delete a Slack message this profile sent with 'blowhorn slack send' (chat.delete). Only your own messages, by the store's send ledger (not_sent_by_profile otherwise, before any Slack call), even when the session is a workspace admin's. A dry run unless --confirm. Exit codes as 'slack send'.

Delete a Slack message this profile sent with 'blowhorn slack send' (chat.delete). Only your own messages, by the store's send ledger (not_sent_by_profile otherwise, before any Slack call), even when the session is a workspace admin's. A dry run unless --confirm. Exit codes as 'slack send'.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack delete`, one property per parameter.

**Schema:** `SlackDeleteRequest`

- `channel`: `string`
  The channel id (C…, D… or G…) when --target is a bare ts
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `confirm`: `boolean`
  Actually send. Without it the command is a dry run that sends nothing
  Default: false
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
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the one random wait 'blowhorn slack delete' takes: before each confirmed delete after the first when --profile names several profiles (a single profile, or a dry run, never waits): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `array of string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `target`: `string`
  The message: a Slack message link, or its ts with --channel and --workspace
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  The workspace host (e.g. mesheryio.slack.com) when --target does not name one; for whoami, which workspace to ask

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What slack delete prints with --json on success: a dry run (the default), the deletion, or a multi-profile wrapper.

**Schema:** `SlackDeleteResponse`

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["delete"]
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["delete"]
- `changed`: `boolean` (required)
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string`
  Present only when nothing changed (Slack said already done).
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["deleted"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["multi"]
- `results`: `array of object` (required)
- `results[].exit_code`: `integer` (required)
- `results[].ok`: `boolean` (required)
- `results[].outcome`: `string` (required)
- `summary`: `object` (required)
- `summary.failed`: `integer` (required)
- `summary.outcomes`: `object` (required)
  Count of results by outcome.
- `summary.profiles`: `integer` (required)
- `summary.succeeded`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackDeleteResponse`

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

**Variant:** SlackDeleteResponse


### POST /cli/slack/edit

Replace the text of a Slack message this profile sent with 'blowhorn slack send' (chat.update). Only your own messages: the store's send ledger must show this profile sent that ts, or the result is not_sent_by_profile before any Slack call. A dry run unless --confirm. --target is the message link (its own ts, never the ?thread_ts= parent) or a bare ts with --channel and --workspace; the text comes from --message, --file or stdin ('-') and is sent untouched. Several profiles (--profile a,b) run one after another. Exit codes as 'slack send'.

Replace the text of a Slack message this profile sent with 'blowhorn slack send' (chat.update). Only your own messages: the store's send ledger must show this profile sent that ts, or the result is not_sent_by_profile before any Slack call. A dry run unless --confirm. --target is the message link (its own ts, never the ?thread_ts= parent) or a bare ts with --channel and --workspace; the text comes from --message, --file or stdin ('-') and is sent untouched. Several profiles (--profile a,b) run one after another. Exit codes as 'slack send'.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack edit`, one property per parameter.

**Schema:** `SlackEditRequest`

- `channel`: `string`
  The channel id (C…, D… or G…) when --target is a bare ts
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `confirm`: `boolean`
  Actually send. Without it the command is a dry run that sends nothing
  Default: false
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
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `message`: `string`
  The message text, sent untouched (Slack mrkdwn included); '-' reads it from stdin
- `message_file`: `string`
  Read the message text from this file ('-' for stdin), sent untouched
- `pace`: `string`
  Pace of the one random wait 'blowhorn slack edit' takes: before each confirmed edit after the first when --profile names several profiles (a single profile, or a dry run, never waits): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `array of string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `target`: `string`
  The message: a Slack message link, or its ts with --channel and --workspace
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  The workspace host (e.g. mesheryio.slack.com) when --target does not name one; for whoami, which workspace to ask

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What slack edit prints with --json on success: a dry run (the default), the edit, or a multi-profile wrapper.

**Schema:** `SlackEditResponse`

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["edit"]
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["edit"]
- `attribution`: `object` (required)
  Fields in Slack's answer showing the message is not plainly the person's (bot_id, app_id, bot_profile, subtype). Empty when none.
- `changed`: `boolean` (required)
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string`
  Present only when nothing changed (Slack said already done).
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["edited"]
- `permalink`: `string | null` (required)
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["multi"]
- `results`: `array of object` (required)
- `results[].exit_code`: `integer` (required)
- `results[].ok`: `boolean` (required)
- `results[].outcome`: `string` (required)
- `summary`: `object` (required)
- `summary.failed`: `integer` (required)
- `summary.outcomes`: `object` (required)
  Count of results by outcome.
- `summary.profiles`: `integer` (required)
- `summary.succeeded`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackEditResponse`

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

**Variant:** SlackEditResponse


### POST /cli/slack/profiles

List every profile's captured Slack workspaces (or only the --profile names given), the credentials each holds (session, user-token, bot-token) and which one --slack-auth would use. Reads the store and makes no Slack call. No secret is printed.

List every profile's captured Slack workspaces (or only the --profile names given), the credentials each holds (session, user-token, bot-token) and which one --slack-auth would use. Reads the store and makes no Slack call. No secret is printed.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack profiles`, one property per parameter.

**Schema:** `SlackProfilesRequest`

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
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn slack profiles' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn slack profiles' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Every profile's Slack workspaces and which credential kinds each holds, read from the store with no Slack call. Presence only, never a credential value.

**Schema:** `SlackProfilesResponse`

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["listed"]
- `profiles`: `array of object` (required)
- `profiles[].known`: `boolean` (required)
- `profiles[].profile`: `string` (required)
- `profiles[].unprefixed`: `array of string` (required)
  Credential kinds held without a workspace prefix (presence only).
- `profiles[].workspaces`: `array of object` (required)
- `profiles[].workspaces[].held`: `array of string` (required)
  Which credential kinds the store holds (presence only).
- `profiles[].workspaces[].user`: `string | null` (required)
- `profiles[].workspaces[].user_id`: `string | null` (required)
- `profiles[].workspaces[].workspace`: `string` (required)
- `profiles[].workspaces[].would_use`: `string | null` (required)
  The mechanism a send would use, or null when none may send.
- `slack_auth`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackProfilesResponse`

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

**Variant:** SlackProfilesResponse

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["listed"]
- `profiles`: `array of object` (required)
- `profiles[].known`: `boolean` (required)
- `profiles[].profile`: `string` (required)
- `profiles[].unprefixed`: `array of string` (required)
  Credential kinds held without a workspace prefix (presence only).
- `profiles[].workspaces`: `array of object` (required)
- `profiles[].workspaces[].held`: `array of string` (required)
  Which credential kinds the store holds (presence only).
- `profiles[].workspaces[].user`: `string | null` (required)
- `profiles[].workspaces[].user_id`: `string | null` (required)
- `profiles[].workspaces[].workspace`: `string` (required)
- `profiles[].workspaces[].would_use`: `string | null` (required)
  The mechanism a send would use, or null when none may send.
- `slack_auth`: `string` (required)

### POST /cli/slack/react

Add an emoji reaction to any Slack message as the profile (reactions.add), or take yours back with --remove (reactions.remove). A dry run unless --confirm. A reaction already there (or already gone) is success with changed: false. --emoji takes white_check_mark or :white_check_mark:. Several profiles (--profile a,b) each react, one after another. Exit codes as 'slack send'.

Add an emoji reaction to any Slack message as the profile (reactions.add), or take yours back with --remove (reactions.remove). A dry run unless --confirm. A reaction already there (or already gone) is success with changed: false. --emoji takes white_check_mark or :white_check_mark:. Several profiles (--profile a,b) each react, one after another. Exit codes as 'slack send'.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack react`, one property per parameter.

**Schema:** `SlackReactRequest`

- `channel`: `string`
  The channel id (C…, D… or G…) when --target is a bare ts
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `confirm`: `boolean`
  Actually send. Without it the command is a dry run that sends nothing
  Default: false
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `emoji`: `string`
  The emoji name, with or without colons (white_check_mark, :+1:)
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the one random wait 'blowhorn slack react' takes: before each confirmed reaction after the first when --profile names several profiles (a single profile, or a dry run, never waits): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `array of string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `remove`: `boolean`
  Take the reaction back (reactions.remove) instead of adding it
  Default: false
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `target`: `string`
  The message: a Slack message link, or its ts with --channel and --workspace
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  The workspace host (e.g. mesheryio.slack.com) when --target does not name one; for whoami, which workspace to ask

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What slack react prints with --json on success: a dry run (the default), the reaction added or removed (changed false when Slack said it was already so), or a multi-profile wrapper.

**Schema:** `SlackReactResponse`

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["react","unreact"]
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `emoji`: `string` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `action`: `string` (required)
  Allowed values: ["react","unreact"]
- `changed`: `boolean` (required)
- `channel`: `string` (required)
- `dry_run`: `boolean` (required)
- `emoji`: `string` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string`
  Present only when nothing changed (Slack said already done).
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["reacted","unreacted"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["multi"]
- `results`: `array of object` (required)
- `results[].exit_code`: `integer` (required)
- `results[].ok`: `boolean` (required)
- `results[].outcome`: `string` (required)
- `summary`: `object` (required)
- `summary.failed`: `integer` (required)
- `summary.outcomes`: `object` (required)
  Count of results by outcome.
- `summary.profiles`: `integer` (required)
- `summary.succeeded`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackReactResponse`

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

**Variant:** SlackReactResponse


### POST /cli/slack/send

Send one message to Slack as one profile, or as each of several (--profile a,b: one after another, each with its own idempotency key, ledger entry and result; one profile's failure never stops the next, and exit is 0 only when every profile succeeded), exactly once. A dry run unless --confirm: the dry run resolves the credential, the target and the idempotency key and says what would happen. --target takes a message link (a thread reply: the ?thread_ts= parent when the link is a reply's), a channel link (a top-level post), or #channel, @user or a channel id with --workspace. The text comes from --message, --file <path>, or stdin with --message - or --file -, and is sent untouched (Slack mrkdwn included). Every send carries a client_msg_id and is claimed in the store's send ledger under its idempotency key (--idempotency-key, else derived from profile, workspace, channel, thread and text) before it goes out: a key already sent replays its ts and link without sending again, and a send whose answer was never recorded is 'outcome unknown' and is never resent automatically. The result names the credential that ran (--slack-auth), whether that was a fallback, warns when a token may show a Slack app's attribution, and reports bot_id, app_id, bot_profile or subtype on Slack's answer. Exit codes: 0 sent, replayed or previewed; 1 refused (credential or Slack); 2 usage or key conflict; 3 store unavailable or a contended key; 4 outcome unknown; 5 rate-limited (Retry-After kept).

Send one message to Slack as one profile, or as each of several (--profile a,b: one after another, each with its own idempotency key, ledger entry and result; one profile's failure never stops the next, and exit is 0 only when every profile succeeded), exactly once. A dry run unless --confirm: the dry run resolves the credential, the target and the idempotency key and says what would happen. --target takes a message link (a thread reply: the ?thread_ts= parent when the link is a reply's), a channel link (a top-level post), or #channel, @user or a channel id with --workspace. The text comes from --message, --file <path>, or stdin with --message - or --file -, and is sent untouched (Slack mrkdwn included). Every send carries a client_msg_id and is claimed in the store's send ledger under its idempotency key (--idempotency-key, else derived from profile, workspace, channel, thread and text) before it goes out: a key already sent replays its ts and link without sending again, and a send whose answer was never recorded is 'outcome unknown' and is never resent automatically. The result names the credential that ran (--slack-auth), whether that was a fallback, warns when a token may show a Slack app's attribution, and reports bot_id, app_id, bot_profile or subtype on Slack's answer. Exit codes: 0 sent, replayed or previewed; 1 refused (credential or Slack); 2 usage or key conflict; 3 store unavailable or a contended key; 4 outcome unknown; 5 rate-limited (Retry-After kept).

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack send`, one property per parameter.

**Schema:** `SlackSendRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `confirm`: `boolean`
  Actually send. Without it the command is a dry run that sends nothing
  Default: false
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
- `idempotency_key`: `string`
  The key this send is recorded under; a key already sent is replayed, never sent twice (default: derived from profile, workspace, channel, thread and text)
- `json_output`: `boolean`
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `message`: `string`
  The message text, sent untouched (Slack mrkdwn included); '-' reads it from stdin
- `message_file`: `string`
  Read the message text from this file ('-' for stdin), sent untouched
- `pace`: `string`
  Pace of the one random wait 'blowhorn slack send' takes: before each confirmed send after the first when --profile names several profiles (a single profile, or a dry run, never waits): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `array of string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `target`: `string`
  Where to send: a Slack message link (thread reply), a channel link (top-level post), or #channel, @user or a channel id with --workspace
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  The workspace host (e.g. mesheryio.slack.com) when --target does not name one; for whoami, which workspace to ask

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What slack send prints with --json on success: a dry run (the default), a real send, a replay of an earlier send under the same idempotency key, or, for several profiles, a multi-profile wrapper. No Slack credential is ever printed.

**Schema:** `SlackSendResponse`

**Variant:** object

- `channel`: `string` (required)
- `client_msg_id`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `kind`: `string` (required)
  What the target resolved to (channel, thread, message link, ...).
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `channel`: `string` (required)
- `client_msg_id`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `kind`: `string` (required)
  What the target resolved to (channel, thread, message link, ...).
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["replayed"]
- `permalink`: `string | null` (required)
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string | null` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `attribution`: `object` (required)
  Fields in Slack's answer showing the message is not plainly the person's (bot_id, app_id, bot_profile, subtype). Empty when none.
- `channel`: `string` (required)
- `client_msg_id`: `string` (required)
- `dry_run`: `boolean` (required)
- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `idempotency_key`: `string` (required)
- `kind`: `string` (required)
  What the target resolved to (channel, thread, message link, ...).
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["sent"]
- `permalink`: `string | null` (required)
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `thread_ts`: `string | null` (required)
- `ts`: `string` (required)
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

**Variant:** object

- `exit_code`: `integer` (required)
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["multi"]
- `results`: `array of object` (required)
- `results[].exit_code`: `integer` (required)
- `results[].ok`: `boolean` (required)
- `results[].outcome`: `string` (required)
- `summary`: `object` (required)
- `summary.failed`: `integer` (required)
- `summary.outcomes`: `object` (required)
  Count of results by outcome.
- `summary.profiles`: `integer` (required)
- `summary.succeeded`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackSendResponse`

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

**Variant:** SlackSendResponse


### POST /cli/slack/whoami

Ask Slack (auth.test) who a profile's Slack credential is in one workspace: user, user id and team, with the credential --slack-auth allowed and whether that was a fallback. Sends no message. --workspace may be left out when the profile has captured exactly one workspace.

Ask Slack (auth.test) who a profile's Slack credential is in one workspace: user, user id and team, with the credential --slack-auth allowed and whether that was a fallback. Sends no message. --workspace may be left out when the profile has captured exactly one workspace.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn slack whoami`, one property per parameter.

**Schema:** `SlackWhoamiRequest`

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
  Print the result as JSON (no secrets)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn slack whoami' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn slack': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn slack whoami' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `workspace`: `string`
  The workspace host (e.g. mesheryio.slack.com) when --target does not name one; for whoami, which workspace to ask

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Who the profile's allowed Slack credential is in a workspace, from Slack's auth.test. Carries no credential.

**Schema:** `SlackWhoamiResponse`

- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `identity`: `object` (required)
  Slack auth.test answer fields that were present.
- `identity.bot_id`: `string`
- `identity.team`: `string`
- `identity.team_id`: `string`
- `identity.url`: `string`
- `identity.user`: `string`
- `identity.user_id`: `string`
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["identified"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SlackWhoamiResponse`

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

**Variant:** SlackWhoamiResponse

- `exit_code`: `integer` (required)
- `fallback`: `boolean` (required)
- `identity`: `object` (required)
  Slack auth.test answer fields that were present.
- `identity.bot_id`: `string`
- `identity.team`: `string`
- `identity.team_id`: `string`
- `identity.url`: `string`
- `identity.user`: `string`
- `identity.user_id`: `string`
- `mechanism`: `string | null` (required)
  Credential kind used: session, user-token or bot-token. The credential itself is never printed.
- `ok`: `boolean` (required)
- `outcome`: `string` (required)
  Allowed values: ["identified"]
- `profile`: `string` (required)
- `skipped`: `array of string` (required)
- `slack_auth`: `string | null` (required)
  The slack auth setting and what set it.
- `warnings`: `array of string` (required)
- `workspace`: `string | null` (required)

