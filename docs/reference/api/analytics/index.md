# Analytics API reference

> The Analytics operations Blowhorn defines, with their request fields and responses.

These are the Analytics operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Analytics

### POST /cli/analytics

Export analytics data for the selected profile into your account's analytics folder, data/accounts/<user id>/analytics/ (data/machine/analytics/ when signed out). LinkedIn exports honor --lookback; X and Bluesky append a follower/following trend row to the profile's CSV history.

Export analytics data for the selected profile into your account's analytics folder, data/accounts/<user id>/analytics/ (data/machine/analytics/ when signed out). LinkedIn exports honor --lookback; X and Bluesky append a follower/following trend row to the profile's CSV history.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics`, one property per parameter.

**Schema:** `AnalyticsRequest`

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
- `lookback`: `integer`
  Days to look back for export
- `pace`: `string`
  Pace of the random delays between 'blowhorn analytics' actions (page loads, typing, clicks, API calls): a preset name (fast/normal/slow) or a numeric multiplier (e.g. 0.5, 2.0). Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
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

What `blowhorn analytics --json` prints: a receipt for the collection run, as one JSON document
after the run's human lines on stdout. The desktop reads the CSVs after the run, so this is a
receipt, not the data. `linkedin` is one row per configured LinkedIn page, `x` is one row per
profile, and `linkedin_error` names a LinkedIn failure when the run still went on to collect X.
A --dry-run prints no receipt: the generic dry-run gate stops the run before collecting, so a
printed receipt always carries `dry_run` false.

**Schema:** `AnalyticsResponse`

- `dry_run`: `any` (required)
  False on every receipt the CLI prints: a --dry-run stops at the generic dry-run gate before collecting and prints no receipt.
- `linkedin`: `array of object` (required)
  One row per configured LinkedIn page, in the same column order as data/analytics/analytics_history.csv.
- `linkedin[].Content Export`: `string` (required)
  The downloaded content export filename, or "N/A" when there was no download.
- `linkedin[].Date`: `string` (required)
  The collection date, YYYY-MM-DD.
- `linkedin[].Followers Export`: `string` (required)
  The downloaded followers export filename, or "N/A" when there was no download.
- `linkedin[].Growth Rate`: `string` (required)
  Growth rate read off the page, or "N/A" when the read failed.
- `linkedin[].Impressions`: `string` (required)
  Impressions read off the page, or "N/A" when the read failed.
- `linkedin[].New Followers (30d)`: `string` (required)
  New followers in the last 30 days, or "N/A" when the read failed.
- `linkedin[].Page`: `string` (required)
  The LinkedIn page the row is for.
- `linkedin[].Reactions`: `string` (required)
  Reactions read off the page, or "N/A" when the read failed.
- `linkedin[].Total Followers`: `string` (required)
  Followers read off the page, or "N/A" when the read failed.
- `linkedin_error`: `string | null`
  The LinkedIn failure, when LinkedIn collection failed and the run still went on to X.
- `ok`: `any` (required)
- `x`: `array of object` (required)
  One row per profile X was collected for.
- `x[].followers`: `integer or string` (required)
  Followers at collection, or "N/A" when the row records an error instead of a reading.
- `x[].following`: `integer or string` (required)
  Following at collection, or "N/A" when the row records an error instead of a reading.
- `x[].profile`: `string` (required)
  The Blowhorn profile the row is for.
- `x[].status`: `string` (required)
  "ok" when the counts were read, else what went wrong.
- `x[].timestamp`: `string` (required)
  UTC timestamp of the reading, or "N/A" when the row records an error instead of a reading.
- `x[].username`: `string` (required)
  The X username collected, empty when no username is stored for the profile.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsResponse`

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

**Variant:** AnalyticsResponse

- `dry_run`: `any` (required)
  False on every receipt the CLI prints: a --dry-run stops at the generic dry-run gate before collecting and prints no receipt.
- `linkedin`: `array of object` (required)
  One row per configured LinkedIn page, in the same column order as data/analytics/analytics_history.csv.
- `linkedin[].Content Export`: `string` (required)
  The downloaded content export filename, or "N/A" when there was no download.
- `linkedin[].Date`: `string` (required)
  The collection date, YYYY-MM-DD.
- `linkedin[].Followers Export`: `string` (required)
  The downloaded followers export filename, or "N/A" when there was no download.
- `linkedin[].Growth Rate`: `string` (required)
  Growth rate read off the page, or "N/A" when the read failed.
- `linkedin[].Impressions`: `string` (required)
  Impressions read off the page, or "N/A" when the read failed.
- `linkedin[].New Followers (30d)`: `string` (required)
  New followers in the last 30 days, or "N/A" when the read failed.
- `linkedin[].Page`: `string` (required)
  The LinkedIn page the row is for.
- `linkedin[].Reactions`: `string` (required)
  Reactions read off the page, or "N/A" when the read failed.
- `linkedin[].Total Followers`: `string` (required)
  Followers read off the page, or "N/A" when the read failed.
- `linkedin_error`: `string | null`
  The LinkedIn failure, when LinkedIn collection failed and the run still went on to X.
- `ok`: `any` (required)
- `x`: `array of object` (required)
  One row per profile X was collected for.
- `x[].followers`: `integer or string` (required)
  Followers at collection, or "N/A" when the row records an error instead of a reading.
- `x[].following`: `integer or string` (required)
  Following at collection, or "N/A" when the row records an error instead of a reading.
- `x[].profile`: `string` (required)
  The Blowhorn profile the row is for.
- `x[].status`: `string` (required)
  "ok" when the counts were read, else what went wrong.
- `x[].timestamp`: `string` (required)
  UTC timestamp of the reading, or "N/A" when the row records an error instead of a reading.
- `x[].username`: `string` (required)
  The X username collected, empty when no username is stored for the profile.

### POST /cli/analytics/activities

Print several activities' results at once, from one set of store reads: the same result 'analytics activity' prints for each (delivery, reception where it is collected, and the derived follower change, per profile and platform), in the order given. An activity number the queue does not have is listed as not found rather than failing the rest. A computer with no store prints a short explanation and exits 3.

