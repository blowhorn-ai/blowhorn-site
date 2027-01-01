# Actions API reference

> The Actions operations Blowhorn defines, with their request fields and responses.

These are the Actions operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Actions

### POST /cli/accept

Accept pending LinkedIn connection invitations other people have sent you, one at a time with a randomized pause between each. An invitation LinkedIn flags with its "Take care when connecting" warning is dismissed and skipped, never accepted, and the run carries on; accepts and skips are reported separately, by name. Ignoring or declining an invitation is out of scope - this command only accepts.

Accept pending LinkedIn connection invitations other people have sent you, one at a time with a randomized pause between each. An invitation LinkedIn flags with its "Take care when connecting" warning is dismissed and skipped, never accepted, and the run carries on; accepts and skips are reported separately, by name. Ignoring or declining an invitation is out of scope - this command only accepts.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn accept`, one property per parameter.

**Schema:** `AcceptRequest`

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
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `limit`: `integer`
  Maximum acceptances confirmed in one run. A click is not an acceptance: only an invitation confirmed gone from the received list counts, and an invitation skipped because LinkedIn warned about it never consumes the budget. 0 means no limit (the run stops at the examination ceiling).
  Default: 20
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn accept' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn accept'. One of: linkedin, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn accept --json` prints on exit 0: the received invitations
the run examined as profile URLs, how many it accepted, and how many it
skipped. A row never carries a display name: identity is the profile URL
only, so no person's name lands in a committed artifact. A flagged
invitation ("Take care when connecting") is skipped, never confirmed: the
warning's own confirm control is never clicked. On a dry run `sent` is 0
and `candidates` are the rows a real run would accept; the preview cannot
know which invitation would raise the warning, because LinkedIn raises it
only after Accept is clicked, so a dry run lists every candidate and says
so rather than promising none would be skipped.

**Schema:** `AcceptResponse`

- `accepted`: `integer`
  Invitations confirmed accepted, the same count as `sent`.
- `candidates`: `array of object` (required)
  The received invitations the run examined, as profile URLs, in list order.
- `candidates[].profile_url`: `string (uri)` (required)
  The inviter's LinkedIn profile URL. Never a display name.
- `dry_run`: `boolean` (required)
  True when nothing was clicked and nothing was written.
- `examined`: `integer`
  Rows examined, including rows left unanswered.
- `failed`: `integer`
  Rows whose acceptance failed after the control was clicked.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read. Acceptance records none of its own; the list is empty unless a held row was carried in.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Invitations confirmed accepted. Always 0 on a dry run.
- `skipped`: `integer` (required)
  Rows examined and left unanswered (flagged, stuck, unactionable, unidentifiable, or unreadable).
- `unconfirmed`: `integer`
  Rows clicked whose acceptance could not be confirmed from the list.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AcceptResponse`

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

**Variant:** AcceptResponse

- `accepted`: `integer`
  Invitations confirmed accepted, the same count as `sent`.
- `candidates`: `array of object` (required)
  The received invitations the run examined, as profile URLs, in list order.
- `candidates[].profile_url`: `string (uri)` (required)
  The inviter's LinkedIn profile URL. Never a display name.
- `dry_run`: `boolean` (required)
  True when nothing was clicked and nothing was written.
- `examined`: `integer`
  Rows examined, including rows left unanswered.
- `failed`: `integer`
  Rows whose acceptance failed after the control was clicked.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read. Acceptance records none of its own; the list is empty unless a held row was carried in.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Invitations confirmed accepted. Always 0 on a dry run.
- `skipped`: `integer` (required)
  Rows examined and left unanswered (flagged, stuck, unactionable, unidentifiable, or unreadable).
- `unconfirmed`: `integer`
  Rows clicked whose acceptance could not be confirmed from the list.

### POST /cli/comment

Post LinkedIn, Reddit, or Bluesky comments from scheduled activities or ad-hoc target/message flags.

Post LinkedIn, Reddit, or Bluesky comments from scheduled activities or ad-hoc target/message flags.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn comment`, one property per parameter.

**Schema:** `CommentRequest`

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
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `message`: `string`
  Comment text for ad-hoc mode
- `pace`: `string`
  Pace of the random delays between 'blowhorn comment' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn comment'. One of: bluesky, linkedin, reddit, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `target`: `string`
  LinkedIn, Reddit, or Bluesky post URL for ad-hoc mode (for Slack thread replies, use 'blowhorn post --target ...' instead)
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

### POST /cli/communities

List the subreddits a profile's Reddit account has joined, as kept on this computer. Without --refresh it reads only the kept list and opens no browser; with --refresh it reads the list from Reddit in the profile's own Chrome and keeps it. Read-only: nothing is ever posted or joined. Needs the Read Reddit permission, and --refresh also needs the reddit_reading setting on.

List the subreddits a profile's Reddit account has joined, as kept on this computer. Without --refresh it reads only the kept list and opens no browser; with --refresh it reads the list from Reddit in the profile's own Chrome and keeps it. Read-only: nothing is ever posted or joined. Needs the Read Reddit permission, and --refresh also needs the reddit_reading setting on.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn communities`, one property per parameter.

**Schema:** `CommunitiesRequest`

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
  Write one JSON document instead of the text: the kept list with when and as which Reddit account it was read, and why a refresh stopped
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn communities' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn communities': reddit, the only platform it reads
- `profile`: `string`
  The one profile whose joined subreddits to list, by name
- `refresh`: `boolean`
  Read the list again from Reddit in the profile's own Chrome, and keep it. Needs defaults.reddit_reading on. Without it the command reads only the list kept on this computer and opens no browser
  Default: false
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn communities --json` writes: the subreddits the profile's Reddit account has joined, as last kept on this computer, with when and as which Reddit account they were read, and why a refresh read nothing or stopped. The list is null when none is kept, or when the kept one was read as another Reddit account than the profile's recorded one (`account_changed`). A refresh that fails or is held leaves the kept list as it was. The exit code is unchanged by --json. Written by engine/rust/cli/src/native/communities.rs.

