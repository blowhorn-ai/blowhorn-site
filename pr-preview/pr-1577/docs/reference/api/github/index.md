# Github API reference

> The Github operations Blowhorn defines, with their request fields and responses.

These are the Github operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Github

### POST /cli/github/squatters

Sweep a repository's assigned-but-stalled issues through GitHub's GraphQL API.

Sweep a repository's assigned-but-stalled issues through GitHub's GraphQL API.

For each assignee whose silence -- measured from the later of their assignment date and their last activity (a comment, a linked PR, a status change) -- reaches --nudge-after-days (default 14), the action posts a fixed-template nudge; --warn-after-days (default 7) later with still no reply it posts a final warning; --unassign-after-days (default 7) after that it removes the assignee and posts a closing comment. Issues with an open linked PR from the assignee, blocked or waiting-on-maintainer labels, security labels, or an assignee who is the issue's own author are never bumped. A dry run is the default: without --apply the sweep prints exactly what it would do and writes nothing. Immediately before any write the issue is re-read, so a run never unassigns someone who just became active. No CLI is required: the sweep talks to GitHub's GraphQL API over HTTPS with the store's GitHub token, and a token that is missing or unauthenticated is a hard error, never a silent fallback.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn github squatters`, one property per parameter.

**Schema:** `GithubSquattersRequest`

- `apply`: `boolean`
  Perform the writes: post the nudge, warning, or closing comment and remove the assignment. Without --apply the run is a dry-run preview and writes nothing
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
- `limit`: `integer`
  Maximum open issues examined in the run (default 100)
  Default: 100
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `nudge_after_days`: `integer`
  Days of assignee silence before a nudge is posted (default 14)
  Default: 14
- `pace`: `string`
  Accepted by 'blowhorn github squatters' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn github'. One of: github, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `repo`: `string`
  Repository to sweep, as owner/name
- `risk_profile`: `string`
  Accepted by 'blowhorn github squatters' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `unassign_after_days`: `integer`
  Days after the final warning with still no reply before the assignment is released (default 7)
  Default: 7
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `warn_after_days`: `integer`
  Days after a nudge with still no reply before the final warning (default 7)
  Default: 7

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

