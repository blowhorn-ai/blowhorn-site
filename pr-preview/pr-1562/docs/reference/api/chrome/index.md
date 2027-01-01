# Chrome API reference

> The Chrome operations Blowhorn defines, with their request fields and responses.

These are the Chrome operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Chrome

### POST /cli/chrome/active-tab

Ask the Chrome extension for the front tab's address and title, through the bridge, and print it. The popover's New order asks here first: it retries briefly and never uses Apple Events, so macOS never prompts for Chrome. If the live read has no tab, a reachable extension may return its last remembered normal-window HTTP(S) tab with stale and age fields. This command navigates nowhere, probes no tab's page, and contacts no platform: it reads only the front tab's own address and title, from the Chrome profile whose bridge answers first. No reachable extension or no live or remembered tab answers with no tab, and --json carries connected and a detail saying why. That read writes nothing but the bridge lock, the same lock `chrome extension-status` writes. --json emits the answer as one object, for a script or the desktop app.

Ask the Chrome extension for the front tab's address and title, through the bridge, and print it. The popover's New order asks here first: it retries briefly and never uses Apple Events, so macOS never prompts for Chrome. If the live read has no tab, a reachable extension may return its last remembered normal-window HTTP(S) tab with stale and age fields. This command navigates nowhere, probes no tab's page, and contacts no platform: it reads only the front tab's own address and title, from the Chrome profile whose bridge answers first. No reachable extension or no live or remembered tab answers with no tab, and --json carries connected and a detail saying why. That read writes nothing but the bridge lock, the same lock `chrome extension-status` writes. --json emits the answer as one object, for a script or the desktop app.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome active-tab`, one property per parameter.

**Schema:** `ChromeActiveTabRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome active-tab' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome active-tab' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The front Chrome tab's address and title, as the Blowhorn extension answers them through the bridge.
`tab` is null when no Chrome with the extension answered a front tab; `connected` says whether any
bridge socket answered at all, and `detail` names the failure, so a caller can tell "no Chrome with
the extension" from "Chrome is up but no tab is front".

**Schema:** `ChromeActiveTabResponse`

- `age_ms`: `integer | null` (required)
  Age of the remembered tab in milliseconds, or null when the tab is live or unavailable.
- `connected`: `boolean` (required)
- `detail`: `string | null` (required)
- `ok`: `any` (required)
- `stale`: `boolean` (required)
  True when the extension returned its last remembered normal-window HTTP(S) tab because the live read had no answer.
- `tab`: `one of null, object` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeActiveTabResponse`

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

**Variant:** ChromeActiveTabResponse

- `age_ms`: `integer | null` (required)
  Age of the remembered tab in milliseconds, or null when the tab is live or unavailable.
- `connected`: `boolean` (required)
- `detail`: `string | null` (required)
- `ok`: `any` (required)
- `stale`: `boolean` (required)
  True when the extension returned its last remembered normal-window HTTP(S) tab because the live read had no answer.
- `tab`: `one of null, object` (required)

### POST /cli/chrome/attach-chrome

Start or report a dedicated Chrome that is open to remote debugging with no Allow dialog, so '--chrome-launch cdp' can attach to a real Chrome unattended. Chrome 136 and later ignore '--remote-debugging-port' on the default data directory, which is why this is a second Chrome on a tree of its own (~/.blowhorn/attach-chrome, on a port Chrome picks and records, bound to 127.0.0.1) and never your daily one. That port has no password and asks for no Allow, and loopback is shared by every macOS user on this Mac, so any other user signed in here can control that Chrome, its cookies and signed-in sessions included. That is why it is off by default: 'start' and 'install-agent' refuse without --allow-other-users. Sign it in only to the accounts Blowhorn posts from.

Start or report a dedicated Chrome that is open to remote debugging with no Allow dialog, so '--chrome-launch cdp' can attach to a real Chrome unattended. Chrome 136 and later ignore '--remote-debugging-port' on the default data directory, which is why this is a second Chrome on a tree of its own (~/.blowhorn/attach-chrome, on a port Chrome picks and records, bound to 127.0.0.1) and never your daily one. That port has no password and asks for no Allow, and loopback is shared by every macOS user on this Mac, so any other user signed in here can control that Chrome, its cookies and signed-in sessions included. That is why it is off by default: 'start' and 'install-agent' refuse without --allow-other-users. Sign it in only to the accounts Blowhorn posts from.

'status' (the default) reads that tree's 'Local State', 'DevToolsActivePort' and 'SingletonLock' and nothing else -- no browser opens, nothing connects -- and its last line says what to do next. 'signin' opens the tree with no remote debugging at all, for the one-time sign-in to each account Blowhorn posts from, because some sites (Google among them) refuse to sign in inside a browser started with debugging on; quit that Chrome when you are done and the sign-ins carry over. 'stop' quits the Chrome holding the tree the way Cmd-Q does (DevTools Browser.close, so fresh sign-ins are saved), waits, then sends SIGTERM; it signals only that Chrome and never SIGKILLs. 'install-agent' adds a per-user LaunchAgent (ai.blowhorn.attach-chrome) that runs 'start' once at each login, so scheduler ticks find it up, and 'uninstall-agent' removes it (the Chrome keeps running). 'start' launches Chrome on the tree, detached, with the port open, and prints the steps that finish the setup: point chrome.data_dir at the tree, map your profiles, then run with '--chrome-launch cdp'. It writes no configuration of its own. The tree is fixed and Chrome picks the port, so its one option of its own is the opt-in. A recorded port is evidence a Chrome is up on that tree, not proof a connect would succeed, and it counts only while a live Chrome holds the tree. Starting is refused when the tree is Google Chrome's own default data directory (never the one chrome.data_dir names, which step 1 above points at this tree), when a live Chrome already has a port recorded there, and while the tree is open without debugging (the signin window): quit that Chrome first. A port file a crashed Chrome left behind is cleared, not refused. --dry-run prints the command line and starts nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome attach-chrome`, one property per parameter.

**Schema:** `ChromeAttachChromeRequest`

- `action`: `string`
  'status' (the default) reports the tree without starting anything; 'signin' opens it with no remote debugging for the one-time sign-in; 'start' launches Chrome on it with the port open; 'stop' quits that Chrome cleanly; 'install-agent' / 'uninstall-agent' manage the LaunchAgent that starts it at login
  Allowed values: ["status","start","signin","stop","install-agent","uninstall-agent"]
  Default: "status"
- `allow_other_users`: `boolean`
  Required by 'start' and 'install-agent': accept that the debugging port they open has no password and that any other macOS user signed in on this Mac can control that Chrome through it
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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome attach-chrome' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome attach-chrome' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the dedicated attach-chrome tree (a second Chrome with the debugging port open, never the
daily one) or what an action did to it. `status`, `start`, `signin` and `stop --dry-run` report
the tree; a real `stop` reports the Chrome it quit; `install-agent` and `uninstall-agent` report
the login LaunchAgent.

**Schema:** `ChromeAttachChromeResponse`

**Variant:** ChromeAttachChromeTree

- `app_path`: `string | null` (required)
- `argv`: `array of string`
  The command line that starts (or would start) Chrome; present on `start` and `signin`.
- `data_dir`: `string` (required)
- `debugging`: `any`
  Present on `signin`, which opens the tree with no debugging port.
- `devtools_port`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `devtools_port.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `devtools_port.path`: `string` (required)
- `devtools_port.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `dry_run`: `boolean`
  Present on `start`, `signin` and `stop`.
- `exists`: `boolean` (required)
- `held_without_debugging`: `boolean` (required)
  True when a live Chrome holds the tree with no debugging port open.
- `holder_pid`: `integer | null` (required)
  The live process holding the tree's SingletonLock, if any.
- `installed`: `boolean` (required)
  Whether Google Chrome is installed.
- `last_used`: `string | null` (required)
- `listening`: `boolean` (required)
- `local_state`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `local_state.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `minimum_version`: `integer` (required)
  The oldest Chrome major Blowhorn supports.
- `next_step`: `string | null` (required)
- `next_steps`: `array of string`
  What to do after a real `start`, or after `signin`.
- `ok`: `any` (required)
- `plan`: `string`
  What a real `stop` would do; present on `stop --dry-run`.
- `profile_count`: `integer` (required)
- `recorded_port`: `integer | null` (required)
- `remote_debugging`: `ChromeRemoteDebugging` (required)
  Whether Chrome's remote-debugging server is up, read from `DevToolsActivePort`. Every field is null when the file said nothing.
- `remote_debugging.browser_path`: `string | null` (required)
- `remote_debugging.enabled`: `boolean | null` (required)
- `remote_debugging.port`: `integer | null` (required)
- `stale_port`: `boolean` (required)
  True when a port is recorded but no live Chrome holds the tree.
- `started`: `boolean`
  Present on `status`, `start` and `signin`; true only after a real `start` or `signin`.
- `stopped`: `any`
  Present on `stop --dry-run`, which signals nothing.
- `supported`: `boolean | null` (required)
  Whether version is at least minimum_version; null when the version is unknown.
- `version`: `string | null` (required)
  The Chrome app bundle's CFBundleShortVersionString; null when it could not be read.

**Variant:** ChromeAttachChromeStopped

- `data_dir`: `string` (required)
- `detail`: `string` (required)
- `dry_run`: `any` (required)
- `method`: `enum` (required)
  Allowed values: ["browser_close","sigterm","none"]
- `ok`: `any` (required)
- `pid`: `integer | null` (required)
  The Chrome that was asked to quit; null when nothing held the tree.
- `stopped`: `any` (required)

**Variant:** ChromeAttachChromeAgentInstalled

- `dry_run`: `boolean` (required)
- `installed`: `boolean` (required)
  True only after a real `install-agent`.
- `next_steps`: `array of string` (required)
- `ok`: `any` (required)
- `path`: `string` (required)
- `plist`: `object` (required)
  The LaunchAgent written (or that would be written) to `path`.
- `plist.AbandonProcessGroup`: `boolean` (required)
- `plist.AssociatedBundleIdentifiers`: `array of string` (required)
- `plist.EnvironmentVariables`: `object` (required)
- `plist.Label`: `string` (required)
- `plist.ProgramArguments`: `array of string` (required)
- `plist.RunAtLoad`: `boolean` (required)
- `plist.StandardErrorPath`: `string` (required)
- `plist.StandardOutPath`: `string` (required)
- `plist.WorkingDirectory`: `string` (required)

**Variant:** ChromeAttachChromeAgentRemoved

- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `path`: `string` (required)
- `removed`: `boolean` (required)
  True when a LaunchAgent file was removed.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeAttachChromeResponse`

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

**Variant:** ChromeAttachChromeResponse


### POST /cli/chrome/confirm

Apply the confirm screen's confirmed choices: turn Chrome profiles into Blowhorn profiles, attach the discovered platform accounts, and map each Chrome profile -- the one write onboarding makes, and the person's confirm is the consent it records. The choices arrive as one JSON document on stdin (--payload-stdin), so a GitHub token or a Bluesky app password in it reaches neither argv nor the daily log:

Apply the confirm screen's confirmed choices: turn Chrome profiles into Blowhorn profiles, attach the discovered platform accounts, and map each Chrome profile -- the one write onboarding makes, and the person's confirm is the consent it records. The choices arrive as one JSON document on stdin (--payload-stdin), so a GitHub token or a Bluesky app password in it reaches neither argv nor the daily log:

  {"assignments": [{"directory": "Profile 3", "profile": "ada-example", "create": true,
     "userId": "<the member's uuid, as 'org members' lists them; omit it for a brand>",
     "platforms": {"linkedin": {"attach": true, "session": true}, "x": {"attach": true},
       "github": {"attach": true, "token": "..."}, "bluesky": {"attach": true, "app_password": "..."},
       "slack": {"attach": true}}}]}

Per assignment, in order: the Blowhorn profile (an existing one the payload names by 'profileId' or by 'profile', the one the directory is already mapped to, or, with "create": true, a new one created in your Blowhorn account representing the member 'userId' names, or nobody for a brand; a name the payload omits is proposed from the Google name, and a profile the organization does not have is never created without "create"); then the attached platforms' credentials, stored in your Blowhorn account and nowhere on this computer; then the mapping, exactly as 'chrome map' records it and, when the extension is already on in that Chrome profile, paired the same way, opening the extension's pairing page there, since a run refuses a mapping the extension cannot prove; a profile without the extension on yet is paired once it is (the desktop's setup does this, or 'chrome map'); then each attached platform's username as the profile's account there: a connection registered and linked to the profile, named for the username and pointing at its account page when the username is a handle, which is where the profile's handles are read from. A platform row the payload marks with "session": true (LinkedIn, Hacker News) stores a confirmed-session credential naming this Chrome profile directory instead of a password: it satisfies eligibility the way a session-capture platform's identity key does, because the run checks that Chrome session before it reaches for a password. GitHub attaches only with its token and Bluesky only with its app password, each riding in the same payload or already stored for the profile for the same account (the assignment's username blank, or the stored handle or login): an assignment that turns either on with neither is refused by name (code blowhorn-engine-1022) before anything is written, so a handle alone is never kept as a connected account. Bluesky may instead ask for its app password to be made: "app_password_from_session": true in place of "app_password" makes one with direct message access from the sign-in bsky.app keeps in that Chrome profile, for the profile's own account, checks it and stores it; when it cannot be made, Bluesky is left as it was and the row's 'bluesky' says why. Slack stores nothing: its session is captured afterwards by 'profile auth --platform slack', and the result says so. A platform named with anything but an object holding 'attach' (true or false), such as a bare true, refuses the assignment instead of being skipped.

A profile the document marks with "in_use": false is recorded not in use: this computer's mapping for that directory is removed, the Blowhorn profile is added to defaults.exclude when that name is not already there, and the profile and its credentials are kept. A platform row with "attach": false is recorded not in use for that profile in .blowhorn.chrome-not-in-use.json beside the config file; a platform left out of the assignment is left as it was recorded. The credential is kept, and a later run on this computer skips a platform still recorded not in use. Marking a platform in use clears that skip for the Blowhorn profile on every Chrome directory in the record, so a later choice in the same document wins. Marking the profile in use again removes it from defaults.exclude only when this screen added that name; a name already in the list is left as written, spelling and notes included. Omitting "in_use" applies only the attached rows, as before.

Each assignment answers for itself in the result -- profile, whether it was created, the keys written per platform, the mapping, the accounts recorded, or the one-sentence refusal -- so a partial confirm is a successful confirm: what landed stays landed, and what refused says why, by name. The exit code is 0 when at least one assignment landed and 1 when none did; a store that cannot be reached is the named cause and exit 3. With --dry-run every check runs and nothing is written, created or mapped.

#### Request body

**Required.**

**Content type:** `application/json`

The JSON document `chrome confirm --payload-stdin` reads. One assignment per Chrome
profile the person decided about. `in_use: false` records that Chrome profile as not
in use. A platform object with `attach: false` records that platform as not in use
on the Blowhorn profile. Neither choice deletes a profile or a credential. A GitHub
token and a Bluesky app password travel in this request and are never echoed.
Only `assignments` and, in each assignment, `directory` are required: the handler
defaults every other field when it is omitted, and it ignores fields it does not
name, at every level of the document. The one exception is an assignment's `email`
or `subject`, which the handler refuses by name: they named a profile's person
before `userId` did, and read as absent they would create a brand where the caller
meant a person.

**Schema:** `ChromeConfirmStdinRequest`