Print several activities' results at once, from one set of store reads: the same result 'analytics activity' prints for each (delivery, reception where it is collected, and the derived follower change, per profile and platform), in the order given. An activity number the queue does not have is listed as not found rather than failing the rest. A computer with no store prints a short explanation and exits 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics activities`, one property per parameter.

**Schema:** `AnalyticsActivitiesRequest`

- `activities`: `array of integer` (required)
  Activity numbers, as 'content list' prints them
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
  Accepted by 'blowhorn analytics activities' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics activities' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints several activities' results from one set of store reads: one `AnalyticsActivityResponse`
per activity found, in the order asked, and `missing`, the activity numbers (as strings, the way
`activityId` spells them) the content queue does not have, in the order asked. A computer with no
store prints the Problem shape and exits 3.

**Schema:** `AnalyticsActivitiesResponse`

- `activities`: `array of AnalyticsActivityResponse` (required)
- `activities[].activityId`: `string` (required)
- `activities[].entries`: `array of AnalyticsActivityEntry` (required)
- `activities[].entries[].delivery`: `ActivityDelivery` (required)
  Whether the activity went out for this profile and platform, from the
  recorded outcome and the run log. Measured, never derived.
  
  Projected for reading: checks only status, evidence, deliveredAt, scheduledFor, link, computer, browserProfile, runId, attemptedAt, durationSeconds, error, fix, logPath and allows every other field.
- `activities[].entries[].followerChange`: `ActivityFollowerChange` (required)
  Derived. The subject's follower count at the reading before the activity
  and the first reading at least the stated number of days after it.
  Correlation only; it does not claim the activity caused the change.
  
  Projected for reading: checks only collected, derived, reason, message, subject, formula, windowDays, before, after, change and allows every other field.
- `activities[].entries[].platform`: `string` (required)
  Platform the entry is for.
- `activities[].entries[].profile`: `string` (required)
  Profile the entry is for.
- `activities[].entries[].reception`: `ActivityReception` (required)
  How the activity was received. Measured figures with the date they were
  read, or collected false with a reason. Never zeros for missing data.
  
  Projected for reading: checks only collected, measured, reason, message, subject, source, asOf, metrics, comparison and allows every other field.
- `activities[].generatedAt`: `string (date-time)` (required)
- `activities[].kind`: `string` (required)
  post, repost or comment.
- `activities[].ok`: `any` (required)
- `activities[].platform`: `string` (required)
- `activities[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `activities[].title`: `string` (required)
- `generatedAt`: `string (date-time)` (required)
- `missing`: `array of string` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsActivitiesResponse`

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

**Variant:** AnalyticsActivitiesResponse

- `activities`: `array of AnalyticsActivityResponse` (required)
- `activities[].activityId`: `string` (required)
- `activities[].entries`: `array of AnalyticsActivityEntry` (required)
- `activities[].entries[].delivery`: `ActivityDelivery` (required)
  Whether the activity went out for this profile and platform, from the
  recorded outcome and the run log. Measured, never derived.
  
  Projected for reading: checks only status, evidence, deliveredAt, scheduledFor, link, computer, browserProfile, runId, attemptedAt, durationSeconds, error, fix, logPath and allows every other field.
- `activities[].entries[].followerChange`: `ActivityFollowerChange` (required)
  Derived. The subject's follower count at the reading before the activity
  and the first reading at least the stated number of days after it.
  Correlation only; it does not claim the activity caused the change.
  
  Projected for reading: checks only collected, derived, reason, message, subject, formula, windowDays, before, after, change and allows every other field.
- `activities[].entries[].platform`: `string` (required)
  Platform the entry is for.
- `activities[].entries[].profile`: `string` (required)
  Profile the entry is for.
- `activities[].entries[].reception`: `ActivityReception` (required)
  How the activity was received. Measured figures with the date they were
  read, or collected false with a reason. Never zeros for missing data.
  
  Projected for reading: checks only collected, measured, reason, message, subject, source, asOf, metrics, comparison and allows every other field.
- `activities[].generatedAt`: `string (date-time)` (required)
- `activities[].kind`: `string` (required)
  post, repost or comment.
- `activities[].ok`: `any` (required)
- `activities[].platform`: `string` (required)
- `activities[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `activities[].title`: `string` (required)
- `generatedAt`: `string (date-time)` (required)
- `missing`: `array of string` (required)
- `ok`: `any` (required)

### POST /cli/analytics/activity

Print one activity's result, read from the store: for each profile and platform it is addressed to, whether it went out (when, the live link, which computer and browser profile ran it, and on a failure the error and the fix), how it was received where reception is collected (LinkedIn page activities, from the page content exports, with the date the figures were read and a comparison with the page's typical activity), and the follower change around it, labelled derived. Anything not collected says so, with a reason, never as a zero. A computer with no store prints a short explanation and exits 3.

Print one activity's result, read from the store: for each profile and platform it is addressed to, whether it went out (when, the live link, which computer and browser profile ran it, and on a failure the error and the fix), how it was received where reception is collected (LinkedIn page activities, from the page content exports, with the date the figures were read and a comparison with the page's typical activity), and the follower change around it, labelled derived. Anything not collected says so, with a reason, never as a zero. A computer with no store prints a short explanation and exits 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics activity`, one property per parameter.

**Schema:** `AnalyticsActivityRequest`

- `activity`: `integer` (required)
  Activity number, as 'content list' prints it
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
  Accepted by 'blowhorn analytics activity' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics activity' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints one activity's result: meshery/schemas v1beta3 `ActivityResult` (camelCase, as that
contract spells it, carried by reference) plus `ok`. `activityId` is the content item's row number. One entry per
profile and platform the activity is addressed to, each with delivery, reception and the derived
follower change. A computer with no store prints the Problem shape and exits 3.

**Schema:** `AnalyticsActivityResponse`

