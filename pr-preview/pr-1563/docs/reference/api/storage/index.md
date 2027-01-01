# Storage API reference

> The Storage operations Blowhorn defines, with their request fields and responses.

These are the Storage operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Storage

### POST /cli/storage/connect

Connect a Google Drive account: open your Blowhorn account's Google Drive page in your

Connect a Google Drive account: open your Blowhorn account's Google Drive page in your
browser, where you sign in and allow access. Google's answer goes to your Blowhorn
account, never to this computer. --no-browser prints the address instead of opening
it, and --json opens nothing and prints it as the first line. --wait SECONDS checks every 2 seconds for
the new connection and answers it, or names the timeout (exit 1). --dry-run prints the
address and opens, reads and waits for nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn storage connect`, one property per parameter.

**Schema:** `StorageConnectRequest`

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
- `kind`: `string` (required)
  The storage to connect: gdrive (Google Drive), the one kind Blowhorn connects today
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `no_browser`: `boolean`
  Print the address instead of opening the browser
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn storage connect' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn storage': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn storage connect' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `wait`: `integer`
  Wait up to SECONDS (0 to 1800) for the connection, checking every 2 seconds; 0, the default, does not wait
  Default: 0

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `storage connect gdrive` prints last. With --json, stdout is a JSON Lines stream, not a
single JSON document: a one-line `{"event": "authorize", "kind": "gdrive", "authorize_url": ...}`
object comes first (not covered here; the desktop app opens its address itself), then this
payload. `outcome` is `dry_run` (nothing opened, read or waited for), `opened` (the browser was
asked to open the address), `printed` (--no-browser or --json: the address was printed for the
caller to open) or `connected` (--wait saw a new connected Google Drive connection, which
`connection` is). A wait that ends with no new connection is a Problem, exit 1. No token is ever
printed: Google's answer goes to your Blowhorn account.

**Schema:** `StorageConnectResponse`

- `authorize_url`: `string` (required)
  Your Blowhorn account's Google Drive authorize address, on the same Blowhorn host every other call uses.
- `connection`: `one of StorageConnection, null` (required)
  The new connection when outcome is connected, else null.
- `dry_run`: `boolean` (required)
- `kind`: `string` (required)
  Allowed values: ["gdrive"]
- `ok`: `any` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run","opened","printed","connected"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StorageConnectResponse`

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

**Variant:** StorageConnectResponse

- `authorize_url`: `string` (required)
  Your Blowhorn account's Google Drive authorize address, on the same Blowhorn host every other call uses.
- `connection`: `one of StorageConnection, null` (required)
  The new connection when outcome is connected, else null.
- `dry_run`: `boolean` (required)
- `kind`: `string` (required)
  Allowed values: ["gdrive"]
- `ok`: `any` (required)
- `outcome`: `string` (required)
  Allowed values: ["dry_run","opened","printed","connected"]

### POST /cli/storage/disconnect

Disconnect one of your Google Drive connections, named by its id: your Blowhorn account

Disconnect one of your Google Drive connections, named by its id: your Blowhorn account
revokes Blowhorn's access with Google and removes the connection. Requires --yes; --dry-run asks nothing and disconnects nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn storage disconnect`, one property per parameter.

**Schema:** `StorageDisconnectRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `connection_id`: `string` (required)
  The connection's id, as storage list prints it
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
  Accepted by 'blowhorn storage disconnect' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn storage': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn storage disconnect' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `yes`: `boolean`
  Confirm the disconnect; without it the command refuses and exits 1
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Whether `storage disconnect` removed the connection (`deleteConnection`: your Blowhorn account
revokes Blowhorn's access with Google, then removes it). With --dry-run nothing is sent and
`disconnected` is false.

**Schema:** `StorageDisconnectResponse`

- `disconnected`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `id`: `string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StorageDisconnectResponse`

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

**Variant:** StorageDisconnectResponse

- `disconnected`: `boolean` (required)
- `dry_run`: `boolean` (required)
- `id`: `string` (required)
- `ok`: `any` (required)

### POST /cli/storage/list

List your Google Drive connections in your Blowhorn account, by email.

List your Google Drive connections in your Blowhorn account, by email.
Each one's id, name, email and state: connected, or needs reconnect when Google no
longer lets Blowhorn in. A connection is yours alone, never a profile's. Needs the
store: unreachable is exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn storage list`, one property per parameter.

**Schema:** `StorageListRequest`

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
  Accepted by 'blowhorn storage list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn storage': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn storage list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Your Google Drive connections in your Blowhorn account (`getConnections` with `kind=gdrive`),
sorted by email, then name, then id. A deleted connection is left out.

**Schema:** `StorageListResponse`

- `connections`: `array of StorageConnection` (required)
- `connections[].created_at`: `string | null` (required)
  When Cloud created the connection (its `createdAt`), or null when it names no time.
- `connections[].email`: `string | null` (required)
  The Google account's email (the connection's `metadata.email`), or null when Cloud names none.
