# Service API reference

> The Service operations Blowhorn defines, with their request fields and responses.

These are the Service operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Service

### POST /cli/service/adopt

Retire what stands in one owner's way so one owner holds the label: with --by app, the file-installed service.

Retire what stands in one owner's way so one owner holds the label: with --by app, the file-installed service.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service adopt`, one property per parameter.

**Schema:** `ServiceAdoptRequest`

- `by`: `string`
  Who takes the label: file (this CLI's LaunchAgent; nothing stands in its way) or app (the desktop app; retires the file agent).
  Allowed values: ["file","app"]
  Default: "file"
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
  Accepted by 'blowhorn service adopt' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service adopt' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints whether `service adopt` retired the other owner's registration so the named owner can take
the service. A refusal (a tick is running, the plist is unreadable) prints the same document with
`ok: false` and the cause in `error`.

**Schema:** `ServiceAdoptResponse`

- `adopted`: `boolean` (required)
- `by`: `string` (required)
  The owner adopting the service (app or file).
- `dry_run`: `boolean`
- `error`: `string`
  Why the adoption was refused (`ok` is false).
- `file_removed`: `boolean` (required)
  Whether the file-installed plist was removed.
- `label`: `string` (required)
- `message`: `string`
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  The owner found before adopting (app, file, none or unknown).
- `reason`: `string`
  Why nothing was done.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceAdoptResponse`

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

**Variant:** ServiceAdoptResponse

- `adopted`: `boolean` (required)
- `by`: `string` (required)
  The owner adopting the service (app or file).
- `dry_run`: `boolean`
- `error`: `string`
  Why the adoption was refused (`ok` is false).
- `file_removed`: `boolean` (required)
  Whether the file-installed plist was removed.
- `label`: `string` (required)
- `message`: `string`
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  The owner found before adopting (app, file, none or unknown).
- `reason`: `string`
  Why nothing was done.

### POST /cli/service/cancel

Ask the running background service to stop its pass at the next safe point; the activity in progress returns to the queue.

Ask the running background service to stop its pass at the next safe point; the activity in progress returns to the queue.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service cancel`, one property per parameter.

**Schema:** `ServiceCancelRequest`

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
  Accepted by 'blowhorn service cancel' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service cancel' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints what `service cancel` asked of the resident service: the pass in flight stops at its next
safe point (never mid-post) and its row returns to the queue. With nothing in flight, or only a
tick the service did not start, nothing is cancelled. `--dry-run` asks nothing.

**Schema:** `ServiceCancelResponse`

**Variant:** ServiceCancelAnswer

- `cancelling`: `boolean` (required)
- `foreign`: `boolean`
  True when the running tick was not started by the service, so it is not the service's to stop.
- `idle`: `boolean` (required)
  True when no pass was in flight.
- `label`: `string` (required)
- `log_path`: `string | null` (required)
- `message`: `string` (required)
- `ok`: `any` (required)
- `pid`: `integer | null` (required)

**Variant:** ServiceCancelDryRun

- `control_socket`: `string` (required)
- `dry_run`: `any` (required)
- `label`: `string` (required)
- `message`: `string` (required)
- `ok`: `any` (required)
- `pass_pid`: `integer | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceCancelResponse`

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

**Variant:** ServiceCancelResponse


### POST /cli/service/install

Install the background service as a per-user LaunchAgent on a machine without the desktop app.

Install the background service as a per-user LaunchAgent on a machine without the desktop app.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service install`, one property per parameter.

**Schema:** `ServiceInstallRequest`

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
  Accepted by 'blowhorn service install' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service install' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service install prints with --json on success: the installed service definition, or the reason nothing was done, or with --dry-run the plan.

**Schema:** `ServiceInstallResponse`

- `bootstrapped`: `boolean` (required)
- `dry_run`: `boolean`
  Present only with --dry-run.
- `installed`: `boolean` (required)
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceInstallResponse`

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

**Variant:** ServiceInstallResponse

- `bootstrapped`: `boolean` (required)
- `dry_run`: `boolean`
  Present only with --dry-run.
- `installed`: `boolean` (required)
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).

### POST /cli/service/restart

Restart the background service between passes, so it picks up a changed checkout.

Restart the background service between passes, so it picks up a changed checkout.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service restart`, one property per parameter.

**Schema:** `ServiceRestartRequest`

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
  Accepted by 'blowhorn service restart' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service restart' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service restart prints with --json on success: the service was asked to restart after its pass, or kickstarted; with --dry-run the plan.

**Schema:** `ServiceRestartResponse`

- `action`: `string`
  'What was done, for example bootstrapped, pass requested, busy, draining, restarting, kickstarted.'
- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `reply`: `object`
  The service control socket's answer when it was asked.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceRestartResponse`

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

