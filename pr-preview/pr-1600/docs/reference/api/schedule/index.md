# Schedule API reference

> The Schedule operations Blowhorn defines, with their request fields and responses.

These are the Schedule operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Schedule

### POST /cli/schedule/bootstrap

Preview or write a validated schedule starter set.

Preview or write a validated schedule starter set.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule bootstrap`, one property per parameter.

**Schema:** `ScheduleBootstrapRequest`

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
  Accepted by 'blowhorn schedule bootstrap' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `replace`: `boolean`
  Replace the current scheduled actions before writing sample ones
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule bootstrap' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule bootstrap prints with --json on success: the sample rows it loaded into the schedule, or with --dry-run the rows it would load. Without --json a real run prints nothing.

**Schema:** `ScheduleBootstrapResponse`

- `activities`: `array of object` (required)
  The sample schedule rows, each keyed by schedule column name (Enabled, Command, Profile, Platform, Params, Run At, Recurrence, Status, ...).
- `count`: `integer` (required)
- `dry_run`: `boolean`
  Present and true only with --dry-run.
- `ok`: `boolean` (required)
- `replace`: `boolean` (required)
  Whether existing rows were (or would be) replaced.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleBootstrapResponse`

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

**Variant:** ScheduleBootstrapResponse

- `activities`: `array of object` (required)
  The sample schedule rows, each keyed by schedule column name (Enabled, Command, Profile, Platform, Params, Run At, Recurrence, Status, ...).
- `count`: `integer` (required)
- `dry_run`: `boolean`
  Present and true only with --dry-run.
- `ok`: `boolean` (required)
- `replace`: `boolean` (required)
  Whether existing rows were (or would be) replaced.

### POST /cli/schedule/delete

Delete a scheduled action by number.

Delete a scheduled action by number.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule delete`, one property per parameter.

**Schema:** `ScheduleDeleteRequest`

- `activity`: `integer` (required)
  Activity number to delete
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `expected_fingerprint`: `string`
  Reject the delete if the current activity fingerprint no longer matches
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
  Accepted by 'blowhorn schedule delete' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule delete' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule delete prints with --json on success: the deleted activity, or with --dry-run the activity and fingerprint it would delete.

**Schema:** `ScheduleDeleteResponse`

**Variant:** ScheduleDeleted

- `activity`: `integer | null` (required)
- `deleted`: `boolean` (required)
- `ok`: `boolean` (required)
- `values`: `ScheduleValues` (required)
  A schedule row's columns, each a string (empty when unset): the command and its params as
  `key=value;key=value`, when it runs and how it repeats, its retry budget, its status and the lock a
  running machine holds.
- `values.Command`: `string` (required)
- `values.Driver Mode`: `string` (required)
- `values.Enabled`: `string` (required)
- `values.Last Error`: `string` (required)
- `values.Last Log Path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach. `schedule get` fills it; `schedule save` answers it empty, and takes the one `schedule get` printed back without storing it.
- `values.Last Run At`: `string` (required)
- `values.Locked At`: `string` (required)
- `values.Locked By`: `string` (required)
- `values.Max Retries`: `string` (required)
  The retry budget for each arming: how many times a failed run is retried before the row is failed. Raising it alone does not schedule a failed row again.
- `values.Next Run At`: `string` (required)
  When the row is next due, in local time. Empty on a completed or failed row means never due again. An update that gives a completed or failed row a Next Run At, or changes its Run At, schedules it again in the same write: Status scheduled and Retry Count 0, with Last Run At, Last Error and Last Log Path kept, unless the update sets Status itself.
- `values.Params`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Recurrence`: `string` (required)
- `values.Retry Count`: `string` (required)
  Failed attempts since the row was last armed. A success sets it to 0, and so does an update that schedules a completed or failed row again.
- `values.Retry Delay Minutes`: `string` (required)
- `values.Risk Profile`: `string` (required)
  The activity's own Risk Profile (#1009): `cautious`, `standard` or `brisk`, or empty to inherit the preset its profile and platform resolve to.
- `values.Run At`: `string` (required)
- `values.Status`: `string` (required)

**Variant:** ScheduleDeleteDryRun

- `activity`: `integer | null` (required)
- `dry_run`: `boolean` (required)
- `expected_fingerprint`: `string | null` (required)
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleDeleteResponse`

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

**Variant:** ScheduleDeleteResponse


### POST /cli/schedule/destinations

List the post destinations that belong to an organization rather than to a person -- the organization blogs today -- and whether this organization has each one: a destination is set up when at least one of its profiles is opted in to it (a platform opt-in in the store, the same fact 'blowhorn post' reads to decide who may publish there). A destination no profile is opted in to can never be posted to, so the desktop app offers no new activity for it; activities already saved for it still show and run. Reads the store once; writes nothing.

List the post destinations that belong to an organization rather than to a person -- the organization blogs today -- and whether this organization has each one: a destination is set up when at least one of its profiles is opted in to it (a platform opt-in in the store, the same fact 'blowhorn post' reads to decide who may publish there). A destination no profile is opted in to can never be posted to, so the desktop app offers no new activity for it; activities already saved for it still show and run. Reads the store once; writes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule destinations`, one property per parameter.

**Schema:** `ScheduleDestinationsRequest`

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
  Accepted by 'blowhorn schedule destinations' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule destinations' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule destinations prints with --json: each post destination that belongs to an organization rather than to a person, and whether a profile of this organization is opted in to it. The desktop app offers a new activity for a destination only when it is set up.

**Schema:** `ScheduleDestinationsResponse`

- `destinations`: `array of object` (required)
- `destinations[].configured`: `boolean` (required)
  At least one profile is opted in to this destination.
- `destinations[].platform`: `string` (required)
  The platform name a content item or a scheduled activity uses (layer5, meshery).
- `destinations[].profiles`: `array of string` (required)
  The profiles opted in, lowercased and sorted.
- `destinations[].site`: `string` (required)
  The site the destination publishes to.
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleDestinationsResponse`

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

**Variant:** ScheduleDestinationsResponse

- `destinations`: `array of object` (required)
- `destinations[].configured`: `boolean` (required)
  At least one profile is opted in to this destination.
- `destinations[].platform`: `string` (required)
  The platform name a content item or a scheduled activity uses (layer5, meshery).
- `destinations[].profiles`: `array of string` (required)
  The profiles opted in, lowercased and sorted.
- `destinations[].site`: `string` (required)
  The site the destination publishes to.
- `ok`: `boolean` (required)

### POST /cli/schedule/duty

Say whether the fleet is on duty: whether this computer is paused, whether someone paused every computer in your organization, and whether everything is stopped, with who did it, when and why. It reads only those three, never the run history, so it answers quickly however long your history is. Reads only -- it claims nothing and changes nothing.

Say whether the fleet is on duty: whether this computer is paused, whether someone paused every computer in your organization, and whether everything is stopped, with who did it, when and why. It reads only those three, never the run history, so it answers quickly however long your history is. Reads only -- it claims nothing and changes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule duty`, one property per parameter.

**Schema:** `ScheduleDutyRequest`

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
  Accepted by 'blowhorn schedule duty' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule duty' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule duty prints with --json: whether the fleet is held, and by which scope (#4219). `machine` is this computer's own pause (its pause file), `pause` the organization-wide pause and `stop` the organization-wide stop, each in the shape `schedule list` gives them. The read never touches the run history, the schedules or the profiles, so a long history can never make the fleet's duty unknown. When the organization's pause or stop cannot be read, the same shape prints with ok: false, `pause` and `stop` null, `code` the registered error code (blowhorn-engine-1024) and a non-zero exit (the store away); `machine` still answers. Read-only.

**Schema:** `ScheduleDutyResponse`

- `code`: `string`
  The registered error code (blowhorn-engine-1024) when `ok` is false; absent otherwise.
- `machine`: `object` (required)
  This computer's own duty: the pause file's state, readable without the store.
- `machine.by`: `string`
  Who paused; absent when none.
- `machine.host`: `string` (required)
  This computer's name.
- `machine.paused`: `boolean` (required)
  Whether this computer is paused (its pause file stands; a file that cannot be read fails closed, paused).
- `machine.reason`: `string`
  Why; absent when none.
- `machine.since`: `string`
  When the pause started, as the file carries it; absent when none.
- `ok`: `boolean` (required)
  Whether the organization's pause and stop were read; false means `pause` and `stop` are unknown, not absent.
- `pause`: `one of PauseState, null` (required)
  The organization-wide pause (`schedule pause --all`) with who set it, or null when none is set or it could not be read (`ok` says which).
- `stop`: `one of StopState, null` (required)
  The organization-wide stop, or null when nothing is stopped or it could not be read (`ok` says which).

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleDutyResponse`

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

**Variant:** ScheduleDutyResponse

- `code`: `string`
  The registered error code (blowhorn-engine-1024) when `ok` is false; absent otherwise.
- `machine`: `object` (required)
  This computer's own duty: the pause file's state, readable without the store.
- `machine.by`: `string`
  Who paused; absent when none.
- `machine.host`: `string` (required)
  This computer's name.
- `machine.paused`: `boolean` (required)
  Whether this computer is paused (its pause file stands; a file that cannot be read fails closed, paused).
- `machine.reason`: `string`
  Why; absent when none.
- `machine.since`: `string`
  When the pause started, as the file carries it; absent when none.
- `ok`: `boolean` (required)
  Whether the organization's pause and stop were read; false means `pause` and `stop` are unknown, not absent.
- `pause`: `one of PauseState, null` (required)
  The organization-wide pause (`schedule pause --all`) with who set it, or null when none is set or it could not be read (`ok` says which).
- `stop`: `one of StopState, null` (required)
  The organization-wide stop, or null when nothing is stopped or it could not be read (`ok` says which).

### POST /cli/schedule/fleet

List every computer sharing your schedule whose background service has reported lately, and whether each is on duty, read from the last scheduler pass it recorded in the store: a pass that ran says on duty, a paused one says off duty, and one that failed says last pass failed. A computer with no pass in the reporting window (about half an hour) is left out, because nothing recent says what it is doing. Reads only -- it claims nothing and changes nothing.

