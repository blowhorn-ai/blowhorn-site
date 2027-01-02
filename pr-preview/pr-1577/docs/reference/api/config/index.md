# Config API reference

> The Config operations Blowhorn defines, with their request fields and responses.

These are the Config operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Config

### POST /cli/config/get

Print one option's effective value and which layer supplied it (a flag, the environment, the file or the built-in). With --json, the same row 'config show --json' carries for the option.

Print one option's effective value and which layer supplied it (a flag, the environment, the file or the built-in). With --json, the same row 'config show --json' carries for the option.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn config get`, one property per parameter.

**Schema:** `ConfigGetRequest`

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
  Emit the option report as machine-readable JSON
  Default: false
- `key`: `string` (required)
  Dotted option key, defaults.<name>, as 'blowhorn config show --json' lists them
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn config get' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn config': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn config get' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints one option as `config show` lists it, plus the path of the `.blowhorn.yaml` that holds it.

**Schema:** `ConfigGetResponse`

- `accepts_number`: `boolean` (required)
- `builtin`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `by_platform`: `array of object`
  The `pace` row only: the effective pace for every platform and the layer that supplied it (`pace_by_platform`, `defaults.pace`, `env`, `risk_profile` or `builtin`).
- `by_platform[].pace`: `string` (required)
- `by_platform[].platform`: `string` (required)
- `by_platform[].source`: `string` (required)
- `choices`: `array of string` (required)
  The accepted values of an `enum` option; empty otherwise.
- `cli_flag`: `string` (required)
  The flag that sets it for one run, or an empty string when it has none.
- `document`: `string`
  Which document holds the option.
  Allowed values: ["config","private"]
- `document_path`: `string` (required)
  The path of that document (`config get` only).
- `editable`: `boolean` (required)
  Whether `config set` can store it.
- `effective`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `env`: `string` (required)
  The environment variable that overrides it.
- `env_value`: `one of string, null, object` (required)
  The raw override string when the variable is set, otherwise null.
- `hint`: `string` (required)
- `key`: `string` (required)
  The option's short name, also its `env_overrides` key.
- `kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","map","path","string"]
- `label`: `string` (required)
- `masked`: `boolean`
  True for a secret option, whose values are {set: boolean}.
- `ok`: `any` (required)
- `path`: `string | null` (required)
  The dotted path in the document (`defaults.headless`), or null for an option with no stored form.
- `source`: `string` (required)
  The layer that supplied effective, such as config, env, builtin or risk_profile.
- `stored`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ConfigGetResponse`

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

**Variant:** ConfigGetResponse

- `accepts_number`: `boolean` (required)
- `builtin`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `by_platform`: `array of object`
  The `pace` row only: the effective pace for every platform and the layer that supplied it (`pace_by_platform`, `defaults.pace`, `env`, `risk_profile` or `builtin`).
- `by_platform[].pace`: `string` (required)
- `by_platform[].platform`: `string` (required)
- `by_platform[].source`: `string` (required)
- `choices`: `array of string` (required)
  The accepted values of an `enum` option; empty otherwise.
- `cli_flag`: `string` (required)
  The flag that sets it for one run, or an empty string when it has none.
- `document`: `string`
  Which document holds the option.
  Allowed values: ["config","private"]
- `document_path`: `string` (required)
  The path of that document (`config get` only).
- `editable`: `boolean` (required)
  Whether `config set` can store it.
- `effective`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `env`: `string` (required)
  The environment variable that overrides it.
- `env_value`: `one of string, null, object` (required)
  The raw override string when the variable is set, otherwise null.
- `hint`: `string` (required)
- `key`: `string` (required)
  The option's short name, also its `env_overrides` key.
- `kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","map","path","string"]
- `label`: `string` (required)
- `masked`: `boolean`
  True for a secret option, whose values are {set: boolean}.
- `ok`: `any` (required)
- `path`: `string | null` (required)
  The dotted path in the document (`defaults.headless`), or null for an option with no stored form.
- `source`: `string` (required)
  The layer that supplied effective, such as config, env, builtin or risk_profile.
- `stored`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.

### POST /cli/config/path

Print the effective global config file path.

Print the effective global config file path.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn config path`, one property per parameter.

**Schema:** `ConfigPathRequest`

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
  Emit the option report as machine-readable JSON
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn config path' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn config': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn config path' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The effective global config file path Blowhorn resolves for this run.