- `activityId`: `string` (required)
- `entries`: `array of AnalyticsActivityEntry` (required)
- `entries[].delivery`: `ActivityDelivery` (required)
  Whether the activity went out for this profile and platform, from the
  recorded outcome and the run log. Measured, never derived.
  
  Projected for reading: checks only status, evidence, deliveredAt, scheduledFor, link, computer, browserProfile, runId, attemptedAt, durationSeconds, error, fix, logPath and allows every other field.
- `entries[].delivery.attemptedAt`: `string | null`
  When the matched run ended.
- `entries[].delivery.browserProfile`: `object | null`
  The browser profile a run used on its computer, when one was mapped. Null when unknown.
- `entries[].delivery.computer`: `string | null`
  Host name of the computer whose run delivered or attempted it.
- `entries[].delivery.deliveredAt`: `string | null`
  When it went out, as recorded.
- `entries[].delivery.durationSeconds`: `number | null`
  How long the matched run took.
- `entries[].delivery.error`: `string | null`
  The error the last failed attempt reported.
- `entries[].delivery.evidence`: `string` (required)
  What the status rests on: recorded (the outcome stored on the
  activity), run (a run log entry), or none (nothing has happened yet).
  
  Allowed values: ["recorded","run","none"]
- `entries[].delivery.fix`: `object | null`
  What to do about a failed delivery. Null when nothing failed.
- `entries[].delivery.link`: `string | null`
  Link to the live item on the platform.
- `entries[].delivery.logPath`: `string | null`
  Log file of the matched run, on the computer that ran it.
- `entries[].delivery.runId`: `string | null`
  Run log identifier of the run that delivered or attempted it.
- `entries[].delivery.scheduledFor`: `string | null`
  When it is due, for a scheduled or pending activity.
- `entries[].delivery.status`: `string` (required)
  delivered (it went out), unconfirmed (the action was taken but its
  outcome could not be read), failed (the last attempt failed and it
  has not gone out), scheduled (due later), pending (due and not yet
  run), draft (not approved, so it will not run).
  
  Allowed values: ["delivered","unconfirmed","failed","scheduled","pending","draft"]
- `entries[].followerChange`: `ActivityFollowerChange` (required)
  Derived. The subject's follower count at the reading before the activity
  and the first reading at least the stated number of days after it.
  Correlation only; it does not claim the activity caused the change.
  
  Projected for reading: checks only collected, derived, reason, message, subject, formula, windowDays, before, after, change and allows every other field.
- `entries[].followerChange.after`: `object | null`
  One measured follower reading. Null when there is none.
- `entries[].followerChange.before`: `object | null`
  One measured follower reading. Null when there is none.
- `entries[].followerChange.change`: `integer | null`
  after.followers minus before.followers.
- `entries[].followerChange.collected`: `boolean` (required)
  Whether follower readings exist on both sides of the activity.
- `entries[].followerChange.derived`: `boolean` (required)
  Always true; the change is computed from two measured readings.
- `entries[].followerChange.formula`: `string`
  How the change is computed.
- `entries[].followerChange.message`: `string`
  One plain sentence for a person explaining the reason.
- `entries[].followerChange.reason`: `string`
  Why there is no change: platform (followers are not collected for
  this subject's platform), notdelivered, noreadings (no reading on
  one side of the activity yet).
  
  Allowed values: ["platform","notdelivered","noreadings"]
- `entries[].followerChange.subject`: `string`
  Account or page whose followers were read.
- `entries[].followerChange.windowDays`: `integer`
  Days after the activity the later reading is taken from, at least.
- `entries[].platform`: `string` (required)
  Platform the entry is for.
- `entries[].profile`: `string` (required)
  Profile the entry is for.
- `entries[].reception`: `ActivityReception` (required)
  How the activity was received. Measured figures with the date they were
  read, or collected false with a reason. Never zeros for missing data.
  
  Projected for reading: checks only collected, measured, reason, message, subject, source, asOf, metrics, comparison and allows every other field.
- `entries[].reception.asOf`: `string | null`
  Date the figures were read; they do not change after it.
- `entries[].reception.collected`: `boolean` (required)
  Whether any reception figures exist for this entry.
- `entries[].reception.comparison`: `object | null`
  Derived. How this activity's figures compare with the same subject's
  other activities: the median of each figure and this activity's ratio
  to it. Null when there are too few other activities to compare with.
  
- `entries[].reception.measured`: `boolean` (required)
  Always true; reception figures are read from the platform, not computed.
- `entries[].reception.message`: `string`
  One plain sentence for a person explaining the reason.
- `entries[].reception.metrics`: `ActivityResultMetrics`
  Per-activity engagement figures. The known keys are declared and are
  null when the source did not report them, never zero. A
  platform-specific figure not listed here is carried under its own key
  only when it was reported, and its value is a number. The schema
  leaves the extra keys untyped (`additionalProperties: true`) because
  a typed index signature cannot hold the declared optional, nullable
  keys in generated TypeScript; readers check an extra figure is a
  number before using it.
  
  Projected for reading: checks only impressions, views, offsiteViews, clicks, clickThroughRate, likes, comments, reposts, follows, engagementRate and allows every other field.
- `entries[].reception.reason`: `string`
  Why reception is not collected: platform (nothing collects reception
  for this platform yet), notdelivered (it has not gone out),
  nolink (no live link to match on), notmatched (no collected figures
  match its link yet), unavailable (the store does not hold reception
  figures).
  
  Allowed values: ["platform","notdelivered","nolink","notmatched","unavailable"]
- `entries[].reception.source`: `string`
  Where the figures came from, for example a platform analytics export.
- `entries[].reception.subject`: `string`
  Account or page the figures belong to.
- `generatedAt`: `string (date-time)` (required)
- `kind`: `string` (required)
  post, repost or comment.
- `ok`: `any` (required)
- `platform`: `string` (required)
- `state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `title`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsActivityResponse`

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

**Variant:** AnalyticsActivityResponse