List every computer sharing your schedule whose background service has reported lately, and whether each is on duty, read from the last scheduler pass it recorded in the store: a pass that ran says on duty, a paused one says off duty, and one that failed says last pass failed. A computer with no pass in the reporting window (about half an hour) is left out, because nothing recent says what it is doing. Reads only -- it claims nothing and changes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule fleet`, one property per parameter.

**Schema:** `ScheduleFleetRequest`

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
  Accepted by 'blowhorn schedule fleet' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule fleet' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule fleet prints with --json: the fleet's duty answer (#4219). `computers` holds each computer whose background service recorded a scheduler pass in the store within the last-known window, with the duty that pass shows and whether the computer has been heard from since. Admin state and connectivity are separate (#2074): duty is the last reported admin state, connectivity is derived from how long ago the pass was. A computer with no pass in the window is not listed, so a reader that knows of it from elsewhere counts it as not reporting, never as on duty. `machine` is this computer's own pause, `pause` the organization-wide one; neither needs the run history. `history` says how far the run-history read behind `computers` reached: available, truncated (the page cap ended it inside the window) or unavailable, with the registered error code in the two latter cases, so a reader always has the state or a coded way forward, never a dead end. With --json and a non-zero exit (the store away), the same shape prints with ok: false. Read-only.

**Schema:** `ScheduleFleetResponse`

- `computers`: `array of object` (required)
  One entry per computer, by host name.
- `computers[].connectivity`: `string` (required)
  `connected` while the last pass is inside three missed check-ins, or a pass is in flight on a live claim lease; `unreachable` past them. A computer silent longer than the last-known window is not listed at all.
  Allowed values: ["connected","unreachable"]
- `computers[].duty`: `string` (required)
  `on_duty` when the pass ran (ok or cancelled at a safe point), `off_duty` when it was paused, `not_on_duty` when it failed or could not reach the store. The last reported admin state, not whether the computer is reachable now.
  Allowed values: ["on_duty","off_duty","not_on_duty"]
- `computers[].host`: `string` (required)
  The computer's name, as its run records carry it.
- `computers[].last_pass_at`: `string` (required)
  When its latest scheduler pass was recorded, local `YYYY-MM-DD HH:MM:SS`.
- `computers[].status`: `string` (required)
  That pass's ledger status: `ok`, `paused`, `cancelled`, `error`, `store_unavailable` or `missing_columns`.
- `connected_window_s`: `integer` (required)
  How recent a computer's last pass must be for it to read connected, in seconds: three missed check-ins. A pass older than this reads unreachable (unless one is in flight on a live claim lease), however recent the last-known window still lists it.
- `history`: `object`
  How far the run-history read behind `computers` reached (#4219).
- `history.code`: `string`
  The registered error code (blowhorn-engine-1024, -1025 or -1026) naming the failure family; absent when the state is available.
- `history.state`: `string` (required)
  `available`: the window read to its end. `truncated`: the page cap ended the read inside the window. `unavailable`: the history could not be read; `computers` is empty and `machine` and `pause` still answer.
  Allowed values: ["available","truncated","unavailable"]
- `last_known_window_s`: `integer` (required)
  How recent a computer's last scheduler pass must be for it to be listed, in seconds.
- `machine`: `object`
  This computer's own duty: the pause file's state, readable without the store or the run history.
- `machine.by`: `string`
  Who paused; absent when none.
- `machine.host`: `string` (required)
  This computer's name.
- `machine.paused`: `boolean` (required)
  Whether this computer is paused (its pause file stands; a file that cannot be read fails closed, paused).
- `machine.reason`: `string`
  Why; absent when none.
- `machine.since`: `string`
  When the pause started, as the file carries it; absent when none.
- `ok`: `boolean` (required)
- `pause`: `object | null`
  The organization-wide pause (every schedule held), or null when none is set.
- `pause.at`: `string`
  When the pause was set, ISO 8601; absent when the store carries no time.
- `pause.by`: `string` (required)
  Who set it.
- `pause.reason`: `string` (required)
  Why.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleFleetResponse`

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

**Variant:** ScheduleFleetResponse

- `computers`: `array of object` (required)
  One entry per computer, by host name.
- `computers[].connectivity`: `string` (required)
  `connected` while the last pass is inside three missed check-ins, or a pass is in flight on a live claim lease; `unreachable` past them. A computer silent longer than the last-known window is not listed at all.
  Allowed values: ["connected","unreachable"]
- `computers[].duty`: `string` (required)
  `on_duty` when the pass ran (ok or cancelled at a safe point), `off_duty` when it was paused, `not_on_duty` when it failed or could not reach the store. The last reported admin state, not whether the computer is reachable now.
  Allowed values: ["on_duty","off_duty","not_on_duty"]
- `computers[].host`: `string` (required)
  The computer's name, as its run records carry it.
- `computers[].last_pass_at`: `string` (required)
  When its latest scheduler pass was recorded, local `YYYY-MM-DD HH:MM:SS`.
- `computers[].status`: `string` (required)
  That pass's ledger status: `ok`, `paused`, `cancelled`, `error`, `store_unavailable` or `missing_columns`.
- `connected_window_s`: `integer` (required)
  How recent a computer's last pass must be for it to read connected, in seconds: three missed check-ins. A pass older than this reads unreachable (unless one is in flight on a live claim lease), however recent the last-known window still lists it.
- `history`: `object`
  How far the run-history read behind `computers` reached (#4219).
- `history.code`: `string`
  The registered error code (blowhorn-engine-1024, -1025 or -1026) naming the failure family; absent when the state is available.
- `history.state`: `string` (required)
  `available`: the window read to its end. `truncated`: the page cap ended the read inside the window. `unavailable`: the history could not be read; `computers` is empty and `machine` and `pause` still answer.
  Allowed values: ["available","truncated","unavailable"]
- `last_known_window_s`: `integer` (required)
  How recent a computer's last scheduler pass must be for it to be listed, in seconds.
- `machine`: `object`
  This computer's own duty: the pause file's state, readable without the store or the run history.
- `machine.by`: `string`
  Who paused; absent when none.
- `machine.host`: `string` (required)
  This computer's name.
- `machine.paused`: `boolean` (required)
  Whether this computer is paused (its pause file stands; a file that cannot be read fails closed, paused).
- `machine.reason`: `string`
  Why; absent when none.
- `machine.since`: `string`
  When the pause started, as the file carries it; absent when none.
- `ok`: `boolean` (required)
- `pause`: `object | null`
  The organization-wide pause (every schedule held), or null when none is set.
- `pause.at`: `string`
  When the pause was set, ISO 8601; absent when the store carries no time.
- `pause.by`: `string` (required)
  Who set it.
- `pause.reason`: `string` (required)
  Why.

### POST /cli/schedule/get

Return a single scheduled action with all fields.

Return a single scheduled action with all fields.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule get`, one property per parameter.

**Schema:** `ScheduleGetRequest`

- `activity`: `integer` (required)
  Activity number to inspect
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
  Accepted by 'blowhorn schedule get' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule get' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints one schedule activity with its column values, fingerprint, parsed params, next scheduled time, lock state, validation errors, the Risk Profile it resolves to, and the limits the platform publishes on its action. It carries no `ok` key.

**Schema:** `ScheduleGetResponse`

- `activity`: `integer` (required)
- `fingerprint`: `string` (required)
  A hash of the values, to pass back as the expected fingerprint of an update.
- `history`: `string`
  Present, and `unavailable`, when the run history behind the risk fields could not be read (#4219): the choices are empty, no hold applies, and `history_error_code` names why.
  Allowed values: ["unavailable"]
- `history_error_code`: `string`
  The registered error code naming why the run history could not be read, with `history`.
- `lock_stale`: `boolean` (required)
- `locked`: `boolean` (required)
- `params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `published_limits`: `array of PublishedLimit` (required)
  The limits the platform publishes on this activity's action, each naming the presets that would go past it. Empty without one profile and one platform, or where the platform publishes none.
- `published_limits[].above`: `array of string` (required)
  The presets whose cap for this activity's profile, once warm, would go past this limit and is cut to it. Empty when every preset stays within it.
- `published_limits[].actions`: `array of string` (required)
  The gate actions the one count covers; several when the platform counts them together.
- `published_limits[].as_of`: `string` (required)
  The date the page was read.
- `published_limits[].count`: `integer` (required)
- `published_limits[].label`: `string` (required)
  The provenance label of the reading (`UNVERIFIED - docs`).
- `published_limits[].per`: `string` (required)
  Allowed values: ["hour","day"]
- `published_limits[].platform`: `string` (required)
- `published_limits[].platform_label`: `string` (required)
  The platform's display name (`X`, `Bluesky`).
- `published_limits[].source`: `string` (required)
  The platform's page the limit was read from.
- `published_limits[].what`: `string` (required)
  The platform's own unit in plain words (`follows`, `original posts`).
- `risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty without one profile and one platform.
- `risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen.
- `risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did).
- `risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform or every profile names no single preset).
  Allowed values: ["yes","no",""]
- `scheduled_for`: `string` (required)
  The same instant `schedule list` prints as `next_run`: when the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `validation_errors`: `array of string` (required)
- `values`: `ScheduleValues` (required)
  A schedule row's columns, each a string (empty when unset): the command and its params as
  `key=value;key=value`, when it runs and how it repeats, its retry budget, its status and the lock a
  running machine holds.
- `values.Command`: `string` (required)
- `values.Driver Mode`: `string` (required)
- `values.Enabled`: `string` (required)
- `values.Last Error`: `string` (required)
- `values.Last Log Path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach. `schedule get` fills it; `schedule save` answers it empty, and takes the one `schedule get` printed back without storing it.
- `values.Last Run At`: `string` (required)
- `values.Locked At`: `string` (required)
- `values.Locked By`: `string` (required)
- `values.Max Retries`: `string` (required)
  The retry budget for each arming: how many times a failed run is retried before the row is failed. Raising it alone does not schedule a failed row again.
- `values.Next Run At`: `string` (required)
  When the row is next due, in local time. Empty on a completed or failed row means never due again. An update that gives a completed or failed row a Next Run At, or changes its Run At, schedules it again in the same write: Status scheduled and Retry Count 0, with Last Run At, Last Error and Last Log Path kept, unless the update sets Status itself.
- `values.Params`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Recurrence`: `string` (required)
- `values.Retry Count`: `string` (required)
  Failed attempts since the row was last armed. A success sets it to 0, and so does an update that schedules a completed or failed row again.