**Schema:** `ConfigPathResponse`

- `ok`: `any` (required)
- `path`: `string` (required)
  The resolved path of the `.blowhorn.yaml` this run uses.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ConfigPathResponse`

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

**Variant:** ConfigPathResponse

- `ok`: `any` (required)
- `path`: `string` (required)
  The resolved path of the `.blowhorn.yaml` this run uses.

### POST /cli/config/set

Set a dotted key in the global config file, keeping the file's comments, key order and unknown keys as written. A key the engine reads is stored in its own type (defaults.headless becomes a boolean, defaults.exclude a list even for one name, an empty value clears the key); for any other key, true/false become booleans and comma-delimited values become lists. A value that starts with a dash is read as an option unless you end the options first: write "blowhorn config set <key> -- <value>", which is also how a refused value gets the sentence saying what a valid one is.

Set a dotted key in the global config file, keeping the file's comments, key order and unknown keys as written. A key the engine reads is stored in its own type (defaults.headless becomes a boolean, defaults.exclude a list even for one name, an empty value clears the key); for any other key, true/false become booleans and comma-delimited values become lists. A value that starts with a dash is read as an option unless you end the options first: write "blowhorn config set <key> -- <value>", which is also how a refused value gets the sentence saying what a valid one is.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn config set`, one property per parameter.

**Schema:** `ConfigSetRequest`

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
  Emit the option report as machine-readable JSON
  Default: false
- `key`: `string` (required)
  Dotted option key, defaults.<name>, as 'blowhorn config show --json' lists them
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn config set' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn config': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn config set' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `value`: `string`
  Value to assign to the key; pass an explicit '' to clear a stored value
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the result of storing one option. A real write prints the whole document as `config show`
does with the key written; a `--dry-run` prints only the key, the value that would be stored and
the path.

**Schema:** `ConfigSetResponse`

**Variant:** ConfigSetDryRun

- `dry_run`: `any` (required)
- `key`: `string` (required)
- `ok`: `any` (required)
- `path`: `string` (required)
- `value`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.

**Variant:** ConfigSetWritten

- `caps`: `array of ConfigCapRow` (required)
  The same daily-cap report `config show` prints.
- `caps[].action`: `string` (required)
  The gate's action name; a user's `follow_per_day` is reported here as outreach.
  Allowed values: ["post","reaction","comment","share","outreach","accept"]
- `caps[].ceiling_per_day`: `integer` (required)
  The built-in per-day ceiling for this platform and action.
- `caps[].effective_per_day`: `integer` (required)
  The lower of the ceiling and the user's value (the ceiling when unset).
- `caps[].error`: `string`
  Present only when `source` is `invalid`; names the unreadable `defaults.caps` entry.
- `caps[].platform`: `string` (required)
  The platform's canonical name (x, linkedin, hn, ...).
- `caps[].source`: `string` (required)
  `config` when the file sets the user's value, `none` when only the ceiling stands, `invalid` when `defaults.caps` cannot be read (the row then shows the ceiling and `error` says why; scheduled jobs are held until it is fixed).
  Allowed values: ["config","none","invalid"]
- `caps[].user_per_day`: `integer | null` (required)
  The user's own per-day cap from `defaults.caps`, or null when unset.
- `changed_keys`: `array of string` (required)
- `created`: `boolean` (required)
  Whether the write created the file.
- `dry_run`: `any` (required)
- `env_overrides`: `object` (required)
- `exists`: `boolean` (required)
- `key`: `string` (required)
- `ok`: `any` (required)
- `options`: `array of ConfigOptionRow` (required)
- `options[].accepts_number`: `boolean` (required)
- `options[].builtin`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].by_platform`: `array of object`
  The `pace` row only: the effective pace for every platform and the layer that supplied it (`pace_by_platform`, `defaults.pace`, `env`, `risk_profile` or `builtin`).
- `options[].by_platform[].pace`: `string` (required)
- `options[].by_platform[].platform`: `string` (required)
- `options[].by_platform[].source`: `string` (required)
- `options[].choices`: `array of string` (required)
  The accepted values of an `enum` option; empty otherwise.
- `options[].cli_flag`: `string` (required)
  The flag that sets it for one run, or an empty string when it has none.
- `options[].document`: `string`
  Which document holds the option.
  Allowed values: ["config","private"]
- `options[].document_path`: `string`
  The path of that document (`config get` only).
- `options[].editable`: `boolean` (required)
  Whether `config set` can store it.
- `options[].effective`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].env`: `string` (required)
  The environment variable that overrides it.