**Schema:** `CommunitiesResponse`

- `account_changed`: `boolean` (required)
  True when a list is kept but was read as a different Reddit account than the profile's recorded one, so it is not shown.
- `dry_run`: `boolean` (required)
  True when --dry-run was given, which opens no browser and keeps nothing.
- `failures`: `array of object` (required)
  What stopped the run, by the stable cause words a Reddit search uses (sign_in_needed, challenge, rate_limited, platform_refused, missing_credential, missing_permission, store_unavailable, local_state_unavailable).
- `failures[].cause`: `string` (required)
- `failures[].message`: `string` (required)
- `held`: `string | null` (required)
  Why the run read nothing from Reddit on purpose, in plain words; null when it was not held.
- `list`: `any of null, object` (required)
  The kept list; null when none is kept or it is not shown.
- `ok`: `boolean` (required)
  True when nothing failed. A refresh held on purpose (a spent day, a stop asked for) is not a failure.
- `platform`: `string` (required)
  Always `reddit`.
- `profile`: `string` (required)
- `refreshed`: `boolean` (required)
  True when this run read the list from Reddit and kept it.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, CommunitiesResponse`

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

**Variant:** CommunitiesResponse

- `account_changed`: `boolean` (required)
  True when a list is kept but was read as a different Reddit account than the profile's recorded one, so it is not shown.
- `dry_run`: `boolean` (required)
  True when --dry-run was given, which opens no browser and keeps nothing.
- `failures`: `array of object` (required)
  What stopped the run, by the stable cause words a Reddit search uses (sign_in_needed, challenge, rate_limited, platform_refused, missing_credential, missing_permission, store_unavailable, local_state_unavailable).
- `failures[].cause`: `string` (required)
- `failures[].message`: `string` (required)
- `held`: `string | null` (required)
  Why the run read nothing from Reddit on purpose, in plain words; null when it was not held.
- `list`: `any of null, object` (required)
  The kept list; null when none is kept or it is not shown.
- `ok`: `boolean` (required)
  True when nothing failed. A refresh held on purpose (a spent day, a stop asked for) is not a failure.
- `platform`: `string` (required)
  Always `reddit`.
- `profile`: `string` (required)
- `refreshed`: `boolean` (required)
  True when this run read the list from Reddit and kept it.

### POST /cli/find

Search Bluesky, GitHub and Reddit for posts, issues, and pull requests matching a query, with optional date, author, and relevancy filters. Read-only: results are printed and nothing is ever posted. Bluesky and GitHub are searched through their APIs. Reddit is searched in the profile's own signed-in Google Chrome, paced and within daily limits, and only while the reddit_reading setting is on (off by default).

Search Bluesky, GitHub and Reddit for posts, issues, and pull requests matching a query, with optional date, author, and relevancy filters. Read-only: results are printed and nothing is ever posted. Bluesky and GitHub are searched through their APIs. Reddit is searched in the profile's own signed-in Google Chrome, paced and within daily limits, and only while the reddit_reading setting is on (off by default).

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn find`, one property per parameter.

**Schema:** `FindRequest`

- `author`: `string`
  Filter by author handle
- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `domain`: `string`
  Filter by linked domain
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
  Write one JSON document instead of the tables: one batch per platform searched, each with its discussion records, status and failures. Text output is unchanged without this flag.
  Default: false
- `lang`: `string`
  Filter by language code
- `limit`: `integer`
  Max results
  Default: 25
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `mentions`: `string`
  Filter by mentioned account
- `pace`: `string`
  Pace of the random delays between 'blowhorn find' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn find'. One of: bluesky, github, reddit, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `query`: `string` (required)
  Words to search for; quote a phrase to keep it together. Bluesky also takes Lucene syntax
- `repo`: `array of string`
  GitHub only: search only in owner/name repositories (repeatable, or comma-delimited)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `since`: `string`
  Filter posts after date (YYYY-MM-DD)
- `sort`: `string`
  Ranking order: 'top' or 'latest' (default: latest)
- `state`: `string`
  GitHub only: open, closed, or all (default: open)
  Default: "open"
- `subreddit`: `string`
  Reddit only: search one subreddit, by its name or a link to it
- `tag`: `string`
  Filter by hashtag(s), comma-delimited
- `type_`: `string`
  GitHub only: issue, pr, or all (default: all)
  Default: "all"
- `until`: `string`
  Filter posts before date (YYYY-MM-DD)