- `activityId`: `string` (required)
- `entries`: `array of AnalyticsActivityEntry` (required)
- `entries[].delivery`: `ActivityDelivery` (required)
  Whether the activity went out for this profile and platform, from the
  recorded outcome and the run log. Measured, never derived.
  
  Projected for reading: checks only status, evidence, deliveredAt, scheduledFor, link, computer, browserProfile, runId, attemptedAt, durationSeconds, error, fix, logPath and allows every other field.
- `entries[].delivery.attemptedAt`: `string | null`
  When the matched run ended.
- `entries[].delivery.browserProfile`: `object | null`
  The browser profile a run used on its computer, when one was mapped. Null when unknown.
- `entries[].delivery.computer`: `string | null`
  Host name of the computer whose run delivered or attempted it.
- `entries[].delivery.deliveredAt`: `string | null`
  When it went out, as recorded.
- `entries[].delivery.durationSeconds`: `number | null`
  How long the matched run took.
- `entries[].delivery.error`: `string | null`
  The error the last failed attempt reported.
- `entries[].delivery.evidence`: `string` (required)
  What the status rests on: recorded (the outcome stored on the
  activity), run (a run log entry), or none (nothing has happened yet).
  
  Allowed values: ["recorded","run","none"]
- `entries[].delivery.fix`: `object | null`
  What to do about a failed delivery. Null when nothing failed.
- `entries[].delivery.link`: `string | null`
  Link to the live item on the platform.
- `entries[].delivery.logPath`: `string | null`
  Log file of the matched run, on the computer that ran it.
- `entries[].delivery.runId`: `string | null`
  Run log identifier of the run that delivered or attempted it.
- `entries[].delivery.scheduledFor`: `string | null`
  When it is due, for a scheduled or pending activity.
- `entries[].delivery.status`: `string` (required)
  delivered (it went out), unconfirmed (the action was taken but its
  outcome could not be read), failed (the last attempt failed and it
  has not gone out), scheduled (due later), pending (due and not yet
  run), draft (not approved, so it will not run).
  
  Allowed values: ["delivered","unconfirmed","failed","scheduled","pending","draft"]
- `entries[].followerChange`: `ActivityFollowerChange` (required)
  Derived. The subject's follower count at the reading before the activity
  and the first reading at least the stated number of days after it.
  Correlation only; it does not claim the activity caused the change.
  
  Projected for reading: checks only collected, derived, reason, message, subject, formula, windowDays, before, after, change and allows every other field.
- `entries[].followerChange.after`: `object | null`
  One measured follower reading. Null when there is none.
- `entries[].followerChange.before`: `object | null`
  One measured follower reading. Null when there is none.
- `entries[].followerChange.change`: `integer | null`
  after.followers minus before.followers.
- `entries[].followerChange.collected`: `boolean` (required)
  Whether follower readings exist on both sides of the activity.
- `entries[].followerChange.derived`: `boolean` (required)
  Always true; the change is computed from two measured readings.
- `entries[].followerChange.formula`: `string`
  How the change is computed.
- `entries[].followerChange.message`: `string`
  One plain sentence for a person explaining the reason.
- `entries[].followerChange.reason`: `string`
  Why there is no change: platform (followers are not collected for
  this subject's platform), notdelivered, noreadings (no reading on
  one side of the activity yet).
  
  Allowed values: ["platform","notdelivered","noreadings"]
- `entries[].followerChange.subject`: `string`
  Account or page whose followers were read.
- `entries[].followerChange.windowDays`: `integer`
  Days after the activity the later reading is taken from, at least.
- `entries[].platform`: `string` (required)
  Platform the entry is for.
- `entries[].profile`: `string` (required)
  Profile the entry is for.
- `entries[].reception`: `ActivityReception` (required)
  How the activity was received. Measured figures with the date they were
  read, or collected false with a reason. Never zeros for missing data.
  
  Projected for reading: checks only collected, measured, reason, message, subject, source, asOf, metrics, comparison and allows every other field.
- `entries[].reception.asOf`: `string | null`
  Date the figures were read; they do not change after it.
- `entries[].reception.collected`: `boolean` (required)
  Whether any reception figures exist for this entry.
- `entries[].reception.comparison`: `object | null`
  Derived. How this activity's figures compare with the same subject's
  other activities: the median of each figure and this activity's ratio
  to it. Null when there are too few other activities to compare with.
  
- `entries[].reception.measured`: `boolean` (required)
  Always true; reception figures are read from the platform, not computed.
- `entries[].reception.message`: `string`
  One plain sentence for a person explaining the reason.
- `entries[].reception.metrics`: `ActivityResultMetrics`
  Per-activity engagement figures. The known keys are declared and are
  null when the source did not report them, never zero. A
  platform-specific figure not listed here is carried under its own key
  only when it was reported, and its value is a number. The schema
  leaves the extra keys untyped (`additionalProperties: true`) because
  a typed index signature cannot hold the declared optional, nullable
  keys in generated TypeScript; readers check an extra figure is a
  number before using it.
  
  Projected for reading: checks only impressions, views, offsiteViews, clicks, clickThroughRate, likes, comments, reposts, follows, engagementRate and allows every other field.
- `entries[].reception.reason`: `string`
  Why reception is not collected: platform (nothing collects reception
  for this platform yet), notdelivered (it has not gone out),
  nolink (no live link to match on), notmatched (no collected figures
  match its link yet), unavailable (the store does not hold reception
  figures).
  
  Allowed values: ["platform","notdelivered","nolink","notmatched","unavailable"]
- `entries[].reception.source`: `string`
  Where the figures came from, for example a platform analytics export.
- `entries[].reception.subject`: `string`
  Account or page the figures belong to.
- `generatedAt`: `string (date-time)` (required)
- `kind`: `string` (required)
  post, repost or comment.