- `options[].env_value`: `one of string, null, object` (required)
  The raw override string when the variable is set, otherwise null.
- `options[].hint`: `string` (required)
- `options[].key`: `string` (required)
  The option's short name, also its `env_overrides` key.
- `options[].kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","map","path","string"]
- `options[].label`: `string` (required)
- `options[].masked`: `boolean`
  True for a secret option, whose values are {set: boolean}.
- `options[].ok`: `any`
- `options[].path`: `string | null` (required)
  The dotted path in the document (`defaults.headless`), or null for an option with no stored form.
- `options[].source`: `string` (required)
  The layer that supplied effective, such as config, env, builtin or risk_profile.
- `options[].stored`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `path`: `string` (required)
- `unknown_keys`: `array of string` (required)
- `value`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `version`: `integer | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ConfigSetResponse`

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

**Variant:** ConfigSetResponse


### POST /cli/config/show

Display the current global config file contents. With --json, report every option .blowhorn.yaml honours instead: the value stored in the file, the environment override in force, the effective value and which of them supplied it, plus any keys under defaults the engine does not read.

Display the current global config file contents. With --json, report every option .blowhorn.yaml honours instead: the value stored in the file, the environment override in force, the effective value and which of them supplied it, plus any keys under defaults the engine does not read.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn config show`, one property per parameter.

**Schema:** `ConfigShowRequest`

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
  Emit the option report as machine-readable JSON
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn config show' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn config': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn config show' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the global config document and every option in it: its stored, built-in and effective
value, which layer supplied it, and the environment variable that overrides it.

**Schema:** `ConfigShowResponse`

- `caps`: `array of ConfigCapRow` (required)
  Every platform action's daily cap: the built-in ceiling, the user's own value from `defaults.caps` when set, and the effective (lower) number.
- `caps[].action`: `string` (required)
  The gate's action name; a user's `follow_per_day` is reported here as outreach.
  Allowed values: ["post","reaction","comment","share","outreach","accept"]
- `caps[].ceiling_per_day`: `integer` (required)
  The built-in per-day ceiling for this platform and action.
- `caps[].effective_per_day`: `integer` (required)
  The lower of the ceiling and the user's value (the ceiling when unset).
- `caps[].error`: `string`
  Present only when `source` is `invalid`; names the unreadable `defaults.caps` entry.
- `caps[].platform`: `string` (required)
  The platform's canonical name (x, linkedin, hn, ...).
- `caps[].source`: `string` (required)
  `config` when the file sets the user's value, `none` when only the ceiling stands, `invalid` when `defaults.caps` cannot be read (the row then shows the ceiling and `error` says why; scheduled jobs are held until it is fixed).
  Allowed values: ["config","none","invalid"]
- `caps[].user_per_day`: `integer | null` (required)
  The user's own per-day cap from `defaults.caps`, or null when unset.
- `env_overrides`: `object` (required)
  Option key to the environment variable that overrides it.
- `exists`: `boolean` (required)
- `ok`: `any` (required)
- `options`: `array of ConfigOptionRow` (required)
- `options[].accepts_number`: `boolean` (required)
- `options[].builtin`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].by_platform`: `array of object`
  The `pace` row only: the effective pace for every platform and the layer that supplied it (`pace_by_platform`, `defaults.pace`, `env`, `risk_profile` or `builtin`).
- `options[].by_platform[].pace`: `string` (required)
- `options[].by_platform[].platform`: `string` (required)
- `options[].by_platform[].source`: `string` (required)
- `options[].choices`: `array of string` (required)
  The accepted values of an `enum` option; empty otherwise.
- `options[].cli_flag`: `string` (required)
  The flag that sets it for one run, or an empty string when it has none.
- `options[].document`: `string`
  Which document holds the option.
  Allowed values: ["config","private"]
- `options[].document_path`: `string`
  The path of that document (`config get` only).
- `options[].editable`: `boolean` (required)
  Whether `config set` can store it.
- `options[].effective`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].env`: `string` (required)
  The environment variable that overrides it.
- `options[].env_value`: `one of string, null, object` (required)
  The raw override string when the variable is set, otherwise null.
- `options[].hint`: `string` (required)
- `options[].key`: `string` (required)
  The option's short name, also its `env_overrides` key.