- `url`: `string`
  Filter by linked URL
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `window`: `string`
  Reddit only, with --sort top: hour, day, week, month, year or all

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn find --json` writes (#2484): one RetrievalBatch per platform searched, in the order the legs ran, the query, whether every leg completed, and one plain sentence naming each leg's outcome. A failed leg does not hide a leg that worked. The exit code is unchanged by --json: a leg that failed is reported here, not in the exit code. Written by engine/rust/core/src/discussion.rs.

**Schema:** `FindResponse`

- `batches`: `array of RetrievalBatch` (required)
- `batches[].failures`: `array of object` (required)
- `batches[].failures[].cause`: `string` (required)
  Why the run failed. missing_permission is a permission your account does not hold, such as Read Reddit; store_unavailable is your Blowhorn account's store; local_state_unavailable is this computer's own state for the run, such as Reddit's daily read count, which could not be read or kept.
  Allowed values: ["missing_credential","missing_permission","sign_in_needed","challenge","rate_limited","platform_refused","unsupported_filter","store_unavailable","local_state_unavailable"]
- `batches[].failures[].message`: `string` (required)
- `batches[].filters`: `object` (required)
  The filters the run applied, by name, as typed. A filter the platform has no equivalent for is refused by name under failures and is not listed.
- `batches[].finished_at`: `string` (required)
- `batches[].held_reason`: `string`
- `batches[].method`: `object` (required)
- `batches[].method.fallback`: `boolean` (required)
  True when the method that ran was a declared fallback of the first choice.
- `batches[].method.id`: `string` (required)
- `batches[].platform`: `string` (required)
- `batches[].profile`: `string` (required)
  The profile the read was made as.
- `batches[].query`: `string` (required)
- `batches[].records`: `array of DiscussionRecord` (required)
- `batches[].records[].author`: `object`
  Only what the source supplied.
- `batches[].records[].body_excerpt`: `string`
  The body cut to 500 characters, with `...` when cut. Not an archive of the thread.
- `batches[].records[].canonical_url`: `string` (required)
- `batches[].records[].community`: `string`
  The repository, subreddit, channel or equivalent container.
- `batches[].records[].created_at`: `string`
- `batches[].records[].engagement`: `object`
  Counts the source supplied, named by what the platform means (likes, reposts, replies, comments, score, views).
- `batches[].records[].id`: `string` (required)
  Stable local id, the platform plus the native id when there is one, else the platform plus the canonical URL.
- `batches[].records[].kind`: `string` (required)
  Allowed values: ["post","comment","issue","pull_request","thread"]
- `batches[].records[].native_id`: `string`
  The platform's own id, when the retriever read one.
- `batches[].records[].platform`: `string` (required)
  Platform id from schemas/data/platforms.json.
- `batches[].records[].retrieval`: `object` (required)
- `batches[].records[].retrieved_at`: `string` (required)
  When Blowhorn read this observation (RFC 3339).
- `batches[].records[].title`: `string`
- `batches[].records[].updated_at`: `string`
- `batches[].started_at`: `string` (required)
- `batches[].status`: `string` (required)
  held means nothing more was read on purpose (a dry run, a spent daily budget, a stop you asked for). A batch with a failure is failed, or partial when it kept records, never held.
  Allowed values: ["complete","partial","held","failed"]
- `ok`: `boolean` (required)
  True when every leg completed or was held (a dry run).
- `query`: `string` (required)
- `summary`: `string` (required)
  A sentence naming each leg: for example Partly complete. bluesky 3 found, github failed.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, FindResponse`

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

**Variant:** FindResponse

- `batches`: `array of RetrievalBatch` (required)
- `batches[].failures`: `array of object` (required)
- `batches[].failures[].cause`: `string` (required)
  Why the run failed. missing_permission is a permission your account does not hold, such as Read Reddit; store_unavailable is your Blowhorn account's store; local_state_unavailable is this computer's own state for the run, such as Reddit's daily read count, which could not be read or kept.
  Allowed values: ["missing_credential","missing_permission","sign_in_needed","challenge","rate_limited","platform_refused","unsupported_filter","store_unavailable","local_state_unavailable"]
- `batches[].failures[].message`: `string` (required)
- `batches[].filters`: `object` (required)
  The filters the run applied, by name, as typed. A filter the platform has no equivalent for is refused by name under failures and is not listed.
- `batches[].finished_at`: `string` (required)
- `batches[].held_reason`: `string`
- `batches[].method`: `object` (required)
- `batches[].method.fallback`: `boolean` (required)
  True when the method that ran was a declared fallback of the first choice.
- `batches[].method.id`: `string` (required)
- `batches[].platform`: `string` (required)
- `batches[].profile`: `string` (required)
  The profile the read was made as.
- `batches[].query`: `string` (required)
- `batches[].records`: `array of DiscussionRecord` (required)
- `batches[].records[].author`: `object`
  Only what the source supplied.
- `batches[].records[].body_excerpt`: `string`
  The body cut to 500 characters, with `...` when cut. Not an archive of the thread.
- `batches[].records[].canonical_url`: `string` (required)
- `batches[].records[].community`: `string`
  The repository, subreddit, channel or equivalent container.
- `batches[].records[].created_at`: `string`
- `batches[].records[].engagement`: `object`
  Counts the source supplied, named by what the platform means (likes, reposts, replies, comments, score, views).
- `batches[].records[].id`: `string` (required)
  Stable local id, the platform plus the native id when there is one, else the platform plus the canonical URL.
- `batches[].records[].kind`: `string` (required)
  Allowed values: ["post","comment","issue","pull_request","thread"]
- `batches[].records[].native_id`: `string`
  The platform's own id, when the retriever read one.
- `batches[].records[].platform`: `string` (required)
  Platform id from schemas/data/platforms.json.
- `batches[].records[].retrieval`: `object` (required)
- `batches[].records[].retrieved_at`: `string` (required)
  When Blowhorn read this observation (RFC 3339).
- `batches[].records[].title`: `string`
- `batches[].records[].updated_at`: `string`
- `batches[].started_at`: `string` (required)
- `batches[].status`: `string` (required)
  held means nothing more was read on purpose (a dry run, a spent daily budget, a stop you asked for). A batch with a failure is failed, or partial when it kept records, never held.
  Allowed values: ["complete","partial","held","failed"]
- `ok`: `boolean` (required)
  True when every leg completed or was held (a dry run).
- `query`: `string` (required)
- `summary`: `string` (required)
  A sentence naming each leg: for example Partly complete. bluesky 3 found, github failed.

### POST /cli/follow

Follow accounts on X, Bluesky, or GitHub. --limit 0 is target-only mode: the --target handle itself is followed and nothing else. With a positive --limit, --target is only the seed - the run follows up to --limit accounts drawn from that account's follower graph, and never follows the target. GitHub runs over the REST API with no browser, so its --dry-run performs the real follower walk and names exactly who would be followed.

Follow accounts on X, Bluesky, or GitHub. --limit 0 is target-only mode: the --target handle itself is followed and nothing else. With a positive --limit, --target is only the seed - the run follows up to --limit accounts drawn from that account's follower graph, and never follows the target. GitHub runs over the REST API with no browser, so its --dry-run performs the real follower walk and names exactly who would be followed.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn follow`, one property per parameter.

