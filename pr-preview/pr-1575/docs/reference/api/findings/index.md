# Findings API reference

> The Findings operations Blowhorn defines, with their request fields and responses.

These are the Findings operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Findings

### POST /cli/findings/list

List what your keyword watches have found, newest first.

List what your keyword watches have found, newest first.
Findings are kept on this computer, for the chosen organization.
What a discussion said is kept for 7 days after it was last seen,
and its link and your decision for 90. A discussion seen removed
or deleted is not listed.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn findings list`, one property per parameter.

**Schema:** `FindingsListRequest`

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
- `limit`: `integer`
  The most findings to list
  Default: 50
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn findings list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn findings': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn findings list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `state`: `string`
  Only findings in this state: new, snoozed, handled, ignored or all
  Default: "all"
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `watch`: `string`
  Only this watch, by the name 'findings list' shows

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn findings list --json` writes: the findings of this computer's keyword watches, newest first. Removed discussions are never among them. Written by engine/rust/cli/src/native/findings.rs.

**Schema:** `FindingsListResponse`

- `count`: `integer` (required)
  How many findings this answer holds.
- `findings`: `array of WatchFinding` (required)
- `findings[].canonical_url`: `string` (required)
  The discussion's address as the platform gave it.
- `findings[].excerpt`: `object`
  What the discussion said. Absent once it has expired, 7 days after the finding was last seen.
- `findings[].excerpt.author`: `string`
- `findings[].excerpt.body_excerpt`: `string`
- `findings[].excerpt.community`: `string`
- `findings[].excerpt.created_at`: `string`
- `findings[].excerpt.engagement`: `object`
- `findings[].excerpt.expires_at`: `string` (required)
- `findings[].excerpt.title`: `string`
- `findings[].first_seen`: `string` (required)
- `findings[].id`: `string` (required)
  What `findings mark` takes.
- `findings[].last_seen`: `string` (required)
- `findings[].native_id`: `string`
  The platform's own id, absent when the read showed none.
- `findings[].new_since_last_run`: `boolean` (required)
  True when the watch's newest run is the one that first saw it.
- `findings[].platform`: `string` (required)
- `findings[].profile`: `string` (required)
- `findings[].query`: `string` (required)
- `findings[].score_reasons`: `array of string`
  Why the finding scored as it did. Nothing computes a score yet.
- `findings[].snoozed_until`: `string`
  When a snoozed finding becomes new again (RFC 3339).
- `findings[].state`: `string` (required)
  Allowed values: ["new","snoozed","handled","ignored"]
- `findings[].watch`: `string` (required)
  The watch's key, `activity-<number>` or `query-<12 hex digits>`.
- `ok`: `boolean` (required)
- `total`: `integer` (required)
  How many matched before --limit.
- `warnings`: `array of string` (required)
  A sentence for each watch that could not be read.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, FindingsListResponse`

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

**Variant:** FindingsListResponse

- `count`: `integer` (required)
  How many findings this answer holds.
- `findings`: `array of WatchFinding` (required)
- `findings[].canonical_url`: `string` (required)
  The discussion's address as the platform gave it.
- `findings[].excerpt`: `object`
  What the discussion said. Absent once it has expired, 7 days after the finding was last seen.
- `findings[].excerpt.author`: `string`
- `findings[].excerpt.body_excerpt`: `string`
- `findings[].excerpt.community`: `string`
- `findings[].excerpt.created_at`: `string`
- `findings[].excerpt.engagement`: `object`
- `findings[].excerpt.expires_at`: `string` (required)
- `findings[].excerpt.title`: `string`
- `findings[].first_seen`: `string` (required)
- `findings[].id`: `string` (required)
  What `findings mark` takes.
- `findings[].last_seen`: `string` (required)
- `findings[].native_id`: `string`
  The platform's own id, absent when the read showed none.
- `findings[].new_since_last_run`: `boolean` (required)
  True when the watch's newest run is the one that first saw it.
- `findings[].platform`: `string` (required)
- `findings[].profile`: `string` (required)
- `findings[].query`: `string` (required)
- `findings[].score_reasons`: `array of string`
  Why the finding scored as it did. Nothing computes a score yet.
- `findings[].snoozed_until`: `string`
  When a snoozed finding becomes new again (RFC 3339).
- `findings[].state`: `string` (required)
  Allowed values: ["new","snoozed","handled","ignored"]
- `findings[].watch`: `string` (required)
  The watch's key, `activity-<number>` or `query-<12 hex digits>`.
- `ok`: `boolean` (required)
- `total`: `integer` (required)
  How many matched before --limit.
- `warnings`: `array of string` (required)
  A sentence for each watch that could not be read.

### POST /cli/findings/mark

Mark a finding handled, ignored, snoozed or new.

Mark a finding handled, ignored, snoozed or new.
A snoozed finding becomes new again at --until, or after 7 days.
Without --watch it is marked in every watch that holds it. Nothing
is sent to any platform. --dry-run changes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn findings mark`, one property per parameter.

**Schema:** `FindingsMarkRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `finding_id`: `string` (required)
  The finding's id, as 'findings list' shows it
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
  Accepted by 'blowhorn findings mark' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn findings': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn findings mark' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `state`: `string` (required)
  handled, ignored, snoozed or new
- `until`: `string`
  With snoozed: the date (2027-01-31) or time the finding becomes new again
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `watch`: `string`
  Only this watch, by the name 'findings list' shows

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn findings mark --json` writes: the state asked for and the watches that hold the finding. Written by engine/rust/cli/src/native/findings.rs.

**Schema:** `FindingsMarkResponse`

- `dry_run`: `boolean` (required)
  True when nothing was changed.
- `id`: `string` (required)
- `ok`: `boolean` (required)
- `snoozed_until`: `string`
- `state`: `string` (required)
  Allowed values: ["new","snoozed","handled","ignored"]
- `warnings`: `array of string` (required)
  A sentence for each watch that could not be read.
- `watches`: `array of string` (required)
  The watches the finding was marked in.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, FindingsMarkResponse`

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

**Variant:** FindingsMarkResponse

- `dry_run`: `boolean` (required)
  True when nothing was changed.
- `id`: `string` (required)
- `ok`: `boolean` (required)
- `snoozed_until`: `string`
- `state`: `string` (required)
  Allowed values: ["new","snoozed","handled","ignored"]
- `warnings`: `array of string` (required)
  A sentence for each watch that could not be read.
- `watches`: `array of string` (required)
  The watches the finding was marked in.