- `ok`: `any` (required)
- `platform`: `string` (required)
- `state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `title`: `string` (required)

### POST /cli/analytics/history

Print the follower history the collectors have already recorded, as one dated series read from the store: every LinkedIn page and every profile's X trend, whichever machine collected them. Tolerates the N/A cells the collectors write, and derives the 30-day net, growth rate and (LinkedIn pages only) unfollowed figures, each labelled derived in the output; X profiles carry a net change and no unfollowed count, because X measures only the total. A store that cannot be reached exits 3.

Print the follower history the collectors have already recorded, as one dated series read from the store: every LinkedIn page and every profile's X trend, whichever machine collected them. Tolerates the N/A cells the collectors write, and derives the 30-day net, growth rate and (LinkedIn pages only) unfollowed figures, each labelled derived in the output; X profiles carry a net change and no unfollowed count, because X measures only the total. A store that cannot be reached exits 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics history`, one property per parameter.

**Schema:** `AnalyticsHistoryRequest`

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
  Accepted by 'blowhorn analytics history' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics history' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `since`: `string`
  How far back to read: a number with d, w, m or y (30d, 12m, 1y), or 'all' (default: 12m)
- `subject`: `string`
  One page or profile name (all by default)
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints follower history read from the analytics CSVs: one series point per subject per date, a
summary per subject with the 30-day derivations, and what each source file held. LinkedIn pages
also carry `unfollowed_30d` and their reception: the latest impressions and reactions, the date
they were read, and their derived 30-day change.

**Schema:** `AnalyticsHistoryResponse`

- `baseline_days`: `integer` (required)
- `derived`: `object` (required)
  Derived field name to how it is computed.
- `ok`: `any` (required)
- `series`: `array of object` (required)
- `series[].date`: `string` (required)
- `series[].followers`: `integer | null` (required)
- `series[].following`: `integer | null` (required)
- `series[].growth_rate`: `number | null` (required)
- `series[].impressions`: `integer | null` (required)
- `series[].kind`: `string` (required)
  Allowed values: ["page","profile"]
- `series[].net_30d`: `integer | null` (required)
- `series[].new_30d`: `integer | null` (required)
- `series[].platform`: `string` (required)
- `series[].reactions`: `integer | null` (required)
- `series[].subject`: `string` (required)
- `series[].unfollowed_30d`: `integer | null`
  LinkedIn pages only.
- `since`: `string | null` (required)
- `since_label`: `string` (required)
- `sources`: `array of object` (required)
- `sources[].error`: `string | null` (required)
- `sources[].exists`: `boolean` (required)
- `sources[].kind`: `string | null` (required)
  Null on the one source the store reports when it holds no readings or could not be read (store/runs.py:load_history); error then says why, when it failed.
  Allowed values: ["page","profile",null]
- `sources[].path`: `string | null` (required)
- `sources[].platform`: `string | null` (required)
  Null on that same no-readings source.
- `sources[].profile`: `string`
  The profile a per-profile source belongs to.
- `sources[].rows`: `integer` (required)
- `sources[].skipped`: `integer` (required)
- `subject`: `string` (required)
  The subject asked for, or `all`.
- `subjects`: `array of object` (required)
- `subjects[].baseline_date`: `string | null` (required)
  The reading the 30-day figures are measured against.
- `subjects[].first`: `string` (required)
- `subjects[].followers`: `integer | null` (required)
- `subjects[].following`: `integer | null` (required)
- `subjects[].growth_rate`: `number | null` (required)
- `subjects[].impressions`: `integer | null`
  LinkedIn pages only. Impressions at the latest reading that has reception figures.
- `subjects[].impressions_change_30d`: `integer | null`
  LinkedIn pages only. Derived; impressions minus the reading at least 30 days earlier.
- `subjects[].kind`: `string` (required)
  Allowed values: ["page","profile"]
- `subjects[].last`: `string` (required)
- `subjects[].net_30d`: `integer | null` (required)
- `subjects[].new_30d`: `integer | null` (required)
- `subjects[].platform`: `string` (required)
- `subjects[].points`: `integer` (required)
- `subjects[].reactions`: `integer | null`
  LinkedIn pages only. Reactions at that reading.
- `subjects[].reactions_change_30d`: `integer | null`
  LinkedIn pages only. Derived; reactions minus the reading at least 30 days earlier.
- `subjects[].reception_date`: `string | null`
  LinkedIn pages only. The date the reception figures were read.
- `subjects[].subject`: `string` (required)
- `subjects[].unfollowed_30d`: `integer | null`
  LinkedIn pages only.