- `values.Retry Delay Minutes`: `string` (required)
- `values.Risk Profile`: `string` (required)
  The activity's own Risk Profile (#1009): `cautious`, `standard` or `brisk`, or empty to inherit the preset its profile and platform resolve to.
- `values.Run At`: `string` (required)
- `values.Status`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleGetResponse`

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

**Variant:** ScheduleGetResponse

- `activity`: `integer` (required)
- `fingerprint`: `string` (required)
  A hash of the values, to pass back as the expected fingerprint of an update.
- `history`: `string`
  Present, and `unavailable`, when the run history behind the risk fields could not be read (#4219): the choices are empty, no hold applies, and `history_error_code` names why.
  Allowed values: ["unavailable"]
- `history_error_code`: `string`
  The registered error code naming why the run history could not be read, with `history`.
- `lock_stale`: `boolean` (required)
- `locked`: `boolean` (required)
- `params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `published_limits`: `array of PublishedLimit` (required)
  The limits the platform publishes on this activity's action, each naming the presets that would go past it. Empty without one profile and one platform, or where the platform publishes none.
- `published_limits[].above`: `array of string` (required)
  The presets whose cap for this activity's profile, once warm, would go past this limit and is cut to it. Empty when every preset stays within it.
- `published_limits[].actions`: `array of string` (required)
  The gate actions the one count covers; several when the platform counts them together.
- `published_limits[].as_of`: `string` (required)
  The date the page was read.
- `published_limits[].count`: `integer` (required)
- `published_limits[].label`: `string` (required)
  The provenance label of the reading (`UNVERIFIED - docs`).
- `published_limits[].per`: `string` (required)
  Allowed values: ["hour","day"]
- `published_limits[].platform`: `string` (required)
- `published_limits[].platform_label`: `string` (required)
  The platform's display name (`X`, `Bluesky`).
- `published_limits[].source`: `string` (required)
  The platform's page the limit was read from.
- `published_limits[].what`: `string` (required)
  The platform's own unit in plain words (`follows`, `original posts`).
- `risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty without one profile and one platform.
- `risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen.
- `risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did).
- `risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform or every profile names no single preset).
  Allowed values: ["yes","no",""]
- `scheduled_for`: `string` (required)
  The same instant `schedule list` prints as `next_run`: when the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `validation_errors`: `array of string` (required)
- `values`: `ScheduleValues` (required)
  A schedule row's columns, each a string (empty when unset): the command and its params as
  `key=value;key=value`, when it runs and how it repeats, its retry budget, its status and the lock a
  running machine holds.
- `values.Command`: `string` (required)
- `values.Driver Mode`: `string` (required)
- `values.Enabled`: `string` (required)
- `values.Last Error`: `string` (required)
- `values.Last Log Path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach. `schedule get` fills it; `schedule save` answers it empty, and takes the one `schedule get` printed back without storing it.
- `values.Last Run At`: `string` (required)
- `values.Locked At`: `string` (required)
- `values.Locked By`: `string` (required)
- `values.Max Retries`: `string` (required)
  The retry budget for each arming: how many times a failed run is retried before the row is failed. Raising it alone does not schedule a failed row again.
- `values.Next Run At`: `string` (required)
  When the row is next due, in local time. Empty on a completed or failed row means never due again. An update that gives a completed or failed row a Next Run At, or changes its Run At, schedules it again in the same write: Status scheduled and Retry Count 0, with Last Run At, Last Error and Last Log Path kept, unless the update sets Status itself.
- `values.Params`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Recurrence`: `string` (required)
- `values.Retry Count`: `string` (required)
  Failed attempts since the row was last armed. A success sets it to 0, and so does an update that schedules a completed or failed row again.
- `values.Retry Delay Minutes`: `string` (required)
- `values.Risk Profile`: `string` (required)
  The activity's own Risk Profile (#1009): `cautious`, `standard` or `brisk`, or empty to inherit the preset its profile and platform resolve to.
- `values.Run At`: `string` (required)
- `values.Status`: `string` (required)

### POST /cli/schedule/list

List scheduled actions and whether they are currently due. With several machines sharing the store the Locked By column names the holder and marks this machine's own claims; a paused action reads paused: yes beside its due state, because due keeps meaning its time has passed.

List scheduled actions and whether they are currently due. With several machines sharing the store the Locked By column names the holder and marks this machine's own claims; a paused action reads paused: yes beside its due state, because due keeps meaning its time has passed.

--limit reads that many activities from where --offset starts (0 when omitted), at most 500, instead of the whole queue. A larger number is read as 500. A filter still applies after that window, so the list can be shorter than the limit while more remain. With --json the answer carries window.nextOffset. --offset without --limit is an error.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule list`, one property per parameter.

**Schema:** `ScheduleListRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `due_only`: `boolean`
  Show only activities that are currently due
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
  Read at most this many activities from where --offset starts, instead of the whole queue. At most 500; a larger number is read as 500. A filter still applies after that window, so the list can be shorter while more remain. With --json the answer carries window.nextOffset.
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `offset`: `integer`
  Where a --limit window starts, in activities. Defaults to 0. Requires --limit.
- `pace`: `string`
  Accepted by 'blowhorn schedule list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the schedule rows with their due, retry, lock and pause state, the all-machines pause if one is set, and the organization-wide stop if one is in force. `ok` is false when required columns are missing.

**Schema:** `ScheduleListResponse`

- `activities`: `array of ScheduleActivity` (required)
- `activities[].activity`: `integer` (required)
- `activities[].command`: `string` (required)
- `activities[].connection`: `one of ScheduleConnection, null`
  The activity's Google Chrome connection, from the tick's gate (#1600): null when a run may start. Absent from older engines.
- `activities[].driver_mode`: `string` (required)
- `activities[].due`: `string` (required)
  `yes` when the activity's time has come: it is enabled and valid, no machine holds a live claim on it, and its `next_run` has passed. Always `no` when `next_run` is empty. A paused activity still reads `yes`, and `paused` says the tick is holding it.
  Allowed values: ["yes","no"]
- `activities[].enabled`: `string` (required)
  Allowed values: ["yes","no"]
- `activities[].errors`: `string` (required)
  Validation errors joined by a semicolon; empty when the activity is valid.
- `activities[].held_here`: `boolean` (required)
  The claim is this install's own: this macOS user on this computer. Never decided by the hostname alone, which every macOS user on a Mac shares.
- `activities[].last_error`: `string` (required)
- `activities[].last_log_path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach.
- `activities[].last_run_at`: `string` (required)
- `activities[].lock_stale`: `boolean` (required)
- `activities[].locked`: `boolean` (required)
- `activities[].locked_at`: `string` (required)
- `activities[].locked_by`: `string` (required)
- `activities[].max_retries`: `integer` (required)
  The retry budget for each arming; see `Max Retries` in the activity's values.
- `activities[].next_run`: `string` (required)
  When the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `activities[].params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `activities[].pause_reason`: `string` (required)
- `activities[].paused`: `string` (required)
  Allowed values: ["yes","no"]
- `activities[].paused_at`: `string` (required)
- `activities[].paused_by`: `string` (required)
- `activities[].platform`: `string` (required)
  The platform, or `all`.
- `activities[].profile`: `string` (required)
  The profile, or a hyphen when the activity names none.
- `activities[].quiet_hours`: `string` (required)
  `yes` when the activity is inside its quiet hours now (see `quiet_hours_window`): the tick holds it, unclaimed, and runs it when the window ends. Computed, never stored.
  Allowed values: ["yes","no"]
- `activities[].quiet_hours_tz`: `string` (required)
  The zone `quiet_hours_window` is read in: an IANA name, or this computer's zone; empty when no window is set.
- `activities[].quiet_hours_until`: `string` (required)
  When the current window ends, in local time; empty when the activity is not in quiet hours now.
- `activities[].quiet_hours_window`: `string` (required)
  The quiet-hours window in force for the activity's profile, `HH:MM-HH:MM` like `22:00-07:00`; empty when no window is set anywhere for it.
- `activities[].recurrence`: `string` (required)
- `activities[].retry_count`: `integer` (required)
  Failed attempts since the activity was last armed; see `Retry Count` in the activity's values.
- `activities[].retry_delay_minutes`: `integer` (required)
- `activities[].risk_hold`: `string` (required)
  Why a Run now would be held, including while the profile is warming up. Empty when the activity may run. A confirmation passes this hold except when `risk_hold_source` is `published`.
- `activities[].risk_hold_source`: `string` (required)
  Where the hold comes from. `published` is a limit the platform states, which a confirmation does not pass. Empty when `risk_hold` is empty.
- `activities[].risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty for an activity without one profile and one platform, which names no single preset.
- `activities[].risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen; empty with `risk_profile`.
- `activities[].risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did, `builtin` when nothing chose one); empty with `risk_profile`.
- `activities[].risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform names no single preset).
  Allowed values: ["yes","no",""]
- `activities[].run_at`: `string` (required)
- `activities[].status`: `string` (required)
  The activity's stored status, such as pending, scheduled, running, retrying or failed. Never a lock.
- `count`: `integer` (required)
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `pause`: `one of PauseState, null` (required)
  The pause every machine honours, or null.
- `stop`: `one of StopState, null` (required)
  The organization-wide stop in force, or null.
- `window`: `ListWindow`
  Present when --limit was given. Omitted when the command reads the whole queue.
- `window.limit`: `integer` (required)
  How many rows this window asked for. At most 500; a larger --limit is read as 500.
- `window.more`: `boolean` (required)
  Whether rows remain past this window.
- `window.nextOffset`: `one of integer, null` (required)
  Where the next window starts, or null when more is false.
- `window.offset`: `integer` (required)
  Where this window started, in rows. 0 when --offset is omitted.