- `assignments`: `array of object` (required)
- `assignments[].create`: `boolean`
  Create the profile `profile` names (or the one proposed from the Chrome profile's name) in your Blowhorn account. A profile the organization does not have is never created without it.
- `assignments[].directory`: `string` (required)
  The Chrome profile directory, as `chrome profiles` prints it.
- `assignments[].in_use`: `boolean`
  False records this Chrome profile as not in use. Omitted means in use, so an older document that only lists chosen rows still applies those rows.
- `assignments[].platforms`: `object`
  Platform id to the choice for that platform. A platform left out is not changed. Omitted means no platform is changed.
- `assignments[].profile`: `string`
  An existing Blowhorn profile by name, or the name of the profile to create when `create` is set.
- `assignments[].profileId`: `string (uuid)`
  An existing Blowhorn profile, by its id as `profile list` prints it. Never with `create`.
- `assignments[].userId`: `string (uuid)`
  Create only. The member of the organization the new profile represents, as `org members` lists them. Omitted creates a brand.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

One result per assignment `chrome confirm` was given on stdin, in the document's order:
the Blowhorn profile each Chrome profile now posts as, whether confirm created it, the
credential keys it wrote per platform (key names only, never a value), and how the Chrome
profile mapping stands. `ok` is true when at least one assignment landed; a refused
assignment carries its reason in its own row and does not stop the others. The assignments
document itself, typed secrets included, arrives on stdin and is never echoed back.

**Schema:** `ChromeConfirmResponse`

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `ok`: `boolean` (required)
  True when at least one assignment landed.
- `results`: `array of object` (required)
- `results[].accounts`: `array of SessionAccount` (required)
  The accounts this assignment recorded in your Blowhorn account - each attached platform's username, then the browser sign-ins it attached; empty for a dry run, a refusal, or a store that keeps no accounts.
- `results[].accounts[].account`: `one of ProfileAccount, null` (required)
- `results[].accounts[].outcome`: `enum` (required)
  none - not signed in and no account is mapped, so nothing was written.
  Allowed values: ["created","updated","reconnected","disconnected","unchanged","none"]
- `results[].accounts[].platform`: `enum` (required)
  Allowed values: ["linkedin","x","reddit","hn","github","bluesky"]
- `results[].accounts[].profile`: `string` (required)
- `results[].bluesky`: `BlueskyFromSession`
  What became of the Bluesky app password a `chrome confirm` assignment asked to make from
  bsky.app's sign-in in its Chrome profile (`app_password_from_session`). Bluesky is attached
  to the profile only when `outcome` is `created`; otherwise it is left as it was. No password
  and no token is ever in it.
- `results[].bluesky.handle`: `string | null` (required)
  The Bluesky account the profile is for, without a leading @; null when none is known.
- `results[].bluesky.name`: `string`
  The app password's name on the account, once one was asked for.
- `results[].bluesky.outcome`: `BlueskyFromSessionOutcome` (required)
  What became of a Bluesky app password made from bsky.app's sign-in in a Chrome profile.
  `created`: an app password with direct message access was made, signed in with, checked
  against direct messages and stored. `refused`: nothing is kept (Bluesky refused, or the new
  password did not sign in, reach direct messages or store, and was deleted again).
  `created_not_read`: the answer to making it was lost; `reason` says what the check after it
  found. `not_eligible`: refused before anything was sent (no Chrome profile to read, bsky.app
  signed out, signed in with an app password or as another account, or its sign-in needs
  bsky.app opened once). `would_create`: a dry run that passed every check.
  Allowed values: ["created","refused","created_not_read","not_eligible","would_create"]
- `results[].bluesky.reason`: `string`
  Why nothing was kept, and what to do next, in Blowhorn's own words; never the server's.
- `results[].code`: `string`
  The registered error code for a refusal that has one, such as blowhorn-engine-1022 when Bluesky or GitHub was turned on with no app password or token given or stored. Absent when the assignment landed or its refusal has no registered code.
- `results[].created`: `boolean` (required)
  Confirm created the profile in your Blowhorn account in this run.
- `results[].directory`: `string` (required)
  The Chrome profile directory the assignment named.
- `results[].error`: `string | null` (required)
  Why this assignment was refused, or null when it landed.
- `results[].mapped`: `one of enum, null` (required)
  mapped - the mapping was written now; already - it already named this profile; would map - a dry run's answer; null when the assignment was refused before mapping, or when the Chrome profile was recorded not in use and no mapping was written.
- `results[].notes`: `array of string` (required)
  Follow-ups the write could not finish itself, such as capturing a Slack session interactively.
- `results[].ok`: `boolean` (required)
- `results[].pairing`: `one of object, null` (required)
  The pairing a mapping starts, or a mapping confirmed again re-starts, as 'chrome map' reports it, when the extension is already on in that Chrome profile; null when nothing was mapped (including a dry run) or the extension is not on there yet, which the desktop's setup pairs once it is (or 'chrome map'). When the page could not open, a note says how to pair.
- `results[].profile`: `string | null` (required)
  The Blowhorn profile the Chrome profile posts as; null when the assignment was refused before a profile was settled.
- `results[].written`: `object` (required)
  Credential key names written, per platform - names only, never a value.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeConfirmResponse`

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

**Variant:** ChromeConfirmResponse

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `ok`: `boolean` (required)
  True when at least one assignment landed.
- `results`: `array of object` (required)
- `results[].accounts`: `array of SessionAccount` (required)
  The accounts this assignment recorded in your Blowhorn account - each attached platform's username, then the browser sign-ins it attached; empty for a dry run, a refusal, or a store that keeps no accounts.
- `results[].accounts[].account`: `one of ProfileAccount, null` (required)
- `results[].accounts[].outcome`: `enum` (required)
  none - not signed in and no account is mapped, so nothing was written.
  Allowed values: ["created","updated","reconnected","disconnected","unchanged","none"]
- `results[].accounts[].platform`: `enum` (required)
  Allowed values: ["linkedin","x","reddit","hn","github","bluesky"]
- `results[].accounts[].profile`: `string` (required)
- `results[].bluesky`: `BlueskyFromSession`
  What became of the Bluesky app password a `chrome confirm` assignment asked to make from
  bsky.app's sign-in in its Chrome profile (`app_password_from_session`). Bluesky is attached
  to the profile only when `outcome` is `created`; otherwise it is left as it was. No password
  and no token is ever in it.
- `results[].bluesky.handle`: `string | null` (required)
  The Bluesky account the profile is for, without a leading @; null when none is known.
- `results[].bluesky.name`: `string`
  The app password's name on the account, once one was asked for.
- `results[].bluesky.outcome`: `BlueskyFromSessionOutcome` (required)
  What became of a Bluesky app password made from bsky.app's sign-in in a Chrome profile.
  `created`: an app password with direct message access was made, signed in with, checked
  against direct messages and stored. `refused`: nothing is kept (Bluesky refused, or the new
  password did not sign in, reach direct messages or store, and was deleted again).
  `created_not_read`: the answer to making it was lost; `reason` says what the check after it
  found. `not_eligible`: refused before anything was sent (no Chrome profile to read, bsky.app
  signed out, signed in with an app password or as another account, or its sign-in needs
  bsky.app opened once). `would_create`: a dry run that passed every check.
  Allowed values: ["created","refused","created_not_read","not_eligible","would_create"]
- `results[].bluesky.reason`: `string`
  Why nothing was kept, and what to do next, in Blowhorn's own words; never the server's.
- `results[].code`: `string`
  The registered error code for a refusal that has one, such as blowhorn-engine-1022 when Bluesky or GitHub was turned on with no app password or token given or stored. Absent when the assignment landed or its refusal has no registered code.
- `results[].created`: `boolean` (required)
  Confirm created the profile in your Blowhorn account in this run.
- `results[].directory`: `string` (required)
  The Chrome profile directory the assignment named.
- `results[].error`: `string | null` (required)
  Why this assignment was refused, or null when it landed.
- `results[].mapped`: `one of enum, null` (required)
  mapped - the mapping was written now; already - it already named this profile; would map - a dry run's answer; null when the assignment was refused before mapping, or when the Chrome profile was recorded not in use and no mapping was written.
- `results[].notes`: `array of string` (required)
  Follow-ups the write could not finish itself, such as capturing a Slack session interactively.
- `results[].ok`: `boolean` (required)
- `results[].pairing`: `one of object, null` (required)
  The pairing a mapping starts, or a mapping confirmed again re-starts, as 'chrome map' reports it, when the extension is already on in that Chrome profile; null when nothing was mapped (including a dry run) or the extension is not on there yet, which the desktop's setup pairs once it is (or 'chrome map'). When the page could not open, a note says how to pair.
- `results[].profile`: `string | null` (required)
  The Blowhorn profile the Chrome profile posts as; null when the assignment was refused before a profile was settled.
- `results[].written`: `object` (required)
  Credential key names written, per platform - names only, never a value.

### POST /cli/chrome/create-profile

Give Blowhorn a Google Chrome profile of its own, for a Chrome that has only its main profile. Asks Chrome to open a new window in a Blowhorn profile directory. With no --profile-directory it opens the first unused one in Local State: 'Blowhorn', else 'Blowhorn 2', 'Blowhorn 3', and so on, so adding another identity never touches a profile of yours. Chrome creates that profile the first time and opens it again every time after, so running this twice makes no second one. Chrome gives the new profile a default name such as 'Person 1', which Blowhorn shows as Blowhorn's profile. After the window opens, Local State is read back until a short bounded wait runs out, so the answer says whether Chrome listed the profile (`confirmed`): a missing directory after the wait is a named failure, not a silent spinner. With --sign-in, the window opens on that platform's sign-in page instead of a new tab, so the setup wizard can guide the single sign-in in that window, one platform at a time, without a mapping. Sign in there to LinkedIn, X and the other sites Blowhorn should use, then 'blowhorn chrome discover' finds the profile and its accounts. Reads Local State only, before the open and after it to confirm; writes nothing, maps nothing, and drives nothing in the window. If no Chrome is running, Chrome starts to open the window and is left running. Your own profiles, windows and tabs are left as they are.

Give Blowhorn a Google Chrome profile of its own, for a Chrome that has only its main profile. Asks Chrome to open a new window in a Blowhorn profile directory. With no --profile-directory it opens the first unused one in Local State: 'Blowhorn', else 'Blowhorn 2', 'Blowhorn 3', and so on, so adding another identity never touches a profile of yours. Chrome creates that profile the first time and opens it again every time after, so running this twice makes no second one. Chrome gives the new profile a default name such as 'Person 1', which Blowhorn shows as Blowhorn's profile. After the window opens, Local State is read back until a short bounded wait runs out, so the answer says whether Chrome listed the profile (`confirmed`): a missing directory after the wait is a named failure, not a silent spinner. With --sign-in, the window opens on that platform's sign-in page instead of a new tab, so the setup wizard can guide the single sign-in in that window, one platform at a time, without a mapping. Sign in there to LinkedIn, X and the other sites Blowhorn should use, then 'blowhorn chrome discover' finds the profile and its accounts. Reads Local State only, before the open and after it to confirm; writes nothing, maps nothing, and drives nothing in the window. If no Chrome is running, Chrome starts to open the window and is left running. Your own profiles, windows and tabs are left as they are.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome create-profile`, one property per parameter.

**Schema:** `ChromeCreateProfileRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome create-profile' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `profile_directory`: `string`
  The Chrome profile directory to open: Blowhorn's own, 'Blowhorn' or 'Blowhorn N' for N of 2 or more, or, with --sign-in, one of your own that Chrome's Local State lists, such as 'Default' or 'Profile 5'. Anything else is refused and nothing opens. With no directory the command picks the first unused Blowhorn directory in Local State.
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome create-profile' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `sign_in_platform`: `string`
  Open on this platform's sign-in page instead of a new tab, so the person signs in there first; the profile is not mapped yet, so no mapping is chosen. For youtube the window opens first on the Blowhorn extension's page that turns YouTube on (choose Allow YouTube); a new Chrome profile has no extension yet, so Chrome shows that page as blocked until you add the extension there. One of linkedin, x, reddit, hn, slack, bluesky, github, youtube
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome create-profile prints with --json: the Chrome profile directory Blowhorn asked Google Chrome to open a window in, whether Local State already listed it, whether Local State listed it after the open, and whether Chrome was asked to open it. Chrome creates a new profile for a directory it does not know and opens the existing one otherwise, so a repeat never makes a second profile; that was probed live on 2026-10-28 (Google Chrome 156 on macOS). After the open, Local State is read back until a bounded wait runs out, so `confirmed` says whether Chrome listed the profile on this run; a missing directory after the wait is a named failure in `detail`. A refusal (Google Chrome not installed) prints a Problem instead.

**Schema:** `ChromeCreateProfileResponse`

- `already_listed`: `boolean | null` (required)
  Local State listed the directory before this call; null when Local State could not be read.
- `confirmed`: `boolean` (required)
  Local State listed the directory after the open (or already did); false when it never listed within the bounded wait.
- `detail`: `string | null` (required)
  Why the window did not open ('chrome could not open blowhorn's chrome profile: <reason>'), the dry-run note, or the named failure when the window opened but the profile was not confirmed; null when it opened and was confirmed.
- `directory`: `string` (required)
  The Chrome profile directory Blowhorn works in, as chrome profiles prints it once Chrome has created it.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the window (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open the window in this profile.
- `platform`: `string | null` (required)
  The --sign-in platform whose sign-in page the window opened on; null when it opened on a new tab.
- `url`: `string` (required)
  The page the window opened on.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeCreateProfileResponse`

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

**Variant:** ChromeCreateProfileResponse

- `already_listed`: `boolean | null` (required)
  Local State listed the directory before this call; null when Local State could not be read.
- `confirmed`: `boolean` (required)
  Local State listed the directory after the open (or already did); false when it never listed within the bounded wait.
- `detail`: `string | null` (required)
  Why the window did not open ('chrome could not open blowhorn's chrome profile: <reason>'), the dry-run note, or the named failure when the window opened but the profile was not confirmed; null when it opened and was confirmed.
- `directory`: `string` (required)
  The Chrome profile directory Blowhorn works in, as chrome profiles prints it once Chrome has created it.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the window (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open the window in this profile.
- `platform`: `string | null` (required)
  The --sign-in platform whose sign-in page the window opened on; null when it opened on a new tab.
- `url`: `string` (required)
  The page the window opened on.

### POST /cli/chrome/discover

Report, for every Chrome profile, the platform accounts discovery can see there -- the read behind onboarding's confirm screen. For each profile: its directory, display name and signed-in Google account (from 'Local State', as 'chrome profiles' reads them), the Blowhorn profile it is mapped to, the platform rows discovery found, a proposed Blowhorn profile slug, whether that slug is free, and how the Google email resolves against the organization's Blowhorn users.

Report, for every Chrome profile, the platform accounts discovery can see there -- the read behind onboarding's confirm screen. For each profile: its directory, display name and signed-in Google account (from 'Local State', as 'chrome profiles' reads them), the Blowhorn profile it is mapped to, the platform rows discovery found, a proposed Blowhorn profile slug, whether that slug is free, and how the Google email resolves against the organization's Blowhorn users.

A platform row is a saved-login username, whether the account is signed in and, when the session itself says, who is signed in. The usernames come from the profile's 'Login Data' and 'Login Data For Account', for an allowlist of hosts only (linkedin.com, x.com and twitter.com, reddit.com, news.ycombinator.com, github.com, bsky.app and bsky.social, slack.com): only the realm and the username are ever selected -- the password column is a blob Chrome encrypts, and it is never selected, decrypted or copied. A platform is signed in only while its login cookie in 'Cookies' or 'Network/Cookies' has not expired: LinkedIn's 'li_at', X's 'auth_token', Reddit's 'reddit_session', Hacker News's 'user', GitHub's 'user_session' and Slack's 'd'. Only each one's presence and expiry are read, never its value; one with no expiry lasts as long as Chrome keeps it. The one cookie value read is GitHub's 'dotcom_user', the login name itself, which names the signed-in account when Chrome holds it unencrypted and 'user_session' has not expired. Bluesky's sign-in comes from the one entry bsky.app keeps in 'Local Storage'. History is never opened -- a visit is not an identity. No browser opens. A `Login Data` or cookie file that is there but cannot be read (Google Chrome holds an open profile's locked) reads as 'saved login not read' or 'sign-in not read' (`saved_login_unread` or `session_unread` under `--json`), never as none saved or signed out. Nothing is written to Chrome. For each Chrome profile mapped here and in use, whose identity holds, a LinkedIn, X or Reddit sign-in it is picked for is recorded as that profile's account in your Blowhorn account, and a sign-in that ended marks the account disconnected; nothing is deleted, and --local and --dry-run record nothing. A not-in-use row for a directory Chrome no longer has is dropped from the record beside the config file.

The resolution answers the create rule without creating: 'one' (the email names exactly one Blowhorn user in the organization; that user's Cloud social links ride along, shown on the confirm screen but never treated as permission to post), 'several' (the member candidates, for a picker), 'none' (no member holds the email), or 'no-email' (nobody is signed in to that Chrome profile). --json emits the whole survey with a stable shape, for the desktop app. A store that cannot be reached is the named cause and exit 3; an unreadable profile list is one sentence and exit 1.

--local reads Chrome's files only and never opens the store, so it works before sign-in: every row's mapping is null, its resolution is 'unresolved' (or 'no-email') and its slug state 'unchecked'. The desktop app runs it when it first opens, then merges the full survey once you are signed in. Chrome's Guest and System profiles are never listed.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome discover`, one property per parameter.

**Schema:** `ChromeDiscoverRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `local`: `boolean`
  Read Chrome's files only, without the store: works before sign-in, resolves nobody
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome discover' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome discover' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The `chrome profiles` rows, plus what setup's confirm step needs for each: the platform
accounts discovery found in that Chrome profile (a saved-login username, or the name the
session itself gives; a signed-in flag from an unexpired login cookie, never its value),
how the profile's Google email resolves under the profile create rule, and the profile
name a create would propose. Nothing is written to Chrome. For each Chrome profile mapped
here, in use, whose identity holds, the LinkedIn, X and Reddit sign-ins it is picked for
are recorded as the profile's accounts in your Blowhorn account (`accounts`); `--local` and
`--dry-run` record nothing (the desktop shows a `--dry-run` survey first, then records in a
second one). `mappings` lists every Chrome profile mapping on this host, one
whose directory Chrome no longer has included, since the run's choice of Chrome profile
counts it too. A not-in-use
row whose directory Chrome no longer has is dropped. Account names are real people's; never
commit a real output.

**Schema:** `ChromeDiscoverResponse`

- `account_errors`: `array of string`
  One sentence per account the store refused to record, naming the profile and platform.
- `accounts`: `array of SessionAccount`
  What this survey recorded in your Blowhorn account, one entry per profile and browser platform it checked.
- `accounts[].account`: `one of ProfileAccount, null` (required)
- `accounts[].outcome`: `enum` (required)
  none - not signed in and no account is mapped, so nothing was written.
  Allowed values: ["created","updated","reconnected","disconnected","unchanged","none"]
- `accounts[].platform`: `enum` (required)
  Allowed values: ["linkedin","x","reddit","hn","github","bluesky"]
- `accounts[].profile`: `string` (required)
- `data_dir`: `string` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `last_used`: `string | null` (required)
  Directory of the profile Chrome last used.
- `local`: `boolean`
  True for `--local`, which reads Chrome's files only, never the store, so nobody is resolved or mapped.
- `local_state`: `object` (required)
- `local_state.detail`: `string | null` (required)
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
- `mappings`: `array of object` (required)
  Every Chrome profile mapping on this host, sorted by profile then directory, including one
  whose directory Chrome no longer has (identity `missing`), which `profiles` cannot list. Empty
  under `--local`, which reads no mapping.
- `mappings[].account`: `string | null` (required)
- `mappings[].detail`: `string | null` (required)
  Why a launch through this mapping would be refused; null when it would not.
- `mappings[].directory`: `string` (required)
- `mappings[].display_name`: `string | null` (required)
- `mappings[].identity`: `string | null` (required)
  Allowed values: ["ok","drift","missing","unknown",null]
- `mappings[].platforms`: `array of string` (required)
  The platforms this Chrome profile is chosen for; empty is the default for every other platform.
- `mappings[].profile`: `string` (required)
  The Blowhorn profile the mapping belongs to.
- `members`: `array of object`
  The organization's members as `org members` lists them (sorted by name, then email), from
  the members read this survey resolves emails against, so a caller needs no second read.
  Absent under `--local`.
- `members[].email`: `string` (required)
- `members[].id`: `string` (required)
- `members[].name`: `string` (required)
- `ok`: `any` (required)
- `profile_count`: `integer` (required)
- `profile_names`: `array of string`
  The organization's live Blowhorn profile names, sorted, from the profiles this survey read
  (the names `profile list` gives), so a caller needs no second read. Absent under `--local`,
  which reads no store.
- `profiles`: `array of object` (required)
- `profiles[].account`: `string` (required)
  Signed-in Google account email, empty when nobody is signed in.
- `profiles[].avatar_url`: `string (uri)`
  The Google account photo Chrome shows as this profile's avatar, the https address on
  googleusercontent.com Chrome downloaded it from (read from `Local State`, like the names).
  Absent when Chrome shows one of its own pictures or has no photo for the profile.
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].gaia_name`: `string` (required)
- `profiles[].identity`: `string | null` (required)
  Whether the recorded identity of the mapping still holds (for example ok or drift); null when unmapped.
- `profiles[].in_use`: `boolean`
  False when this Chrome profile was recorded not in use. True only when a record says it is in use. Absent when no choice was recorded.
- `profiles[].last_used`: `boolean` (required)
- `profiles[].mapped_platforms`: `array of string` (required)
  The platforms the mapping is chosen for; empty is the default for every other platform, and empty when unmapped.
- `profiles[].mapped_to`: `string | null` (required)
  The Blowhorn profile mapped to this Chrome profile on this host.
- `profiles[].platforms`: `object` (required)
  One entry per platform discovery looks for; a username is a saved login's username or, for GitHub, the live account cookie's value when signed in.
- `profiles[].platforms.bluesky`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.github`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.hn`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.linkedin`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.reddit`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.slack`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.x`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].proposed_slug`: `string | null` (required)
  The profile name a create would propose, from the Chrome profile's display name; null when nothing usable can be proposed.
- `profiles[].resolution`: `one of object, object, object, object, object` (required)
  The create rule's answer for the profile's Google email, without creating anything.
- `profiles[].slug_state`: `enum` (required)
  Whether the proposed name is free, already the resolved user's own profile, taken by another profile, or not a usable name; unchecked under `--local`.
  Allowed values: ["free","own","taken","invalid","unchecked"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeDiscoverResponse`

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

**Variant:** ChromeDiscoverResponse

- `account_errors`: `array of string`
  One sentence per account the store refused to record, naming the profile and platform.
- `accounts`: `array of SessionAccount`
  What this survey recorded in your Blowhorn account, one entry per profile and browser platform it checked.
- `accounts[].account`: `one of ProfileAccount, null` (required)
- `accounts[].outcome`: `enum` (required)
  none - not signed in and no account is mapped, so nothing was written.
  Allowed values: ["created","updated","reconnected","disconnected","unchanged","none"]
- `accounts[].platform`: `enum` (required)
  Allowed values: ["linkedin","x","reddit","hn","github","bluesky"]
- `accounts[].profile`: `string` (required)
- `data_dir`: `string` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `last_used`: `string | null` (required)
  Directory of the profile Chrome last used.
- `local`: `boolean`
  True for `--local`, which reads Chrome's files only, never the store, so nobody is resolved or mapped.
- `local_state`: `object` (required)
- `local_state.detail`: `string | null` (required)
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
- `mappings`: `array of object` (required)
  Every Chrome profile mapping on this host, sorted by profile then directory, including one
  whose directory Chrome no longer has (identity `missing`), which `profiles` cannot list. Empty
  under `--local`, which reads no mapping.
- `mappings[].account`: `string | null` (required)
- `mappings[].detail`: `string | null` (required)
  Why a launch through this mapping would be refused; null when it would not.
- `mappings[].directory`: `string` (required)
- `mappings[].display_name`: `string | null` (required)
- `mappings[].identity`: `string | null` (required)
  Allowed values: ["ok","drift","missing","unknown",null]
- `mappings[].platforms`: `array of string` (required)
  The platforms this Chrome profile is chosen for; empty is the default for every other platform.
- `mappings[].profile`: `string` (required)
  The Blowhorn profile the mapping belongs to.
- `members`: `array of object`
  The organization's members as `org members` lists them (sorted by name, then email), from
  the members read this survey resolves emails against, so a caller needs no second read.
  Absent under `--local`.
- `members[].email`: `string` (required)
- `members[].id`: `string` (required)
- `members[].name`: `string` (required)
- `ok`: `any` (required)
- `profile_count`: `integer` (required)
- `profile_names`: `array of string`
  The organization's live Blowhorn profile names, sorted, from the profiles this survey read
  (the names `profile list` gives), so a caller needs no second read. Absent under `--local`,
  which reads no store.
- `profiles`: `array of object` (required)
- `profiles[].account`: `string` (required)
  Signed-in Google account email, empty when nobody is signed in.
- `profiles[].avatar_url`: `string (uri)`
  The Google account photo Chrome shows as this profile's avatar, the https address on
  googleusercontent.com Chrome downloaded it from (read from `Local State`, like the names).
  Absent when Chrome shows one of its own pictures or has no photo for the profile.
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].gaia_name`: `string` (required)
- `profiles[].identity`: `string | null` (required)
  Whether the recorded identity of the mapping still holds (for example ok or drift); null when unmapped.
- `profiles[].in_use`: `boolean`
  False when this Chrome profile was recorded not in use. True only when a record says it is in use. Absent when no choice was recorded.
- `profiles[].last_used`: `boolean` (required)
- `profiles[].mapped_platforms`: `array of string` (required)
  The platforms the mapping is chosen for; empty is the default for every other platform, and empty when unmapped.
- `profiles[].mapped_to`: `string | null` (required)
  The Blowhorn profile mapped to this Chrome profile on this host.
- `profiles[].platforms`: `object` (required)
  One entry per platform discovery looks for; a username is a saved login's username or, for GitHub, the live account cookie's value when signed in.
- `profiles[].platforms.bluesky`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.github`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.hn`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.linkedin`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.reddit`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.slack`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].platforms.x`: `ChromeDiscoveredPlatform` (required)
  What discovery found for one platform in one Chrome profile: whether it is signed in
  there - read from an unexpired login cookie's presence, never its value, or for Bluesky
  from bsky.app's one Local Storage entry, of which no token is ever returned - who is
  signed in when the session itself says, and the account name to offer for it, which is a
  saved login otherwise. No password is ever read, and no cookie value but GitHub's public
  login name. The session's expiry timestamp is metadata, never a value, and reads as null
  when discovery could not read one.
- `profiles[].proposed_slug`: `string | null` (required)
  The profile name a create would propose, from the Chrome profile's display name; null when nothing usable can be proposed.
- `profiles[].resolution`: `one of object, object, object, object, object` (required)
  The create rule's answer for the profile's Google email, without creating anything.
- `profiles[].slug_state`: `enum` (required)
  Whether the proposed name is free, already the resolved user's own profile, taken by another profile, or not a usable name; unchecked under `--local`.
  Allowed values: ["free","own","taken","invalid","unchecked"]

### POST /cli/chrome/extension-enable

Open the Blowhorn extension's Chrome Web Store page in each Chrome profile you name, so you can turn the extension on there with one click. When 'extension-install --all-profiles --external' has written Chrome's external-extensions file, Chrome adds the extension to each profile turned off, and the store page shows Enable now; a profile Chrome has not reopened since then shows Add to Chrome. Name a profile with --chrome-profile, the directory 'blowhorn chrome profiles' prints; repeat it for more than one. Reads Local State to check each directory; writes nothing. If no Chrome is running, Chrome starts to open the page and is left running; Blowhorn drives nothing in it. 'blowhorn chrome extension-status' then says whether each profile has it on (profile_states in --json).

Open the Blowhorn extension's Chrome Web Store page in each Chrome profile you name, so you can turn the extension on there with one click. When 'extension-install --all-profiles --external' has written Chrome's external-extensions file, Chrome adds the extension to each profile turned off, and the store page shows Enable now; a profile Chrome has not reopened since then shows Add to Chrome. Name a profile with --chrome-profile, the directory 'blowhorn chrome profiles' prints; repeat it for more than one. Reads Local State to check each directory; writes nothing. If no Chrome is running, Chrome starts to open the page and is left running; Blowhorn drives nothing in it. 'blowhorn chrome extension-status' then says whether each profile has it on (profile_states in --json).

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome extension-enable`, one property per parameter.

**Schema:** `ChromeExtensionEnableRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `chrome_profiles`: `array of string`
  A Chrome profile directory, exactly as 'blowhorn chrome profiles' prints it ('Profile 12'): open the store page there. Repeatable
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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome extension-enable' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome extension-enable' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome extension-enable prints with --json: the store page it asked Chrome to open and, for each Chrome profile named, whether Chrome was asked. Whether you then turned the extension on is read by chrome extension-status (profile_states), never by this command.

**Schema:** `ChromeExtensionEnableResponse`

- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the store page in at least one profile (always true on a dry run); false with exit 1 when it was asked in none.
- `profiles`: `array of object` (required)
- `profiles[].detail`: `string | null` (required)
  Why the page did not open in this profile ('chrome could not open the Chrome Web Store page: <reason>'); null when it did.
- `profiles[].directory`: `string` (required)
  The Chrome profile directory, as chrome profiles prints it.
- `profiles[].display_name`: `string` (required)
- `profiles[].opened`: `boolean` (required)
  Chrome was asked to open the store page in this profile.
- `url`: `string` (required)
  The extension's Chrome Web Store page.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeExtensionEnableResponse`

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

**Variant:** ChromeExtensionEnableResponse

- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the store page in at least one profile (always true on a dry run); false with exit 1 when it was asked in none.
- `profiles`: `array of object` (required)
- `profiles[].detail`: `string | null` (required)
  Why the page did not open in this profile ('chrome could not open the Chrome Web Store page: <reason>'); null when it did.
- `profiles[].directory`: `string` (required)
  The Chrome profile directory, as chrome profiles prints it.
- `profiles[].display_name`: `string` (required)
- `profiles[].opened`: `boolean` (required)
  Chrome was asked to open the store page in this profile.
- `url`: `string` (required)
  The extension's Chrome Web Store page.

### POST /cli/chrome/extension-install

Write the native-messaging host manifest Chrome launches for the Blowhorn Chrome extension, and print where the unpacked extension lives so you can load it. The manifest is com.blowhorn.chrome_extension.json under Chrome's NativeMessagingHosts directory (~/Library/Application Support/Google/Chrome/NativeMessagingHosts on macOS, ~/.config/google-chrome/NativeMessagingHosts on Linux), named com.blowhorn.chrome_extension, type stdio, path an executable launcher chrome_extension-host in Blowhorn's directory (~/Library/Application Support/Blowhorn on macOS, ~/.local/share/blowhorn on Linux) that execs the Rust native host, blowhorn-host, and allowed_origins naming the extension id from the key in extension/manifest.json, the Chrome Web Store id and the older unpacked id. If you already installed the host, run this command again and reload the extension once. A missing key or an unreadable extension manifest is one sentence and nothing is written; --dry-run prints both paths and the manifest and writes nothing. This command does not launch Chrome and does not load the extension.

Write the native-messaging host manifest Chrome launches for the Blowhorn Chrome extension, and print where the unpacked extension lives so you can load it. The manifest is com.blowhorn.chrome_extension.json under Chrome's NativeMessagingHosts directory (~/Library/Application Support/Google/Chrome/NativeMessagingHosts on macOS, ~/.config/google-chrome/NativeMessagingHosts on Linux), named com.blowhorn.chrome_extension, type stdio, path an executable launcher chrome_extension-host in Blowhorn's directory (~/Library/Application Support/Blowhorn on macOS, ~/.local/share/blowhorn on Linux) that execs the Rust native host, blowhorn-host, and allowed_origins naming the extension id from the key in extension/manifest.json, the Chrome Web Store id and the older unpacked id. If you already installed the host, run this command again and reload the extension once. A missing key or an unreadable extension manifest is one sentence and nothing is written; --dry-run prints both paths and the manifest and writes nothing. This command does not launch Chrome and does not load the extension.

--profile <name> names the Blowhorn profile whose mapped Chrome profile should get the extension (resolved through 'blowhorn chrome map' on this machine); --chrome-profile '<directory>' names the Chrome profile directory itself, as 'blowhorn chrome profiles' prints it, and can be given more than once. Either one writes the native host as above, checks the directory is in Chrome's Local State, and prints the steps to load the extension in that profile alone: Chrome has no file this command can write that installs an extension in one profile only, since the policy and the external-extensions file both reach every profile. A profile with no mapping, a directory Chrome does not have, and either flag with --all-profiles are one sentence and nothing is written; a store that cannot be reached is the named cause and exit 3. A --profile inherited from BLOWHORN_PROFILE or defaults.profile does not count.

--all-profiles also asks Chrome to install that extension in every Chrome profile on this machine. It is every Chrome profile, not --profile all. The default route writes ExtensionInstallForcelist: silent, every profile, Chrome shows Managed by your organization, and macOS may ask for an administrator password once. On macOS that policy is your own user's, never the computer's, so other macOS users' Chrome is left alone. On Linux the policy file (/etc/opt/chrome/policies/managed/blowhorn.json) and the external file (/usr/share/google-chrome/extensions/<id>.json) need root, Blowhorn never asks for it, and a write this user cannot make is refused with the file, its exact content and the sudo command that writes that one file. Never run this command under sudo: the host and launcher would land under root's home, which your Chrome never reads, so a run under sudo is refused by name. --external writes Chrome's external-extensions file instead, so Chrome offers the install in each profile, one click there, and does not show that banner. --external without --all-profiles is refused and writes nothing. Switching route removes the other route's file for this extension id. Both routes name the extension id from that same key and the Chrome Web Store update url; Chrome can fetch the extension only once that id is published. A policy file that exists and cannot be read is one sentence and nothing is written. Per-profile lines say what Chrome was asked to do, never that a profile's copy was confirmed. Those lines cover the configured Chrome data directory. The policy route applies the extension to every Chrome profile on this machine. --json appends one trailing object (manifest, launcher, extension_dir, removed), for a script or the desktop app. With --all-profiles that object also carries route, extension_id, profiles, profiles_error and profiles_scope; with --profile or --chrome-profile it carries targets. --ensure, with exactly one --profile or --chrome-profile, ensures the extension for that profile the way a run does on demand: it repairs the native host when missing or stale, registers the extension for that profile's data directory when nothing is there yet, and re-probes hello once. A profile already carrying a Chrome Web Store install is left alone, and a store install too old for this Blowhorn is reported with Chrome's own update step, never forced. --ensure refuses --all-profiles and --external, writes nothing with --dry-run, and never starts, restarts, or kills Chrome.

The launcher execs the Rust native host, blowhorn-host: engine/rust/target/release/blowhorn-host under the engine's code root (shipped inside Blowhorn.app; in a checkout, built with 'cargo build --release -p blowhorn-host' in engine/rust), or the binary --rust-host names. A binary that is missing or not executable is one sentence saying how to get it back, nothing is written, and the installed launcher stays as it is. A --rust-host choice is kept in the launcher itself: a later install or --ensure, the desktop app's automatic one included, keeps that binary while it is executable, and points the launcher back at the engine's own, saying so, once it is not. A launcher an older Blowhorn left running the Python native host, which is gone, is pointed at the Rust host the same way. --native-host python is refused. --json carries native_host, rust (or python for a launcher not yet moved), and native_host_fallback, the sentence when the launcher's host was replaced.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome extension-install`, one property per parameter.

**Schema:** `ChromeExtensionInstallRequest`

- `all_profiles`: `boolean`
  Also ask Chrome to install the Chrome extension in every Chrome profile on this machine. The default is the policy route (silent, every profile, Managed by your organization). This is every Chrome profile, not --profile all.
  Default: false
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `chrome_profiles`: `array of string`
  A Chrome profile directory, exactly as 'blowhorn chrome profiles' prints it ('Profile 12'): write the host and print the steps to load the extension in that profile alone. Repeatable. Refused with --all-profiles
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `ensure`: `boolean`
  Ensure the extension for one named Chrome profile, the way a run does when it finds the extension missing, stale, or outdated: repair the native host, register the extension for that profile's data directory when nothing is there yet, and re-probe hello once. Needs exactly one --profile or --chrome-profile, and refuses --all-profiles and --external. A profile already carrying a Chrome Web Store install is left alone: Chrome's updater owns it, and this never forces a store update. Writes nothing with --dry-run. Never starts, restarts, or kills Chrome.
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `external`: `boolean`
  With --all-profiles, write Chrome's external-extensions file instead of the policy, so Chrome offers the install in each profile and does not show Managed by your organization. Refused without --all-profiles; nothing is written.
  Default: false
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `native_host`: `string`
  Which native host the launcher runs. rust, the default and the only host, is the Rust host the app ships (in a checkout, built with 'cargo build --release -p blowhorn-host' in engine/rust). python, the host it replaced, is refused and nothing is written.
  Allowed values: ["python","rust"]
- `pace`: `string`
  Accepted by 'blowhorn chrome extension-install' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome extension-install' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `rust_host`: `string`
  The Rust host binary the launcher runs instead of the engine's own engine/rust/target/release/blowhorn-host. A binary that is missing or not executable is refused
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome extension-install prints with --json. With --json, stdout is exactly this one JSON document; the human instruction lines are written to stderr instead, where they still reach a terminal and the desktop console's log. The object carries profile detail only for --profile or --all-profiles runs, and an ensure report only for --ensure runs.

**Schema:** `ChromeExtensionInstallResponse`

- `dry_run`: `boolean` (required)
- `ensure`: `object`
  Present for an --ensure run. The on-demand ensure report - what was repaired, what is registered, whether hello re-probed connected, and the one remaining person step when it did not. Never claims a store update - a store install too old for this Blowhorn is reported with Chrome's own update step in person_step.
- `ensure.bridge_held`: `boolean` (required)
  Another run may hold the bridge; no ensure ran.
- `ensure.connected`: `boolean` (required)
  Hello re-probed connected after the ensure.
- `ensure.connection_detail`: `string | null` (required)
- `ensure.data_dir`: `string` (required)
- `ensure.dry_run`: `boolean` (required)
- `ensure.external_path`: `string` (required)
- `ensure.external_present`: `boolean` (required)
- `ensure.external_present_before`: `boolean` (required)
  The external-extensions file was already there before the ensure.
- `ensure.external_refusal`: `string | null` (required)
  Why the external-extensions file could not be written, when it could not.
- `ensure.external_written`: `boolean` (required)
- `ensure.failure_sentence`: `string` (required)
  Empty when connected; otherwise what was repaired plus the person step.
- `ensure.host_refusal`: `string | null` (required)
  Why the native host could not be written, when it could not.
- `ensure.launcher_present_before`: `boolean` (required)
- `ensure.launcher_repaired`: `boolean` (required)
- `ensure.manifest_repaired`: `boolean` (required)
- `ensure.manifest_state`: `string` (required)
  The native host manifest state before repair - current, stale, missing, or unreadable.
- `ensure.native_host`: `string` (required)
  Which native host the launcher runs after the ensure. rust, or python while a launcher an older Blowhorn left execing the retired Python host was not rewritten (a run held the bridge, or the write failed).
  Allowed values: ["python","rust"]
- `ensure.native_host_fallback`: `string | null` (required)
  Set when the launcher's host could no longer run (the retired Python host, or a Rust host that is missing or not executable) and the ensure pointed it (or, in a dry run, would point it) at the Rust host, or, when the launcher was not written, will on the next install or --ensure.
- `ensure.ok`: `boolean` (required)
  Connected, or a dry run (which reports only).
- `ensure.person_step`: `string` (required)
  The one remaining person step when the run did not connect.
- `ensure.policy_present`: `boolean` (required)
- `ensure.profile_directory`: `string` (required)
- `ensure.skew_detail`: `string | null` (required)
  The re-probe's skew sentence, when the socket answered but the version or verbs are short of this Blowhorn.
- `ensure.store_outdated`: `boolean` (required)
- `ensure.store_version`: `string | null` (required)
  The mapped profile's Chrome Web Store install version, when it has one.
- `ensure.unpacked`: `string | null` (required)
  The mapped profile's loaded-unpacked install version, when it has one.
- `ensure.unpacked_manifest_present`: `boolean` (required)
- `ensure.unpacked_present`: `boolean` (required)
- `extension_dir`: `string` (required)
  Path of the unpacked extension to load.
- `extension_id`: `string`
- `launcher`: `string` (required)
  Path of the native host launcher.
- `manifest`: `string` (required)
  Path of the native messaging host manifest.
- `native_host`: `string` (required)
  Which native host the launcher runs (or, in a dry run, would run). rust, the only host since the Python one was removed; python only from an --ensure that did not rewrite a launcher an older Blowhorn left execing it.
  Allowed values: ["python","rust"]
- `native_host_fallback`: `string | null` (required)
  The sentence saying which host the install replaced in the launcher (or, in a dry run, would replace) because it could no longer run, the retired Python host or a Rust host that is missing or not executable, and the Rust host the launcher runs instead; null otherwise.
- `ok`: `boolean` (required)
- `profiles`: `array of object`
  Per Chrome profile outcome of an all-profiles install.
- `profiles[].account`: `string` (required)
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].result`: `string` (required)
- `profiles_error`: `string | null`
- `profiles_scope`: `string`
- `route`: `string`
  Present for an all-profiles install.
  Allowed values: ["policy","external"]
- `targets`: `array of object`
  Present for a one-profile install (--profile or --chrome-profile).
- `targets[].account`: `string` (required)
- `targets[].directory`: `string` (required)
- `targets[].display_name`: `string` (required)
- `targets[].profile`: `string | null` (required)
- `targets[].result`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeExtensionInstallResponse`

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

**Variant:** ChromeExtensionInstallResponse

- `dry_run`: `boolean` (required)
- `ensure`: `object`
  Present for an --ensure run. The on-demand ensure report - what was repaired, what is registered, whether hello re-probed connected, and the one remaining person step when it did not. Never claims a store update - a store install too old for this Blowhorn is reported with Chrome's own update step in person_step.
- `ensure.bridge_held`: `boolean` (required)
  Another run may hold the bridge; no ensure ran.
- `ensure.connected`: `boolean` (required)
  Hello re-probed connected after the ensure.
- `ensure.connection_detail`: `string | null` (required)
- `ensure.data_dir`: `string` (required)
- `ensure.dry_run`: `boolean` (required)
- `ensure.external_path`: `string` (required)
- `ensure.external_present`: `boolean` (required)
- `ensure.external_present_before`: `boolean` (required)
  The external-extensions file was already there before the ensure.
- `ensure.external_refusal`: `string | null` (required)
  Why the external-extensions file could not be written, when it could not.
- `ensure.external_written`: `boolean` (required)
- `ensure.failure_sentence`: `string` (required)
  Empty when connected; otherwise what was repaired plus the person step.
- `ensure.host_refusal`: `string | null` (required)
  Why the native host could not be written, when it could not.
- `ensure.launcher_present_before`: `boolean` (required)
- `ensure.launcher_repaired`: `boolean` (required)
- `ensure.manifest_repaired`: `boolean` (required)
- `ensure.manifest_state`: `string` (required)
  The native host manifest state before repair - current, stale, missing, or unreadable.
- `ensure.native_host`: `string` (required)
  Which native host the launcher runs after the ensure. rust, or python while a launcher an older Blowhorn left execing the retired Python host was not rewritten (a run held the bridge, or the write failed).
  Allowed values: ["python","rust"]
- `ensure.native_host_fallback`: `string | null` (required)
  Set when the launcher's host could no longer run (the retired Python host, or a Rust host that is missing or not executable) and the ensure pointed it (or, in a dry run, would point it) at the Rust host, or, when the launcher was not written, will on the next install or --ensure.
- `ensure.ok`: `boolean` (required)
  Connected, or a dry run (which reports only).
- `ensure.person_step`: `string` (required)
  The one remaining person step when the run did not connect.
- `ensure.policy_present`: `boolean` (required)
- `ensure.profile_directory`: `string` (required)
- `ensure.skew_detail`: `string | null` (required)
  The re-probe's skew sentence, when the socket answered but the version or verbs are short of this Blowhorn.
- `ensure.store_outdated`: `boolean` (required)
- `ensure.store_version`: `string | null` (required)
  The mapped profile's Chrome Web Store install version, when it has one.
- `ensure.unpacked`: `string | null` (required)
  The mapped profile's loaded-unpacked install version, when it has one.
- `ensure.unpacked_manifest_present`: `boolean` (required)
- `ensure.unpacked_present`: `boolean` (required)
- `extension_dir`: `string` (required)
  Path of the unpacked extension to load.
- `extension_id`: `string`
- `launcher`: `string` (required)
  Path of the native host launcher.
- `manifest`: `string` (required)
  Path of the native messaging host manifest.
- `native_host`: `string` (required)
  Which native host the launcher runs (or, in a dry run, would run). rust, the only host since the Python one was removed; python only from an --ensure that did not rewrite a launcher an older Blowhorn left execing it.
  Allowed values: ["python","rust"]
- `native_host_fallback`: `string | null` (required)
  The sentence saying which host the install replaced in the launcher (or, in a dry run, would replace) because it could no longer run, the retired Python host or a Rust host that is missing or not executable, and the Rust host the launcher runs instead; null otherwise.
- `ok`: `boolean` (required)
- `profiles`: `array of object`
  Per Chrome profile outcome of an all-profiles install.
- `profiles[].account`: `string` (required)
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].result`: `string` (required)
- `profiles_error`: `string | null`
- `profiles_scope`: `string`
- `route`: `string`
  Present for an all-profiles install.
  Allowed values: ["policy","external"]
- `targets`: `array of object`
  Present for a one-profile install (--profile or --chrome-profile).
- `targets[].account`: `string` (required)
- `targets[].directory`: `string` (required)
- `targets[].display_name`: `string` (required)
- `targets[].profile`: `string | null` (required)
- `targets[].result`: `string` (required)

### POST /cli/chrome/extension-mode

Show or set how runs drive the Blowhorn Chrome extension. background is the default. Both modes open Blowhorn's tab inactive beside the tab you are on (or in its own window with --window own-window, or split beside it with --window split-view on Chrome 155 or later), in a Blowhorn group that is collapsed by default, and take a screenshot through the debugger without selecting the tab. Nothing brings the tab forward. classic keeps focus emulation on only while an action holds the debugger and sends input through the page. background turns focus emulation on from the first page and sends trusted input. With no MODE it reports the mode a run started now would use and where it comes from: your Blowhorn account setting, or the background default. A job whose driver mode is extension-classic or extension-background outranks the account setting for that job. Setting MODE writes extensionMode to your account's Blowhorn preferences in your Blowhorn account (sign in first with 'blowhorn auth login'); default clears it. --group collapsed or open writes chromeGroup the same way: how the Blowhorn tab group sits beside your tabs between steps. Collapsed is the default. --window side-tab, own-window or split-view writes chromeWindow the same way: where Blowhorn works. side-tab is an inactive tab beside your tabs, the default. own-window is one window of its own, mostly behind yours with an edge showing, opened without focus and closed when a run ends; on a Mac keep that edge showing, since a window fully covered, minimized, hidden or on another desktop reads like a background tab. split-view is a tab split beside yours on Chrome 155 or later, falling back to own-window on an older Chrome; the split tab stays visible, so the page reads a real outer size and a real screen position. Whichever you choose, a run's end closes Blowhorn's tab and its tab group, or waits until you leave the tab if you are looking at it. --json emits the report as one object, for a script or the desktop app.

Show or set how runs drive the Blowhorn Chrome extension. background is the default. Both modes open Blowhorn's tab inactive beside the tab you are on (or in its own window with --window own-window, or split beside it with --window split-view on Chrome 155 or later), in a Blowhorn group that is collapsed by default, and take a screenshot through the debugger without selecting the tab. Nothing brings the tab forward. classic keeps focus emulation on only while an action holds the debugger and sends input through the page. background turns focus emulation on from the first page and sends trusted input. With no MODE it reports the mode a run started now would use and where it comes from: your Blowhorn account setting, or the background default. A job whose driver mode is extension-classic or extension-background outranks the account setting for that job. Setting MODE writes extensionMode to your account's Blowhorn preferences in your Blowhorn account (sign in first with 'blowhorn auth login'); default clears it. --group collapsed or open writes chromeGroup the same way: how the Blowhorn tab group sits beside your tabs between steps. Collapsed is the default. --window side-tab, own-window or split-view writes chromeWindow the same way: where Blowhorn works. side-tab is an inactive tab beside your tabs, the default. own-window is one window of its own, mostly behind yours with an edge showing, opened without focus and closed when a run ends; on a Mac keep that edge showing, since a window fully covered, minimized, hidden or on another desktop reads like a background tab. split-view is a tab split beside yours on Chrome 155 or later, falling back to own-window on an older Chrome; the split tab stays visible, so the page reads a real outer size and a real screen position. Whichever you choose, a run's end closes Blowhorn's tab and its tab group, or waits until you leave the tab if you are looking at it. --json emits the report as one object, for a script or the desktop app.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome extension-mode`, one property per parameter.

**Schema:** `ChromeExtensionModeRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `extension_mode`: `string`
  classic, background, or default to clear the account setting; omit to show
- `group`: `string`
  collapsed or open: how the Blowhorn tab group sits beside your tabs between steps. default clears the account setting (collapsed)
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome extension-mode' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome extension-mode' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `window`: `string`
  side-tab, own-window or split-view: where Blowhorn works, in an inactive tab beside your tabs, in a window of its own, mostly behind yours with an edge showing, that never takes focus (on a Mac, keep that edge showing), or split beside your tab on Chrome 155 or later, falling back to its own window on an older Chrome. default clears the account setting (side-tab)

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome extension-mode prints with --json: the extension mode a run started now would use, where it comes from, the account setting, each feature on or off, the tab group setting and where Blowhorn works (the driving window). With MODE, --group or --window, written says the account setting was saved to your Blowhorn account.

**Schema:** `ChromeExtensionModeResponse`

- `account`: `string | null` (required)
  The extensionMode account preference, or null when it is not set.
  Allowed values: ["classic","background",null]
- `account_error`: `string | null` (required)
  Why the account setting could not be read from your Blowhorn account; account is then the cached setting a run falls back to.
- `features`: `object` (required)
- `features.checkpoint_front`: `boolean` (required)
- `features.first_page`: `boolean` (required)
- `features.lease_at_goto`: `boolean` (required)
- `features.placement`: `boolean` (required)
- `features.quiet_screenshot`: `boolean` (required)
- `features.trusted_input`: `boolean` (required)
- `group`: `string` (required)
  How the Blowhorn tab group sits beside your tabs between steps. Collapsed unless the account says open.
  Allowed values: ["collapsed","open"]
- `group_account`: `string | null` (required)
  The chromeGroup account preference, or null when it is not set.
  Allowed values: ["collapsed","open",null]
- `mode`: `string` (required)
  Allowed values: ["classic","background"]
- `ok`: `boolean` (required)
- `source`: `string` (required)
  Which layer decided. A job's driver mode is a fourth layer that only a running job has.
  Allowed values: ["account","default"]
- `window`: `string` (required)
  Where Blowhorn works in Chrome. side_tab is an inactive tab beside your tabs. own_window is a window of its own, mostly behind yours with an edge showing, which never takes focus. split_view is a tab split beside your tab on Chrome 155 or later, falling back to own_window on an older Chrome. side_tab unless the account says otherwise.
  Allowed values: ["side_tab","own_window","split_view"]
- `window_account`: `string | null` (required)
  The chromeWindow account preference, or null when it is not set.
  Allowed values: ["side_tab","own_window","split_view",null]
- `written`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeExtensionModeResponse`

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

**Variant:** ChromeExtensionModeResponse

- `account`: `string | null` (required)
  The extensionMode account preference, or null when it is not set.
  Allowed values: ["classic","background",null]
- `account_error`: `string | null` (required)
  Why the account setting could not be read from your Blowhorn account; account is then the cached setting a run falls back to.
- `features`: `object` (required)
- `features.checkpoint_front`: `boolean` (required)
- `features.first_page`: `boolean` (required)
- `features.lease_at_goto`: `boolean` (required)
- `features.placement`: `boolean` (required)
- `features.quiet_screenshot`: `boolean` (required)
- `features.trusted_input`: `boolean` (required)
- `group`: `string` (required)
  How the Blowhorn tab group sits beside your tabs between steps. Collapsed unless the account says open.
  Allowed values: ["collapsed","open"]
- `group_account`: `string | null` (required)
  The chromeGroup account preference, or null when it is not set.
  Allowed values: ["collapsed","open",null]
- `mode`: `string` (required)
  Allowed values: ["classic","background"]
- `ok`: `boolean` (required)
- `source`: `string` (required)
  Which layer decided. A job's driver mode is a fourth layer that only a running job has.
  Allowed values: ["account","default"]
- `window`: `string` (required)
  Where Blowhorn works in Chrome. side_tab is an inactive tab beside your tabs. own_window is a window of its own, mostly behind yours with an edge showing, which never takes focus. split_view is a tab split beside your tab on Chrome 155 or later, falling back to own_window on an older Chrome. side_tab unless the account says otherwise.
  Allowed values: ["side_tab","own_window","split_view"]
- `window_account`: `string | null` (required)
  The chromeWindow account preference, or null when it is not set.
  Allowed values: ["side_tab","own_window","split_view",null]
- `written`: `boolean` (required)

### POST /cli/chrome/extension-status

Report whether the Blowhorn Chrome extension is installed and connected: the unpacked extension directory, the native-host manifest (missing, current, or stale against this checkout's extension/manifest.json), the launcher, and whether the Chrome extension answers hello on its socket. An answered hello proves the extension is loaded in the real Chrome and talking; this command navigates nowhere, probes no tab, and contacts no platform. A manifest whose launcher is gone is not installed. The report also says which install route is on disk: policy (ExtensionInstallForcelist, every Chrome profile, Managed by your organization), external (Chrome offers the install in each profile), or none. That read writes nothing. Which Chrome profile accepted that install is not something this command can see. It does name each Chrome profile whose Secure Preferences or Preferences record a Chrome Web Store install of the extension, with its version, and tells a store install too old for this Blowhorn to update in chrome://extensions, never to load it unpacked. The one thing written is a lock beside each Chrome profile's own socket, in Blowhorn's directory (~/Library/Application Support/Blowhorn on macOS, ~/.local/share/blowhorn on Linux), which every Blowhorn client holds while it talks to that profile's Chrome extension: while a run holds one profile's lock, that profile's hello is not written, is reported not checked, and --json carries bridge_busy: true with a detail saying a run may be holding the bridge; another profile's run never waits on it. --json emits the report as one object, for a script or the desktop app.

Report whether the Blowhorn Chrome extension is installed and connected: the unpacked extension directory, the native-host manifest (missing, current, or stale against this checkout's extension/manifest.json), the launcher, and whether the Chrome extension answers hello on its socket. An answered hello proves the extension is loaded in the real Chrome and talking; this command navigates nowhere, probes no tab, and contacts no platform. A manifest whose launcher is gone is not installed. The report also says which install route is on disk: policy (ExtensionInstallForcelist, every Chrome profile, Managed by your organization), external (Chrome offers the install in each profile), or none. That read writes nothing. Which Chrome profile accepted that install is not something this command can see. It does name each Chrome profile whose Secure Preferences or Preferences record a Chrome Web Store install of the extension, with its version, and tells a store install too old for this Blowhorn to update in chrome://extensions, never to load it unpacked. The one thing written is a lock beside each Chrome profile's own socket, in Blowhorn's directory (~/Library/Application Support/Blowhorn on macOS, ~/.local/share/blowhorn on Linux), which every Blowhorn client holds while it talks to that profile's Chrome extension: while a run holds one profile's lock, that profile's hello is not written, is reported not checked, and --json carries bridge_busy: true with a detail saying a run may be holding the bridge; another profile's run never waits on it. --json emits the report as one object, for a script or the desktop app.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome extension-status`, one property per parameter.

**Schema:** `ChromeExtensionStatusRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome extension-status' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome extension-status' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints whether the Blowhorn Chrome extension is installed (native-messaging manifest, launcher,
policy, unpacked directory) and whether it answers the bridge.

**Schema:** `ChromeExtensionStatusResponse`

- `bridge_busy`: `boolean` (required)
- `connected`: `boolean` (required)
  Whether a one-shot hello to the Unix-socket bridge answered. This is a hint, not the extension's presence. Readers use extension_state.
- `connection_detail`: `string | null` (required)
- `extension_id`: `string` (required)
- `extension_state`: `string` (required)
  Derived on each read from the native host's live heartbeat (written while the extension holds the native-messaging port), whether Chrome records the extension as enabled in a profile, and a bridge hello, which is only a hint. present means the extension is on or talking. absent means a successful read found it not installed or enabled and no live host. unknown means the store did not answer (a busy bridge, a stale or unreadable heartbeat, a failed probe). The Activity list shows that an order needs the extension only when this is absent. connected remains the raw hello boolean.
  Allowed values: ["present","absent","unknown"]
- `external_installed`: `boolean` (required)
- `external_path`: `string` (required)
- `installed`: `boolean` (required)
- `launcher_path`: `string` (required)
- `launcher_present`: `boolean` (required)
- `manifest_detail`: `string | null` (required)
- `manifest_path`: `string` (required)
- `manifest_state`: `string` (required)
  The manifest's state, such as current, stale, missing or invalid.
- `native_host_fallback`: `string | null` (required)
  The sentence saying the installed launcher's host cannot run (it execs the retired Python host, or a Rust host that is missing or not executable) and the next install or --ensure points it at the Rust host; null otherwise.
- `ok`: `any` (required)
- `policy_error`: `string | null` (required)
- `policy_installed`: `boolean` (required)
- `policy_path`: `string` (required)
- `profile_states`: `array of object` (required)
  The extension's state in each Chrome profile (Default and Profile N directories with a Preferences file), read from that profile's Secure Preferences or Preferences. enabled is on; disabled is in the profile and turned off (how the external route adds it until you turn it on); removed is an external add you removed; absent is nothing recorded yet.
- `profile_states[].outdated`: `boolean | null` (required)
  Whether this profile's extension version is below the floor in schemas/data/extension-minimum.json. null when no version was read (unknown, and it never blocks). The engine computes it with version_covers; a reader does not restate that rule.
- `profile_states[].profile`: `string` (required)
- `profile_states[].state`: `string` (required)
  Allowed values: ["enabled","disabled","removed","absent"]
- `profile_states[].version`: `string | null` (required)
- `requirements`: `array of object` (required)
  Engine-owned activity and platform prerequisites used by New order.
- `requirements[].activity`: `string` (required)
- `requirements[].platform`: `string` (required)
- `requirements[].reason`: `string` (required)
- `requirements[].requirement`: `string` (required)
  Allowed values: ["extension","chrome","none"]
- `route`: `string | null` (required)
  The install route on disk (browser/extension_install.py:InstallStatus.route) - policy, or external when only the external file is there; null when neither is, or when the policy file could not be read (policy_error says why).
  Allowed values: ["policy","external",null]
- `unpacked_dir`: `string` (required)
- `unpacked_present`: `boolean` (required)
- `webstore_profiles`: `array of object` (required)
  Chrome profiles that installed the extension from the web store.
- `webstore_profiles[].profile`: `string` (required)
- `webstore_profiles[].version`: `string | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeExtensionStatusResponse`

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

**Variant:** ChromeExtensionStatusResponse

- `bridge_busy`: `boolean` (required)
- `connected`: `boolean` (required)
  Whether a one-shot hello to the Unix-socket bridge answered. This is a hint, not the extension's presence. Readers use extension_state.
- `connection_detail`: `string | null` (required)
- `extension_id`: `string` (required)
- `extension_state`: `string` (required)
  Derived on each read from the native host's live heartbeat (written while the extension holds the native-messaging port), whether Chrome records the extension as enabled in a profile, and a bridge hello, which is only a hint. present means the extension is on or talking. absent means a successful read found it not installed or enabled and no live host. unknown means the store did not answer (a busy bridge, a stale or unreadable heartbeat, a failed probe). The Activity list shows that an order needs the extension only when this is absent. connected remains the raw hello boolean.
  Allowed values: ["present","absent","unknown"]
- `external_installed`: `boolean` (required)
- `external_path`: `string` (required)
- `installed`: `boolean` (required)
- `launcher_path`: `string` (required)
- `launcher_present`: `boolean` (required)
- `manifest_detail`: `string | null` (required)
- `manifest_path`: `string` (required)
- `manifest_state`: `string` (required)
  The manifest's state, such as current, stale, missing or invalid.
- `native_host_fallback`: `string | null` (required)
  The sentence saying the installed launcher's host cannot run (it execs the retired Python host, or a Rust host that is missing or not executable) and the next install or --ensure points it at the Rust host; null otherwise.
- `ok`: `any` (required)
- `policy_error`: `string | null` (required)
- `policy_installed`: `boolean` (required)
- `policy_path`: `string` (required)
- `profile_states`: `array of object` (required)
  The extension's state in each Chrome profile (Default and Profile N directories with a Preferences file), read from that profile's Secure Preferences or Preferences. enabled is on; disabled is in the profile and turned off (how the external route adds it until you turn it on); removed is an external add you removed; absent is nothing recorded yet.
- `profile_states[].outdated`: `boolean | null` (required)
  Whether this profile's extension version is below the floor in schemas/data/extension-minimum.json. null when no version was read (unknown, and it never blocks). The engine computes it with version_covers; a reader does not restate that rule.
- `profile_states[].profile`: `string` (required)
- `profile_states[].state`: `string` (required)
  Allowed values: ["enabled","disabled","removed","absent"]
- `profile_states[].version`: `string | null` (required)
- `requirements`: `array of object` (required)
  Engine-owned activity and platform prerequisites used by New order.
- `requirements[].activity`: `string` (required)
- `requirements[].platform`: `string` (required)
- `requirements[].reason`: `string` (required)
- `requirements[].requirement`: `string` (required)
  Allowed values: ["extension","chrome","none"]
- `route`: `string | null` (required)
  The install route on disk (browser/extension_install.py:InstallStatus.route) - policy, or external when only the external file is there; null when neither is, or when the policy file could not be read (policy_error says why).
  Allowed values: ["policy","external",null]
- `unpacked_dir`: `string` (required)
- `unpacked_present`: `boolean` (required)
- `webstore_profiles`: `array of object` (required)
  Chrome profiles that installed the extension from the web store.
- `webstore_profiles[].profile`: `string` (required)
- `webstore_profiles[].version`: `string | null` (required)

### POST /cli/chrome/map

Map a Blowhorn profile to one of this machine's Chrome profiles, by the Chrome profile's directory name as 'blowhorn chrome profiles' prints it ('Default', 'Profile 12'). The command checks that the Blowhorn profile is in the store, that Chrome has that directory (Chrome silently creates a new, empty profile for a directory it does not know, so a typo is refused rather than recorded), and that the directory is not already mapped to another Blowhorn profile on this machine; then it records the display name and signed-in account Chrome shows for the directory and prints what it recorded. A Blowhorn profile may have several Chrome profiles mapped on one machine (Work and Personal, say), so mapping another directory adds it; mapping a directory the profile already has refreshes the recorded identity, which is how a drifted name or account is confirmed. A Chrome profile belongs to one Blowhorn profile per machine. --replace removes the profile's other mappings on this machine in the same write.

Map a Blowhorn profile to one of this machine's Chrome profiles, by the Chrome profile's directory name as 'blowhorn chrome profiles' prints it ('Default', 'Profile 12'). The command checks that the Blowhorn profile is in the store, that Chrome has that directory (Chrome silently creates a new, empty profile for a directory it does not know, so a typo is refused rather than recorded), and that the directory is not already mapped to another Blowhorn profile on this machine; then it records the display name and signed-in account Chrome shows for the directory and prints what it recorded. A Blowhorn profile may have several Chrome profiles mapped on one machine (Work and Personal, say), so mapping another directory adds it; mapping a directory the profile already has refreshes the recorded identity, which is how a drifted name or account is confirmed. A Chrome profile belongs to one Blowhorn profile per machine. --replace removes the profile's other mappings on this machine in the same write.

Which Chrome profile a run uses, per platform: the one mapped --for that platform; else the profile's only mapping; else its one mapping with no --for (its default, which serves every platform no other mapping names). With several mappings and none of those, the run refuses by name. --for linkedin,x chooses this Chrome profile for those platforms and takes them off the profile's other mappings here; --default clears this mapping's platforms; neither keeps what the mapping had.

A mapping is identity, never permission: it does not make a profile eligible for anything; every browser run reads it to find the profile's Chrome and refuses a profile without one.

Mapping also pairs the profile: once the mapping is recorded the command asks Chrome to open a window on the Blowhorn extension's pairing page in that Chrome profile, carrying a token made from this machine's pairing key (chrome_pairing.key in Blowhorn's launcher directory, created on first use and readable only by you). The page keeps the token in the extension's storage, and a run through the extension refuses before any action unless the extension it reaches reports this profile's token. Mapping a profile to the directory it already has pairs it again. When Chrome cannot be asked to open the page the mapping still stands and the command says why and what to run. --json adds 'pairing': opened (whether Chrome was asked to open the page) and detail (why not, or null). With --dry-run the command checks everything, records nothing and opens no pairing page. Each refusal is one sentence and exit 1; a store that cannot be reached is the named cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome map`, one property per parameter.

**Schema:** `ChromeMapRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `default`: `boolean`
  Name no platform for this mapping: it serves every platform no other mapping of the profile names
  Default: false
- `directory`: `string` (required)
  The Chrome profile directory, exactly as 'blowhorn chrome profiles' prints it ('Default', 'Profile 12')
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `for_platforms`: `array of string`
  The platforms this Chrome profile is the one for (comma-separated or repeated: linkedin,x); they move off the profile's other mappings on this machine
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  The Blowhorn profile, as the store's profiles name it (company)
- `pace`: `string`
  Accepted by 'blowhorn chrome map' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `replace`: `boolean`
  Remove the profile's other Chrome profile mappings on this machine in the same write
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome map' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the mapping `chrome map` recorded (or, with `--dry-run`, would record) between a Blowhorn
profile and a Chrome profile directory. `replaced` is the earlier mapping of the same directory,
if any (mapping it again confirms a drifted name or account); `removed` lists the profile's other
mappings on this machine that `--replace` dropped. A recorded mapping
also carries `pairing`: whether the extension's pairing page was opened in that Chrome profile;
a dry run opens nothing and has no `pairing`.

**Schema:** `ChromeMapResponse`

- `binding`: `ChromeBinding` (required)
  A Blowhorn profile mapped to a Chrome profile directory on one machine. A mapping is identity, not
  permission. A profile may map several Chrome profiles on one machine; a Chrome profile belongs to at
  most one Blowhorn profile there. A `--dry-run` preview carries only the first four fields and
  `platforms`.
- `binding.account`: `string | null` (required)
- `binding.created_at`: `string | null`
- `binding.directory`: `string` (required)
  The Chrome profile directory name, such as Profile 5.
- `binding.display_name`: `string | null` (required)
- `binding.host`: `string`
- `binding.platforms`: `array of string`
  The platforms a run uses this Chrome profile for. Empty makes it the profile's default: it serves
  every platform none of the profile's other Chrome profiles on this machine names.
- `binding.profile`: `string` (required)
  The Blowhorn profile slug.
- `binding.subject_id`: `string`
  The profile's subject uuid.
- `binding.updated_at`: `string | null`
- `dry_run`: `boolean` (required)
- `host`: `string` (required)
- `ok`: `any` (required)
- `pairing`: `object`
- `pairing.detail`: `string | null` (required)
  Why the page was not opened, or null.
- `pairing.opened`: `boolean` (required)
  Chrome was asked to open the pairing page in the mapped Chrome profile. Pairing is done once the page says so.
- `removed`: `array of ChromeBinding` (required)
- `removed[].account`: `string | null` (required)
- `removed[].created_at`: `string | null`
- `removed[].directory`: `string` (required)
  The Chrome profile directory name, such as Profile 5.
- `removed[].display_name`: `string | null` (required)
- `removed[].host`: `string`
- `removed[].platforms`: `array of string`
  The platforms a run uses this Chrome profile for. Empty makes it the profile's default: it serves
  every platform none of the profile's other Chrome profiles on this machine names.
- `removed[].profile`: `string` (required)
  The Blowhorn profile slug.
- `removed[].subject_id`: `string`
  The profile's subject uuid.
- `removed[].updated_at`: `string | null`
- `replaced`: `one of ChromeBinding, null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeMapResponse`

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

**Variant:** ChromeMapResponse

- `binding`: `ChromeBinding` (required)
  A Blowhorn profile mapped to a Chrome profile directory on one machine. A mapping is identity, not
  permission. A profile may map several Chrome profiles on one machine; a Chrome profile belongs to at
  most one Blowhorn profile there. A `--dry-run` preview carries only the first four fields and
  `platforms`.
- `binding.account`: `string | null` (required)
- `binding.created_at`: `string | null`
- `binding.directory`: `string` (required)
  The Chrome profile directory name, such as Profile 5.
- `binding.display_name`: `string | null` (required)
- `binding.host`: `string`
- `binding.platforms`: `array of string`
  The platforms a run uses this Chrome profile for. Empty makes it the profile's default: it serves
  every platform none of the profile's other Chrome profiles on this machine names.
- `binding.profile`: `string` (required)
  The Blowhorn profile slug.
- `binding.subject_id`: `string`
  The profile's subject uuid.
- `binding.updated_at`: `string | null`
- `dry_run`: `boolean` (required)
- `host`: `string` (required)
- `ok`: `any` (required)
- `pairing`: `object`
- `pairing.detail`: `string | null` (required)
  Why the page was not opened, or null.
- `pairing.opened`: `boolean` (required)
  Chrome was asked to open the pairing page in the mapped Chrome profile. Pairing is done once the page says so.
- `removed`: `array of ChromeBinding` (required)
- `removed[].account`: `string | null` (required)
- `removed[].created_at`: `string | null`
- `removed[].directory`: `string` (required)
  The Chrome profile directory name, such as Profile 5.
- `removed[].display_name`: `string | null` (required)
- `removed[].host`: `string`
- `removed[].platforms`: `array of string`
  The platforms a run uses this Chrome profile for. Empty makes it the profile's default: it serves
  every platform none of the profile's other Chrome profiles on this machine names.
- `removed[].profile`: `string` (required)
  The Blowhorn profile slug.
- `removed[].subject_id`: `string`
  The profile's subject uuid.
- `removed[].updated_at`: `string | null`
- `replaced`: `one of ChromeBinding, null` (required)

### POST /cli/chrome/open

Open Google Chrome itself, so a Chrome that has never been opened can write its local state. The launch is the same handoff as 'open-profile' and 'create-profile', on Chrome's main profile and with no page, so Chrome's own startup pages are left alone. Writes nothing, maps nothing, and drives nothing in the window. If no Chrome is running, Chrome starts and is left running. Your own profiles, windows and tabs are left as they are.

Open Google Chrome itself, so a Chrome that has never been opened can write its local state. The launch is the same handoff as 'open-profile' and 'create-profile', on Chrome's main profile and with no page, so Chrome's own startup pages are left alone. Writes nothing, maps nothing, and drives nothing in the window. If no Chrome is running, Chrome starts and is left running. Your own profiles, windows and tabs are left as they are.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome open`, one property per parameter.

**Schema:** `ChromeOpenRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome open' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome open' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome open prints with --json: whether Google Chrome was asked to open. The launch is the same handoff as chrome open-profile, on Chrome's main profile directory and with no page, so a Chrome that has never been opened can write its local state. A refusal (Google Chrome not installed) prints a Problem instead.

**Schema:** `ChromeOpenResponse`

- `detail`: `string | null` (required)
  Why Chrome was not asked to open; null when it was.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeOpenResponse`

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

**Variant:** ChromeOpenResponse

- `detail`: `string | null` (required)
  Why Chrome was not asked to open; null when it was.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open.

### POST /cli/chrome/open-profile

Open a window in the Chrome profile a Blowhorn profile is mapped to on this machine, so you can look at it or sign in to a platform there yourself. The mapping decides which Chrome profile opens, by the same rule a run uses: with --sign-in, the mapping chosen for that platform; without it, the profile's only mapping or its default one. A profile with no mapping here, a mapping Chrome no longer has, or a name or account that drifted since the mapping was made is refused by name and nothing opens -- a mapping is identity, never a guess at another profile. With --sign-in <platform> the window opens on that platform's sign-in page; without it, on a new tab. Blowhorn asks Chrome to open the window and steps back: it drives nothing in it, attaches nothing to it, and never restarts or closes Chrome -- a Chrome already running just gains the window. If no Chrome is running, Chrome starts to open the window and is left running. Writes nothing. After you sign in there, 'blowhorn chrome discover' sees the sign-in and records it as the profile's account.

Open a window in the Chrome profile a Blowhorn profile is mapped to on this machine, so you can look at it or sign in to a platform there yourself. The mapping decides which Chrome profile opens, by the same rule a run uses: with --sign-in, the mapping chosen for that platform; without it, the profile's only mapping or its default one. A profile with no mapping here, a mapping Chrome no longer has, or a name or account that drifted since the mapping was made is refused by name and nothing opens -- a mapping is identity, never a guess at another profile. With --sign-in <platform> the window opens on that platform's sign-in page; without it, on a new tab. Blowhorn asks Chrome to open the window and steps back: it drives nothing in it, attaches nothing to it, and never restarts or closes Chrome -- a Chrome already running just gains the window. If no Chrome is running, Chrome starts to open the window and is left running. Writes nothing. After you sign in there, 'blowhorn chrome discover' sees the sign-in and records it as the profile's account.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome open-profile`, one property per parameter.

**Schema:** `ChromeOpenProfileRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  The Blowhorn profile, as the store's profiles name it (company)
- `pace`: `string`
  Accepted by 'blowhorn chrome open-profile' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome open-profile' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `sign_in_platform`: `string`
  Open on this platform's sign-in page instead of a new tab, and choose the mapping by that platform, as a run would. For youtube the window opens first on the Blowhorn extension's page that turns YouTube on in that Chrome profile (choose Allow YouTube), then goes on to YouTube. One of linkedin, x, reddit, hn, slack, bluesky, github, youtube
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome open-profile prints with --json: the Chrome profile the Blowhorn profile's mapping chose on this machine, the page the window opened on (a platform's sign-in page with --sign-in, else a new tab), and whether Chrome was asked to open it. Whether you then signed in is read by a later session check, never by this command. A refusal (no mapping, a drifted or missing directory, a platform with no sign-in page) prints a Problem instead.

**Schema:** `ChromeOpenProfileResponse`

- `account`: `string` (required)
  The signed-in account recorded when the mapping was made; empty when nobody was signed in.
- `detail`: `string | null` (required)
  Why the window did not open ('chrome could not open that chrome profile: <reason>'), or the dry-run note; null when it opened.
- `directory`: `string` (required)
  The Chrome profile directory the mapping chose, as chrome profiles prints it.
- `display_name`: `string` (required)
  The display name recorded when the mapping was made.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the window (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open the window in this profile.
- `platform`: `string | null` (required)
  The --sign-in platform, or null when the window opened on a new tab.
- `profile`: `string` (required)
  The Blowhorn profile whose mapping was opened.
- `url`: `string` (required)
  The page the window opened on.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeOpenProfileResponse`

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

**Variant:** ChromeOpenProfileResponse

- `account`: `string` (required)
  The signed-in account recorded when the mapping was made; empty when nobody was signed in.
- `detail`: `string | null` (required)
  Why the window did not open ('chrome could not open that chrome profile: <reason>'), or the dry-run note; null when it opened.
- `directory`: `string` (required)
  The Chrome profile directory the mapping chose, as chrome profiles prints it.
- `display_name`: `string` (required)
  The display name recorded when the mapping was made.
- `dry_run`: `boolean` (required)
- `ok`: `boolean` (required)
  Chrome was asked to open the window (always true on a dry run); false with exit 1 when it could not be asked.
- `opened`: `boolean` (required)
  Chrome was asked to open the window in this profile.
- `platform`: `string | null` (required)
  The --sign-in platform, or null when the window opened on a new tab.
- `profile`: `string` (required)
  The Blowhorn profile whose mapping was opened.
- `url`: `string` (required)
  The page the window opened on.

### POST /cli/chrome/profiles

List every profile Chrome knows: its directory name (the identity a mapping uses), its display name, the signed-in Google account (blank when nobody is signed in), a marker on the profile Chrome used last, and the Blowhorn profile it is mapped to on this machine with whether that mapping's recorded name and account still match ('ok' or 'drift'). The profile list is read from 'Local State' in the Chrome data directory, beside 'DevToolsActivePort', and from no other file; the mapping is read from the store once; no browser opens.

List every profile Chrome knows: its directory name (the identity a mapping uses), its display name, the signed-in Google account (blank when nobody is signed in), a marker on the profile Chrome used last, and the Blowhorn profile it is mapped to on this machine with whether that mapping's recorded name and account still match ('ok' or 'drift'). The profile list is read from 'Local State' in the Chrome data directory, beside 'DevToolsActivePort', and from no other file; the mapping is read from the store once; no browser opens.

After the profiles Chrome lists, a mapping on this machine whose directory Chrome no longer lists is named as a stale mapping, with the profile and platforms it belongs to and the exact 'blowhorn chrome unmap <profile> "<directory>"' command that removes it; nothing is removed silently. --json emits the same list as JSON with a stable shape: one object per profile with directory, display_name, account, gaia_name, last_used, mapped_to (a Blowhorn profile name or null) and identity ('ok', 'drift' or null when unmapped), plus host and stale_mappings (each stale mapping with directory, display_name, account, mapped_to, mapped_platforms, identity 'missing' and unmap_command), for a script or the desktop app to read. When 'Local State' is missing or cannot be read the command says so in one line and exits 1; a store that cannot be reached is the named cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome profiles`, one property per parameter.

**Schema:** `ChromeProfilesRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome profiles' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome profiles' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The Chrome profiles found under the Chrome data directory, each with the Blowhorn profile mapped to it on this machine, if any, plus the mappings on this machine whose directory Chrome no longer lists (stale_mappings), each with the command that removes it. Account names are real people's; never commit a real output.

**Schema:** `ChromeProfilesResponse`

- `data_dir`: `string` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `last_used`: `string | null` (required)
  Directory of the profile Chrome last used.
- `local_state`: `object` (required)
- `local_state.detail`: `string | null` (required)
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
- `ok`: `boolean` (required)
- `profile_count`: `integer` (required)
- `profiles`: `array of object` (required)
- `profiles[].account`: `string` (required)
  Signed-in Google account email, empty when nobody is signed in.
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].gaia_name`: `string` (required)
- `profiles[].identity`: `string | null` (required)
  Whether the recorded identity of the mapping still holds (for example ok or drift); null when unmapped.
- `profiles[].last_used`: `boolean` (required)
- `profiles[].mapped_platforms`: `array of string` (required)
  The platforms this Chrome profile is chosen for; empty when it is the profile's default or unmapped.
- `profiles[].mapped_to`: `string | null` (required)
  The Blowhorn profile mapped to this Chrome profile on this host.
- `stale_mappings`: `array of object` (required)
  Mappings on this host whose Chrome profile directory Chrome no longer lists. They are still recorded and are never removed silently; each names the exact unmap command that removes it. Empty when every mapping's directory is listed.
- `stale_mappings[].account`: `string` (required)
  The signed-in Google account email recorded when the mapping was made, empty when nobody was signed in.
- `stale_mappings[].directory`: `string` (required)
  The Chrome profile directory the mapping records, which Chrome no longer lists.
- `stale_mappings[].display_name`: `string` (required)
  The display name recorded when the mapping was made.
- `stale_mappings[].identity`: `string` (required)
  Always missing - Chrome no longer lists the directory.
- `stale_mappings[].mapped_platforms`: `array of string` (required)
  The platforms this mapping is chosen for; empty when it is the profile's default.
- `stale_mappings[].mapped_to`: `string` (required)
  The Blowhorn profile the stale mapping belongs to on this host.
- `stale_mappings[].unmap_command`: `string` (required)
  The exact command that removes this mapping and no other.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeProfilesResponse`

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

**Variant:** ChromeProfilesResponse

- `data_dir`: `string` (required)
- `host`: `string` (required)
  The machine host the mappings are keyed by.
- `last_used`: `string | null` (required)
  Directory of the profile Chrome last used.
- `local_state`: `object` (required)
- `local_state.detail`: `string | null` (required)
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
- `ok`: `boolean` (required)
- `profile_count`: `integer` (required)
- `profiles`: `array of object` (required)
- `profiles[].account`: `string` (required)
  Signed-in Google account email, empty when nobody is signed in.
- `profiles[].directory`: `string` (required)
- `profiles[].display_name`: `string` (required)
- `profiles[].gaia_name`: `string` (required)
- `profiles[].identity`: `string | null` (required)
  Whether the recorded identity of the mapping still holds (for example ok or drift); null when unmapped.
- `profiles[].last_used`: `boolean` (required)
- `profiles[].mapped_platforms`: `array of string` (required)
  The platforms this Chrome profile is chosen for; empty when it is the profile's default or unmapped.
- `profiles[].mapped_to`: `string | null` (required)
  The Blowhorn profile mapped to this Chrome profile on this host.
- `stale_mappings`: `array of object` (required)
  Mappings on this host whose Chrome profile directory Chrome no longer lists. They are still recorded and are never removed silently; each names the exact unmap command that removes it. Empty when every mapping's directory is listed.
- `stale_mappings[].account`: `string` (required)
  The signed-in Google account email recorded when the mapping was made, empty when nobody was signed in.
- `stale_mappings[].directory`: `string` (required)
  The Chrome profile directory the mapping records, which Chrome no longer lists.
- `stale_mappings[].display_name`: `string` (required)
  The display name recorded when the mapping was made.
- `stale_mappings[].identity`: `string` (required)
  Always missing - Chrome no longer lists the directory.
- `stale_mappings[].mapped_platforms`: `array of string` (required)
  The platforms this mapping is chosen for; empty when it is the profile's default.
- `stale_mappings[].mapped_to`: `string` (required)
  The Blowhorn profile the stale mapping belongs to on this host.
- `stale_mappings[].unmap_command`: `string` (required)
  The exact command that removes this mapping and no other.

### POST /cli/chrome/remember

Remember the confirm screen's choices as they stand, before Confirm: write one Chrome profile's on/off choices into the local not-in-use record (.blowhorn.chrome-not-in-use.json beside the config file), so a choice made before Confirm survives an app restart and the next survey starts from it. The choices arrive as one JSON document on stdin (--payload-stdin):

Remember the confirm screen's choices as they stand, before Confirm: write one Chrome profile's on/off choices into the local not-in-use record (.blowhorn.chrome-not-in-use.json beside the config file), so a choice made before Confirm survives an app restart and the next survey starts from it. The choices arrive as one JSON document on stdin (--payload-stdin):

  {"assignments": [{"directory": "Profile 3", "profile": "ada-example", "in_use": true,
     "platforms": {"linkedin": {"attach": true}, "x": {"attach": false}}}]}

Per assignment: the Blowhorn profile the card is for ('profile', the proposed slug when the profile does not exist yet; omitted when the screen proposes none), whether the Chrome profile is in use ('in_use', omitted means in use), and each account shown a switch ('platforms', 'attach' false records that account not in use, true clears a recorded refusal for it on every Chrome directory of that profile). A platform left out is left as it was recorded. A platform named with anything but an object holding 'attach' (true or false), such as a bare true, refuses the assignment instead of being skipped. Nothing is created, mapped or written to your Blowhorn account: this only records what the screen shows, so the next 'chrome discover' starts a turned-off account off and an account it has never seen on. It never adds a name to defaults.exclude: that is Confirm's, when the choice is confirmed. A directory Chrome no longer lists is dropped from the record, and when the last of them was the one Confirm excluded a profile for, that name comes off defaults.exclude. No store is read, so it works before sign-in. Each assignment answers for itself in the result, so a partial remember is a successful remember. The exit code is 0 when at least one assignment landed and 1 when none did. With --dry-run every check runs and nothing is written.

#### Request body

**Required.**

**Content type:** `application/json`

The JSON document `chrome remember --payload-stdin` reads. One assignment per Chrome
profile the person decided about, as the confirm screen shows it: the Blowhorn profile
the card is for, whether the Chrome profile is in use, and each account shown a switch.
`in_use: false` records that Chrome profile as not in use; a platform object with
`attach: false` records that platform as not in use for that profile. Neither choice
deletes a profile or a credential, and neither adds a name to `defaults.exclude`: that
is Confirm's, when the choice is confirmed. Only `assignments`
and, in each assignment, `directory` are required: the handler defaults every other
field when it is omitted, and it ignores fields it does not name.

**Schema:** `ChromeRememberStdinRequest`

- `assignments`: `array of object` (required)
- `assignments[].directory`: `string` (required)
  The Chrome profile directory, as `chrome profiles` prints it.
- `assignments[].in_use`: `boolean`
  False records this Chrome profile as not in use. Omitted means in use.
- `assignments[].platforms`: `object`
  Platform id to the choice for that platform. A platform left out is not changed. Omitted means no platform is changed.
- `assignments[].profile`: `string`
  The Blowhorn profile the card is for, or the slug the screen proposes when the profile does not exist yet. Omitted when the screen proposes none.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

One result per assignment `chrome remember` was given on stdin, in the document's order:
the Blowhorn profile each Chrome profile's choices were recorded for, and what the record
now says. `ok` is true when at least one assignment landed; a refused assignment carries
its reason in its own row and does not stop the others. The assignments document itself
arrives on stdin and is never echoed back.

**Schema:** `ChromeRememberResponse`

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
  The machine host the record is keyed by.
- `ok`: `boolean` (required)
  True when at least one assignment landed.
- `results`: `array of object` (required)
- `results[].directory`: `string` (required)
  The Chrome profile directory the assignment named.
- `results[].error`: `string | null` (required)
  Why this assignment was refused, or null when it landed.
- `results[].notes`: `array of string` (required)
  What the write recorded, per account left not in use and when the Chrome profile itself was recorded not in use.
- `results[].ok`: `boolean` (required)
- `results[].profile`: `string | null` (required)
  The Blowhorn profile the record now names for the directory; null when the assignment was refused before a profile was settled.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeRememberResponse`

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

**Variant:** ChromeRememberResponse

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
  The machine host the record is keyed by.
- `ok`: `boolean` (required)
  True when at least one assignment landed.
- `results`: `array of object` (required)
- `results[].directory`: `string` (required)
  The Chrome profile directory the assignment named.
- `results[].error`: `string | null` (required)
  Why this assignment was refused, or null when it landed.
- `results[].notes`: `array of string` (required)
  What the write recorded, per account left not in use and when the Chrome profile itself was recorded not in use.
- `results[].ok`: `boolean` (required)
- `results[].profile`: `string | null` (required)
  The Blowhorn profile the record now names for the directory; null when the assignment was refused before a profile was settled.

### POST /cli/chrome/spaces-setup

Set up Blowhorn's desktop on this Mac: a macOS desktop (Space) for Blowhorn's Chrome window, so runs stop landing on your own desktop. It reuses a second desktop or display that already exists first. Otherwise, with --create ask (the default) and Accessibility granted to Blowhorn's helper, it makes one desktop by pressing Mission Control's add button for you; without that grant, or with --create guided, it opens Mission Control and waits up to 60 s for you to click + once. --create never makes no desktop and never asks for Accessibility. When nothing works, runs work beside your tabs and setup says why. Setup runs only when you ask for it, never during a run. --display names the display to use; --no-reuse skips the existing desktop and goes straight to making one. --json emits the outcome and the status document the desktop app stores on this computer. macOS only.

Set up Blowhorn's desktop on this Mac: a macOS desktop (Space) for Blowhorn's Chrome window, so runs stop landing on your own desktop. It reuses a second desktop or display that already exists first. Otherwise, with --create ask (the default) and Accessibility granted to Blowhorn's helper, it makes one desktop by pressing Mission Control's add button for you; without that grant, or with --create guided, it opens Mission Control and waits up to 60 s for you to click + once. --create never makes no desktop and never asks for Accessibility. When nothing works, runs work beside your tabs and setup says why. Setup runs only when you ask for it, never during a run. --display names the display to use; --no-reuse skips the existing desktop and goes straight to making one. --json emits the outcome and the status document the desktop app stores on this computer. macOS only.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome spaces-setup`, one property per parameter.

**Schema:** `ChromeSpacesSetupRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `create`: `string`
  ask (default): reuse, else one press when Accessibility is granted, else the guided click. guided: reuse, else the guided click only. never: reuse only, and never open Mission Control
  Default: "ask"
- `display`: `string`
  The display UUID to use, as the helper reports it; omit for the main display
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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `no_reuse`: `boolean`
  Skip an existing desktop you could reuse and make a new one
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn chrome spaces-setup' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome spaces-setup' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What chrome spaces-setup prints with --json: the outcome of setting up Blowhorn's desktop on this Mac (where Blowhorn's Chrome window goes) and the ChromeSpacesStatus document the desktop app stores on this computer. A dry run prints the plan instead, with dry_run true and no outcome. A refusal is the Problem shape with ok false and exit 1.

**Schema:** `ChromeSpacesSetupResponse`

- `allow_reuse`: `boolean`
  False when --no-reuse was given.
- `create`: `string`
  The create policy the run used.
  Allowed values: ["ask","guided","never"]
- `display`: `string | null`
  The display UUID named with --display, or null for the main display.
- `document`: `object`
  The ChromeSpacesStatus document (schemas/components/schemas/files/ChromeSpacesStatus.yaml) this outcome records.
- `document.setup`: `object` (required)
- `document.setup.checkedAt`: `string | null` (required)
- `document.setup.macosBuild`: `string | null` (required)
- `document.setup.method`: `string` (required)
  Allowed values: ["ax-windowmanager","ax-dock","guided","none"]
- `document.setup.reason`: `string | null` (required)
- `document.setup.result`: `string` (required)
  Allowed values: ["existing","created","guided","beside"]
- `document.space`: `object` (required)
- `document.space.display`: `string | null` (required)
- `document.space.origin`: `string | null` (required)
  Allowed values: ["existing","created","guided",null]
- `document.space.uuid`: `string | null` (required)
- `dry_run`: `boolean`
  True when --dry-run was given; nothing was opened and outcome and document are absent. False or absent otherwise.
- `ok`: `boolean` (required)
- `outcome`: `object`
- `outcome.display_uuid`: `string | null` (required)
  The display UUID the desktop belongs to, or null when beside.
- `outcome.placement`: `string` (required)
  Where setup landed. beside means no desktop; runs work beside the person's tabs.
  Allowed values: ["existing","created","guided","beside"]
- `outcome.reason`: `string | null` (required)
  Why setup landed beside, in plain words, or null.
- `outcome.space_uuid`: `string | null` (required)
  The Space UUID SkyLight reports for the recorded desktop, or null when beside.
- `outcome.status`: `object` (required)
- `outcome.status.checkedAt`: `string | null` (required)
- `outcome.status.macosBuild`: `string | null` (required)
- `outcome.status.method`: `string` (required)
  Allowed values: ["ax-windowmanager","ax-dock","guided","none"]
- `outcome.status.reason`: `string | null` (required)
- `outcome.status.result`: `string` (required)
  Allowed values: ["existing","created","guided","beside"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeSpacesSetupResponse`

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

**Variant:** ChromeSpacesSetupResponse

- `allow_reuse`: `boolean`
  False when --no-reuse was given.
- `create`: `string`
  The create policy the run used.
  Allowed values: ["ask","guided","never"]
- `display`: `string | null`
  The display UUID named with --display, or null for the main display.
- `document`: `object`
  The ChromeSpacesStatus document (schemas/components/schemas/files/ChromeSpacesStatus.yaml) this outcome records.
- `document.setup`: `object` (required)
- `document.setup.checkedAt`: `string | null` (required)
- `document.setup.macosBuild`: `string | null` (required)
- `document.setup.method`: `string` (required)
  Allowed values: ["ax-windowmanager","ax-dock","guided","none"]
- `document.setup.reason`: `string | null` (required)
- `document.setup.result`: `string` (required)
  Allowed values: ["existing","created","guided","beside"]
- `document.space`: `object` (required)
- `document.space.display`: `string | null` (required)
- `document.space.origin`: `string | null` (required)
  Allowed values: ["existing","created","guided",null]
- `document.space.uuid`: `string | null` (required)
- `dry_run`: `boolean`
  True when --dry-run was given; nothing was opened and outcome and document are absent. False or absent otherwise.
- `ok`: `boolean` (required)
- `outcome`: `object`
- `outcome.display_uuid`: `string | null` (required)
  The display UUID the desktop belongs to, or null when beside.
- `outcome.placement`: `string` (required)
  Where setup landed. beside means no desktop; runs work beside the person's tabs.
  Allowed values: ["existing","created","guided","beside"]
- `outcome.reason`: `string | null` (required)
  Why setup landed beside, in plain words, or null.
- `outcome.space_uuid`: `string | null` (required)
  The Space UUID SkyLight reports for the recorded desktop, or null when beside.
- `outcome.status`: `object` (required)
- `outcome.status.checkedAt`: `string | null` (required)
- `outcome.status.macosBuild`: `string | null` (required)
- `outcome.status.method`: `string` (required)
  Allowed values: ["ax-windowmanager","ax-dock","guided","none"]
- `outcome.status.reason`: `string | null` (required)
- `outcome.status.result`: `string` (required)
  Allowed values: ["existing","created","guided","beside"]

### POST /cli/chrome/status

Report whether Google Chrome is installed, whether it is running, whether its remote-debugging switch is on (chrome://inspect/#remote-debugging), the debugging port it recorded, how many profiles it has, and the launch mode a run would use right now: the configured setting (--chrome-launch, BLOWHORN_CHROME_LAUNCH, defaults.chrome.launch_mode, then the extension default), whether 'auto' would attach to this Chrome or launch Blowhorn's own, and why. When something is off, the last line says what to do next: where to turn the switch on, or that Chrome needs opening. Read-only: two files under the Chrome data directory and one process listing; no browser opens and nothing connects to Chrome.

Report whether Google Chrome is installed, whether it is running, whether its remote-debugging switch is on (chrome://inspect/#remote-debugging), the debugging port it recorded, how many profiles it has, and the launch mode a run would use right now: the configured setting (--chrome-launch, BLOWHORN_CHROME_LAUNCH, defaults.chrome.launch_mode, then the extension default), whether 'auto' would attach to this Chrome or launch Blowhorn's own, and why. When something is off, the last line says what to do next: where to turn the switch on, or that Chrome needs opening. Read-only: two files under the Chrome data directory and one process listing; no browser opens and nothing connects to Chrome.

--json emits the same report as JSON with a stable shape (installed, running, remote_debugging.enabled, remote_debugging.port, profile_count, last_used, ready, next_step, launch_mode.setting, launch_mode.mode, launch_mode.reason). The command exits 0 whenever it could report, whatever the report says.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome status`, one property per parameter.

**Schema:** `ChromeStatusRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome status' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome status' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints what Blowhorn can see of the operator's Chrome (the install and its version, whether it
runs, the debugging port) and whether the configured launch mode is ready. Reads the app bundle's
Info.plist and two files under Chrome's data directory, and nothing else.

**Schema:** `ChromeStatusResponse`

- `app_path`: `string | null` (required)
- `data_dir`: `string` (required)
- `devtools_port`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `devtools_port.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `devtools_port.path`: `string` (required)
- `devtools_port.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `installed`: `boolean` (required)
- `last_used`: `string | null` (required)
  The Chrome profile directory used last.
- `launch_mode`: `ChromeLaunchMode` (required)
  How a run would reach Chrome right now, and whether that route is ready.
- `launch_mode.forced`: `boolean` (required)
  True unless the setting is `auto`.
- `launch_mode.mode`: `string` (required)
  The mode a run would use after `auto` is resolved.
- `launch_mode.ready`: `boolean` (required)
- `launch_mode.reason`: `string` (required)
- `launch_mode.setting`: `string` (required)
  The configured launch mode (extension, persistent, cdp or auto).
- `launch_mode.source`: `string` (required)
  Which layer chose the setting (flag, env, config or builtin).
- `launch_mode_note`: `string | null` (required)
- `local_state`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `local_state.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `minimum_version`: `integer` (required)
  The oldest Chrome major Blowhorn supports.
- `next_step`: `string | null` (required)
- `ok`: `any` (required)
- `profile_count`: `integer` (required)
- `ready`: `boolean` (required)
- `remote_debugging`: `ChromeRemoteDebugging` (required)
  Whether Chrome's remote-debugging server is up, read from `DevToolsActivePort`. Every field is null when the file said nothing.
- `remote_debugging.browser_path`: `string | null` (required)
- `remote_debugging.enabled`: `boolean | null` (required)
- `remote_debugging.port`: `integer | null` (required)
- `running`: `boolean` (required)
- `supported`: `boolean | null` (required)
  Whether version is at least minimum_version; null when the version is unknown.
- `version`: `string | null` (required)
  The Chrome app bundle's CFBundleShortVersionString; null when it could not be read.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeStatusResponse`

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

**Variant:** ChromeStatusResponse

- `app_path`: `string | null` (required)
- `data_dir`: `string` (required)
- `devtools_port`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `devtools_port.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `devtools_port.path`: `string` (required)
- `devtools_port.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `installed`: `boolean` (required)
- `last_used`: `string | null` (required)
  The Chrome profile directory used last.
- `launch_mode`: `ChromeLaunchMode` (required)
  How a run would reach Chrome right now, and whether that route is ready.
- `launch_mode.forced`: `boolean` (required)
  True unless the setting is `auto`.
- `launch_mode.mode`: `string` (required)
  The mode a run would use after `auto` is resolved.
- `launch_mode.ready`: `boolean` (required)
- `launch_mode.reason`: `string` (required)
- `launch_mode.setting`: `string` (required)
  The configured launch mode (extension, persistent, cdp or auto).
- `launch_mode.source`: `string` (required)
  Which layer chose the setting (flag, env, config or builtin).
- `launch_mode_note`: `string | null` (required)
- `local_state`: `ChromeFileCheck` (required)
  What one of Chrome's files (`Local State`, `DevToolsActivePort`) said, or why it could not be read.
- `local_state.detail`: `string | null` (required)
  Why the file is not `ok`; null when it is.
- `local_state.path`: `string` (required)
- `local_state.state`: `string` (required)
  Allowed values: ["ok","missing","unreadable","malformed"]
- `minimum_version`: `integer` (required)
  The oldest Chrome major Blowhorn supports.
- `next_step`: `string | null` (required)
- `ok`: `any` (required)
- `profile_count`: `integer` (required)
- `ready`: `boolean` (required)
- `remote_debugging`: `ChromeRemoteDebugging` (required)
  Whether Chrome's remote-debugging server is up, read from `DevToolsActivePort`. Every field is null when the file said nothing.
- `remote_debugging.browser_path`: `string | null` (required)
- `remote_debugging.enabled`: `boolean | null` (required)
- `remote_debugging.port`: `integer | null` (required)
- `running`: `boolean` (required)
- `supported`: `boolean | null` (required)
  Whether version is at least minimum_version; null when the version is unknown.
- `version`: `string | null` (required)
  The Chrome app bundle's CFBundleShortVersionString; null when it could not be read.

### POST /cli/chrome/suggest

Print a proposed mapping from every Blowhorn profile in the store to a Chrome profile on this machine, matched by display name (a Chrome profile named 'Company' proposes for the Blowhorn profile company), and apply nothing. Each row says why: 'name match', 'none' when no Chrome profile matches, 'ambiguous' when two match, 'already mapped' for a profile that has a mapping, and the holder's name when the matching directory is mapped to someone else. Apply a row you agree with by running the 'blowhorn chrome map' line it prints.

Print a proposed mapping from every Blowhorn profile in the store to a Chrome profile on this machine, matched by display name (a Chrome profile named 'Company' proposes for the Blowhorn profile company), and apply nothing. Each row says why: 'name match', 'none' when no Chrome profile matches, 'ambiguous' when two match, 'already mapped' for a profile that has a mapping, and the holder's name when the matching directory is mapped to someone else. Apply a row you agree with by running the 'blowhorn chrome map' line it prints.

--json emits the same rows as JSON. A store that cannot be reached is the named cause and exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome suggest`, one property per parameter.

**Schema:** `ChromeSuggestRequest`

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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn chrome suggest' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome suggest' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints, for each Blowhorn profile, the Chrome profile directory whose signed-in account looks
like it, and whether the profile is already mapped. Nothing is written.

**Schema:** `ChromeSuggestResponse`

- `data_dir`: `string` (required)
- `elsewhere`: `array of object`
  The Chrome profile mappings the same person registered on their other computers, as those
  computers last reported them to their Blowhorn account, read-only: a profile is never mapped
  from another computer's Chrome profile. Each lists the sign-ins that computer reported under
  the mapping. Present only when this computer is registered with the account in the
  organization and the read answered.
- `elsewhere[].directory`: `string | null` (required)
  The one Chrome profile on this computer whose name matches the other computer's, a candidate to map with chrome map once the person confirms it; null when there is not exactly one.
- `elsewhere[].display_name`: `string | null` (required)
  The name Chrome shows for that profile on the other computer; null when it reported none.
- `elsewhere[].host`: `string | null` (required)
  The other computer's name.
- `elsewhere[].host_status`: `string` (required)
  The other computer's connection status (connected, disconnected, ...).
- `elsewhere[].is_default`: `boolean` (required)
  Whether it is the profile's default mapping (every platform no other mapping of the profile names).
- `elsewhere[].mapped_here`: `boolean` (required)
  Whether the profile already has a Chrome profile mapped on this computer.
- `elsewhere[].platforms`: `array of string` (required)
  The platforms the mapping serves; empty for the profile's default mapping.
- `elsewhere[].profile`: `string` (required)
  The Blowhorn profile the other computer maps, by its name here when it is one of this organization's profiles.
- `elsewhere[].profile_id`: `string` (required)
  The Blowhorn profile's id, the same on every computer.
- `elsewhere[].reported_at`: `string | null` (required)
  When the other computer last reported its mappings, by your Blowhorn account's clock.
- `elsewhere[].sessions`: `array of object` (required)
  The sign-ins the other computer reported under this mapping.
- `elsewhere[].sessions[].handle`: `string | null` (required)
  The account's handle on the platform, without a leading @; null when the other computer did not read one.
- `elsewhere[].sessions[].last_verified_at`: `string` (required)
  When the other computer last checked the sign-in, by its own clock.
- `elsewhere[].sessions[].platform`: `string` (required)
- `elsewhere[].sessions[].state`: `string` (required)
  Allowed values: ["signed_in","signed_out","unknown"]
- `elsewhere[].their_directory`: `string` (required)
  The Chrome profile folder on the other computer (a folder name, never a path).
- `host`: `string` (required)
- `ok`: `any` (required)
- `suggestions`: `array of object` (required)
- `suggestions[].account`: `string | null` (required)
- `suggestions[].directory`: `string | null` (required)
- `suggestions[].display_name`: `string | null` (required)
- `suggestions[].identity`: `string | null` (required)
  Whether the mapped directory still shows the expected account (ok, drift, missing or unknown); null when unmapped.
- `suggestions[].mapped`: `boolean` (required)
- `suggestions[].note`: `string | null` (required)
- `suggestions[].profile`: `string` (required)
  The profile's name.
- `suggestions[].profile_id`: `string (uuid)` (required)
  The profile's id, its identity; the name can change, the id never does.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeSuggestResponse`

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

**Variant:** ChromeSuggestResponse

- `data_dir`: `string` (required)
- `elsewhere`: `array of object`
  The Chrome profile mappings the same person registered on their other computers, as those
  computers last reported them to their Blowhorn account, read-only: a profile is never mapped
  from another computer's Chrome profile. Each lists the sign-ins that computer reported under
  the mapping. Present only when this computer is registered with the account in the
  organization and the read answered.
- `elsewhere[].directory`: `string | null` (required)
  The one Chrome profile on this computer whose name matches the other computer's, a candidate to map with chrome map once the person confirms it; null when there is not exactly one.
- `elsewhere[].display_name`: `string | null` (required)
  The name Chrome shows for that profile on the other computer; null when it reported none.
- `elsewhere[].host`: `string | null` (required)
  The other computer's name.
- `elsewhere[].host_status`: `string` (required)
  The other computer's connection status (connected, disconnected, ...).
- `elsewhere[].is_default`: `boolean` (required)
  Whether it is the profile's default mapping (every platform no other mapping of the profile names).
- `elsewhere[].mapped_here`: `boolean` (required)
  Whether the profile already has a Chrome profile mapped on this computer.
- `elsewhere[].platforms`: `array of string` (required)
  The platforms the mapping serves; empty for the profile's default mapping.
- `elsewhere[].profile`: `string` (required)
  The Blowhorn profile the other computer maps, by its name here when it is one of this organization's profiles.
- `elsewhere[].profile_id`: `string` (required)
  The Blowhorn profile's id, the same on every computer.
- `elsewhere[].reported_at`: `string | null` (required)
  When the other computer last reported its mappings, by your Blowhorn account's clock.
- `elsewhere[].sessions`: `array of object` (required)
  The sign-ins the other computer reported under this mapping.
- `elsewhere[].sessions[].handle`: `string | null` (required)
  The account's handle on the platform, without a leading @; null when the other computer did not read one.
- `elsewhere[].sessions[].last_verified_at`: `string` (required)
  When the other computer last checked the sign-in, by its own clock.
- `elsewhere[].sessions[].platform`: `string` (required)
- `elsewhere[].sessions[].state`: `string` (required)
  Allowed values: ["signed_in","signed_out","unknown"]
- `elsewhere[].their_directory`: `string` (required)
  The Chrome profile folder on the other computer (a folder name, never a path).
- `host`: `string` (required)
- `ok`: `any` (required)
- `suggestions`: `array of object` (required)
- `suggestions[].account`: `string | null` (required)
- `suggestions[].directory`: `string | null` (required)
- `suggestions[].display_name`: `string | null` (required)
- `suggestions[].identity`: `string | null` (required)
  Whether the mapped directory still shows the expected account (ok, drift, missing or unknown); null when unmapped.
- `suggestions[].mapped`: `boolean` (required)
- `suggestions[].note`: `string | null` (required)
- `suggestions[].profile`: `string` (required)
  The profile's name.
- `suggestions[].profile_id`: `string (uuid)` (required)
  The profile's id, its identity; the name can change, the id never does.

### POST /cli/chrome/unmap

Remove one of a Blowhorn profile's Chrome profile mappings on this machine. Name the Chrome profile directory when the profile has more than one mapped here; with one, it may be left out. Chrome is not read and nothing under its directory is touched: only the row in this machine's mapping file goes, so a mapping can be removed when 'Local State' is missing or unreadable. A profile with no mapping on this machine, or several and no directory named, is a one-sentence refusal and exit 1; with --dry-run the command says what would be removed and removes nothing.

Remove one of a Blowhorn profile's Chrome profile mappings on this machine. Name the Chrome profile directory when the profile has more than one mapped here; with one, it may be left out. Chrome is not read and nothing under its directory is touched: only the row in this machine's mapping file goes, so a mapping can be removed when 'Local State' is missing or unreadable. A profile with no mapping on this machine, or several and no directory named, is a one-sentence refusal and exit 1; with --dry-run the command says what would be removed and removes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn chrome unmap`, one property per parameter.

**Schema:** `ChromeUnmapRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `directory`: `string`
  The Chrome profile directory to unmap, as 'blowhorn chrome profiles' prints it; needed only when the profile has more than one mapped on this machine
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
  Emit the report as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `name`: `string` (required)
  The Blowhorn profile, as the store's profiles name it (company)
- `pace`: `string`
  Accepted by 'blowhorn chrome unmap' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn chrome': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn chrome unmap' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The one mapping chrome unmap removed from this machine, or, with --dry-run, would remove. A profile with several mappings names the directory to unmap.

**Schema:** `ChromeUnmapResponse`

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
- `ok`: `boolean` (required)
- `removed`: `object` (required)
- `removed.account`: `string` (required)
- `removed.created_at`: `string | null` (required)
- `removed.directory`: `string` (required)
- `removed.display_name`: `string` (required)
- `removed.host`: `string` (required)
- `removed.platforms`: `array of string` (required)
- `removed.profile`: `string` (required)
- `removed.subject_id`: `string` (required)
- `removed.updated_at`: `string | null` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ChromeUnmapResponse`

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

**Variant:** ChromeUnmapResponse

- `dry_run`: `boolean` (required)
- `host`: `string` (required)
- `ok`: `boolean` (required)
- `removed`: `object` (required)
- `removed.account`: `string` (required)
- `removed.created_at`: `string | null` (required)
- `removed.directory`: `string` (required)
- `removed.display_name`: `string` (required)
- `removed.host`: `string` (required)
- `removed.platforms`: `array of string` (required)
- `removed.profile`: `string` (required)
- `removed.subject_id`: `string` (required)
- `removed.updated_at`: `string | null` (required)