**Variant:** ServiceRestartResponse

- `action`: `string`
  'What was done, for example bootstrapped, pass requested, busy, draining, restarting, kickstarted.'
- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `reply`: `object`
  The service control socket's answer when it was asked.

### POST /cli/service/run

Run the background service in this terminal: a pass whenever a routine falls due, re-scanning at least every minute, until stopped. This is what launchd runs.

Run the background service in this terminal: a pass whenever a routine falls due, re-scanning at least every minute, until stopped. This is what launchd runs.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service run`, one property per parameter.

**Schema:** `ServiceRunRequest`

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
  Accepted by 'blowhorn service run' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service run' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service run prints with --json on success: with --dry-run the plan, otherwise a single line when the foreground supervisor exits.

**Schema:** `ServiceRunResponse`

**Variant:** ServiceRunDryRun

- `checkout`: `string` (required)
- `control_socket`: `string` (required)
- `dry_run`: `boolean` (required)
- `log_dir`: `string` (required)
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `pass_argv`: `array of string` (required)
- `rescan_s`: `number` (required)
  The longest the service sleeps between passes; it wakes sooner for a due routine.
- `state_path`: `string` (required)
- `would_take_over`: `integer | null` (required)
  Pid of a stale state the run would take over.

**Variant:** Exited

- `exit_reason`: `string` (required)
- `ok`: `boolean` (required)
  True when the supervisor exited with code 0.
- `state_path`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceRunResponse`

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

**Variant:** ServiceRunResponse


### POST /cli/service/start

Start the installed background service, or ask a running one for a pass now.

Start the installed background service, or ask a running one for a pass now.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service start`, one property per parameter.

**Schema:** `ServiceStartRequest`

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
  Accepted by 'blowhorn service start' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service start' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service start prints with --json on success: the service was loaded, asked for a pass, or kickstarted; with --dry-run the plan.

**Schema:** `ServiceStartResponse`

- `action`: `string`
  'What was done, for example bootstrapped, pass requested, busy, draining, restarting, kickstarted.'
- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `reply`: `object`
  The service control socket's answer when it was asked.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceStartResponse`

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

**Variant:** ServiceStartResponse

- `action`: `string`
  'What was done, for example bootstrapped, pass requested, busy, draining, restarting, kickstarted.'
- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `reply`: `object`
  The service control socket's answer when it was asked.

### POST /cli/service/status

Show the background service: who registered it, whether it runs, its last pass.

Show the background service: who registered it, whether it runs, its last pass.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service status`, one property per parameter.

**Schema:** `ServiceStatusRequest`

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
  Accepted by 'blowhorn service status' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service status' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the background service's state - installed, loaded, owner, definition drift, tick in flight and the resident supervisor. Reads launchd and the service's state file.

**Schema:** `ServiceStatusResponse`

- `chrome`: `null` (required)
  Reserved; always null today.
- `control_socket`: `string` (required)
- `diagnosis`: `one of ServiceDiagnosis, null` (required)
- `drift`: `array of object` (required)
- `drift[].expected`: `any` (required)
- `drift[].installed`: `any` (required)
- `drift[].key`: `string` (required)
- `drift_summary`: `string | null` (required)
- `installed`: `boolean` (required)
- `label`: `string` (required)
  The launchd label.
- `last_exit`: `one of null, object` (required)
  How the job last ended, decoded from launchctl list's LastExitStatus (a wait status: 256 is exit 1), with launchctl print's own `last exit code` / `last terminating signal` preferred. Null when launchd recorded nothing.
- `legacy`: `object | null` (required)
  Set when this checkout has a file-installed ai.blowhorn.service it wrote before the dev label (the app's label, which the app may still adopt). `blowhorn service update` moves it to this label.
- `legacy.label`: `string` (required)
- `legacy.loaded`: `boolean` (required)
- `legacy.message`: `string` (required)
- `legacy.plist_path`: `string` (required)
- `loaded`: `boolean` (required)
- `logs`: `one of null, object` (required)
  The stdout and stderr captures the job writes (a file agent's StandardOutPath / StandardErrorPath, else the bundled launcher's launchd.std*.log under the log parent's machine/), the stderr capture's last non-empty lines and when it was last written. Null in the desktop demo. The tail is null when the file cannot be read.
- `ok`: `any` (required)
- `owner`: `string` (required)
  Who holds the label: app (the app's registration), file (a plist of ours, loaded or stopped), none, or unknown (loaded, but launchd named no owner and no file of ours is on disk, or launchd could not be read); every verb that would act refuses unknown.
  Allowed values: ["app","file","none","unknown"]
- `parent_bundle_version`: `string | null` (required)
  launchctl's `parent bundle version` for an app-registered job, the version of the copy that registered it. Null when not loaded, when launchctl names none, or for a file-owned job.
- `plist_path`: `string` (required)
- `program_path`: `string | null` (required)
  The executable the loaded job runs. For an app-owned job, the running pid's executable (`ps -o comm=`), which names the copy of Blowhorn that registered it; for a file-owned job, ProgramArguments[0] of the installed plist. Null when unknown or not loaded.
- `project_dir`: `string` (required)
- `resident`: `one of ServiceResidentState, null` (required)
- `state_path`: `string` (required)
- `stderr`: `string` (required)
- `stdout`: `string` (required)
- `tick_running`: `object` (required)
- `tick_running.pid`: `integer | null` (required)
- `tick_running.running`: `boolean` (required)
- `tick_running.started_at`: `string | null` (required)
- `unreadable`: `string | null` (required)
  Why an installed plist could not be compared.
- `up_to_date`: `boolean | null` (required)
  Null when nothing is installed or the installed file could not be compared.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceStatusResponse`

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