- `subjects[].username`: `string | null` (required)
- `unreadable_rows`: `integer` (required)
- `until`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsHistoryResponse`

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

**Variant:** AnalyticsHistoryResponse

- `baseline_days`: `integer` (required)
- `derived`: `object` (required)
  Derived field name to how it is computed.
- `ok`: `any` (required)
- `series`: `array of object` (required)
- `series[].date`: `string` (required)
- `series[].followers`: `integer | null` (required)
- `series[].following`: `integer | null` (required)
- `series[].growth_rate`: `number | null` (required)
- `series[].impressions`: `integer | null` (required)
- `series[].kind`: `string` (required)
  Allowed values: ["page","profile"]
- `series[].net_30d`: `integer | null` (required)
- `series[].new_30d`: `integer | null` (required)
- `series[].platform`: `string` (required)
- `series[].reactions`: `integer | null` (required)
- `series[].subject`: `string` (required)
- `series[].unfollowed_30d`: `integer | null`
  LinkedIn pages only.
- `since`: `string | null` (required)
- `since_label`: `string` (required)
- `sources`: `array of object` (required)
- `sources[].error`: `string | null` (required)
- `sources[].exists`: `boolean` (required)
- `sources[].kind`: `string | null` (required)
  Null on the one source the store reports when it holds no readings or could not be read (store/runs.py:load_history); error then says why, when it failed.
  Allowed values: ["page","profile",null]
- `sources[].path`: `string | null` (required)
- `sources[].platform`: `string | null` (required)
  Null on that same no-readings source.
- `sources[].profile`: `string`
  The profile a per-profile source belongs to.
- `sources[].rows`: `integer` (required)
- `sources[].skipped`: `integer` (required)
- `subject`: `string` (required)
  The subject asked for, or `all`.
- `subjects`: `array of object` (required)
- `subjects[].baseline_date`: `string | null` (required)
  The reading the 30-day figures are measured against.
- `subjects[].first`: `string` (required)
- `subjects[].followers`: `integer | null` (required)
- `subjects[].following`: `integer | null` (required)
- `subjects[].growth_rate`: `number | null` (required)
- `subjects[].impressions`: `integer | null`
  LinkedIn pages only. Impressions at the latest reading that has reception figures.
- `subjects[].impressions_change_30d`: `integer | null`
  LinkedIn pages only. Derived; impressions minus the reading at least 30 days earlier.
- `subjects[].kind`: `string` (required)
  Allowed values: ["page","profile"]
- `subjects[].last`: `string` (required)
- `subjects[].net_30d`: `integer | null` (required)
- `subjects[].new_30d`: `integer | null` (required)
- `subjects[].platform`: `string` (required)
- `subjects[].points`: `integer` (required)
- `subjects[].reactions`: `integer | null`
  LinkedIn pages only. Reactions at that reading.
- `subjects[].reactions_change_30d`: `integer | null`
  LinkedIn pages only. Derived; reactions minus the reading at least 30 days earlier.
- `subjects[].reception_date`: `string | null`
  LinkedIn pages only. The date the reception figures were read.
- `subjects[].subject`: `string` (required)
- `subjects[].unfollowed_30d`: `integer | null`
  LinkedIn pages only.
- `subjects[].username`: `string | null` (required)
- `unreadable_rows`: `integer` (required)
- `until`: `string` (required)

### POST /cli/analytics/import-exports

Read the LinkedIn page content exports already on disk and record each activity's reception figures in the store: impressions, views, clicks, click-through rate, likes, comments, reposts, follows and engagement rate from each export's All posts sheet, dated by the export. Each activity is matched to its activity by its link; activities made outside Blowhorn are kept and marked unmatched. Prints activities read, matched and stored per file. Safe to run again: a reading lands once per activity and export date. --dry-run reads and matches without writing.

Read the LinkedIn page content exports already on disk and record each activity's reception figures in the store: impressions, views, clicks, click-through rate, likes, comments, reposts, follows and engagement rate from each export's All posts sheet, dated by the export. Each activity is matched to its activity by its link; activities made outside Blowhorn are kept and marked unmatched. Prints activities read, matched and stored per file. Safe to run again: a reading lands once per activity and export date. --dry-run reads and matches without writing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics import-exports`, one property per parameter.

**Schema:** `AnalyticsImportExportsRequest`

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
  Accepted by 'blowhorn analytics import-exports' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `paths`: `array of string`
  Export files to read (default: every content export in the analytics folder)
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics import-exports' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the per-file verification of an import of LinkedIn page content exports' All posts sheets:
rows read, matched to a content item by link, unmatched (kept), skipped with a reason, and the
error for a file that could not be read, plus totals. `stored` is 0 on a dry run.

**Schema:** `AnalyticsImportExportsResponse`

- `dryRun`: `boolean` (required)
- `files`: `array of object` (required)
- `files[].activities`: `integer` (required)
- `files[].error`: `string | null` (required)
- `files[].exportDate`: `string (date) | null` (required)
- `files[].file`: `string` (required)
- `files[].matched`: `integer` (required)
- `files[].page`: `string | null` (required)
- `files[].sheet`: `string` (required)
- `files[].sheetPresent`: `boolean` (required)
- `files[].skipped`: `array of object` (required)
- `files[].skipped[].reason`: `string` (required)
- `files[].skipped[].row`: `integer` (required)
- `files[].unmatched`: `integer` (required)
- `ok`: `any` (required)
- `totals`: `object` (required)
- `totals.activities`: `integer` (required)
- `totals.errors`: `integer` (required)
- `totals.files`: `integer` (required)
- `totals.filesWithSheet`: `integer` (required)
- `totals.matched`: `integer` (required)
- `totals.readings`: `integer` (required)
- `totals.stored`: `integer` (required)
- `totals.unmatched`: `integer` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsImportExportsResponse`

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

**Variant:** AnalyticsImportExportsResponse

- `dryRun`: `boolean` (required)
- `files`: `array of object` (required)
- `files[].activities`: `integer` (required)
- `files[].error`: `string | null` (required)
- `files[].exportDate`: `string (date) | null` (required)
- `files[].file`: `string` (required)
- `files[].matched`: `integer` (required)
- `files[].page`: `string | null` (required)
- `files[].sheet`: `string` (required)
- `files[].sheetPresent`: `boolean` (required)
- `files[].skipped`: `array of object` (required)
- `files[].skipped[].reason`: `string` (required)
- `files[].skipped[].row`: `integer` (required)
- `files[].unmatched`: `integer` (required)
- `ok`: `any` (required)
- `totals`: `object` (required)
- `totals.activities`: `integer` (required)
- `totals.errors`: `integer` (required)
- `totals.files`: `integer` (required)
- `totals.filesWithSheet`: `integer` (required)
- `totals.matched`: `integer` (required)
- `totals.readings`: `integer` (required)
- `totals.stored`: `integer` (required)
- `totals.unmatched`: `integer` (required)

### POST /cli/analytics/operations

Aggregate the run ledger, read from the store, into operations per profile, per platform, per command, per day or per host: how many runs each action made, what they confirmed, skipped and failed, and which profiles and platforms were active. Reads the ledger only - a dry run is counted apart and never as an operation, and records exist from the first run after this command shipped, so a window older than that reports zero rather than guessing. Per host is the per-machine history now that several machines share one store. A store that cannot be reached exits 3.

Aggregate the run ledger, read from the store, into operations per profile, per platform, per command, per day or per host: how many runs each action made, what they confirmed, skipped and failed, and which profiles and platforms were active. Reads the ledger only - a dry run is counted apart and never as an operation, and records exist from the first run after this command shipped, so a window older than that reports zero rather than guessing. Per host is the per-machine history now that several machines share one store. A store that cannot be reached exits 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics operations`, one property per parameter.