**Schema:** `FollowRequest`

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
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `limit`: `integer`
  Max follows; 0 means target-only mode
  Default: 20
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn follow' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn follow'. One of: bluesky, github, x, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `target`: `string`
  Target account handle (comma-delimited when --limit 0)
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

### POST /cli/invite

Send LinkedIn page-follow invitations to your connections, sourced either by scraping the page's invitation dialog or from a LinkedIn Connections.csv export in the profile's cache folder, data/accounts/<user id>/cache/profiles/<profile id>/ (data/machine/cache/profiles/<profile id>/ when signed out). --limit N bounds the work: at most N candidates are collected and examined, and the number you type is never multiplied, so a run may send fewer than N. Exits non-zero when a run reaches the invite page and confirms none sent, so a session that walks candidates and invites nobody cannot pass for a successful one - including a run that clicked Invite and confirmed nothing, whatever stopped it, so a spent credit budget can never cover for a panel that is not working. Reads the page's own monthly invite-credit budget and never attempts more invitations than there are credits, reporting the shortfall instead; a budget it cannot read is reported as unknown and bounds nothing, so an unreadable one never blocks a run. --dry-run walks your connections list for real and prints the name and profile URL of everyone a real run would take to the invite page, then stops: the invite page is never opened, nothing is selected or sent, and no state file is written. The preview reports that same credit budget and how many of the people it found actually fit in it, read off the admin dashboard with the panel-opening query stripped so previewing never opens the panel. It needs --page, because the preview filters out people already recorded in that page's ledger, and it exits non-zero when sourcing failed rather than reporting an empty list as success. Once Invite was clicked for someone and nothing read afterwards says whether it went out, that person is held: recorded as clicked, outcome not read, never invited again by any run, and listed at the start of every run until you settle them with --requeue URL or --dismiss URL (--held lists them; all three open no browser and need --page).

Send LinkedIn page-follow invitations to your connections, sourced either by scraping the page's invitation dialog or from a LinkedIn Connections.csv export in the profile's cache folder, data/accounts/<user id>/cache/profiles/<profile id>/ (data/machine/cache/profiles/<profile id>/ when signed out). --limit N bounds the work: at most N candidates are collected and examined, and the number you type is never multiplied, so a run may send fewer than N. Exits non-zero when a run reaches the invite page and confirms none sent, so a session that walks candidates and invites nobody cannot pass for a successful one - including a run that clicked Invite and confirmed nothing, whatever stopped it, so a spent credit budget can never cover for a panel that is not working. Reads the page's own monthly invite-credit budget and never attempts more invitations than there are credits, reporting the shortfall instead; a budget it cannot read is reported as unknown and bounds nothing, so an unreadable one never blocks a run. --dry-run walks your connections list for real and prints the name and profile URL of everyone a real run would take to the invite page, then stops: the invite page is never opened, nothing is selected or sent, and no state file is written. The preview reports that same credit budget and how many of the people it found actually fit in it, read off the admin dashboard with the panel-opening query stripped so previewing never opens the panel. It needs --page, because the preview filters out people already recorded in that page's ledger, and it exits non-zero when sourcing failed rather than reporting an empty list as success. Once Invite was clicked for someone and nothing read afterwards says whether it went out, that person is held: recorded as clicked, outcome not read, never invited again by any run, and listed at the start of every run until you settle them with --requeue URL or --dismiss URL (--held lists them; all three open no browser and need --page).

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn invite`, one property per parameter.

**Schema:** `InviteRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dismiss`: `string`
  Held mode: dismiss one held person by profile URL, because it went out or you do not want them tried again. Drops the note so the entry reads as processed and no run contacts them again. Never touches an entry recorded as sent; opens no browser; --dry-run only previews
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
- `held`: `boolean`
  Held mode: list the people this command holds as clicked, outcome not read (the sending control was clicked for them and nothing read afterwards says whether it went out), with their URL and the day they were recorded. Reads the ledger only; opens no browser and changes nothing. Every real run and dry run prints the same list first
  Default: false
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `limit`: `integer`
  Maximum candidates this run collects and examines on the invite page (e.g. --limit 20 walks 20, never more); each one that can be invited is invited, so a run may send fewer than the limit. 0 is the stop-on-invited sentinel, which examines at most 49
  Default: 20
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn invite' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `page`: `string`
  Page ID/name (1/2/3, or the name of the page), or a LinkedIn company or showcase admin URL
- `platform`: `string`
  Platform scope for 'blowhorn invite'. One of: linkedin, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `requeue`: `string`
  Held mode: re-queue one held person by profile URL after checking LinkedIn's own record that nothing went out. Removes their held ledger entry, so the next run treats them as a candidate again. Never touches an entry recorded as sent; opens no browser; --dry-run only previews
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `source`: `string`
  Invitation source
  Default: "scrape"
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn invite --json` prints on exit 0: the rows the run examined
as profile URLs, how many invitations it sent, how many rows it skipped,
and the rows it holds. A row never carries a display name: identity is the
profile URL only, so no person's name lands in a committed artifact. On a
dry run `sent` is 0 and `candidates` are the rows a real run would take to
the invite page; the invite page itself is never opened. `credits` is the
monthly invite-credit budget read off the dashboard, or null when it was
not read (the CSV source opens no browser).

**Schema:** `InviteResponse`

- `candidates`: `array of object` (required)
  The rows the run examined, as profile URLs, in the order it examined them.
- `candidates[].profile_url`: `string (uri)` (required)
  The candidate's LinkedIn profile URL. Never a display name.
- `credits`: `one of null, object`
  The monthly invite-credit budget, or null when it was not read.
- `dry_run`: `boolean` (required)
  True when nothing was sent and nothing was written.