**Variant:** ServiceStatusResponse

- `chrome`: `null` (required)
  Reserved; always null today.
- `control_socket`: `string` (required)
- `diagnosis`: `one of ServiceDiagnosis, null` (required)
- `drift`: `array of object` (required)
- `drift[].expected`: `any` (required)
- `drift[].installed`: `any` (required)
- `drift[].key`: `string` (required)
- `drift_summary`: `string | null` (required)
- `installed`: `boolean` (required)
- `label`: `string` (required)
  The launchd label.
- `last_exit`: `one of null, object` (required)
  How the job last ended, decoded from launchctl list's LastExitStatus (a wait status: 256 is exit 1), with launchctl print's own `last exit code` / `last terminating signal` preferred. Null when launchd recorded nothing.
- `legacy`: `object | null` (required)
  Set when this checkout has a file-installed ai.blowhorn.service it wrote before the dev label (the app's label, which the app may still adopt). `blowhorn service update` moves it to this label.
- `legacy.label`: `string` (required)
- `legacy.loaded`: `boolean` (required)
- `legacy.message`: `string` (required)
- `legacy.plist_path`: `string` (required)
- `loaded`: `boolean` (required)
- `logs`: `one of null, object` (required)
  The stdout and stderr captures the job writes (a file agent's StandardOutPath / StandardErrorPath, else the bundled launcher's launchd.std*.log under the log parent's machine/), the stderr capture's last non-empty lines and when it was last written. Null in the desktop demo. The tail is null when the file cannot be read.
- `ok`: `any` (required)
- `owner`: `string` (required)
  Who holds the label: app (the app's registration), file (a plist of ours, loaded or stopped), none, or unknown (loaded, but launchd named no owner and no file of ours is on disk, or launchd could not be read); every verb that would act refuses unknown.
  Allowed values: ["app","file","none","unknown"]
- `parent_bundle_version`: `string | null` (required)
  launchctl's `parent bundle version` for an app-registered job, the version of the copy that registered it. Null when not loaded, when launchctl names none, or for a file-owned job.
- `plist_path`: `string` (required)
- `program_path`: `string | null` (required)
  The executable the loaded job runs. For an app-owned job, the running pid's executable (`ps -o comm=`), which names the copy of Blowhorn that registered it; for a file-owned job, ProgramArguments[0] of the installed plist. Null when unknown or not loaded.
- `project_dir`: `string` (required)
- `resident`: `one of ServiceResidentState, null` (required)
- `state_path`: `string` (required)
- `stderr`: `string` (required)
- `stdout`: `string` (required)
- `tick_running`: `object` (required)
- `tick_running.pid`: `integer | null` (required)
- `tick_running.running`: `boolean` (required)
- `tick_running.started_at`: `string | null` (required)
- `unreadable`: `string | null` (required)
  Why an installed plist could not be compared.
- `up_to_date`: `boolean | null` (required)
  Null when nothing is installed or the installed file could not be compared.

### POST /cli/service/stop

Stop the background service, waiting for the pass in flight to finish; the installed definition stays.

Stop the background service, waiting for the pass in flight to finish; the installed definition stays.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service stop`, one property per parameter.

**Schema:** `ServiceStopRequest`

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
  Accepted by 'blowhorn service stop' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service stop' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service stop prints with --json on success: whether the service was stopped, the reason nothing was done, or with --dry-run the plan.

**Schema:** `ServiceStopResponse`

- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `stopped`: `boolean` (required)
- `waited_s`: `number`
  Seconds waited for the service to leave launchd.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceStopResponse`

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

**Variant:** ServiceStopResponse

- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `stopped`: `boolean` (required)
- `waited_s`: `number`
  Seconds waited for the service to leave launchd.

### POST /cli/service/test

Validate the schedule and preview a pass, the way the service would run it.

Validate the schedule and preview a pass, the way the service would run it.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service test`, one property per parameter.

**Schema:** `ServiceTestRequest`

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
  Accepted by 'blowhorn service test' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service test' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service test prints with --json on success: the outputs of schedule validate and a dry-run schedule tick, or with --dry-run the two commands it would run.

**Schema:** `ServiceTestResponse`

**Variant:** ServiceTestResult

- `label`: `string` (required)
- `loaded`: `boolean` (required)
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
- `preview`: `any` (required)
  The parsed JSON of the dry-run schedule tick (see ScheduleTickResponse), or its raw text.
- `validate`: `any` (required)
  The parsed JSON of schedule validate, or its raw text when it was not JSON.

**Variant:** ServiceTestDryRun

- `commands`: `array of array of string` (required)
- `dry_run`: `boolean` (required)
- `message`: `string` (required)
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceTestResponse`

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

**Variant:** ServiceTestResponse


### POST /cli/service/uninstall

Stop and remove the per-user background service this CLI installed.

Stop and remove the per-user background service this CLI installed.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service uninstall`, one property per parameter.

**Schema:** `ServiceUninstallRequest`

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
  Accepted by 'blowhorn service uninstall' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service uninstall' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service uninstall prints with --json on success: whether the service definition was removed, the reason nothing was done, or with --dry-run the plan.

**Schema:** `ServiceUninstallResponse`

- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `removed`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceUninstallResponse`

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

**Variant:** ServiceUninstallResponse

- `dry_run`: `boolean`
  Present only with --dry-run.
- `label`: `string` (required)
  The launchd label of the background service.
- `message`: `string` (required)
- `ok`: `boolean` (required)
- `owner`: `string` (required)
  Which owner registered the service (file, app, none or unknown).
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (for example not installed, already installed).
- `removed`: `boolean` (required)

### POST /cli/service/update

Bring the installed service definition up to date with this checkout's template.

Bring the installed service definition up to date with this checkout's template.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn service update`, one property per parameter.

**Schema:** `ServiceUpdateRequest`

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
  Accepted by 'blowhorn service update' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn service': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn service update' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What service update prints with --json on success: whether the installed service definition was rewritten to match this checkout, or why nothing was done; with --dry-run the plan.

**Schema:** `ServiceUpdateResponse`

- `drift`: `array of string` (required)
  The keys of the installed definition that differ from this checkout's.
- `drift_summary`: `string | null` (required)
- `dry_run`: `boolean`
- `label`: `string` (required)
- `loaded`: `boolean`
- `message`: `string`
- `ok`: `boolean` (required)
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (registered by Blowhorn.app, not installed, up to date).
- `reloaded`: `boolean`
- `tick_running`: `object` (required)
- `tick_running.pid`: `integer | null` (required)
- `tick_running.running`: `boolean` (required)
- `tick_running.started_at`: `string | null` (required)
- `up_to_date`: `boolean`
- `updated`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ServiceUpdateResponse`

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

**Variant:** ServiceUpdateResponse

- `drift`: `array of string` (required)
  The keys of the installed definition that differ from this checkout's.
- `drift_summary`: `string | null` (required)
- `dry_run`: `boolean`
- `label`: `string` (required)
- `loaded`: `boolean`
- `message`: `string`
- `ok`: `boolean` (required)
- `plist_path`: `string` (required)
- `reason`: `string`
  Present when nothing needed doing (registered by Blowhorn.app, not installed, up to date).
- `reloaded`: `boolean`
- `tick_running`: `object` (required)
- `tick_running.pid`: `integer | null` (required)
- `tick_running.running`: `boolean` (required)
- `tick_running.started_at`: `string | null` (required)
- `up_to_date`: `boolean`
- `updated`: `boolean` (required)

