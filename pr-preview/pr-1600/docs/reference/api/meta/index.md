# Meta API reference

> The Meta operations Blowhorn defines, with their request fields and responses.

These are the Meta operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Meta

### POST /cli/classify-url

Say what a link is, by the platform rules the engine keeps: 'post' when it names an existing post or comment on a supported platform, with the verbs that platform takes ('respond', 'amplify'); 'page' for any other web link, with the platform whose site it is on; 'none' for anything that is not a web link. The desktop app's drop reads this to choose its sheet. It reads the link text only: it opens no browser, signs in to nothing and writes nothing.

Say what a link is, by the platform rules the engine keeps: 'post' when it names an existing post or comment on a supported platform, with the verbs that platform takes ('respond', 'amplify'); 'page' for any other web link, with the platform whose site it is on; 'none' for anything that is not a web link. The desktop app's drop reads this to choose its sheet. It reads the link text only: it opens no browser, signs in to nothing and writes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn classify-url`, one property per parameter.

**Schema:** `ClassifyUrlRequest`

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
  Emit the classification as JSON with a stable shape, for a script or the desktop app
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn classify-url' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn classify-url': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn classify-url' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `url`: `string` (required)
  The link to classify
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints, for one link, what it is: `post` (an existing post or comment on a supported platform,
with the verbs it takes), `page` (any other web link) or `none` (not a web link). Nothing is
opened, signed in to or written; the classification reads the link text by the engine's own
platform rules (`engine/blowhorn/url_classify.py`).

**Schema:** `ClassifyUrlResponse`

- `kind`: `string` (required)
  post (engage with it), page (a new order that uses the page) or none (not a web link).
  Allowed values: ["post","page","none"]
- `ok`: `any` (required)
- `platform`: `string | null` (required)
  The platform the link names, or null when it names none.
  Allowed values: ["linkedin","x","reddit","bluesky","slack","github","hn",null]
- `url`: `string` (required)
  The link as it was given, trimmed.
- `verbs`: `array of string` (required)
  The engage verbs a post takes, in the order the sheet offers them; empty for a page and for a platform with none.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ClassifyUrlResponse`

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

**Variant:** ClassifyUrlResponse

- `kind`: `string` (required)
  post (engage with it), page (a new order that uses the page) or none (not a web link).
  Allowed values: ["post","page","none"]
- `ok`: `any` (required)
- `platform`: `string | null` (required)
  The platform the link names, or null when it names none.
  Allowed values: ["linkedin","x","reddit","bluesky","slack","github","hn",null]
- `url`: `string` (required)
  The link as it was given, trimmed.
- `verbs`: `array of string` (required)
  The engage verbs a post takes, in the order the sheet offers them; empty for a page and for a platform with none.

### POST /cli/setup

Set up Blowhorn on this computer, safely and repeatably. Each step checks first and changes only what is missing or stale, so running it again is safe; every line says ok (already in place), changed (written by this run), planned, declined, todo (needs you) or failed. It checks that blowhorn is on PATH, lists your Chrome profiles from Chrome's Local State file, writes the Chrome extension's native-messaging host when it is missing or stale, adds the marked PATH block to your shell startup files (~/.zshrc, ~/.bashrc, ~/.config/fish/config.fish) when it is missing, so new terminals find blowhorn in ~/.local/bin, and checks your Blowhorn sign-in. Before it writes the native host it says, in plain language, which Chrome profiles the file reaches and asks; the PATH block is asked about the same way; --yes answers yes for a script, and --dry-run writes nothing. With --json, or with no terminal to ask in, nobody is asked: it writes nothing and reports planned. It never starts, opens or attaches to Chrome and installs no extension. It ends with what is left for you: sign in, install the extension from the Chrome Web Store, check it answers, and get the app from blowhorn.ai/download. --json prints the same as one object.

Set up Blowhorn on this computer, safely and repeatably. Each step checks first and changes only what is missing or stale, so running it again is safe; every line says ok (already in place), changed (written by this run), planned, declined, todo (needs you) or failed. It checks that blowhorn is on PATH, lists your Chrome profiles from Chrome's Local State file, writes the Chrome extension's native-messaging host when it is missing or stale, adds the marked PATH block to your shell startup files (~/.zshrc, ~/.bashrc, ~/.config/fish/config.fish) when it is missing, so new terminals find blowhorn in ~/.local/bin, and checks your Blowhorn sign-in. Before it writes the native host it says, in plain language, which Chrome profiles the file reaches and asks; the PATH block is asked about the same way; --yes answers yes for a script, and --dry-run writes nothing. With --json, or with no terminal to ask in, nobody is asked: it writes nothing and reports planned. It never starts, opens or attaches to Chrome and installs no extension. It ends with what is left for you: sign in, install the extension from the Chrome Web Store, check it answers, and get the app from blowhorn.ai/download. --json prints the same as one object.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn setup`, one property per parameter.