- `examined`: `integer`
  Rows examined, including rows that yielded no invitation.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read, listed before the run did anything and never retried.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Invitations confirmed sent. Always 0 on a dry run.
- `skipped`: `integer` (required)
  Rows examined that yielded no invitation (already invited, already following, disabled, or unresolvable).
- `unresolved`: `integer`
  Candidates the run could not resolve to a single row on the invite page.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, InviteResponse`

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

**Variant:** InviteResponse

- `candidates`: `array of object` (required)
  The rows the run examined, as profile URLs, in the order it examined them.
- `candidates[].profile_url`: `string (uri)` (required)
  The candidate's LinkedIn profile URL. Never a display name.
- `credits`: `one of null, object`
  The monthly invite-credit budget, or null when it was not read.
- `dry_run`: `boolean` (required)
  True when nothing was sent and nothing was written.
- `examined`: `integer`
  Rows examined, including rows that yielded no invitation.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read, listed before the run did anything and never retried.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Invitations confirmed sent. Always 0 on a dry run.
- `skipped`: `integer` (required)
  Rows examined that yielded no invitation (already invited, already following, disabled, or unresolvable).
- `unresolved`: `integer`
  Candidates the run could not resolve to a single row on the invite page.

### POST /cli/post

Publish pending posts or amplify existing content across supported platforms. GitHub is the one platform 'blowhorn post' cannot publish to: it is amplify-only, so '--platform github' needs an issue or pull-request URL (from --amplify or a github activity's 'Amplify' column) and refuses without one. That amplification adds all five uplifting reactions -- +1, laugh, hooray, heart, rocket -- to the target from every selected profile under its own GH_TOKEN, over the REST API with no browser, and re-running it adds none of them twice. With --payload-stdin it is a dry fire instead: one order that is not saved, read on stdin, is walked through the same dry run as far as the platform's final click, and nothing is posted or written to your Blowhorn account. A YouTube Studio upload that stops after the file is attached leaves a private draft; the next post of that same row is held and the file is not attached again until you delete or finish the draft in YouTube Studio and run with --resolve-studio-draft.

Publish pending posts or amplify existing content across supported platforms. GitHub is the one platform 'blowhorn post' cannot publish to: it is amplify-only, so '--platform github' needs an issue or pull-request URL (from --amplify or a github activity's 'Amplify' column) and refuses without one. That amplification adds all five uplifting reactions -- +1, laugh, hooray, heart, rocket -- to the target from every selected profile under its own GH_TOKEN, over the REST API with no browser, and re-running it adds none of them twice. With --payload-stdin it is a dry fire instead: one order that is not saved, read on stdin, is walked through the same dry run as far as the platform's final click, and nothing is posted or written to your Blowhorn account. A YouTube Studio upload that stops after the file is attached leaves a private draft; the next post of that same row is held and the file is not attached again until you delete or finish the draft in YouTube Studio and run with --resolve-studio-draft.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn post`, one property per parameter.

**Schema:** `PostRequest`

- `amplify`: `string`
  URL of existing content to amplify instead of publishing something new. Overrides the activity's 'Amplify' column for this run. LinkedIn repost, X retweet/quote, Reddit upvote, Bluesky repost, GitHub reactions. On GitHub it names an issue or pull request and blowhorn adds all five uplifting reactions to it (+1, laugh, hooray, heart, rocket) from every selected profile under that profile's own GH_TOKEN; re-running adds none of them twice. --platform github REQUIRES a target -- this flag, or a github activity's 'Amplify' column -- because it amplifies only and cannot publish a new GitHub post; it refuses the run rather than doing nothing. Ignored for Slack -- use --target instead; Slack's 'Amplify' column selects the channel/DM/thread target, not an amplified source. Ignored for blog platforms (layer5/meshery).
