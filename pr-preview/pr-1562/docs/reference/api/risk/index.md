# Risk API reference

> The Risk operations Blowhorn defines, with their request fields and responses.

These are the Risk operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Risk

### POST /cli/risk/grid

Show the Risk Profile of every profile on every platform at once: the choice for everyone, each platform's choice for every profile (and whether it is kept for every computer or on this computer only), each profile's own choice, and for each profile on each platform the preset in effect, the level that chose it, and whether it is still warming up and running cautious. Reads the store once.

Show the Risk Profile of every profile on every platform at once: the choice for everyone, each platform's choice for every profile (and whether it is kept for every computer or on this computer only), each profile's own choice, and for each profile on each platform the preset in effect, the level that chose it, and whether it is still warming up and running cautious. Reads the store once.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn risk grid`, one property per parameter.

**Schema:** `RiskGridRequest`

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
  Accepted by 'blowhorn risk grid' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn risk'. One of: bluesky, github, hn, linkedin, reddit, slack, x, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn risk grid' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The Risk Profile of every profile on every platform in one answer - the choice for everyone, each platform's choice for every profile, each profile's own choice, and each cell's preset with the level that chose it - read from the store once. What the desktop Safety page draws its grid from.

**Schema:** `RiskGridResponse`

- `customized_dials`: `array of string` (required)
  The dials this computer's file or environment set outside the preset for everyone; any makes the profile custom.
- `everyone`: `object` (required)
  The choice for every profile on every platform, the slider's own answer.
- `everyone.risk_profile`: `string` (required)
  Allowed values: ["cautious","standard","brisk"]
- `everyone.source`: `string` (required)
  The environment variable, your account's choice, this computer's .blowhorn.yaml, or the built-in standard.
  Allowed values: ["env","account","config","builtin"]
- `ok`: `boolean` (required)
- `platform_defaults`: `object` (required)
  Whether the organization's choices for each platform could be read.
- `platform_defaults.error`: `string | null` (required)
  Why they could not be read; null when they were. Until they can be, every cell resolves as the risk gate does, with each platform read as cautious.
- `platform_defaults.shared`: `boolean` (required)
- `platforms`: `array of object` (required)
  One entry per platform a Risk Profile can be chosen for, in the order the grid draws them.
- `platforms[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `platforms[].risk_profile`: `string | null` (required)
  The platform's choice for every profile; null when it has none and its profiles inherit.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].scope`: `string | null` (required)
  shared when every computer reads it, this_computer when it is kept in this computer's .blowhorn.yaml only.
  Allowed values: ["shared","this_computer",null]
- `platforms[].set_at`: `string | null` (required)
  When a shared choice was set, ISO 8601.
- `platforms[].set_by`: `string | null` (required)
  Who set a shared choice, as the store recorded it.
- `platforms[].source`: `string | null` (required)
  Allowed values: ["store:platform","config:platform",null]
- `profiles`: `array of object` (required)
- `profiles[].cells`: `array of object` (required)
- `profiles[].cells[].effective`: `string` (required)
  What a scheduled run uses now - cautious while warming up, else the chosen preset.
  Allowed values: ["cautious","standard","brisk"]
- `profiles[].cells[].level`: `string` (required)
  Which level chose it: set for this cell, inherited from the platform's or the profile's choice (the more careful one when both choose), from everyone, or built in.
  Allowed values: ["cell","platform","profile","everyone","builtin"]
- `profiles[].cells[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `profiles[].cells[].risk_profile`: `string` (required)
  The preset chosen for this profile on this platform.
  Allowed values: ["cautious","standard","brisk"]
- `profiles[].cells[].set_here`: `boolean` (required)
  True when the choice was made for this profile on this platform.
- `profiles[].cells[].source`: `string` (required)
- `profiles[].cells[].warming`: `boolean` (required)
- `profiles[].name`: `string` (required)
  The profile's display name when it has one, else its name.
- `profiles[].profile`: `string` (required)
  The profile's name, lowercase.
- `profiles[].risk_profile`: `string | null` (required)
  The profile's own choice for every platform; null when it has none.
  Allowed values: ["cautious","standard","brisk",null]
- `profiles[].source`: `string | null` (required)
  Allowed values: ["store:profile","config:profile",null]
- `profiles[].warming`: `boolean` (required)
  True while any of its platforms is still warming up.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, RiskGridResponse`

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

**Variant:** RiskGridResponse

- `customized_dials`: `array of string` (required)
  The dials this computer's file or environment set outside the preset for everyone; any makes the profile custom.
- `everyone`: `object` (required)
  The choice for every profile on every platform, the slider's own answer.
- `everyone.risk_profile`: `string` (required)
  Allowed values: ["cautious","standard","brisk"]
- `everyone.source`: `string` (required)
  The environment variable, your account's choice, this computer's .blowhorn.yaml, or the built-in standard.
  Allowed values: ["env","account","config","builtin"]
- `ok`: `boolean` (required)
- `platform_defaults`: `object` (required)
  Whether the organization's choices for each platform could be read.
- `platform_defaults.error`: `string | null` (required)
  Why they could not be read; null when they were. Until they can be, every cell resolves as the risk gate does, with each platform read as cautious.
- `platform_defaults.shared`: `boolean` (required)
- `platforms`: `array of object` (required)
  One entry per platform a Risk Profile can be chosen for, in the order the grid draws them.
- `platforms[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `platforms[].risk_profile`: `string | null` (required)
  The platform's choice for every profile; null when it has none and its profiles inherit.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].scope`: `string | null` (required)
  shared when every computer reads it, this_computer when it is kept in this computer's .blowhorn.yaml only.
  Allowed values: ["shared","this_computer",null]
- `platforms[].set_at`: `string | null` (required)
  When a shared choice was set, ISO 8601.
- `platforms[].set_by`: `string | null` (required)
  Who set a shared choice, as the store recorded it.
- `platforms[].source`: `string | null` (required)
  Allowed values: ["store:platform","config:platform",null]
- `profiles`: `array of object` (required)
- `profiles[].cells`: `array of object` (required)
- `profiles[].cells[].effective`: `string` (required)
  What a scheduled run uses now - cautious while warming up, else the chosen preset.
  Allowed values: ["cautious","standard","brisk"]
- `profiles[].cells[].level`: `string` (required)
  Which level chose it: set for this cell, inherited from the platform's or the profile's choice (the more careful one when both choose), from everyone, or built in.
  Allowed values: ["cell","platform","profile","everyone","builtin"]
- `profiles[].cells[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `profiles[].cells[].risk_profile`: `string` (required)
  The preset chosen for this profile on this platform.
  Allowed values: ["cautious","standard","brisk"]
- `profiles[].cells[].set_here`: `boolean` (required)
  True when the choice was made for this profile on this platform.
- `profiles[].cells[].source`: `string` (required)
- `profiles[].cells[].warming`: `boolean` (required)
- `profiles[].name`: `string` (required)
  The profile's display name when it has one, else its name.
- `profiles[].profile`: `string` (required)
  The profile's name, lowercase.
- `profiles[].risk_profile`: `string | null` (required)
  The profile's own choice for every platform; null when it has none.
  Allowed values: ["cautious","standard","brisk",null]
- `profiles[].source`: `string | null` (required)
  Allowed values: ["store:profile","config:profile",null]
- `profiles[].warming`: `boolean` (required)
  True while any of its platforms is still warming up.

### POST /cli/risk/set

Choose a Risk Profile: cautious, standard (the built-in default) or brisk. With no --profile and no --platform it is written to .blowhorn.yaml (defaults.risk_profile). With --platform alone it is the choice for every profile on that platform, saved for your whole organization so every computer reads it; when it cannot be saved there (your account does not keep it yet, you are not an organization admin, or the store cannot be reached) it is kept on this computer in .blowhorn.yaml (defaults.risk_profile_by_platform) and the command says so. With --profile it is stored on that profile in the store (Risk Profile, or Risk Profile By Platform with --platform). When a platform's choice and a profile's own choice differ, the more careful one applies. default clears the choice at that scope (for a platform, on this computer too). --dry-run says what would change and writes nothing.

Choose a Risk Profile: cautious, standard (the built-in default) or brisk. With no --profile and no --platform it is written to .blowhorn.yaml (defaults.risk_profile). With --platform alone it is the choice for every profile on that platform, saved for your whole organization so every computer reads it; when it cannot be saved there (your account does not keep it yet, you are not an organization admin, or the store cannot be reached) it is kept on this computer in .blowhorn.yaml (defaults.risk_profile_by_platform) and the command says so. With --profile it is stored on that profile in the store (Risk Profile, or Risk Profile By Platform with --platform). When a platform's choice and a profile's own choice differ, the more careful one applies. default clears the choice at that scope (for a platform, on this computer too). --dry-run says what would change and writes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn risk set`, one property per parameter.

**Schema:** `RiskSetRequest`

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
  Accepted by 'blowhorn risk set' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn risk'. One of: bluesky, github, hn, linkedin, reddit, slack, x, all ('all' means every platform listed here)
- `preset`: `string` (required)
  cautious, standard or brisk; default clears the choice at this scope
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn risk set' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Where the risk profile was written (or, with --dry-run, would be) and the value stored. Clearing a choice with "default" stores an empty value.

**Schema:** `RiskSetResponse`

- `cleared_this_computer`: `boolean` (required)
  Whether clearing a platform's shared choice also cleared this computer's own choice for that platform in .blowhorn.yaml, so the platform inherits again everywhere.
- `dry_run`: `boolean` (required)
- `fallback_reason`: `string | null` (required)
  Why a platform's choice for every profile could not be saved for the whole organization and was kept on this computer instead; null when it was saved where it was asked for.
- `key`: `string` (required)
  The config key or store profile attribute written; organization: <platform> for a platform's choice saved for the whole organization.
- `ok`: `boolean` (required)
- `platform`: `string | null` (required)
- `profile`: `string | null` (required)
- `risk_profile`: `string | null` (required)
  The preset set, null when the choice was cleared.
  Allowed values: ["cautious","standard","brisk",null]
- `scope`: `string` (required)
  Where the choice lives: everyone (this computer's .blowhorn.yaml, every platform), shared (one platform for every profile, saved for the whole organization so every computer reads it), this_computer (one platform for every profile, kept in this computer's .blowhorn.yaml because the shared choice could not be saved), or profile (a profile's own choice in the store).
  Allowed values: ["everyone","shared","this_computer","profile"]
- `value`: `string | null` (required)
  The value written. A per-platform store attribute holds a comma-joined platform:preset list; null or empty when cleared.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, RiskSetResponse`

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

**Variant:** RiskSetResponse

- `cleared_this_computer`: `boolean` (required)
  Whether clearing a platform's shared choice also cleared this computer's own choice for that platform in .blowhorn.yaml, so the platform inherits again everywhere.
- `dry_run`: `boolean` (required)
- `fallback_reason`: `string | null` (required)
  Why a platform's choice for every profile could not be saved for the whole organization and was kept on this computer instead; null when it was saved where it was asked for.
- `key`: `string` (required)
  The config key or store profile attribute written; organization: <platform> for a platform's choice saved for the whole organization.
- `ok`: `boolean` (required)
- `platform`: `string | null` (required)
- `profile`: `string | null` (required)
- `risk_profile`: `string | null` (required)
  The preset set, null when the choice was cleared.
  Allowed values: ["cautious","standard","brisk",null]
- `scope`: `string` (required)
  Where the choice lives: everyone (this computer's .blowhorn.yaml, every platform), shared (one platform for every profile, saved for the whole organization so every computer reads it), this_computer (one platform for every profile, kept in this computer's .blowhorn.yaml because the shared choice could not be saved), or profile (a profile's own choice in the store).
  Allowed values: ["everyone","shared","this_computer","profile"]
- `value`: `string | null` (required)
  The value written. A per-platform store attribute holds a comma-joined platform:preset list; null or empty when cleared.

### POST /cli/risk/show

Show the Risk Profile in effect for each platform: the one chosen, the level and the source that chose it (--profile reads that profile's choices from the store; every run also reads the organization's choice for each platform, .blowhorn.yaml, BLOWHORN_RISK_PROFILE, your account's choice and the built-in standard) and what the preset sets. When a platform's choice and a profile's own choice differ, the more careful one applies. A new profile or computer still runs cautious until it is warm, whatever is chosen.

Show the Risk Profile in effect for each platform: the one chosen, the level and the source that chose it (--profile reads that profile's choices from the store; every run also reads the organization's choice for each platform, .blowhorn.yaml, BLOWHORN_RISK_PROFILE, your account's choice and the built-in standard) and what the preset sets. When a platform's choice and a profile's own choice differ, the more careful one applies. A new profile or computer still runs cautious until it is warm, whatever is chosen.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn risk show`, one property per parameter.

**Schema:** `RiskShowRequest`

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
  Accepted by 'blowhorn risk show' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn risk'. One of: bluesky, github, hn, linkedin, reddit, slack, x, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn risk show' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The effective risk profile for each platform (or the one named), with the layer that chose it, the dials it sets, and the dials set outside it.

**Schema:** `RiskShowResponse`

- `customized_dials`: `array of string` (required)
  The dials this machine's file or environment set outside the chosen preset, to a value the preset would not have set; a profile with any is a custom profile. Machine-wide, the same for every platform row.
- `ok`: `boolean` (required)
- `platform_defaults`: `object` (required)
  Whether the organization's choices for each platform could be read for this answer.
- `platform_defaults.error`: `string | null` (required)
  Why the organization's platform choices could not be read; null when they were. Until they can be read, scheduled runs treat each platform as cautious.
- `platform_defaults.shared`: `boolean` (required)
  True when they were read (or no store is set up, so there are none); false when the read failed.
- `platforms`: `array of object` (required)
- `platforms[].concurrency`: `object` (required)
  How much may run at once under this platform's preset, each value with the layer that supplied it (the preset itself, the file, or the environment).
- `platforms[].concurrency.max_runs`: `integer | null` (required)
  Most runs at once across everything; null for no global limit.
- `platforms[].concurrency.max_runs_source`: `string` (required)
  Which layer supplied max_runs (risk_profile, config or env).
- `platforms[].concurrency.per_platform`: `string` (required)
  platform - one profile's run at a time on a platform; profile - runs for different profiles may share a platform.
  Allowed values: ["platform","profile"]
- `platforms[].concurrency.per_platform_source`: `string` (required)
  Which layer supplied per_platform (risk_profile, config or env).
- `platforms[].level`: `string` (required)
  The scope of the layer that chose it, most specific first: one run, one activity, one profile on one platform (cell), the platform's choice for every profile, the profile's own choice for every platform, everyone, or the built-in standard. When a platform and a profile both choose, the more careful one is the one named.
  Allowed values: ["run","activity","cell","platform","profile","everyone","builtin"]
- `platforms[].outreach`: `string` (required)
  Whether outreach (connect, invite, follow) may run - off, established or on (risk_profile.py PRESETS).
  Allowed values: ["off","established","on"]
- `platforms[].pace`: `string` (required)
  The preset's pace (slow, normal or fast).
- `platforms[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `platforms[].platform_choice`: `string | null` (required)
  What the platform's own choice for every profile says, whether or not it won; null when the platform has none.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].platform_source`: `string | null` (required)
  Where the platform's own choice comes from (store:platform for the organization's, config:platform for this computer's file); null when there is none.
- `platforms[].profile_choice`: `string | null` (required)
  What the profile's own choice for every platform says, whether or not it won; null for no profile or no choice.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].profile_source`: `string | null` (required)
  Where the profile's own choice comes from (store:profile or config:profile); null when there is none.
- `platforms[].quiet_hours`: `array of integer | null` (required)
  [start_hour, end_hour] local time during which nothing runs; null when there are none.
- `platforms[].risk_profile`: `string` (required)
  Allowed values: ["cautious","standard","brisk"]
- `platforms[].source`: `string` (required)
  Which layer chose the profile (for example a command-line flag, the store, the organization's choice for the platform, the config file or the built-in default).
- `platforms[].warmup_days`: `integer` (required)
- `profile`: `string | null` (required)
  The Blowhorn profile asked about, null for the machine-wide answer.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, RiskShowResponse`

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

**Variant:** RiskShowResponse

- `customized_dials`: `array of string` (required)
  The dials this machine's file or environment set outside the chosen preset, to a value the preset would not have set; a profile with any is a custom profile. Machine-wide, the same for every platform row.
- `ok`: `boolean` (required)
- `platform_defaults`: `object` (required)
  Whether the organization's choices for each platform could be read for this answer.
- `platform_defaults.error`: `string | null` (required)
  Why the organization's platform choices could not be read; null when they were. Until they can be read, scheduled runs treat each platform as cautious.
- `platform_defaults.shared`: `boolean` (required)
  True when they were read (or no store is set up, so there are none); false when the read failed.
- `platforms`: `array of object` (required)
- `platforms[].concurrency`: `object` (required)
  How much may run at once under this platform's preset, each value with the layer that supplied it (the preset itself, the file, or the environment).
- `platforms[].concurrency.max_runs`: `integer | null` (required)
  Most runs at once across everything; null for no global limit.
- `platforms[].concurrency.max_runs_source`: `string` (required)
  Which layer supplied max_runs (risk_profile, config or env).
- `platforms[].concurrency.per_platform`: `string` (required)
  platform - one profile's run at a time on a platform; profile - runs for different profiles may share a platform.
  Allowed values: ["platform","profile"]
- `platforms[].concurrency.per_platform_source`: `string` (required)
  Which layer supplied per_platform (risk_profile, config or env).
- `platforms[].level`: `string` (required)
  The scope of the layer that chose it, most specific first: one run, one activity, one profile on one platform (cell), the platform's choice for every profile, the profile's own choice for every platform, everyone, or the built-in standard. When a platform and a profile both choose, the more careful one is the one named.
  Allowed values: ["run","activity","cell","platform","profile","everyone","builtin"]
- `platforms[].outreach`: `string` (required)
  Whether outreach (connect, invite, follow) may run - off, established or on (risk_profile.py PRESETS).
  Allowed values: ["off","established","on"]
- `platforms[].pace`: `string` (required)
  The preset's pace (slow, normal or fast).
- `platforms[].platform`: `string` (required)
  Allowed values: ["linkedin","x","bluesky","reddit","hn","slack","github"]
- `platforms[].platform_choice`: `string | null` (required)
  What the platform's own choice for every profile says, whether or not it won; null when the platform has none.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].platform_source`: `string | null` (required)
  Where the platform's own choice comes from (store:platform for the organization's, config:platform for this computer's file); null when there is none.
- `platforms[].profile_choice`: `string | null` (required)
  What the profile's own choice for every platform says, whether or not it won; null for no profile or no choice.
  Allowed values: ["cautious","standard","brisk",null]
- `platforms[].profile_source`: `string | null` (required)
  Where the profile's own choice comes from (store:profile or config:profile); null when there is none.
- `platforms[].quiet_hours`: `array of integer | null` (required)
  [start_hour, end_hour] local time during which nothing runs; null when there are none.
- `platforms[].risk_profile`: `string` (required)
  Allowed values: ["cautious","standard","brisk"]
- `platforms[].source`: `string` (required)
  Which layer chose the profile (for example a command-line flag, the store, the organization's choice for the platform, the config file or the built-in default).
- `platforms[].warmup_days`: `integer` (required)
- `profile`: `string | null` (required)
  The Blowhorn profile asked about, null for the machine-wide answer.

