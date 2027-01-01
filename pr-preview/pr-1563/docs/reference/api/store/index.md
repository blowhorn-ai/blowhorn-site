# Store API reference

> The Store operations Blowhorn defines, with their request fields and responses.

These are the Store operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Store

### POST /cli/store

Report whether this computer can use Blowhorn, and say why not when it cannot: signed in, a client the server still accepts, and a member of the organization. --replay-spool also drains the results already waiting in the local write-back spool; apart from it, nothing here writes anything.

Report whether this computer can use Blowhorn, and say why not when it cannot: signed in, a client the server still accepts, and a member of the organization. --replay-spool also drains the results already waiting in the local write-back spool; apart from it, nothing here writes anything.

Exits 0 when the store is usable and 3 when it is not -- the same code every other command uses for an unreachable store, so a wrapper can tell an outage from a failed job. --json emits the check as one object: ok, exitCode, cause, error, organization, reachable, spoolDepth, warnings, rungs, replay and cloud; configured is always true, and configPath, configMode, dsn, tunnel, serverVersion, schema and validation are always null.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn store`, one property per parameter.

**Schema:** `StoreRequest`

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
  Emit the check as machine-readable JSON (the shape the desktop app's Setup row reads)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn store' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn store': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `replay_spool`: `boolean`
  Write out the results waiting in the local write-back spool now, rather than leaving them for the next run to drain, and report how many write-backs were pushed, kept and dropped. An entry whose activity no longer exists is named and dropped from the pending file (the month's ledger still holds it); nothing else is ever deleted. With --dry-run it writes nothing and reports what the run without it would have done
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn store' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the Blowhorn check: the capabilities handshake as one rung, a replay rung with
`--replay-spool`, and any warnings. One shape covers a usable store (`ok: true`, exit 0) and a
named cause (`ok: false`, exit 3), so the desktop's Setup row reads both alike. The keys the
retired Postgres probe filled (`configPath`, `configMode`, `dsn`, `tunnel`, `serverVersion`,
`schema`) are always null and `properties` is always empty.

**Schema:** `StoreResponse`

- `cause`: `string | null` (required)
  The named cause (cloud_signed_out, cloud_refused, cloud_upgrade_required, cloud_rate_limited and so on); null when the store is usable.
- `cloud`: `object`
  The capabilities handshake.
- `cloud.bound`: `boolean` (required)
- `cloud.cause`: `string | null` (required)
- `cloud.contract_version`: `string | null` (required)
- `cloud.message`: `string` (required)
- `cloud.notice`: `string | null` (required)
  Set when this organization has more computers registered than its plan allows.
- `cloud.ok`: `boolean` (required)
- `cloud.organization_id`: `string | null` (required)
- `configMode`: `string | null` (required)
  The private file's mode, such as 0600.
- `configPath`: `string | null` (required)
- `configured`: `boolean | null` (required)
- `dsn`: `string | null` (required)
  The connection string with the password replaced by asterisks.
- `error`: `string | null` (required)
- `exitCode`: `integer` (required)
  Allowed values: [0,3]
- `offline`: `boolean` (required)
- `ok`: `boolean` (required)
- `organization`: `string | null` (required)
- `properties`: `array of StoreSettingRow` (required)
- `properties[].choices`: `array of string` (required)
- `properties[].document`: `string` (required)
  Which file holds it - the tracked config or the private connection file.
  Allowed values: ["config","private"]
- `properties[].hint`: `string` (required)
- `properties[].key`: `string` (required)
  The dotted setting name, such as store.host or defaults.store.organization.
- `properties[].kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","path","string"]
- `properties[].label`: `string` (required)
- `properties[].masked`: `boolean` (required)
- `properties[].source`: `string` (required)
  The layer that supplied the value, such as config, env or builtin.
- `properties[].value`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `reachable`: `boolean | null` (required)
- `replay`: `one of null, object` (required)
- `rungs`: `array of object` (required)
- `rungs[].detail`: `string` (required)
- `rungs[].name`: `string` (required)
- `rungs[].state`: `string` (required)
  Allowed values: ["ok","warn","fail","skipped"]
- `schema`: `one of null, object` (required)
- `serverVersion`: `string | null` (required)
- `spoolDepth`: `integer` (required)
  Write-backs waiting in the local spool.
- `tunnel`: `one of null, object` (required)
- `validation`: `null` (required)
  Reserved; always null today.
- `warnings`: `array of string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StoreResponse`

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

**Variant:** StoreResponse

- `cause`: `string | null` (required)
  The named cause (cloud_signed_out, cloud_refused, cloud_upgrade_required, cloud_rate_limited and so on); null when the store is usable.
- `cloud`: `object`
  The capabilities handshake.
- `cloud.bound`: `boolean` (required)
- `cloud.cause`: `string | null` (required)
- `cloud.contract_version`: `string | null` (required)
- `cloud.message`: `string` (required)
- `cloud.notice`: `string | null` (required)
  Set when this organization has more computers registered than its plan allows.
- `cloud.ok`: `boolean` (required)
- `cloud.organization_id`: `string | null` (required)
- `configMode`: `string | null` (required)
  The private file's mode, such as 0600.
- `configPath`: `string | null` (required)
- `configured`: `boolean | null` (required)
- `dsn`: `string | null` (required)
  The connection string with the password replaced by asterisks.
- `error`: `string | null` (required)
- `exitCode`: `integer` (required)
  Allowed values: [0,3]
- `offline`: `boolean` (required)
- `ok`: `boolean` (required)
- `organization`: `string | null` (required)
- `properties`: `array of StoreSettingRow` (required)
- `properties[].choices`: `array of string` (required)
- `properties[].document`: `string` (required)
  Which file holds it - the tracked config or the private connection file.
  Allowed values: ["config","private"]
- `properties[].hint`: `string` (required)
- `properties[].key`: `string` (required)
  The dotted setting name, such as store.host or defaults.store.organization.
- `properties[].kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","path","string"]
- `properties[].label`: `string` (required)
- `properties[].masked`: `boolean` (required)
- `properties[].source`: `string` (required)
  The layer that supplied the value, such as config, env or builtin.
- `properties[].value`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `reachable`: `boolean | null` (required)
- `replay`: `one of null, object` (required)
- `rungs`: `array of object` (required)
- `rungs[].detail`: `string` (required)
- `rungs[].name`: `string` (required)
- `rungs[].state`: `string` (required)
  Allowed values: ["ok","warn","fail","skipped"]
- `schema`: `one of null, object` (required)
- `serverVersion`: `string | null` (required)
- `spoolDepth`: `integer` (required)
  Write-backs waiting in the local spool.
- `tunnel`: `one of null, object` (required)
- `validation`: `null` (required)
  Reserved; always null today.
- `warnings`: `array of string` (required)