- `check_queue`: `boolean`
  Show pending posts from the content queue without publishing anything. Honors --platform / --profile / --exclude for filtering. Read-only - does not open a browser, hit a platform API, or invoke 'claude' for blog activities.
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
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `json_output`: `boolean`
  With --payload-stdin, end with the dry fire's result as one JSON object
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `message`: `string`
  Send this text as one ad-hoc Slack message instead of posting from the content queue: no activity is read or marked done. Needs --platform slack, one profile named with --profile (not all, not a list) and --target ('#channel', '@user', a Slack channel link, or a Slack message link for a thread reply -- anything else is refused, never sent to #general); a profile from .blowhorn.yaml or BLOWHORN_PROFILE does not count as named. A link also picks the workspace's credentials. Refused with --check-queue or --amplify. --dry-run says what would be sent and sends nothing.
- `pace`: `string`
  Pace of the random delays between 'blowhorn post' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `payload_stdin`: `boolean`
  Dry fire one order that is not saved: read one content item's values as JSON on stdin (the fields 'content save' takes, naming one Profile and one Platform) and walk it through the dry run as far as the platform's final click, printing each stage as it is reached. Needs --dry-run; --profile and --platform are not read. Writes nothing - no content item, schedule, ledger entry or run record. Hacker News is refused, because its dry run signs in.
  Default: false
- `platform`: `string`
  Platform scope for 'blowhorn post'. One of: bluesky, github, hn, layer5, linkedin, meshery, reddit, slack, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `resolve_studio_draft`: `boolean`
  Clear the leftover YouTube Studio draft record for each pending YouTube upload this post would run, after you have deleted or finished that draft in YouTube Studio. Does not open Chrome, attach a file, or mark the activity done. The next post of the row attaches again.
  Default: false
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `slack_auth`: `string`
  Which Slack credential may send, for one run: 'session' (your captured signed-in web session; the message is yours, with no app attached), 'user-token' (an xoxp- app token for you) or 'bot-token' (an xoxb- bot token), or a comma-delimited list of them tried in order (e.g. 'session,user-token,bot-token'). One value is directive: that credential or a refusal naming why. A token may show the Slack app's attribution. This flag, then BLOWHORN_SLACK_AUTH, then defaults.slack.auth_mode in .blowhorn.yaml, then the built-in, selects it; any other value is refused before anything runs. Dry runs and results name the credential that ran and whether it was a fallback
- `target`: `string`
  Ad-hoc target that overrides the activity's values for this run. Slack: '#channel', '@user', a Slack channel link, or a Slack message link (posts as a thread reply); a link also picks that workspace's credentials. Other platforms: generally leave unset and use the activity's 'Comment on' column for replies. Ignored for blog platforms (layer5/meshery).
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What a dry fire did: `post --dry-run --payload-stdin --json` read one order that is not saved
(one content item's values, naming one profile and one platform) and walked it through the
dry run as far as the platform's final click. `stages` lists each point the walk reached, in
order, as it printed them. Nothing was posted and nothing was written to the store - no
content item, schedule, ledger entry or run record. `post --json` reports nothing else: a
queue run prints text. A refusal (Hacker News, a profile without the credential, a sign-in
that failed) is the failure response, with the stages it reached.

**Schema:** `PostResponse`

- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `platform`: `string` (required)
  The platform walked. Hacker News is refused, because its dry run signs in.
  Allowed values: ["linkedin","x","reddit","slack","bluesky","github","youtube"]
- `posted`: `any` (required)
  Always false. A dry fire never posts.
- `profile`: `string` (required)
  The profile the order was rehearsed as, lowercased.
- `rehearsal`: `any` (required)
- `stages`: `array of object` (required)
- `stages[].detail`: `string` (required)
  The stage in words, as the line printed for it.
- `stages[].stage`: `string` (required)
  `checked` the profile may post there; `browser` its browser profile opened; `signin`
  the session check passed; `api` the platform posts over its API, with no browser;
  `stopped` the platform's own dry run returned, short of composing; `refused` the walk
  ended here, and `detail` says why.
  Allowed values: ["checked","browser","signin","api","stopped","refused"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, PostResponse`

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

**Variant:** PostResponse

- `dry_run`: `any` (required)
- `ok`: `any` (required)
- `platform`: `string` (required)
  The platform walked. Hacker News is refused, because its dry run signs in.
  Allowed values: ["linkedin","x","reddit","slack","bluesky","github","youtube"]
- `posted`: `any` (required)
  Always false. A dry fire never posts.
- `profile`: `string` (required)
  The profile the order was rehearsed as, lowercased.
- `rehearsal`: `any` (required)
- `stages`: `array of object` (required)
- `stages[].detail`: `string` (required)
  The stage in words, as the line printed for it.
- `stages[].stage`: `string` (required)
  `checked` the profile may post there; `browser` its browser profile opened; `signin`
  the session check passed; `api` the platform posts over its API, with no browser;
  `stopped` the platform's own dry run returned, short of composing; `refused` the walk
  ended here, and `detail` says why.
  Allowed values: ["checked","browser","signin","api","stopped","refused"]

### POST /cli/source

Collect people into the store from GitHub or LFX. GitHub lists one audience of one or more repositories (stargazers unless you name another) and stores one row per login. LFX reads one mentorship project's mentee list and upserts the mentees roster. One run names one platform: --repo and --audience belong to GitHub, --project and --start-page belong to LFX. A GitHub run lists the audience with the profile's stored GH_TOKEN. --dry-run lists that audience and writes nothing. Addresses are not printed. An LFX dry run names the list and writes nothing; a real LFX run reads each profile through Chrome. It does not follow, connect, or send mail.

Collect people into the store from GitHub or LFX. GitHub lists one audience of one or more repositories (stargazers unless you name another) and stores one row per login. LFX reads one mentorship project's mentee list and upserts the mentees roster. One run names one platform: --repo and --audience belong to GitHub, --project and --start-page belong to LFX. A GitHub run lists the audience with the profile's stored GH_TOKEN. --dry-run lists that audience and writes nothing. Addresses are not printed. An LFX dry run names the list and writes nothing; a real LFX run reads each profile through Chrome. It does not follow, connect, or send mail.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn source`, one property per parameter.

**Schema:** `SourceRequest`

- `audience`: `string`
  GitHub only: which people to list (default stargazers). One of owner, contributors, forks, stargazers, watchers, subscribers, issues; all is their union and applies only when you type it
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
  Maximum people examined in the run (default: no limit)
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn source' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn source'. One of: github, lfx (any other platform, including 'all', is rejected)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `project`: `string`
  LFX only, required: a project UUID or a mentees URL on mentorship.lfx.linuxfoundation.org
- `repo`: `array of string`
  GitHub only, repeatable: a repository as owner/name. At least one is required
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `start_page`: `integer`
  LFX only: zero-based page to resume from (default 0)
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

### POST /cli/star

Star GitHub repositories. From every selected profile, over the REST API with no browser: --platform github --repo owner/repo, repeatable. Already-starred repositories are counted apart, never re-credited. --dry-run reads each repository's star state for real and names exactly which would be starred, issuing no PUT. A live run exits 0 only when at least one repository was confirmed and every attempted repository was confirmed by at least one profile. Star cannot be scheduled: it stars only the repositories named on the command line.

Star GitHub repositories. From every selected profile, over the REST API with no browser: --platform github --repo owner/repo, repeatable. Already-starred repositories are counted apart, never re-credited. --dry-run reads each repository's star state for real and names exactly which would be starred, issuing no PUT. A live run exits 0 only when at least one repository was confirmed and every attempted repository was confirmed by at least one profile. Star cannot be scheduled: it stars only the repositories named on the command line.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn star`, one property per parameter.

**Schema:** `StarRequest`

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
- `ignore_risk`: `boolean`
  Run this once even if your Risk Profile would hold it (a daily cap, quiet hours, outreach turned off or a pause after a sign-in challenge). Only this run; your Risk Profile stays as it is. A limit the platform itself publishes still applies
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn star' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn star'. One of: github (any other platform, including 'all', is rejected)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `repo`: `array of string`
  GitHub only, repeatable: a repository as owner/name, or a github.com URL for one. At least one is required
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

### POST /cli/unfollow

Unfollow one Bluesky account (--platform bluesky --target <handle>) through the Bluesky API. X unfollow does not run: it is refused before a browser opens until a follow-back badge and a confirmed landing are both read, so no X account is unfollowed or logged as unfollowed. Unfollow cannot be scheduled.

Unfollow one Bluesky account (--platform bluesky --target <handle>) through the Bluesky API. X unfollow does not run: it is refused before a browser opens until a follow-back badge and a confirmed landing are both read, so no X account is unfollowed or logged as unfollowed. Unfollow cannot be scheduled.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn unfollow`, one property per parameter.

**Schema:** `UnfollowRequest`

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
  Accepted and not read: a run unfollows the one --target from each profile
  Default: 20
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn unfollow' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn unfollow'. One of: bluesky (any other platform, including 'all', is rejected)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `target`: `string`
  Bluesky handle to unfollow
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

The command prints human-readable text; it has no --json contract.

**Content type:** `text/plain`

Human-readable stdout from a command that has no --json flag. Its wording is not a contract; parse nothing out of it.

**Schema:** `CliTextOutput`

### POST /cli/watch

Search Bluesky, GitHub and Reddit for a query as one profile, and keep what each run finds on this computer, so the next run lists only what is new. Read-only: nothing is ever posted. Schedule it with 'blowhorn schedule save' to keep watching a topic, and read and mark what it found with 'blowhorn findings'. Reddit is read only while the reddit_reading setting is on, and only when your account holds the Read Reddit permission.

Search Bluesky, GitHub and Reddit for a query as one profile, and keep what each run finds on this computer, so the next run lists only what is new. Read-only: nothing is ever posted. Schedule it with 'blowhorn schedule save' to keep watching a topic, and read and mark what it found with 'blowhorn findings'. Reddit is read only while the reddit_reading setting is on, and only when your account holds the Read Reddit permission.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn watch`, one property per parameter.

**Schema:** `WatchRequest`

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
  Write one JSON document instead of the text: the watch, the run number, and one batch per platform searched with the ids of its new findings.
  Default: false
- `limit`: `integer`
  Max results each platform reads per run
  Default: 25
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Pace of the random delays between 'blowhorn watch' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn watch'. One of: bluesky, github, reddit, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `query`: `string` (required)
  Words to watch for; quote a phrase to keep it together
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `sort`: `string`
  Ranking order (default: latest).
  Allowed values: ["latest","top"]
- `subreddit`: `string`
  Reddit only: search one subreddit, by its name or a link to it
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `window`: `string`
  Reddit only, with --sort top: how far back to read.
  Allowed values: ["hour","day","week","month","year","all"]

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn watch --json` writes: the watch the run belongs to, its run number, and one RetrievalBatch per platform searched, in the order the legs ran, each with the ids of the findings it added to the watch. A leg held before it searched (Reddit reading off, a stop) is a held batch with its reason. The exit code is unchanged by --json. Written by engine/rust/cli/src/native/watch.rs.

**Schema:** `WatchResponse`

- `dry_run`: `boolean` (required)
- `legs`: `array of object` (required)
- `legs[].batch`: `RetrievalBatch` (required)
  What one retriever run returned for one platform (#2484). `find --platform all` returns one batch per leg: a failed leg does not hide the legs that worked, and a good leg does not hide a failed one. Written by engine/rust/core/src/discussion.rs.
- `legs[].batch.failures`: `array of object` (required)
- `legs[].batch.filters`: `object` (required)
  The filters the run applied, by name, as typed. A filter the platform has no equivalent for is refused by name under failures and is not listed.
- `legs[].batch.finished_at`: `string` (required)
- `legs[].batch.held_reason`: `string`
- `legs[].batch.method`: `object` (required)
- `legs[].batch.platform`: `string` (required)
- `legs[].batch.profile`: `string` (required)
  The profile the read was made as.
- `legs[].batch.query`: `string` (required)
- `legs[].batch.records`: `array of DiscussionRecord` (required)
- `legs[].batch.started_at`: `string` (required)
- `legs[].batch.status`: `string` (required)
  held means nothing more was read on purpose (a dry run, a spent daily budget, a stop you asked for). A batch with a failure is failed, or partial when it kept records, never held.
  Allowed values: ["complete","partial","held","failed"]
- `legs[].new`: `array of string` (required)
  The ids of the findings this leg added to the watch, the ids `blowhorn findings` lists.
- `ok`: `boolean` (required)
  True when every leg completed or was held.
- `query`: `string` (required)
- `run`: `integer | null` (required)
  The run's number within the watch; null for a dry run, which keeps nothing.
- `summary`: `string` (required)
  A sentence naming each leg: for example github: 4 read, 1 new; reddit: not run.
- `watch`: `string` (required)
  The watch's key, for `blowhorn findings --watch`. A scheduled watch is `activity-<number>`; one run by hand is `query-` and 12 hexadecimal digits of what it searches for.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, WatchResponse`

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

**Variant:** WatchResponse

- `dry_run`: `boolean` (required)
- `legs`: `array of object` (required)
- `legs[].batch`: `RetrievalBatch` (required)
  What one retriever run returned for one platform (#2484). `find --platform all` returns one batch per leg: a failed leg does not hide the legs that worked, and a good leg does not hide a failed one. Written by engine/rust/core/src/discussion.rs.
- `legs[].batch.failures`: `array of object` (required)
- `legs[].batch.filters`: `object` (required)
  The filters the run applied, by name, as typed. A filter the platform has no equivalent for is refused by name under failures and is not listed.
- `legs[].batch.finished_at`: `string` (required)
- `legs[].batch.held_reason`: `string`
- `legs[].batch.method`: `object` (required)
- `legs[].batch.platform`: `string` (required)
- `legs[].batch.profile`: `string` (required)
  The profile the read was made as.
- `legs[].batch.query`: `string` (required)
- `legs[].batch.records`: `array of DiscussionRecord` (required)
- `legs[].batch.started_at`: `string` (required)
- `legs[].batch.status`: `string` (required)
  held means nothing more was read on purpose (a dry run, a spent daily budget, a stop you asked for). A batch with a failure is failed, or partial when it kept records, never held.
  Allowed values: ["complete","partial","held","failed"]
- `legs[].new`: `array of string` (required)
  The ids of the findings this leg added to the watch, the ids `blowhorn findings` lists.
- `ok`: `boolean` (required)
  True when every leg completed or was held.
- `query`: `string` (required)
- `run`: `integer | null` (required)
  The run's number within the watch; null for a dry run, which keeps nothing.
- `summary`: `string` (required)
  A sentence naming each leg: for example github: 4 read, 1 new; reddit: not run.
- `watch`: `string` (required)
  The watch's key, for `blowhorn findings --watch`. A scheduled watch is `activity-<number>`; one run by hand is `query-` and 12 hexadecimal digits of what it searches for.

### POST /cli/withdraw

Withdraw LinkedIn invitations that have been pending longer than --older-than days, freeing headroom under LinkedIn's cap on unaccepted invitations. People only, never Pages. Previews by default; clicks only with --apply.

Withdraw LinkedIn invitations that have been pending longer than --older-than days, freeing headroom under LinkedIn's cap on unaccepted invitations. People only, never Pages. Previews by default; clicks only with --apply.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn withdraw`, one property per parameter.

**Schema:** `WithdrawRequest`

- `apply`: `boolean`
  Actually withdraw. Without it the run clicks nothing and only lists what it would withdraw. LinkedIn blocks resending to a withdrawn person for up to 3 weeks, so this is not reversible; --dry-run overrides this flag.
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
- `limit`: `integer`
  Maximum withdrawals confirmed in one run. A click is not a withdrawal: only a card confirmed gone from the sent list counts. 0 means withdraw nothing.
  Default: 20
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `older_than`: `integer`
  Minimum days an invitation must have been pending to be eligible. LinkedIn renders only relative ages, and one worded in a way Blowhorn cannot read is always kept and reported under Unreadable.
  Default: 21
- `pace`: `string`
  Pace of the random delays between 'blowhorn withdraw' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn withdraw'. One of: linkedin, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Risk Profile this run uses: cautious, standard or brisk. For this one run it beats the schedule's value, the profile's choice and configuration. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `blowhorn withdraw --json` prints on exit 0: the sent invitations the
run examined as profile URLs, how many withdrawals it confirmed, and how
many cards it left alone. A row never carries a display name: identity is
the profile URL only, so no person's name lands in a committed artifact.
`--limit` is spent only on confirmed withdrawals: a click that reads no
confirmation neither consumes the budget nor counts as withdrawn, and a
combined unconfirmed/failed streak halts the run. A card whose age cannot be
parsed is always kept and counted under `unreadable`, never withdrawn. On a
dry run `sent` is 0 and `candidates` are the eligible rows `--apply` would
withdraw.

**Schema:** `WithdrawResponse`

- `candidates`: `array of object` (required)
  The eligible sent invitations the run examined, as profile URLs, oldest first as the list renders them.
- `candidates[].profile_url`: `string (uri)` (required)
  The invitee's LinkedIn profile URL. Never a display name.
- `dry_run`: `boolean` (required)
  True when nothing was withdrawn and nothing was written.
- `examined`: `integer`
  Cards examined, including cards left alone.
- `failed`: `integer`
  Cards whose withdrawal failed after the control was clicked.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read. Withdrawal records none of its own; the list is empty unless a held row was carried in.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Withdrawals confirmed (the card provably left the sent list). Always 0 on a dry run.
- `skipped`: `integer` (required)
  Cards examined and left alone (too new to withdraw, or an age that could not be parsed).
- `too_new`: `integer`
  Cards newer than the `--older-than` cutoff, left alone.
- `unconfirmed`: `integer`
  Cards clicked whose withdrawal could not be confirmed from the list.
- `unreadable`: `integer`
  Cards whose pending age could not be parsed, kept and never withdrawn.
- `withdrawn`: `integer`
  Withdrawals confirmed, the same count as `sent`.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, WithdrawResponse`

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

**Variant:** WithdrawResponse

- `candidates`: `array of object` (required)
  The eligible sent invitations the run examined, as profile URLs, oldest first as the list renders them.
- `candidates[].profile_url`: `string (uri)` (required)
  The invitee's LinkedIn profile URL. Never a display name.
- `dry_run`: `boolean` (required)
  True when nothing was withdrawn and nothing was written.
- `examined`: `integer`
  Cards examined, including cards left alone.
- `failed`: `integer`
  Cards whose withdrawal failed after the control was clicked.
- `held`: `array of object` (required)
  Rows held as clicked with the outcome not read. Withdrawal records none of its own; the list is empty unless a held row was carried in.
- `held[].profile_url`: `string (uri)` (required)
- `sent`: `integer` (required)
  Withdrawals confirmed (the card provably left the sent list). Always 0 on a dry run.
- `skipped`: `integer` (required)
  Cards examined and left alone (too new to withdraw, or an age that could not be parsed).
- `too_new`: `integer`
  Cards newer than the `--older-than` cutoff, left alone.
- `unconfirmed`: `integer`
  Cards clicked whose withdrawal could not be confirmed from the list.
- `unreadable`: `integer`
  Cards whose pending age could not be parsed, kept and never withdrawn.
- `withdrawn`: `integer`
  Withdrawals confirmed, the same count as `sent`.