- `window.total`: `one of integer, null` (required)
  How many rows the queue reports in all, or null when the page did not say.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleListResponse`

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

**Variant:** ScheduleListResponse

- `activities`: `array of ScheduleActivity` (required)
- `activities[].activity`: `integer` (required)
- `activities[].command`: `string` (required)
- `activities[].connection`: `one of ScheduleConnection, null`
  The activity's Google Chrome connection, from the tick's gate (#1600): null when a run may start. Absent from older engines.
- `activities[].driver_mode`: `string` (required)
- `activities[].due`: `string` (required)
  `yes` when the activity's time has come: it is enabled and valid, no machine holds a live claim on it, and its `next_run` has passed. Always `no` when `next_run` is empty. A paused activity still reads `yes`, and `paused` says the tick is holding it.
  Allowed values: ["yes","no"]
- `activities[].enabled`: `string` (required)
  Allowed values: ["yes","no"]
- `activities[].errors`: `string` (required)
  Validation errors joined by a semicolon; empty when the activity is valid.
- `activities[].held_here`: `boolean` (required)
  The claim is this install's own: this macOS user on this computer. Never decided by the hostname alone, which every macOS user on a Mac shares.
- `activities[].last_error`: `string` (required)
- `activities[].last_log_path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach.
- `activities[].last_run_at`: `string` (required)
- `activities[].lock_stale`: `boolean` (required)
- `activities[].locked`: `boolean` (required)
- `activities[].locked_at`: `string` (required)
- `activities[].locked_by`: `string` (required)
- `activities[].max_retries`: `integer` (required)
  The retry budget for each arming; see `Max Retries` in the activity's values.
- `activities[].next_run`: `string` (required)
  When the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `activities[].params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `activities[].pause_reason`: `string` (required)
- `activities[].paused`: `string` (required)
  Allowed values: ["yes","no"]
- `activities[].paused_at`: `string` (required)
- `activities[].paused_by`: `string` (required)
- `activities[].platform`: `string` (required)
  The platform, or `all`.
- `activities[].profile`: `string` (required)
  The profile, or a hyphen when the activity names none.
- `activities[].quiet_hours`: `string` (required)
  `yes` when the activity is inside its quiet hours now (see `quiet_hours_window`): the tick holds it, unclaimed, and runs it when the window ends. Computed, never stored.
  Allowed values: ["yes","no"]
- `activities[].quiet_hours_tz`: `string` (required)
  The zone `quiet_hours_window` is read in: an IANA name, or this computer's zone; empty when no window is set.
- `activities[].quiet_hours_until`: `string` (required)
  When the current window ends, in local time; empty when the activity is not in quiet hours now.
- `activities[].quiet_hours_window`: `string` (required)
  The quiet-hours window in force for the activity's profile, `HH:MM-HH:MM` like `22:00-07:00`; empty when no window is set anywhere for it.
- `activities[].recurrence`: `string` (required)
- `activities[].retry_count`: `integer` (required)
  Failed attempts since the activity was last armed; see `Retry Count` in the activity's values.
- `activities[].retry_delay_minutes`: `integer` (required)
- `activities[].risk_hold`: `string` (required)
  Why a Run now would be held, including while the profile is warming up. Empty when the activity may run. A confirmation passes this hold except when `risk_hold_source` is `published`.
- `activities[].risk_hold_source`: `string` (required)
  Where the hold comes from. `published` is a limit the platform states, which a confirmation does not pass. Empty when `risk_hold` is empty.
- `activities[].risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty for an activity without one profile and one platform, which names no single preset.
- `activities[].risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen; empty with `risk_profile`.
- `activities[].risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did, `builtin` when nothing chose one); empty with `risk_profile`.
- `activities[].risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform names no single preset).
  Allowed values: ["yes","no",""]
- `activities[].run_at`: `string` (required)
- `activities[].status`: `string` (required)
  The activity's stored status, such as pending, scheduled, running, retrying or failed. Never a lock.
- `count`: `integer` (required)
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `pause`: `one of PauseState, null` (required)
  The pause every machine honours, or null.
- `stop`: `one of StopState, null` (required)
  The organization-wide stop in force, or null.
- `window`: `ListWindow`
  Present when --limit was given. Omitted when the command reads the whole queue.
- `window.limit`: `integer` (required)
  How many rows this window asked for. At most 500; a larger --limit is read as 500.
- `window.more`: `boolean` (required)
  Whether rows remain past this window.
- `window.nextOffset`: `one of integer, null` (required)
  Where the next window starts, or null when more is false.
- `window.offset`: `integer` (required)
  Where this window started, in rows. 0 when --offset is omitted.
- `window.total`: `one of integer, null` (required)
  How many rows the queue reports in all, or null when the page did not say.

### POST /cli/schedule/pause

Pause all scheduled processing: every tick keeps running but claims no activities until 'blowhorn schedule resume', and due times carry forward. A job already running finishes first. Pausing has three scopes and an activity is claimed only when none of them says paused: without a flag it is this machine only (a local file, never the store), --all is every machine sharing the store, and --activity N is one scheduled activity on every machine.

Pause all scheduled processing: every tick keeps running but claims no activities until 'blowhorn schedule resume', and due times carry forward. A job already running finishes first. Pausing has three scopes and an activity is claimed only when none of them says paused: without a flag it is this machine only (a local file, never the store), --all is every machine sharing the store, and --activity N is one scheduled activity on every machine.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule pause`, one property per parameter.

**Schema:** `SchedulePauseRequest`

- `activity`: `integer`
  Pause one scheduled activity instead of a whole machine: that job is claimed by nobody until 'blowhorn schedule resume --activity N', and every other activity keeps running everywhere. Distinct from setting the activity's Enabled to no, which is an editorial state with no reason and no intent to resume
- `all_machines`: `boolean`
  Pause every machine sharing this store, not just this one: no machine claims an activity until 'blowhorn schedule resume --all'. Recorded in the store with who paused it and why, so every machine reports the same reason. Without this flag the pause is this machine only
  Default: false
- `by`: `string`
  Tool name recorded as the pause owner, as <tool>@<host> (default: cli)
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
  Accepted by 'blowhorn schedule pause' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `reason`: `string`
  Short note stored with the pause and shown by 'blowhorn schedule status'
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule pause' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the pause `schedule pause` set: on this machine (the pause file), on every machine sharing
the store (`--all`) or on one activity (`--activity`). Pausing an existing pause changes nothing and says so in
`was_paused`. `--dry-run` prints the plan.

**Schema:** `SchedulePauseResponse`

**Variant:** SchedulePauseDryRun

- `activity`: `integer`
- `by`: `string` (required)
- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `path`: `string`
  The pause file (machine scope).
- `reason`: `string` (required)
- `scope`: `string`
  Allowed values: ["all","activity"]

**Variant:** SchedulePauseSet

- `activity`: `integer`
- `by`: `string | null` (required)
- `corrupt`: `boolean`
- `error`: `string | null`
- `ok`: `any` (required)
- `path`: `string | null`
  The pause file (machine scope).
- `paused`: `any` (required)
- `reason`: `string` (required)
- `scope`: `string`
  Allowed values: ["all","activity"]
- `since`: `string | null` (required)
- `was_paused`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SchedulePauseResponse`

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

**Variant:** SchedulePauseResponse


### POST /cli/schedule/resume

Resume scheduled processing after 'blowhorn schedule pause'; activities that fell due meanwhile run once, as soon as the service takes them up. The same three scopes: without a flag this machine's own pause is lifted, --all lifts the pause every machine sharing the store honours, and --activity N lifts one paused action. Lifting one scope leaves the other two as they were.

Resume scheduled processing after 'blowhorn schedule pause'; activities that fell due meanwhile run once, as soon as the service takes them up. The same three scopes: without a flag this machine's own pause is lifted, --all lifts the pause every machine sharing the store honours, and --activity N lifts one paused action. Lifting one scope leaves the other two as they were.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule resume`, one property per parameter.

**Schema:** `ScheduleResumeRequest`

- `activity`: `integer`
  Let one held scheduled activity be claimed again, on every machine, the one 'blowhorn schedule pause --activity N' held. Every other scope stays as it is
- `all_machines`: `boolean`
  Lift the pause every machine sharing this store honours, the one 'blowhorn schedule pause --all' set. This machine's own pause and any paused action stay as they are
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
  Accepted by 'blowhorn schedule resume' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule resume' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints what `schedule resume` lifted - this machine's pause file, the all-machines pause (`--all`) or
one activity's hold (`--activity`) - and how long it lasted. Resuming something not paused changes nothing and
says so in `was_paused`. `--dry-run` prints the plan.

**Schema:** `ScheduleResumeResponse`

**Variant:** ScheduleResumeDryRun

- `activity`: `integer`
- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `path`: `string`
- `scope`: `string`
  Allowed values: ["all","activity"]

**Variant:** ScheduleResumeLifted

- `activity`: `integer`
- `ok`: `any` (required)
- `path`: `string`
  The pause file (machine scope).
- `paused`: `any` (required)
- `paused_by`: `string | null`
- `paused_for_s`: `integer | null`
- `paused_since`: `string | null`
- `reason`: `string`
  Why it had been paused (store scopes).
- `resumed_at`: `string`
- `scope`: `string`
  Allowed values: ["all","activity"]
- `was_corrupt`: `boolean`
- `was_paused`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleResumeResponse`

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

**Variant:** ScheduleResumeResponse


### POST /cli/schedule/save

Create or update a scheduled action from a JSON payload. Giving a completed or failed activity a new Next Run At, or a Run At that changes, schedules it again in place with a fresh retry budget (Status scheduled, Retry Count 0; its last run and last error are kept); raising Max Retries alone does not.

Create or update a scheduled action from a JSON payload. Giving a completed or failed activity a new Next Run At, or a Run At that changes, schedules it again in place with a fresh retry budget (Status scheduled, Retry Count 0; its last run and last error are kept); raising Max Retries alone does not.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule save`, one property per parameter.

**Schema:** `ScheduleSaveRequest`

- `activity`: `integer`
  Activity number to update; omit to create a new activity
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `expected_fingerprint`: `string`
  Reject the write if the current activity fingerprint no longer matches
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
  Accepted by 'blowhorn schedule save' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `payload`: `string` (required)
  JSON object representing scheduled action fields
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule save' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the schedule activity that was created or updated, with the values and fingerprint it now has: the activity as written, including what the write decided on its own, such as a Next Run At that followed a changed Run At, or a completed or failed activity given a new time and scheduled again with Status scheduled and Retry Count 0, or an activity stored on all for a command that runs in one place (accept on all) stored as that place when the write names no platform. With --dry-run, the payload, activity and fingerprint it would write, and nothing written.