- `connections[].id`: `string` (required)
  The connection's id, the ID `storage rename` and `storage disconnect` take.
- `connections[].kind`: `string` (required)
  The storage the connection reaches; Google Drive is the one kind today.
  Allowed values: ["gdrive"]
- `connections[].name`: `string` (required)
- `connections[].state`: `string` (required)
  Allowed values: ["connected","needs_reconnect"]
- `connections[].status`: `string` (required)
  Cloud's own status word for the connection, as it answered it.
- `count`: `integer` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StorageListResponse`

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

**Variant:** StorageListResponse

- `connections`: `array of StorageConnection` (required)
- `connections[].created_at`: `string | null` (required)
  When Cloud created the connection (its `createdAt`), or null when it names no time.
- `connections[].email`: `string | null` (required)
  The Google account's email (the connection's `metadata.email`), or null when Cloud names none.
- `connections[].id`: `string` (required)
  The connection's id, the ID `storage rename` and `storage disconnect` take.
- `connections[].kind`: `string` (required)
  The storage the connection reaches; Google Drive is the one kind today.
  Allowed values: ["gdrive"]
- `connections[].name`: `string` (required)
- `connections[].state`: `string` (required)
  Allowed values: ["connected","needs_reconnect"]
- `connections[].status`: `string` (required)
  Cloud's own status word for the connection, as it answered it.
- `count`: `integer` (required)
- `ok`: `any` (required)

### POST /cli/storage/rename

Rename one of your Google Drive connections, named by its id (as storage list prints

Rename one of your Google Drive connections, named by its id (as storage list prints
it). Only the name changes. --dry-run says what would change and writes nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn storage rename`, one property per parameter.

**Schema:** `StorageRenameRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `connection_id`: `string` (required)
  The connection's id, as storage list prints it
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
- `name`: `string` (required)
  The connection's new name (1 to 255 characters)
- `pace`: `string`
  Accepted by 'blowhorn storage rename' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn storage': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn storage rename' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The connection after `storage rename` (`updateConnection`, the name alone changed). With
--dry-run nothing is written and `connection` is the connection as it would read, `renamed`
false.

**Schema:** `StorageRenameResponse`

- `connection`: `StorageConnection` (required)
  One of your storage connections in your Blowhorn account, as the `storage` commands print it: a
  Blowhorn connection of kind `gdrive` (meshery/schemas v1beta3 `Connection`, type
  `platform`, subType `gdrive`) projected to what a person needs to tell their Google Drive
  accounts apart. It is yours alone, never a profile's, and carries no secret: Google's token stays
  in your Blowhorn account and never reaches this computer. `state` is `connected` for a
  connection Cloud marks connected and `needs_reconnect` for any other live status (Google no
  longer lets Blowhorn in, or Cloud disconnected it); a deleted connection is never listed.
- `connection.created_at`: `string | null` (required)
  When Cloud created the connection (its `createdAt`), or null when it names no time.
- `connection.email`: `string | null` (required)
  The Google account's email (the connection's `metadata.email`), or null when Cloud names none.
- `connection.id`: `string` (required)
  The connection's id, the ID `storage rename` and `storage disconnect` take.
- `connection.kind`: `string` (required)
  The storage the connection reaches; Google Drive is the one kind today.
  Allowed values: ["gdrive"]
- `connection.name`: `string` (required)
- `connection.state`: `string` (required)
  Allowed values: ["connected","needs_reconnect"]
- `connection.status`: `string` (required)
  Cloud's own status word for the connection, as it answered it.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `renamed`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, StorageRenameResponse`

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

**Variant:** StorageRenameResponse

- `connection`: `StorageConnection` (required)
  One of your storage connections in your Blowhorn account, as the `storage` commands print it: a
  Blowhorn connection of kind `gdrive` (meshery/schemas v1beta3 `Connection`, type
  `platform`, subType `gdrive`) projected to what a person needs to tell their Google Drive
  accounts apart. It is yours alone, never a profile's, and carries no secret: Google's token stays
  in your Blowhorn account and never reaches this computer. `state` is `connected` for a
  connection Cloud marks connected and `needs_reconnect` for any other live status (Google no
  longer lets Blowhorn in, or Cloud disconnected it); a deleted connection is never listed.
- `connection.created_at`: `string | null` (required)
  When Cloud created the connection (its `createdAt`), or null when it names no time.
- `connection.email`: `string | null` (required)
  The Google account's email (the connection's `metadata.email`), or null when Cloud names none.
- `connection.id`: `string` (required)
  The connection's id, the ID `storage rename` and `storage disconnect` take.
- `connection.kind`: `string` (required)
  The storage the connection reaches; Google Drive is the one kind today.
  Allowed values: ["gdrive"]
- `connection.name`: `string` (required)
- `connection.state`: `string` (required)
  Allowed values: ["connected","needs_reconnect"]
- `connection.status`: `string` (required)
  Cloud's own status word for the connection, as it answered it.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)
- `renamed`: `boolean` (required)