**Schema:** `SetupRequest`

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
  Print the result as one JSON object: steps, profiles, changed, already_ok and next_steps.
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn setup' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn setup': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn setup' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `yes`: `boolean`
  Agree to the writes setup asks about (the Chrome native host, the PATH block) without being asked, for a script or the desktop app.
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What setup did or would do, step by step. It carries no ok key; the exit code is 1 when any step failed and the same object is still printed.

**Schema:** `SetupResponse`

- `already_ok`: `array of string` (required)
  Names of the steps whose state is ok.
- `changed`: `array of string` (required)
  Names of the steps whose state is changed.
- `next_steps`: `array of string` (required)
- `profiles`: `array of string` (required)
  Chrome profiles detected, labelled by name and directory. These are real people's names; never commit real output.
- `steps`: `array of object` (required)
- `steps[].detail`: `string` (required)
- `steps[].name`: `string` (required)
- `steps[].state`: `string` (required)
  Allowed values: ["ok","changed","planned","declined","todo","failed"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, SetupResponse`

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

**Variant:** SetupResponse

- `already_ok`: `array of string` (required)
  Names of the steps whose state is ok.
- `changed`: `array of string` (required)
  Names of the steps whose state is changed.
- `next_steps`: `array of string` (required)
- `profiles`: `array of string` (required)
  Chrome profiles detected, labelled by name and directory. These are real people's names; never commit real output.
- `steps`: `array of object` (required)
- `steps[].detail`: `string` (required)
- `steps[].name`: `string` (required)
- `steps[].state`: `string` (required)
  Allowed values: ["ok","changed","planned","declined","todo","failed"]

### POST /cli/uninstall

Remove Blowhorn from this machine: the background service (the ai.blowhorn.service LaunchAgent, booted out and its file removed), the Chrome native host (the com.blowhorn.chrome_extension manifest, its launcher under ~/Library/Application Support/Blowhorn, and the every-profile install entries 'chrome extension-install --all-profiles' wrote), the ~/.local/bin/blowhorn launcher tools/install.sh wrote (a launcher without the installer's marker is kept), the marked PATH block in ~/.zshrc, ~/.bashrc and ~/.config/fish/config.fish (only the block comes out; the rest of each file stays), /Applications/Blowhorn.app (the bundle first unregisters its own Login Items entries - open at login and the background service - through its --unregister-login-items; a bundle too old to have it is reported not unregistered, naming System Settings > General > Login Items as the step left to you), and the checkout's venv/ (--venv-dir, else BLOWHORN_VENV_DIR, else <checkout>/venv, removed only when it holds pyvenv.cfg), node_modules/, desktop/node_modules/ and data/logs/. Every item is reported as removed, not present, not checked, kept, not unregistered or failed, in that order; a failed or not-unregistered item is reported and the run goes on, exiting 1 at the end. The sign-in on this machine (the Keychain item, the account record, and the guided setup progress) is removed on every uninstall. Local data is kept and named -- the store connection file an older version wrote (no longer read), the desktop app's state, Blowhorn's own Chrome trees and the checkout's data/cache/, data/accounts/ and data/machine/ (each account's runtime state) -- unless --purge is given, which removes them after you type 'purge' at the prompt (or pass --yes, which --json needs); your Blowhorn account is never touched. Nothing under a Chrome profile is read or written: nobody is signed out of Chrome, Google Chrome stays installed, and the extension stays on the Chrome Web Store. Refused by name, in a dry run too, while a scheduler tick, a service pass, an extension run, Blowhorn.app, a desktop app started from this checkout or, with --purge, a Chrome on ~/.blowhorn is running, and while a write-back spool this run removes (under the checkout's data/logs/, or the app's state under --purge) holds run records that have not reached the shared store (run 'blowhorn store --replay-spool' first, or pass --discard-unsynced-runs when the store will never be reachable again); a spool in any other log directory is left in place and named with its count. --dry-run lists every item and removes nothing. ./tools/uninstall.sh at the checkout root runs the same command from the built binary, with no venv, once the venv is gone. --from-trash is the run the app makes on itself after you drag it to the Trash, before the Trash is emptied: purge scope is forced, the bundle is looked for in ~/.Trash as well as /Applications and removing it takes it out of the Trash, and the Login Items entry of a bundle that is already gone is reported instead of failing the run. macOS only; Linux and any other platform are refused by name.

Remove Blowhorn from this machine: the background service (the ai.blowhorn.service LaunchAgent, booted out and its file removed), the Chrome native host (the com.blowhorn.chrome_extension manifest, its launcher under ~/Library/Application Support/Blowhorn, and the every-profile install entries 'chrome extension-install --all-profiles' wrote), the ~/.local/bin/blowhorn launcher tools/install.sh wrote (a launcher without the installer's marker is kept), the marked PATH block in ~/.zshrc, ~/.bashrc and ~/.config/fish/config.fish (only the block comes out; the rest of each file stays), /Applications/Blowhorn.app (the bundle first unregisters its own Login Items entries - open at login and the background service - through its --unregister-login-items; a bundle too old to have it is reported not unregistered, naming System Settings > General > Login Items as the step left to you), and the checkout's venv/ (--venv-dir, else BLOWHORN_VENV_DIR, else <checkout>/venv, removed only when it holds pyvenv.cfg), node_modules/, desktop/node_modules/ and data/logs/. Every item is reported as removed, not present, not checked, kept, not unregistered or failed, in that order; a failed or not-unregistered item is reported and the run goes on, exiting 1 at the end. The sign-in on this machine (the Keychain item, the account record, and the guided setup progress) is removed on every uninstall. Local data is kept and named -- the store connection file an older version wrote (no longer read), the desktop app's state, Blowhorn's own Chrome trees and the checkout's data/cache/, data/accounts/ and data/machine/ (each account's runtime state) -- unless --purge is given, which removes them after you type 'purge' at the prompt (or pass --yes, which --json needs); your Blowhorn account is never touched. Nothing under a Chrome profile is read or written: nobody is signed out of Chrome, Google Chrome stays installed, and the extension stays on the Chrome Web Store. Refused by name, in a dry run too, while a scheduler tick, a service pass, an extension run, Blowhorn.app, a desktop app started from this checkout or, with --purge, a Chrome on ~/.blowhorn is running, and while a write-back spool this run removes (under the checkout's data/logs/, or the app's state under --purge) holds run records that have not reached the shared store (run 'blowhorn store --replay-spool' first, or pass --discard-unsynced-runs when the store will never be reachable again); a spool in any other log directory is left in place and named with its count. --dry-run lists every item and removes nothing. ./tools/uninstall.sh at the checkout root runs the same command from the built binary, with no venv, once the venv is gone. --from-trash is the run the app makes on itself after you drag it to the Trash, before the Trash is emptied: purge scope is forced, the bundle is looked for in ~/.Trash as well as /Applications and removing it takes it out of the Trash, and the Login Items entry of a bundle that is already gone is reported instead of failing the run. macOS only; Linux and any other platform are refused by name.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn uninstall`, one property per parameter.

**Schema:** `UninstallRequest`

- `bin_dir`: `string`
  Where tools/install.sh wrote the launchers (its --bin-dir; default ~/.local/bin)
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `discard_unsynced_runs`: `boolean`
  Give up the run records waiting in a write-back spool this run removes (runs/pending-store.ndjson under the checkout's data/logs/, or the app's state under --purge) instead of refusing, when the shared store will never be reachable again; otherwise run 'blowhorn store --replay-spool' first. Asks you to type discard after naming the count of records it deletes (or pass --yes, which --json needs)
  Default: false
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `from_trash`: `boolean`
  The run the app makes on itself after you drag Blowhorn.app to the Trash, before the Trash is emptied: purge scope is forced (everything goes, local data included), the bundle is looked for in ~/.Trash as well as /Applications, removing it takes it out of the Trash, and the Login Items entry of a bundle that is already gone is reported instead of failing the run. Asks you to type purge first (or pass --yes, which --json needs)
  Default: false
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit the report as one JSON object: ok, dry_run, purge, from_trash, refusals, every item with its result, and the kept paths
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn uninstall' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn uninstall': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `purge`: `boolean`
  Also remove local data a plain uninstall keeps: ~/.config/blowhorn (an older version's store.yaml, no longer read), the rest of ~/Library/Application Support/Blowhorn, ~/.blowhorn, the app's per-user Library state, the checkout's data/cache/, data/accounts/ and data/machine/ (each account's runtime state) and the pause file. The sign-in (Keychain item and account record) is removed on every uninstall, with or without this flag. Asks you to type purge first; your Blowhorn account is never touched
  Default: false
- `risk_profile`: `string`
  Accepted by 'blowhorn uninstall' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `venv_dir`: `string`
  A virtualenv left by an older Python-era install; tools/install.sh no longer creates one (default BLOWHORN_VENV_DIR, else <checkout>/venv). Removed only when it holds pyvenv.cfg; the filesystem root, your home directory, the checkout and a directory holding either are refused
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `yes`: `boolean`
  Confirm --purge, --from-trash or --discard-unsynced-runs without the prompt, for a run with no terminal; refused without one of them
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The uninstall report - one object listing each artifact and what happened to it. The same shape is printed on a failed or refused run with ok false and error set; the early refusals (an option combination, an unsupported platform) print only ok false and error (see Problem).

**Schema:** `UninstallResponse`

- `discard_unsynced_runs`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `from_trash`: `boolean` (required)
  True on the --from-trash run the trashed app makes on itself; purge is forced true there.
- `items`: `array of object` (required)
- `items[].action`: `string` (required)
  Allowed values: ["remove","keep","never","manual"]
- `items[].category`: `string` (required)
  account, service, native host, chrome install, launcher, path block, desktop app, checkout, local data or shared store.
- `items[].detail`: `string | null` (required)
- `items[].kind`: `string` (required)
  launchd, file, tree, policy entry, login items, keychain, path block or remote.
- `items[].label`: `string` (required)
- `items[].note`: `string | null` (required)
- `items[].path`: `string | null` (required)
- `items[].present`: `boolean` (required)
- `items[].result`: `string` (required)
  removed, would remove, not present, not checked, skipped, kept, never touched, failed or not unregistered. skipped is a Keychain item left unread because BLOWHORN_KEYCHAIN turns the Keychain off (the detail says one saved before may remain, and the command that removes it); it does not fail the run.
- `kept`: `array of string | null` (required)
  Paths of local data left in place.
- `not_checked`: `array of string` (required)
  Places that could not be read, each naming the file and what was therefore not looked for.
- `ok`: `boolean` (required)
- `platform`: `string` (required)
- `purge`: `boolean` (required)
- `refusals`: `array of string` (required)
  Sentences naming what is in flight; when non-empty nothing runs.
- `store_touched`: `boolean` (required)
  Always false; uninstall never changes the shared store.
- `unsynced_runs_given_up`: `array of object` (required)
- `unsynced_runs_given_up[].count`: `integer` (required)
- `unsynced_runs_given_up[].log_dir`: `string` (required)
- `unsynced_runs_given_up[].path`: `string` (required)
- `unsynced_runs_kept`: `array of object` (required)
- `unsynced_runs_kept[].count`: `integer` (required)
- `unsynced_runs_kept[].log_dir`: `string` (required)
- `unsynced_runs_kept[].path`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, UninstallResponse`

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

**Variant:** UninstallResponse

- `discard_unsynced_runs`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `from_trash`: `boolean` (required)
  True on the --from-trash run the trashed app makes on itself; purge is forced true there.
- `items`: `array of object` (required)
- `items[].action`: `string` (required)
  Allowed values: ["remove","keep","never","manual"]
- `items[].category`: `string` (required)
  account, service, native host, chrome install, launcher, path block, desktop app, checkout, local data or shared store.
- `items[].detail`: `string | null` (required)
- `items[].kind`: `string` (required)
  launchd, file, tree, policy entry, login items, keychain, path block or remote.
- `items[].label`: `string` (required)
- `items[].note`: `string | null` (required)
- `items[].path`: `string | null` (required)
- `items[].present`: `boolean` (required)
- `items[].result`: `string` (required)
  removed, would remove, not present, not checked, skipped, kept, never touched, failed or not unregistered. skipped is a Keychain item left unread because BLOWHORN_KEYCHAIN turns the Keychain off (the detail says one saved before may remain, and the command that removes it); it does not fail the run.
- `kept`: `array of string | null` (required)
  Paths of local data left in place.
- `not_checked`: `array of string` (required)
  Places that could not be read, each naming the file and what was therefore not looked for.
- `ok`: `boolean` (required)
- `platform`: `string` (required)
- `purge`: `boolean` (required)
- `refusals`: `array of string` (required)
  Sentences naming what is in flight; when non-empty nothing runs.
- `store_touched`: `boolean` (required)
  Always false; uninstall never changes the shared store.
- `unsynced_runs_given_up`: `array of object` (required)
- `unsynced_runs_given_up[].count`: `integer` (required)
- `unsynced_runs_given_up[].log_dir`: `string` (required)
- `unsynced_runs_given_up[].path`: `string` (required)
- `unsynced_runs_kept`: `array of object` (required)
- `unsynced_runs_kept[].count`: `integer` (required)
- `unsynced_runs_kept[].log_dir`: `string` (required)
- `unsynced_runs_kept[].path`: `string` (required)

### POST /cli/upgrade

Carry this Mac's local data from an earlier home into this one. It carries profiles, analytics history, every run-ledger line (duplicates included), the write-back spool, the pause and the settings you changed. The earlier home is left exactly as it was, nothing already in the new home is overwritten, and a file that differs is kept and named in the report. Browser session folders are never carried. The pause is carried first, so a paused Mac is paused in the new home even if a later part fails. Each completed carry is recorded in upgrades.json in the new home, so it runs once; a carry that fails is not recorded and the next run tries again, adding nothing twice. While a scheduled pass is still running from the earlier home the answer is busy and nothing is touched. The earlier home is found from --source, then from the engine record the app wrote before this launch, then from the previous checkout at ~/code/blowhorn. A folder that belongs to another macOS user is never carried, even when named with --source; the report says so and carries nothing. --dry-run -- including one that comes from your settings -- only plans: the answer is planned, nothing is written, and the upgrade is still due. The desktop app runs this itself at launch; you never need a terminal for it.

Carry this Mac's local data from an earlier home into this one. It carries profiles, analytics history, every run-ledger line (duplicates included), the write-back spool, the pause and the settings you changed. The earlier home is left exactly as it was, nothing already in the new home is overwritten, and a file that differs is kept and named in the report. Browser session folders are never carried. The pause is carried first, so a paused Mac is paused in the new home even if a later part fails. Each completed carry is recorded in upgrades.json in the new home, so it runs once; a carry that fails is not recorded and the next run tries again, adding nothing twice. While a scheduled pass is still running from the earlier home the answer is busy and nothing is touched. The earlier home is found from --source, then from the engine record the app wrote before this launch, then from the previous checkout at ~/code/blowhorn. A folder that belongs to another macOS user is never carried, even when named with --source; the report says so and carries nothing. --dry-run -- including one that comes from your settings -- only plans: the answer is planned, nothing is written, and the upgrade is still due. The desktop app runs this itself at launch; you never need a terminal for it.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn upgrade`, one property per parameter.

**Schema:** `UpgradeRequest`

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
  Emit the report as one JSON object: ok, status (upgraded, planned, current, busy or failed), dry_run, target, source, a one-line summary, and one entry per step with its counts and any files kept
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn upgrade' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn upgrade': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn upgrade' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `source`: `string`
  The earlier version's home to carry data from; without it the engine record from before this launch is read, then the previous checkout at ~/code/blowhorn
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The upgrade report: whether this Mac's local data was carried from an earlier version's home into the home this version uses, and what each step carried. The same shape is printed on a busy or failed run with ok false and error set (a busy or failed status is read from status, here and in details on the desktop runner's failure shape).

**Schema:** `UpgradeResponse`

- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `ok`: `boolean` (required)
- `source`: `string | null` (required)
  The earlier home data was carried from, or null when none was found.
- `status`: `string` (required)
  upgraded (steps applied and recorded), planned (a dry run: nothing written, the upgrade is still due), current (nothing to carry), busy (a pass is running from the earlier home; nothing was touched), failed (a step failed or the record would not parse; nothing was recorded for the failed step).
  Allowed values: ["upgraded","planned","current","busy","failed"]
- `steps`: `array of object` (required)
- `steps[].counts`: `object`
  What the step carried, by kind (pause, analytics_files, ledger_lines, spool_lines, settings).
- `steps[].id`: `string` (required)
- `steps[].kept`: `array of string`
  Target files that already held different bytes -- kept, never overwritten, and named.
- `steps[].layout`: `string`
  The earlier home's layout (root for analytics at its root, data for it under data/).
  Allowed values: ["root","data"]
- `steps[].notes`: `array of string`
- `steps[].reason`: `string`
  Why a not-run step did not run.
- `steps[].source`: `string`
- `steps[].status`: `string` (required)
  not-run when the earlier home was refused (it belongs to another macOS user); reason says why and nothing was carried.
  Allowed values: ["applied","planned","already-applied","not-run"]
- `summary`: `string` (required)
  One line saying what happened, for a notification or a status row.
- `target`: `string` (required)
  The home data was carried into (the home whose .blowhorn.yaml the run resolved).

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, UpgradeResponse`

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

**Variant:** UpgradeResponse

- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `ok`: `boolean` (required)
- `source`: `string | null` (required)
  The earlier home data was carried from, or null when none was found.
- `status`: `string` (required)
  upgraded (steps applied and recorded), planned (a dry run: nothing written, the upgrade is still due), current (nothing to carry), busy (a pass is running from the earlier home; nothing was touched), failed (a step failed or the record would not parse; nothing was recorded for the failed step).
  Allowed values: ["upgraded","planned","current","busy","failed"]
- `steps`: `array of object` (required)
- `steps[].counts`: `object`
  What the step carried, by kind (pause, analytics_files, ledger_lines, spool_lines, settings).
- `steps[].id`: `string` (required)
- `steps[].kept`: `array of string`
  Target files that already held different bytes -- kept, never overwritten, and named.
- `steps[].layout`: `string`
  The earlier home's layout (root for analytics at its root, data for it under data/).
  Allowed values: ["root","data"]
- `steps[].notes`: `array of string`
- `steps[].reason`: `string`
  Why a not-run step did not run.
- `steps[].source`: `string`
- `steps[].status`: `string` (required)
  not-run when the earlier home was refused (it belongs to another macOS user); reason says why and nothing was carried.
  Allowed values: ["applied","planned","already-applied","not-run"]
- `summary`: `string` (required)
  One line saying what happened, for a notification or a status row.
- `target`: `string` (required)
  The home data was carried into (the home whose .blowhorn.yaml the run resolved).