**Schema:** `ScheduleSaveResponse`

**Variant:** ScheduleSaveWritten

- `activity`: `integer` (required)
- `created`: `boolean` (required)
- `fingerprint`: `string` (required)
- `ok`: `any` (required)
- `platform_rewritten`: `object`
  Present only when the write named no platform and the activity's stored platform was replaced by the one place its command runs (accept stored on all becomes linkedin).
- `platform_rewritten.from`: `string` (required)
- `platform_rewritten.to`: `string` (required)
- `values`: `ScheduleValues` (required)
  A schedule row's columns, each a string (empty when unset): the command and its params as
  `key=value;key=value`, when it runs and how it repeats, its retry budget, its status and the lock a
  running machine holds.
- `values.Command`: `string` (required)
- `values.Driver Mode`: `string` (required)
- `values.Enabled`: `string` (required)
- `values.Last Error`: `string` (required)
- `values.Last Log Path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach. `schedule get` fills it; `schedule save` answers it empty, and takes the one `schedule get` printed back without storing it.
- `values.Last Run At`: `string` (required)
- `values.Locked At`: `string` (required)
- `values.Locked By`: `string` (required)
- `values.Max Retries`: `string` (required)
  The retry budget for each arming: how many times a failed run is retried before the row is failed. Raising it alone does not schedule a failed row again.
- `values.Next Run At`: `string` (required)
  When the row is next due, in local time. Empty on a completed or failed row means never due again. An update that gives a completed or failed row a Next Run At, or changes its Run At, schedules it again in the same write: Status scheduled and Retry Count 0, with Last Run At, Last Error and Last Log Path kept, unless the update sets Status itself.
- `values.Params`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Recurrence`: `string` (required)
- `values.Retry Count`: `string` (required)
  Failed attempts since the row was last armed. A success sets it to 0, and so does an update that schedules a completed or failed row again.
- `values.Retry Delay Minutes`: `string` (required)
- `values.Risk Profile`: `string` (required)
  The activity's own Risk Profile (#1009): `cautious`, `standard` or `brisk`, or empty to inherit the preset its profile and platform resolve to.
- `values.Run At`: `string` (required)
- `values.Status`: `string` (required)

**Variant:** ScheduleSaveDryRun

- `activity`: `integer | null` (required)
- `dry_run`: `boolean` (required)
- `expected_fingerprint`: `string | null` (required)
- `ok`: `boolean` (required)
- `payload`: `object` (required)
  The --payload document as given.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleSaveResponse`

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

**Variant:** ScheduleSaveResponse


### POST /cli/schedule/status

Show whether processing is paused, the last pass's heartbeat, whether passes are still running, today's run counts from the run ledger, and the background service's state.

Show whether processing is paused, the last pass's heartbeat, whether passes are still running, today's run counts from the run ledger, and the background service's state.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule status`, one property per parameter.

**Schema:** `ScheduleStatusRequest`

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
  Accepted by 'blowhorn schedule status' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule status' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the scheduler at a glance: whether this machine is paused, the last pass's heartbeat and
whether passes are still running (`stalled` is true when none has run lately), today's run counts,
the store as the last pass saw it (never a probe) and the background service's state. There is no
countdown: the service runs when something is due, and re-scans at least every minute.

**Schema:** `ScheduleStatusResponse`

- `heartbeat_path`: `string | null` (required)
- `last_tick`: `one of ScheduleHeartbeat, null` (required)
  The last pass's heartbeat; null when no pass has run.
- `log_dir`: `string | null` (required)
- `ok`: `any` (required)
- `pause`: `PauseState` (required)
  A scheduler pause in the shape every scope shares. The machine scope (the pause file) carries
  `path`; the all-machines scope carries `scope: all` and a null `path`; a corrupt pause file adds
  `corrupt` and `error`.
- `pause.by`: `string | null` (required)
- `pause.by_user`: `one of object, null`
  Who took the fleet off duty, resolved from `by` through `getUserProfileById` (`schedule list` only):
  their Cloud id, first name and profile photo. Null when Cloud does not hold the id, or when the
  pause names a machine-only `tool@host/user` owner: the Fleet card then says "someone on your team".
  Absent on the machine and activity scopes, which name no Cloud user.
- `pause.corrupt`: `boolean`
- `pause.error`: `string | null`
- `pause.path`: `string | null`
- `pause.paused`: `boolean` (required)
- `pause.reason`: `string` (required)
- `pause.scope`: `string`
  Allowed values: ["machine","all","activity"]
- `pause.since`: `string | null` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `paused`: `boolean` (required)
- `runs_dir`: `string` (required)
- `service`: `any of ServiceState, WindowsServiceState, Problem` (required)
  The background service: launchd's on macOS, the Task Scheduler task's on Windows, each as
  `service status --json` reads it there. When its state cannot be read (any other platform, or
  a launchd or Task Scheduler read that failed) the command still exits 0 and this is a Problem
  naming why.
- `stalled`: `boolean` (required)
  True when the last heartbeat is too old for a service that re-scans every minute, so no pass has run lately on this machine.
- `store`: `object` (required)
- `store.available`: `boolean | null` (required)
  Null when no pass has said either way.
- `store.cause`: `string | null` (required)
  The named cause beside `error` (schema_behind, tunnel_refused and so on); null when the last pass reached the store or no pass has said either way.
- `store.error`: `string | null` (required)
- `store.ticks_skipped`: `integer` (required)
- `store.unavailable_since`: `string | null` (required)
- `today`: `one of null, object` (required)
  Today's pass counts from the run ledger; null without a log directory.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleStatusResponse`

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

**Variant:** ScheduleStatusResponse

- `heartbeat_path`: `string | null` (required)
- `last_tick`: `one of ScheduleHeartbeat, null` (required)
  The last pass's heartbeat; null when no pass has run.
- `log_dir`: `string | null` (required)
- `ok`: `any` (required)
- `pause`: `PauseState` (required)
  A scheduler pause in the shape every scope shares. The machine scope (the pause file) carries
  `path`; the all-machines scope carries `scope: all` and a null `path`; a corrupt pause file adds
  `corrupt` and `error`.
- `pause.by`: `string | null` (required)
- `pause.by_user`: `one of object, null`
  Who took the fleet off duty, resolved from `by` through `getUserProfileById` (`schedule list` only):
  their Cloud id, first name and profile photo. Null when Cloud does not hold the id, or when the
  pause names a machine-only `tool@host/user` owner: the Fleet card then says "someone on your team".
  Absent on the machine and activity scopes, which name no Cloud user.
- `pause.corrupt`: `boolean`
- `pause.error`: `string | null`
- `pause.path`: `string | null`
- `pause.paused`: `boolean` (required)
- `pause.reason`: `string` (required)
- `pause.scope`: `string`
  Allowed values: ["machine","all","activity"]
- `pause.since`: `string | null` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `paused`: `boolean` (required)
- `runs_dir`: `string` (required)
- `service`: `any of ServiceState, WindowsServiceState, Problem` (required)
  The background service: launchd's on macOS, the Task Scheduler task's on Windows, each as
  `service status --json` reads it there. When its state cannot be read (any other platform, or
  a launchd or Task Scheduler read that failed) the command still exits 0 and this is a Problem
  naming why.
- `stalled`: `boolean` (required)
  True when the last heartbeat is too old for a service that re-scans every minute, so no pass has run lately on this machine.
- `store`: `object` (required)
- `store.available`: `boolean | null` (required)
  Null when no pass has said either way.
- `store.cause`: `string | null` (required)
  The named cause beside `error` (schema_behind, tunnel_refused and so on); null when the last pass reached the store or no pass has said either way.
- `store.error`: `string | null` (required)
- `store.ticks_skipped`: `integer` (required)
- `store.unavailable_since`: `string | null` (required)
- `today`: `one of null, object` (required)
  Today's pass counts from the run ledger; null without a log directory.

### POST /cli/schedule/tick

Run one scheduler polling pass against due scheduled actions, executing each through the same command routing the CLI uses and writing a per-job log under <log-dir>/scheduler/. While 'blowhorn schedule pause' is in effect the pass claims nothing unless --ignore-pause is passed; a real pass also records its heartbeat in <log-dir>/scheduler/last-tick.json and appends one tick record to the run ledger, <log-dir>/runs/<YYYY-MM>.jsonl. Browser visibility comes from each job: its own headless=/headed= params, then the environment, then Settings.