**Schema:** `AnalyticsOperationsRequest`

- `chrome_launch`: `string`
  How this run reaches Google Chrome, for one run: 'extension' (the default) drives Chrome through the Blowhorn Chrome extension and starts no Playwright Chrome; 'persistent' launches Blowhorn's own Chrome from chrome.automation_data_dir with the mapped profile directory inside it; 'cdp' attaches to a running Chrome that is ready per 'blowhorn chrome status' (daily Chrome asks you to Allow once per connection; a dedicated attach-chrome started with 'blowhorn chrome attach-chrome start' does not); and 'auto' attaches when Chrome is ready and launches otherwise. This flag, then BLOWHORN_CHROME_LAUNCH, then BLOWHORN_BROWSER_DRIVER, then defaults.chrome.launch_mode in .blowhorn.yaml, selects the driver a run actually uses. Any other value is refused before anything runs. Every browser run needs the profile mapped with 'blowhorn chrome map' first, in any mode. A scheduler tick's jobs each resolve their own mode (this flag on the tick, BLOWHORN_CHROME_LAUNCH, the job's driver mode, BLOWHORN_BROWSER_DRIVER, defaults.chrome.launch_mode, then the extension)
- `config`: `string`
  Path to global config file (default: ./.blowhorn.yaml)
- `dry_run`: `boolean`
  Simulate execution without making changes
  Default: false
- `exclude`: `string`
  Profiles to exclude when using --profile all (comma delimited); alias: --e; use 'none' or an empty string to clear configured defaults
- `group_by`: `string`
  Aggregate per profile, platform, command, day or host -- host is the machine that ran it (default: profile)
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `kind`: `string`
  Which ledger records to aggregate: run (action runs, the default) or tick (scheduler passes)
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn analytics operations' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics operations' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `since`: `string`
  How far back to read: a number with d, w, m or y (30d, 12m, 1y), or 'all' (default: 30d)
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the operations ledger aggregated for a window: totals, and one group per profile, platform,
command, day or host with its record count, failed runs, summed counts and breakdowns. A dry run
counts only in `dry_runs`.

**Schema:** `AnalyticsOperationsResponse`

- `dry_runs`: `integer` (required)
- `group_by`: `string` (required)
  Allowed values: ["profile","platform","command","day","host"]
- `groups`: `array of object` (required)
- `groups[].by_command`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].by_platform`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].by_profile`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].counts`: `RunCounts` (required)
  Summed action counts of a set of ledger records. For a scheduler tick record the counts are activities, not actions.
- `groups[].counts.attempted`: `integer` (required)
- `groups[].counts.confirmed`: `integer` (required)
- `groups[].counts.failed`: `integer` (required)
- `groups[].counts.skipped`: `integer` (required)
- `groups[].counts.unconfirmed`: `integer` (required)
  Actions clicked whose outcome was never read.
- `groups[].dry_runs`: `integer` (required)
- `groups[].failed_runs`: `integer` (required)
- `groups[].first_ts`: `string | null` (required)
- `groups[].key`: `string` (required)
  The profile, platform, command, day or host this group is.
- `groups[].last_ts`: `string | null` (required)
- `groups[].records`: `integer` (required)
- `kind`: `string` (required)
  Allowed values: ["run","tick"]
- `ok`: `any` (required)
- `records`: `integer` (required)
- `runs_dir`: `string` (required)
- `since`: `string | null` (required)
- `since_label`: `string` (required)
- `totals`: `object` (required)
- `totals.by_command`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_platform`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_profile`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_source`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.commands`: `array of string` (required)
- `totals.counts`: `RunCounts` (required)
  Summed action counts of a set of ledger records. For a scheduler tick record the counts are activities, not actions.
- `totals.counts.attempted`: `integer` (required)
- `totals.counts.confirmed`: `integer` (required)
- `totals.counts.failed`: `integer` (required)
- `totals.counts.skipped`: `integer` (required)
- `totals.counts.unconfirmed`: `integer` (required)
  Actions clicked whose outcome was never read.
- `totals.dry_runs`: `integer` (required)
- `totals.failed_runs`: `integer` (required)
- `totals.first_ts`: `string | null` (required)
- `totals.last_ts`: `string | null` (required)
- `totals.platforms_active`: `integer` (required)
- `totals.profiles_active`: `integer` (required)
- `totals.records`: `integer` (required)
- `unreadable_lines`: `integer` (required)
- `until`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsOperationsResponse`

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

**Variant:** AnalyticsOperationsResponse

- `dry_runs`: `integer` (required)
- `group_by`: `string` (required)
  Allowed values: ["profile","platform","command","day","host"]
- `groups`: `array of object` (required)
- `groups[].by_command`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].by_platform`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].by_profile`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `groups[].counts`: `RunCounts` (required)
  Summed action counts of a set of ledger records. For a scheduler tick record the counts are activities, not actions.
- `groups[].counts.attempted`: `integer` (required)
- `groups[].counts.confirmed`: `integer` (required)
- `groups[].counts.failed`: `integer` (required)
- `groups[].counts.skipped`: `integer` (required)
- `groups[].counts.unconfirmed`: `integer` (required)
  Actions clicked whose outcome was never read.
- `groups[].dry_runs`: `integer` (required)
- `groups[].failed_runs`: `integer` (required)
- `groups[].first_ts`: `string | null` (required)
- `groups[].key`: `string` (required)
  The profile, platform, command, day or host this group is.
- `groups[].last_ts`: `string | null` (required)
- `groups[].records`: `integer` (required)
- `kind`: `string` (required)
  Allowed values: ["run","tick"]