- `options[].kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","map","path","string"]
- `options[].label`: `string` (required)
- `options[].masked`: `boolean`
  True for a secret option, whose values are {set: boolean}.
- `options[].ok`: `any`
- `options[].path`: `string | null` (required)
  The dotted path in the document (`defaults.headless`), or null for an option with no stored form.
- `options[].source`: `string` (required)
  The layer that supplied effective, such as config, env, builtin or risk_profile.
- `options[].stored`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `path`: `string` (required)
  The config file read.
- `unknown_keys`: `array of string` (required)
  Dotted `defaults.*` keys the document holds that no option describes.
- `version`: `integer | null` (required)
  The document's `version`, or null when it has none (or does not exist).

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ConfigShowResponse`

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

**Variant:** ConfigShowResponse

- `caps`: `array of ConfigCapRow` (required)
  Every platform action's daily cap: the built-in ceiling, the user's own value from `defaults.caps` when set, and the effective (lower) number.
- `caps[].action`: `string` (required)
  The gate's action name; a user's `follow_per_day` is reported here as outreach.
  Allowed values: ["post","reaction","comment","share","outreach","accept"]
- `caps[].ceiling_per_day`: `integer` (required)
  The built-in per-day ceiling for this platform and action.
- `caps[].effective_per_day`: `integer` (required)
  The lower of the ceiling and the user's value (the ceiling when unset).
- `caps[].error`: `string`
  Present only when `source` is `invalid`; names the unreadable `defaults.caps` entry.
- `caps[].platform`: `string` (required)
  The platform's canonical name (x, linkedin, hn, ...).
- `caps[].source`: `string` (required)
  `config` when the file sets the user's value, `none` when only the ceiling stands, `invalid` when `defaults.caps` cannot be read (the row then shows the ceiling and `error` says why; scheduled jobs are held until it is fixed).
  Allowed values: ["config","none","invalid"]
- `caps[].user_per_day`: `integer | null` (required)
  The user's own per-day cap from `defaults.caps`, or null when unset.
- `env_overrides`: `object` (required)
  Option key to the environment variable that overrides it.
- `exists`: `boolean` (required)
- `ok`: `any` (required)
- `options`: `array of ConfigOptionRow` (required)
- `options[].accepts_number`: `boolean` (required)
- `options[].builtin`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].by_platform`: `array of object`
  The `pace` row only: the effective pace for every platform and the layer that supplied it (`pace_by_platform`, `defaults.pace`, `env`, `risk_profile` or `builtin`).
- `options[].by_platform[].pace`: `string` (required)
- `options[].by_platform[].platform`: `string` (required)
- `options[].by_platform[].source`: `string` (required)
- `options[].choices`: `array of string` (required)
  The accepted values of an `enum` option; empty otherwise.
- `options[].cli_flag`: `string` (required)
  The flag that sets it for one run, or an empty string when it has none.
- `options[].document`: `string`
  Which document holds the option.
  Allowed values: ["config","private"]
- `options[].document_path`: `string`
  The path of that document (`config get` only).
- `options[].editable`: `boolean` (required)
  Whether `config set` can store it.
- `options[].effective`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `options[].env`: `string` (required)
  The environment variable that overrides it.
- `options[].env_value`: `one of string, null, object` (required)
  The raw override string when the variable is set, otherwise null.
- `options[].hint`: `string` (required)
- `options[].key`: `string` (required)
  The option's short name, also its `env_overrides` key.
- `options[].kind`: `string` (required)
  Allowed values: ["bool","enum","int","list","map","path","string"]
- `options[].label`: `string` (required)
- `options[].masked`: `boolean`
  True for a secret option, whose values are {set: boolean}.
- `options[].ok`: `any`
- `options[].path`: `string | null` (required)
  The dotted path in the document (`defaults.headless`), or null for an option with no stored form.
- `options[].source`: `string` (required)
  The layer that supplied effective, such as config, env, builtin or risk_profile.
- `options[].stored`: `ConfigOptionValue` (required)
  A value a config option can hold: a string, number, integer, boolean, a list of strings, null
  (unset), or, for a masked option such as `store.password`, the object `{set: boolean}` that says
  whether a value exists and never carries it.
- `path`: `string` (required)
  The config file read.
- `unknown_keys`: `array of string` (required)
  Dotted `defaults.*` keys the document holds that no option describes.
- `version`: `integer | null` (required)
  The document's `version`, or null when it has none (or does not exist).