Run one scheduler polling pass against due scheduled actions, executing each through the same command routing the CLI uses and writing a per-job log under <log-dir>/scheduler/. While 'blowhorn schedule pause' is in effect the pass claims nothing unless --ignore-pause is passed; a real pass also records its heartbeat in <log-dir>/scheduler/last-tick.json and appends one tick record to the run ledger, <log-dir>/runs/<YYYY-MM>.jsonl. Browser visibility comes from each job: its own headless=/headed= params, then the environment, then Settings.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule tick`, one property per parameter.

**Schema:** `ScheduleTickRequest`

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
- `ignore_pause`: `boolean`
  Run even while 'blowhorn schedule pause' is in effect; without it a paused scheduler claims nothing
  Default: false
- `ignore_quiet_hours`: `boolean`
  Run even inside the quiet hours (defaults.quiet_hours, or a profile's own Quiet Hours setting); without it a due activity inside the window is held until it ends
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `limit`: `integer`
  Maximum number of due activities to process; 0 means no limit
  Default: 0
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace handed to every action 'blowhorn schedule tick' runs in-process this pass -- the random delays between that action's browser or API steps: a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule tick prints with --json: the pass's counts and one entry per activity it handled (or would handle with --dry-run).

**Schema:** `ScheduleTickResponse`

- `cancelled`: `boolean` (required)
- `candidates`: `integer` (required)
- `checked`: `integer` (required)
- `heartbeat_path`: `string | null` (required)
- `leave`: `one of PauseState, null` (required)
  The last-known fleet leave that stopped the pass at a safe point while the store could not be read, or null.
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
  False when the schedule is missing required columns, or when this install is already running a tick.
- `pause`: `object | null` (required)
  The pause that held the pass, with its scope (machine, all or activity); null when not paused.
- `paused`: `boolean` (required)
- `processed`: `integer` (required)
- `record_path`: `string | null` (required)
- `refused`: `string | null` (required)
  The sentence Blowhorn prints when this install is already running a tick. The command then exits 1. Null on a pass that ran.
- `results`: `array of ScheduleTickResult` (required)
  One entry per activity the pass handled.
- `results[].activity`: `integer` (required)
- `results[].command`: `string` (required)
- `results[].connection`: `ScheduleConnection`
  An activity's Google Chrome connection, from the tick's gate (#1600). `held` is a run that waits, not one that fails, with the plain reason and the one in-app action that clears it; `heal` is a connection Blowhorn reconnects on its own before the run; `open` is a mapped Google Chrome profile that is not open, which Blowhorn opens in the background before the run.
- `results[].connection.action`: `string | null` (required)
  The one thing the person can do: `turn_on_extension` (turn the Blowhorn extension on in that Google Chrome profile), `reconnect` (reconnect it now), `choose_chrome_profile` (choose or confirm the Google Chrome profile) or `restart_chrome` (restart Google Chrome, the one action left when a native host process from before an upgrade is still answering and ending it did not clear the hold); null when Blowhorn heals it alone.
- `results[].connection.chrome_directory`: `string | null` (required)
  The Google Chrome profile directory the activity's profile is mapped to; null when none is.
- `results[].connection.profile`: `string` (required)
- `results[].connection.reason`: `string | null` (required)
  Why it waits or reconnects, in plain words that name no command.
- `results[].connection.state`: `string` (required)
  Allowed values: ["held","heal","open"]
- `results[].profile`: `string` (required)
- `results[].quiet_hours`: `object`
  The quiet hours that held the activity (status held), as engine/blowhorn/scheduler.py:QuietGate.check reads them: the window, its zone, where the window came from and when it ends. A setting that could not be read holds too, with until empty and reason naming why.
- `results[].quiet_hours.reason`: `string`
- `results[].quiet_hours.source`: `string` (required)
- `results[].quiet_hours.tz`: `string` (required)
- `results[].quiet_hours.until`: `string` (required)
- `results[].quiet_hours.window`: `string` (required)
- `results[].reason`: `string`
  Why a preview blocked the activity, or why a reclaim was skipped. Words, such as which account is not connected. Absent when the activity would run.
- `results[].reclaim`: `object`
  The earlier run this claim displaced, which started and never recorded an outcome (engine/blowhorn/scheduler.py:_reclaim_suspect). The activity is held rather than run again on a guess.
- `results[].reclaim.previous_holder`: `string | null` (required)
  The claim that started the earlier run, `<host>:<pid>`.
- `results[].reclaim.previous_since`: `string` (required)
  When that claim was taken; empty when it was not recorded.
- `results[].risk`: `object`
  The risk-profile decision that held (or would hold) the activity.
- `results[].risk.allowed`: `boolean` (required)
- `results[].risk.reason`: `string` (required)
  Why it was held (risk_profile.py:Decision.reason); empty when it was allowed.
- `results[].risk.resume_at`: `string | null` (required)
- `results[].risk.risk_profile`: `string` (required)
- `results[].risk.source`: `string` (required)
  Where the held preset came from - `schedule` when the activity's own Risk Profile (#1009) decided it.
- `results[].risk.warming`: `boolean` (required)
- `results[].status`: `string` (required)
  The activity's resulting status, or `would-run`, `blocked`, `held`, `invalid` or `cancelled`.
- `skipped_cancelled`: `array` (required)
- `skipped_paused`: `array` (required)
  Due activities left waiting because of a pause.
- `stop`: `one of StopState, null` (required)
  The organization-wide stop in force, or null.
- `stopped`: `boolean` (required)
  True when the organization-wide stop ended the pass at a safe point; a stopped pass is also cancelled, with the stop named in `stop`.
- `store_cause`: `string | null`
  The named cause when the store was unreachable (store_error carries its sentence); null otherwise.
- `store_error`: `string | null` (required)
  Set on a degraded pass when the store was unreachable (the command then exits 3).
- `store_unavailable_since`: `string | null` (required)
- `store_unavailable_ticks`: `integer` (required)
- `unrunnable`: `array of object`
  Present when the pass recorded on Blowhorn why a due schedule cannot run (invalid params, no row number, a row number another schedule shares): one entry per schedule it claimed to say so. `status` is `invalid` (released failed with the reasons in `errors`) or `returned` (it became runnable before the claim and was given back for the next pass). `activity` is 0 for a schedule with no row number.
- `unrunnable[].activity`: `integer` (required)
- `unrunnable[].errors`: `array of string`
- `unrunnable[].schedule_id`: `string | null` (required)
- `unrunnable[].status`: `string` (required)
  Allowed values: ["invalid","returned"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleTickResponse`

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

**Variant:** ScheduleTickResponse

- `cancelled`: `boolean` (required)
- `candidates`: `integer` (required)
- `checked`: `integer` (required)
- `heartbeat_path`: `string | null` (required)
- `leave`: `one of PauseState, null` (required)
  The last-known fleet leave that stopped the pass at a safe point while the store could not be read, or null.
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
  False when the schedule is missing required columns, or when this install is already running a tick.
- `pause`: `object | null` (required)
  The pause that held the pass, with its scope (machine, all or activity); null when not paused.
- `paused`: `boolean` (required)
- `processed`: `integer` (required)
- `record_path`: `string | null` (required)
- `refused`: `string | null` (required)
  The sentence Blowhorn prints when this install is already running a tick. The command then exits 1. Null on a pass that ran.
- `results`: `array of ScheduleTickResult` (required)
  One entry per activity the pass handled.