- `ok`: `any` (required)
- `records`: `integer` (required)
- `runs_dir`: `string` (required)
- `since`: `string | null` (required)
- `since_label`: `string` (required)
- `totals`: `object` (required)
- `totals.by_command`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_platform`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_profile`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.by_source`: `CountMap` (required)
  Record counts keyed by data - a command, a platform, a profile or a source name.
- `totals.commands`: `array of string` (required)
- `totals.counts`: `RunCounts` (required)
  Summed action counts of a set of ledger records. For a scheduler tick record the counts are activities, not actions.
- `totals.counts.attempted`: `integer` (required)
- `totals.counts.confirmed`: `integer` (required)
- `totals.counts.failed`: `integer` (required)
- `totals.counts.skipped`: `integer` (required)
- `totals.counts.unconfirmed`: `integer` (required)
  Actions clicked whose outcome was never read.
- `totals.dry_runs`: `integer` (required)
- `totals.failed_runs`: `integer` (required)
- `totals.first_ts`: `string | null` (required)
- `totals.last_ts`: `string | null` (required)
- `totals.platforms_active`: `integer` (required)
- `totals.profiles_active`: `integer` (required)
- `totals.records`: `integer` (required)
- `unreadable_lines`: `integer` (required)
- `until`: `string` (required)

### POST /cli/analytics/pages

List, add, remove or seed the LinkedIn pages analytics collects from for the signed-in organization, read from and written to the store: each page's name, its kind (company or showcase) and its numeric page id, from which the followers and content analytics URLs are derived. Collection walks the enabled pages; an organization with none configured collects the pages in use before per-organization configuration, and 'seed' writes those pages into the store once so the organization can edit its own list from there. --dry-run shows an add, remove or seed without writing. A store that cannot be reached exits 3.

List, add, remove or seed the LinkedIn pages analytics collects from for the signed-in organization, read from and written to the store: each page's name, its kind (company or showcase) and its numeric page id, from which the followers and content analytics URLs are derived. Collection walks the enabled pages; an organization with none configured collects the pages in use before per-organization configuration, and 'seed' writes those pages into the store once so the organization can edit its own list from there. --dry-run shows an add, remove or seed without writing. A store that cannot be reached exits 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn analytics pages`, one property per parameter.

**Schema:** `AnalyticsPagesRequest`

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
  Accepted by 'blowhorn analytics pages' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `pages_action`: `string`
  What to do: list (the default), add, remove or seed
- `pages_disabled`: `boolean`
  Add the page disabled: listed, but collection skips it until it is added again without this flag
  Default: false
- `pages_id`: `string`
  The page's numeric LinkedIn id, or its LinkedIn page URL (add)
- `pages_kind`: `string`
  The page's LinkedIn kind: company or showcase (add; read from the URL when the page value is one)
- `pages_name`: `string`
  The page's display name, as analytics history names it (add and remove)
- `platform`: `string`
  Platform scope for 'blowhorn analytics'. One of: bluesky, linkedin, x, youtube, all ('all' means every platform listed here)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn analytics pages' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

The signed-in organization's LinkedIn analytics pages (#741): for `list`, every configured
page; for `add` and `seed`, the pages the write left; for `remove`, an empty list. Each page
carries its name, its LinkedIn kind (company or showcase), its numeric page id and whether it
is enabled, plus the followers and content analytics URLs derived from the kind and id.

**Schema:** `AnalyticsPagesResponse`

- `action`: `string` (required)
  Allowed values: ["list","add","remove","seed"]
- `dryRun`: `boolean` (required)
- `ok`: `any` (required)
- `pages`: `array of object` (required)
- `pages[].content_url`: `string` (required)
- `pages[].enabled`: `boolean` (required)
- `pages[].followers_url`: `string` (required)
- `pages[].name`: `string` (required)
- `pages[].page_id`: `string` (required)
- `pages[].page_kind`: `string` (required)
  Allowed values: ["company","showcase"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, AnalyticsPagesResponse`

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

**Variant:** AnalyticsPagesResponse

- `action`: `string` (required)
  Allowed values: ["list","add","remove","seed"]
- `dryRun`: `boolean` (required)
- `ok`: `any` (required)
- `pages`: `array of object` (required)
- `pages[].content_url`: `string` (required)
- `pages[].enabled`: `boolean` (required)
- `pages[].followers_url`: `string` (required)
- `pages[].name`: `string` (required)
- `pages[].page_id`: `string` (required)
- `pages[].page_kind`: `string` (required)
  Allowed values: ["company","showcase"]

### POST /cli/report

Write analytics_report.html into your account's analytics folder, data/accounts/<user id>/analytics/ (data/machine/analytics/ when signed out). LinkedIn page figures come from the store. When the store has none, the report says so and still writes the X history and the rest. Run 'blowhorn analytics' first if you want fresh numbers.

Write analytics_report.html into your account's analytics folder, data/accounts/<user id>/analytics/ (data/machine/analytics/ when signed out). LinkedIn page figures come from the store. When the store has none, the report says so and still writes the X history and the rest. Run 'blowhorn analytics' first if you want fresh numbers.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn report`, one property per parameter.

**Schema:** `ReportRequest`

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
- `no_open`: `boolean`
  Write analytics_report.html without opening a browser
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn report' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform scope. 'blowhorn report' is not platform-specific, so the only accepted value is 'all' (the default)
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn report' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Whether the HTML analytics report was regenerated and opened. With --json, stdout is exactly this one JSON document; the summary table and progress lines are written to stderr instead. The same shape is printed with ok false (and exit 1) when generation failed.

**Schema:** `ReportResponse`

- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `generated`: `boolean` (required)
- `ok`: `boolean` (required)
- `opened`: `boolean` (required)
  Whether the report was opened in the default browser; false with --no-open.
- `path`: `string` (required)
  Where the report is (or would be) written.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ReportResponse`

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

**Variant:** ReportResponse

- `dry_run`: `boolean` (required)
- `error`: `string | null` (required)
- `generated`: `boolean` (required)
- `ok`: `boolean` (required)
- `opened`: `boolean` (required)
  Whether the report was opened in the default browser; false with --no-open.
- `path`: `string` (required)
  Where the report is (or would be) written.

