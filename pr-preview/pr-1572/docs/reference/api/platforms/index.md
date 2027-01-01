# Platforms API reference

> The Platforms operations Blowhorn defines, with their request fields and responses.

These are the Platforms operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Platforms

### POST /cli/platforms/capabilities

Show what each platform allows: text limits and counting, media, tagging, actions and published rates, with the provenance of every fact and the tier overrides a profile's account unlocks. A fact with no value is not on record and is never enforced. --platform reads one platform; --stale keeps only the platforms with a fact past its review date.

Show what each platform allows: text limits and counting, media, tagging, actions and published rates, with the provenance of every fact and the tier overrides a profile's account unlocks. A fact with no value is not on record and is never enforced. --platform reads one platform; --stale keeps only the platforms with a fact past its review date.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn platforms capabilities`, one property per parameter.

**Schema:** `PlatformsCapabilitiesRequest`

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
  Accepted by 'blowhorn platforms capabilities' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn platforms'. One of: bluesky, facebook, github, hn, instagram, linkedin, reddit, slack, tiktok, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn platforms capabilities' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `stale`: `boolean`
  Keep only the platforms with a fact past their review date
  Default: false
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What each platform allows, from the registry: the capability facts with their provenance, the tier overrides a profile's account unlocks, and how Blowhorn itself reads and paces the platform. A fact with no value is not on record and is never enforced.

**Schema:** `PlatformsCapabilitiesResponse`

- `ok`: `any` (required)
- `platforms`: `object` (required)
  The platforms read, keyed by platform id.
- `stale`: `array of object` (required)
  The facts past their review date, scoped to the platforms included.
- `stale[].path`: `string` (required)
  The dotted path of the fact.
- `stale[].platform`: `string` (required)
  The platform id the fact belongs to.
- `stale[].reviewBy`: `string (date)` (required)
  The date the fact was due to be re-read by.
- `stale[].tier`: `string | null` (required)
  The tier the override belongs to, or null for a base fact.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, PlatformsCapabilitiesResponse`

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

**Variant:** PlatformsCapabilitiesResponse

- `ok`: `any` (required)
- `platforms`: `object` (required)
  The platforms read, keyed by platform id.
- `stale`: `array of object` (required)
  The facts past their review date, scoped to the platforms included.
- `stale[].path`: `string` (required)
  The dotted path of the fact.
- `stale[].platform`: `string` (required)
  The platform id the fact belongs to.
- `stale[].reviewBy`: `string (date)` (required)
  The date the fact was due to be re-read by.
- `stale[].tier`: `string | null` (required)
  The tier the override belongs to, or null for a base fact.