- `results[].activity`: `integer` (required)
- `results[].command`: `string` (required)
- `results[].connection`: `ScheduleConnection`
  An activity's Google Chrome connection, from the tick's gate (#1600). `held` is a run that waits, not one that fails, with the plain reason and the one in-app action that clears it; `heal` is a connection Blowhorn reconnects on its own before the run; `open` is a mapped Google Chrome profile that is not open, which Blowhorn opens in the background before the run.
- `results[].connection.action`: `string | null` (required)
  The one thing the person can do: `turn_on_extension` (turn the Blowhorn extension on in that Google Chrome profile), `reconnect` (reconnect it now), `choose_chrome_profile` (choose or confirm the Google Chrome profile) or `restart_chrome` (restart Google Chrome, the one action left when a native host process from before an upgrade is still answering and ending it did not clear the hold); null when Blowhorn heals it alone.
- `results[].connection.chrome_directory`: `string | null` (required)
  The Google Chrome profile directory the activity's profile is mapped to; null when none is.
- `results[].connection.profile`: `string` (required)
- `results[].connection.reason`: `string | null` (required)
  Why it waits or reconnects, in plain words that name no command.
- `results[].connection.state`: `string` (required)
  Allowed values: ["held","heal","open"]
- `results[].profile`: `string` (required)
- `results[].quiet_hours`: `object`
  The quiet hours that held the activity (status held), as engine/blowhorn/scheduler.py:QuietGate.check reads them: the window, its zone, where the window came from and when it ends. A setting that could not be read holds too, with until empty and reason naming why.
- `results[].quiet_hours.reason`: `string`
- `results[].quiet_hours.source`: `string` (required)
- `results[].quiet_hours.tz`: `string` (required)
- `results[].quiet_hours.until`: `string` (required)
- `results[].quiet_hours.window`: `string` (required)
- `results[].reason`: `string`
  Why a preview blocked the activity, or why a reclaim was skipped. Words, such as which account is not connected. Absent when the activity would run.
- `results[].reclaim`: `object`
  The earlier run this claim displaced, which started and never recorded an outcome (engine/blowhorn/scheduler.py:_reclaim_suspect). The activity is held rather than run again on a guess.
- `results[].reclaim.previous_holder`: `string | null` (required)
  The claim that started the earlier run, `<host>:<pid>`.
- `results[].reclaim.previous_since`: `string` (required)
  When that claim was taken; empty when it was not recorded.
- `results[].risk`: `object`
  The risk-profile decision that held (or would hold) the activity.
- `results[].risk.allowed`: `boolean` (required)
- `results[].risk.reason`: `string` (required)
  Why it was held (risk_profile.py:Decision.reason); empty when it was allowed.
- `results[].risk.resume_at`: `string | null` (required)
- `results[].risk.risk_profile`: `string` (required)
- `results[].risk.source`: `string` (required)
  Where the held preset came from - `schedule` when the activity's own Risk Profile (#1009) decided it.
- `results[].risk.warming`: `boolean` (required)
- `results[].status`: `string` (required)
  The activity's resulting status, or `would-run`, `blocked`, `held`, `invalid` or `cancelled`.
- `skipped_cancelled`: `array` (required)
- `skipped_paused`: `array` (required)
  Due activities left waiting because of a pause.
- `stop`: `one of StopState, null` (required)
  The organization-wide stop in force, or null.
- `stopped`: `boolean` (required)
  True when the organization-wide stop ended the pass at a safe point; a stopped pass is also cancelled, with the stop named in `stop`.
- `store_cause`: `string | null`
  The named cause when the store was unreachable (store_error carries its sentence); null otherwise.
- `store_error`: `string | null` (required)
  Set on a degraded pass when the store was unreachable (the command then exits 3).
- `store_unavailable_since`: `string | null` (required)
- `store_unavailable_ticks`: `integer` (required)
- `unrunnable`: `array of object`
  Present when the pass recorded on Blowhorn why a due schedule cannot run (invalid params, no row number, a row number another schedule shares): one entry per schedule it claimed to say so. `status` is `invalid` (released failed with the reasons in `errors`) or `returned` (it became runnable before the claim and was given back for the next pass). `activity` is 0 for a schedule with no row number.
- `unrunnable[].activity`: `integer` (required)
- `unrunnable[].errors`: `array of string`
- `unrunnable[].schedule_id`: `string | null` (required)
- `unrunnable[].status`: `string` (required)
  Allowed values: ["invalid","returned"]

### POST /cli/schedule/trigger-now

Force a specific scheduled action to run immediately. While 'blowhorn schedule pause' is in effect the activity is not run and the command exits 1, unless --ignore-pause is passed. A Risk Profile hold, including while a profile is warming up, also keeps it from running unless you confirm at the prompt or pass --ignore-risk. A limit the platform publishes still applies. Browser visibility comes from the job: its own headless=/headed= params, then the environment, then Settings. With --payload-stdin and --dry-run it rehearses a routine nobody has saved instead: the routine's values arrive on stdin, as the editor builds them, and no activity number is given.

Force a specific scheduled action to run immediately. While 'blowhorn schedule pause' is in effect the activity is not run and the command exits 1, unless --ignore-pause is passed. A Risk Profile hold, including while a profile is warming up, also keeps it from running unless you confirm at the prompt or pass --ignore-risk. A limit the platform publishes still applies. Browser visibility comes from the job: its own headless=/headed= params, then the environment, then Settings. With --payload-stdin and --dry-run it rehearses a routine nobody has saved instead: the routine's values arrive on stdin, as the editor builds them, and no activity number is given.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule trigger-now`, one property per parameter.

**Schema:** `ScheduleTriggerNowRequest`

- `activity`: `integer`
  Activity number to execute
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
- `ignore_pause`: `boolean`
  Run even while 'blowhorn schedule pause' is in effect; without it a paused scheduler claims nothing
  Default: false
- `ignore_quiet_hours`: `boolean`
  Run even inside the quiet hours (defaults.quiet_hours, or a profile's own Quiet Hours setting); without it a due activity inside the window is held until it ends
  Default: false
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace handed to every action 'blowhorn schedule trigger-now' runs in-process this pass -- the random delays between that action's browser or API steps: a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `payload_stdin`: `boolean`
  Dry fire one routine that is not saved: read one schedule row's values as JSON on stdin (the fields 'schedule save' takes, naming one Command, Profile and Platform) and walk it through the dry run as far as the action stops, printing each stage as it is reached. Needs --dry-run; no activity number is given, and --profile and --platform are not read. Writes nothing - no schedule row, ledger entry or run record. Hacker News is refused, because its dry run signs in.
  Default: false
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule trigger-now prints with --json: the pass's counts and one entry per activity it
handled (or would handle with --dry-run), or the dry fire's result when --payload-stdin
rehearses a routine nobody saved.

**Schema:** `ScheduleTriggerNowResponse`

**Variant:** ScheduleTriggerNowPass

- `cancelled`: `boolean` (required)
- `candidates`: `integer` (required)
- `checked`: `integer` (required)
- `heartbeat_path`: `string | null` (required)
- `leave`: `one of PauseState, null` (required)
  The last-known fleet leave that stopped the pass at a safe point while the store could not be read, or null (the same pass object schedule tick prints).
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
  False when the schedule is missing required columns, or when this install is already running a tick.
- `pause`: `object | null` (required)
  The pause that held the pass, with its scope (machine, all or activity); null when not paused.
- `paused`: `boolean` (required)
- `processed`: `integer` (required)
- `record_path`: `string | null` (required)
- `refused`: `string | null` (required)
  The sentence Blowhorn prints when this install is already running a tick. The command then exits 1. Null on a pass that ran.
- `results`: `array of ScheduleTickResult` (required)
  One entry per activity the pass handled.
- `results[].activity`: `integer` (required)
- `results[].command`: `string` (required)
- `results[].connection`: `ScheduleConnection`
  An activity's Google Chrome connection, from the tick's gate (#1600). `held` is a run that waits, not one that fails, with the plain reason and the one in-app action that clears it; `heal` is a connection Blowhorn reconnects on its own before the run; `open` is a mapped Google Chrome profile that is not open, which Blowhorn opens in the background before the run.
- `results[].connection.action`: `string | null` (required)
  The one thing the person can do: `turn_on_extension` (turn the Blowhorn extension on in that Google Chrome profile), `reconnect` (reconnect it now), `choose_chrome_profile` (choose or confirm the Google Chrome profile) or `restart_chrome` (restart Google Chrome, the one action left when a native host process from before an upgrade is still answering and ending it did not clear the hold); null when Blowhorn heals it alone.
- `results[].connection.chrome_directory`: `string | null` (required)
  The Google Chrome profile directory the activity's profile is mapped to; null when none is.
- `results[].connection.profile`: `string` (required)
- `results[].connection.reason`: `string | null` (required)
  Why it waits or reconnects, in plain words that name no command.
- `results[].connection.state`: `string` (required)
  Allowed values: ["held","heal","open"]
- `results[].profile`: `string` (required)
- `results[].quiet_hours`: `object`
  The quiet hours that held the activity (status held), as engine/blowhorn/scheduler.py:QuietGate.check reads them: the window, its zone, where the window came from and when it ends. A setting that could not be read holds too, with until empty and reason naming why.
- `results[].quiet_hours.reason`: `string`
- `results[].quiet_hours.source`: `string` (required)
- `results[].quiet_hours.tz`: `string` (required)
- `results[].quiet_hours.until`: `string` (required)
- `results[].quiet_hours.window`: `string` (required)
- `results[].reason`: `string`
  Why a preview blocked the activity, or why a reclaim was skipped. Words, such as which account is not connected. Absent when the activity would run.
- `results[].reclaim`: `object`
  The earlier run this claim displaced, which started and never recorded an outcome (engine/blowhorn/scheduler.py:_reclaim_suspect). The activity is held rather than run again on a guess.
- `results[].reclaim.previous_holder`: `string | null` (required)
  The claim that started the earlier run, `<host>:<pid>`.
- `results[].reclaim.previous_since`: `string` (required)
  When that claim was taken; empty when it was not recorded.
- `results[].risk`: `object`
  The risk-profile decision that held (or would hold) the activity.
- `results[].risk.allowed`: `boolean` (required)
- `results[].risk.reason`: `string` (required)
  Why it was held (risk_profile.py:Decision.reason); empty when it was allowed.
- `results[].risk.resume_at`: `string | null` (required)
- `results[].risk.risk_profile`: `string` (required)
- `results[].risk.source`: `string` (required)
  Where the held preset came from - `schedule` when the activity's own Risk Profile (#1009) decided it.
- `results[].risk.warming`: `boolean` (required)
- `results[].status`: `string` (required)
  The activity's resulting status, or `would-run`, `blocked`, `held`, `invalid` or `cancelled`.
- `skipped_cancelled`: `array` (required)
- `skipped_paused`: `array` (required)
  Due activities left waiting because of a pause.
- `stop`: `one of StopState, null` (required)
  The organization-wide stop in force, or null.
- `stopped`: `boolean` (required)
  True when the organization-wide stop ended the pass at a safe point; a stopped pass is also cancelled, with the stop named in `stop`.
- `store_cause`: `string | null`
  The named cause when the store was unreachable (store_error carries its sentence); null otherwise.
- `store_error`: `string | null` (required)
  Set on a degraded pass when the store was unreachable (the command then exits 3).
- `store_unavailable_since`: `string | null` (required)
- `store_unavailable_ticks`: `integer` (required)

**Variant:** ScheduleTriggerNowRehearse

- `command`: `string` (required)
  The routine's command, as the row names it.
- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `platform`: `string` (required)
  The platform the routine runs on (`all` when the routine names no single one, as a
  `report` routine does). Hacker News is refused, because its dry run signs in.
- `profile`: `string` (required)
  The profile the routine was rehearsed as, lowercased.
- `rehearsal`: `any` (required)
- `stages`: `array of object` (required)
- `stages[].detail`: `string` (required)
  The stage in words, as the line printed for it.
- `stages[].stage`: `string` (required)
  `checked` the routine validated; `stopped` the action's own dry run returned, short of
  acting; `refused` the walk ended here, and `detail` says why.
  Allowed values: ["checked","stopped","refused"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleTriggerNowResponse`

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

**Variant:** ScheduleTriggerNowResponse


### POST /cli/schedule/validate

Validate the schedule's actions against the supported schema.

Validate the schedule's actions against the supported schema.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule validate`, one property per parameter.

**Schema:** `ScheduleValidateRequest`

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
  Accepted by 'blowhorn schedule validate' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule validate' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the activities whose command, profile or params fail validation. `ok` is false when any activity is invalid or a required column is missing; the same document is printed then.

**Schema:** `ScheduleValidateResponse`

- `invalid_activities`: `array of object` (required)
- `invalid_activities[].activity`: `integer` (required)
- `invalid_activities[].command`: `string` (required)
- `invalid_activities[].errors`: `array of string` (required)
- `invalid_activities[].profile`: `string` (required)
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `total_activities`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleValidateResponse`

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

**Variant:** ScheduleValidateResponse

- `invalid_activities`: `array of object` (required)
- `invalid_activities[].activity`: `integer` (required)
- `invalid_activities[].command`: `string` (required)
- `invalid_activities[].errors`: `array of string` (required)
- `invalid_activities[].profile`: `string` (required)
- `missing_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `total_activities`: `integer` (required)

### POST /cli/schedule/why

Explain why a scheduled activity has or has not run on this machine, in the order the scheduler decides it: whether the activity is enabled and valid, whether anything is pausing it (the activity itself, this machine, or every machine), whether it is due, whether another machine holds the claim and when that lease expires, whether this machine can reach the store and when it last ticked, and what the run history says happened the last time it ran. Reads only -- it claims nothing, runs nothing and changes nothing, so it is safe against an activity that is mid-flight.

Explain why a scheduled activity has or has not run on this machine, in the order the scheduler decides it: whether the activity is enabled and valid, whether anything is pausing it (the activity itself, this machine, or every machine), whether it is due, whether another machine holds the claim and when that lease expires, whether this machine can reach the store and when it last ticked, and what the run history says happened the last time it ran. Reads only -- it claims nothing, runs nothing and changes nothing, so it is safe against an activity that is mid-flight.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn schedule why`, one property per parameter.

**Schema:** `ScheduleWhyRequest`

- `activity`: `integer` (required)
  The scheduled action's number to explain (the same number 'blowhorn schedule list' prints)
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
  Accepted by 'blowhorn schedule why' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn schedule': it selects which scheduled activities this command reads or acts on, and is not a platform blowhorn posts to directly. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every scheduled activity is included)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn schedule why' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What schedule why prints with --json: the diagnosis ladder for one schedule activity (enabled, valid, paused, quiet hours, due, claimed, this machine, last run) and a one-sentence verdict. Read-only.

**Schema:** `ScheduleWhyResponse`

- `activity`: `integer` (required)
- `capability`: `object`
  Present only on a computer that cannot run the activity's command (a Windows computer or a Rust-only layout, which has no engine for a command that carries no job context): a pass leaves the row unclaimed for a computer that can run it.
- `capability.command`: `string` (required)
- `capability.reason`: `string` (required)
- `claim`: `object` (required)
  The activity's lease - claimed, by, at, lease_expires_at, stale, this_machine.
- `command`: `string` (required)
- `due`: `boolean` (required)
  Whether the activity's time has come, read from the same instant schedule list prints as next_run. The claim and the pauses are rungs of their own.
- `due_at`: `string | null` (required)
  That instant in local time. Empty when the activity is never due again (a completed once-only activity, or a completed or failed activity with no Next Run At) or has no Run At.
- `due_for_s`: `integer | null` (required)
- `enabled`: `boolean` (required)
- `in_quiet_hours`: `boolean` (required)
  Whether the activity is inside its quiet hours now.
- `last_run`: `object | null` (required)
- `not_due_reason`: `string | null` (required)
- `ok`: `boolean` (required)
- `pause`: `object | null` (required)
  The pause holding the activity, with its scope; null when none.
- `pause_scopes`: `object or array | null` (required)
  Each pause scope (machine, all, activity) and whether it holds the activity.
- `paused`: `boolean` (required)
- `platform`: `string` (required)
- `profile`: `string` (required)
- `quiet_hours`: `object | null` (required)
  The quiet hours in force for the activity's profile; null when no window is set anywhere for it. A profile whose own Quiet Hours setting cannot be read holds its activities, as the tick does: window, tz, until and until_clock read empty or null, held is true and reason names the setting.
- `quiet_hours.held`: `boolean` (required)
  Whether the activity is inside the window now.
- `quiet_hours.reason`: `string`
  Present only when the profile's own Quiet Hours or Quiet Hours Time Zone setting cannot be read: the sentence that names it.
- `quiet_hours.source`: `string` (required)
  Whether the window came from the profile's own Quiet Hours setting or the defaults.
  Allowed values: ["profile","defaults"]
- `quiet_hours.tz`: `string` (required)
  The zone the window is read in: an IANA name, or this computer's zone.
- `quiet_hours.until`: `string | null` (required)
  When the window ends, as an instant in its zone; null when not held.
- `quiet_hours.until_clock`: `string | null` (required)
  That ending as the zone's wall clock, `HH:MM`; null when not held.
- `quiet_hours.window`: `string` (required)
  The window, `HH:MM-HH:MM` like `22:00-07:00`; empty when the profile's own setting cannot be read.
- `risk`: `object` (required)
  The activity's Risk Profile (#1009): its own setting (empty when it inherits), the preset it effectively runs, and where that preset came from (`schedule` for its own setting).
- `risk.effective`: `string` (required)
- `risk.profile`: `string` (required)
- `risk.source`: `string` (required)
- `status`: `string` (required)
- `this_machine`: `object` (required)
  This machine's host, last tick (the heartbeat's name for its last pass), store state, and whether passes are still running (passing).
- `valid`: `boolean` (required)
- `validation_errors`: `array of string` (required)
- `verdict`: `object` (required)
- `verdict.rung`: `string` (required)
  The first rung that stopped the activity.
  Allowed values: ["enabled","valid","capability","paused","quiet_hours","due","claimed","this_machine","last_run"]
- `verdict.sentence`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ScheduleWhyResponse`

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

**Variant:** ScheduleWhyResponse

- `activity`: `integer` (required)
- `capability`: `object`
  Present only on a computer that cannot run the activity's command (a Windows computer or a Rust-only layout, which has no engine for a command that carries no job context): a pass leaves the row unclaimed for a computer that can run it.
- `capability.command`: `string` (required)
- `capability.reason`: `string` (required)
- `claim`: `object` (required)
  The activity's lease - claimed, by, at, lease_expires_at, stale, this_machine.
- `command`: `string` (required)
- `due`: `boolean` (required)
  Whether the activity's time has come, read from the same instant schedule list prints as next_run. The claim and the pauses are rungs of their own.
- `due_at`: `string | null` (required)
  That instant in local time. Empty when the activity is never due again (a completed once-only activity, or a completed or failed activity with no Next Run At) or has no Run At.
- `due_for_s`: `integer | null` (required)
- `enabled`: `boolean` (required)
- `in_quiet_hours`: `boolean` (required)
  Whether the activity is inside its quiet hours now.
- `last_run`: `object | null` (required)
- `not_due_reason`: `string | null` (required)
- `ok`: `boolean` (required)
- `pause`: `object | null` (required)
  The pause holding the activity, with its scope; null when none.
- `pause_scopes`: `object or array | null` (required)
  Each pause scope (machine, all, activity) and whether it holds the activity.
- `paused`: `boolean` (required)
- `platform`: `string` (required)
- `profile`: `string` (required)
- `quiet_hours`: `object | null` (required)
  The quiet hours in force for the activity's profile; null when no window is set anywhere for it. A profile whose own Quiet Hours setting cannot be read holds its activities, as the tick does: window, tz, until and until_clock read empty or null, held is true and reason names the setting.
- `quiet_hours.held`: `boolean` (required)
  Whether the activity is inside the window now.
- `quiet_hours.reason`: `string`
  Present only when the profile's own Quiet Hours or Quiet Hours Time Zone setting cannot be read: the sentence that names it.
- `quiet_hours.source`: `string` (required)
  Whether the window came from the profile's own Quiet Hours setting or the defaults.
  Allowed values: ["profile","defaults"]
- `quiet_hours.tz`: `string` (required)
  The zone the window is read in: an IANA name, or this computer's zone.
- `quiet_hours.until`: `string | null` (required)
  When the window ends, as an instant in its zone; null when not held.
- `quiet_hours.until_clock`: `string | null` (required)
  That ending as the zone's wall clock, `HH:MM`; null when not held.
- `quiet_hours.window`: `string` (required)
  The window, `HH:MM-HH:MM` like `22:00-07:00`; empty when the profile's own setting cannot be read.
- `risk`: `object` (required)
  The activity's Risk Profile (#1009): its own setting (empty when it inherits), the preset it effectively runs, and where that preset came from (`schedule` for its own setting).
- `risk.effective`: `string` (required)
- `risk.profile`: `string` (required)
- `risk.source`: `string` (required)
- `status`: `string` (required)
- `this_machine`: `object` (required)
  This machine's host, last tick (the heartbeat's name for its last pass), store state, and whether passes are still running (passing).
- `valid`: `boolean` (required)
- `validation_errors`: `array of string` (required)
- `verdict`: `object` (required)
- `verdict.rung`: `string` (required)
  The first rung that stopped the activity.
  Allowed values: ["enabled","valid","capability","paused","quiet_hours","due","claimed","this_machine","last_run"]
- `verdict.sentence`: `string` (required)

### POST /cli/stop

Stop everything, right now: on this machine, or on every machine sharing the store with --all. A stop does what a pause does -- nothing new is claimed anywhere it covers -- and one thing more: work already running stops at its next safe point, never mid-post, so a pass mid-flight on another machine, or a manual or agent run there, ends the way a cancelled one does and its work returns to the queue. 'blowhorn stop --resume' lifts a stop, and lifts only the pause the stop itself set: a pause that was already in place when the stop landed stays in place.

Stop everything, right now: on this machine, or on every machine sharing the store with --all. A stop does what a pause does -- nothing new is claimed anywhere it covers -- and one thing more: work already running stops at its next safe point, never mid-post, so a pass mid-flight on another machine, or a manual or agent run there, ends the way a cancelled one does and its work returns to the queue. 'blowhorn stop --resume' lifts a stop, and lifts only the pause the stop itself set: a pause that was already in place when the stop landed stays in place.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn stop`, one property per parameter.

**Schema:** `StopRequest`

- `all_machines`: `boolean`
  Stop every machine sharing this store, not just this one: no machine claims an activity, and work already running on any of them stops at its next safe point. Recorded in the store with who stopped it and why, so every machine reports the same reason. Without this flag the stop is this machine only
  Default: false
- `by`: `string`
  Tool name recorded as who stopped, as <tool>@<host> (default: cli)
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
  Accepted by 'blowhorn stop' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn stop': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `reason`: `string`
  Short note stored with the stop and shown wherever the stop is reported
- `resume`: `boolean`
  Lift a stop instead of setting one: this machine's, or every machine's with --all. Lifting a stop also lifts the pause the stop itself set, and no other pause
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn stop' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn stop` prints with `--json`: a stop set on this machine or on every machine
sharing the store (`--all`), or a stop lifted with `--resume`. Setting a stop that already
stands changes nothing and says so in `was_stopped`. `flag_carried` is false when the backend
cannot carry the stop record (your Blowhorn account, until the wire construct grows a member for it):
the organization-wide pause the stop raises still lands, and `was_stopped` is then null,
because no record exists to ask. `pass_cancelled` is what asking this machine's background
service to stop its pass answered: true when a pass is stopping, false when none is in flight,
null when no service answers here. `--dry-run` prints the plan.

**Schema:** `StopResponse`

**Variant:** StopSet

- `by`: `string | null` (required)
- `flag_carried`: `boolean` (required)
- `ok`: `any` (required)
- `pass_cancelled`: `boolean | null` (required)
- `path`: `string`
  The local stop record (machine scope).
- `raised_pause`: `boolean` (required)
- `reason`: `string` (required)
- `scope`: `string` (required)
  Allowed values: ["machine","all"]
- `since`: `string | null` (required)
- `stopped`: `any` (required)
- `was_stopped`: `boolean | null` (required)

**Variant:** StopResumed

- `flag_carried`: `boolean`
- `ok`: `any` (required)
- `path`: `string`
  The local stop record (machine scope).
- `pause_lifted`: `boolean` (required)
- `raised_pause`: `boolean`
- `reason`: `string`
- `resumed_at`: `string`
- `scope`: `string` (required)
  Allowed values: ["machine","all"]
- `stopped`: `any` (required)
- `stopped_by`: `string | null`
- `stopped_for_s`: `integer | null`
- `stopped_since`: `string | null`
- `was_stopped`: `boolean | null` (required)

**Variant:** StopDryRun

- `by`: `string`
- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `reason`: `string`
- `resume`: `any`
- `scope`: `string` (required)
  Allowed values: ["machine","all"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StopResponse`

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

**Variant:** StopResponse


