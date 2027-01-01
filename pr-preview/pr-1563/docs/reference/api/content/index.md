# Content API reference

> The Content operations Blowhorn defines, with their request fields and responses.

These are the Content operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Content

### POST /cli/content/approve

Approve one activity by number, so a post run may publish it, and record who approved it and when in the activity's 'Approved by' column. Where your organization's plan includes approval before publishing, an account that does not hold the Decide Content Item Approvals permission is refused. An activity that is already approved is refused. --dry-run reports the activity and approves nothing.

Approve one activity by number, so a post run may publish it, and record who approved it and when in the activity's 'Approved by' column. Where your organization's plan includes approval before publishing, an account that does not hold the Decide Content Item Approvals permission is refused. An activity that is already approved is refused. --dry-run reports the activity and approves nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content approve`, one property per parameter.

**Schema:** `ContentApproveRequest`

- `activity`: `integer` (required)
  Activity number, as 'content list' prints it (stable for the life of the activity)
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
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn content approve' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn content approve' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the content row that was approved, with its resulting state, fingerprint and the 'Approved by'
record the approval wrote. `--dry-run` (the demo runs every command dry) prints the plan and approves
nothing.

**Schema:** `ContentApproveResponse`

**Variant:** ContentApproveDryRun

- `activity`: `integer` (required)
- `dry_run`: `any` (required)
- `ok`: `any` (required)

**Variant:** ContentApproveDone

- `activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `fingerprint`: `string` (required)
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
- `values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `values.Amplify`: `string` (required)
- `values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `values.Approved?`: `string` (required)
- `values.Comment on`: `string` (required)
- `values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Date Promoted`: `string` (required)
- `values.Destination`: `string` (required)
- `values.Encoded Post`: `string` (required)
- `values.GDrive Link`: `string` (required)
- `values.Image URL`: `string` (required)
- `values.Message Text`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Promote On`: `string` (required)
- `values.Promotion Link`: `string` (required)
- `values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Title`: `string` (required)
- `values.Video URL`: `string` (required)
- `values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ContentApproveResponse`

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

**Variant:** ContentApproveResponse


### POST /cli/content/delete

Delete one activity by number. Requires --yes; --dry-run reports the activity and touches nothing; --expected-fingerprint refuses the delete if the activity changed since it was read. The activity is removed from the store and every other activity keeps its number.

Delete one activity by number. Requires --yes; --dry-run reports the activity and touches nothing; --expected-fingerprint refuses the delete if the activity changed since it was read. The activity is removed from the store and every other activity keeps its number.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content delete`, one property per parameter.

**Schema:** `ContentDeleteRequest`

- `activity`: `integer` (required)
  Activity number, as 'content list' prints it (stable for the life of the activity)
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
  Refuse the write if the post's fingerprint (from 'content get' or 'content list') no longer matches
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn content delete' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn content delete' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false
- `yes`: `boolean`
  Confirm the delete; without it the command refuses and exits 1 (use --dry-run to preview)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the content activity that was deleted, with the values it held; with --dry-run, the activity and fingerprint it would delete.

**Schema:** `ContentDeleteResponse`

**Variant:** ContentDeleted

- `activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `deleted`: `any` (required)
- `ok`: `any` (required)
- `values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `values.Amplify`: `string` (required)
- `values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `values.Approved?`: `string` (required)
- `values.Comment on`: `string` (required)
- `values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Date Promoted`: `string` (required)
- `values.Destination`: `string` (required)
- `values.Encoded Post`: `string` (required)
- `values.GDrive Link`: `string` (required)
- `values.Image URL`: `string` (required)
- `values.Message Text`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Promote On`: `string` (required)
- `values.Promotion Link`: `string` (required)
- `values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Title`: `string` (required)
- `values.Video URL`: `string` (required)
- `values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]

**Variant:** ContentDeleteDryRun

- `activity`: `integer | null` (required)
- `dry_run`: `boolean` (required)
- `expected_fingerprint`: `string | null` (required)
- `ok`: `boolean` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ContentDeleteResponse`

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

**Variant:** ContentDeleteResponse


### POST /cli/content/get

Print one post by number: every column, its state, its validation problems, and the fingerprint that 'content save' and 'content delete' take as --expected-fingerprint so a later write can refuse an activity edited in the store meanwhile.

Print one post by number: every column, its state, its validation problems, and the fingerprint that 'content save' and 'content delete' take as --expected-fingerprint so a later write can refuse an activity edited in the store meanwhile.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content get`, one property per parameter.

**Schema:** `ContentGetRequest`

- `activity`: `integer` (required)
  Activity number, as 'content list' prints it (stable for the life of the activity)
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
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn content get' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn content get' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints one content row with its canonical column values, state, fingerprint and any validation errors. It carries no `ok` key.

**Schema:** `ContentGetResponse`

- `activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `fingerprint`: `string` (required)
  A hash of the values, to pass back as the expected fingerprint of an update.
- `platform`: `string` (required)
  The normalized platform name; empty when the row names none.
- `preview`: `string` (required)
- `problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `validation_errors`: `array of string` (required)
- `values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `values.Amplify`: `string` (required)
- `values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `values.Approved?`: `string` (required)
- `values.Comment on`: `string` (required)
- `values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Date Promoted`: `string` (required)
- `values.Destination`: `string` (required)
- `values.Encoded Post`: `string` (required)
- `values.GDrive Link`: `string` (required)
- `values.Image URL`: `string` (required)
- `values.Message Text`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Promote On`: `string` (required)
- `values.Promotion Link`: `string` (required)
- `values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Title`: `string` (required)
- `values.Video URL`: `string` (required)
- `values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ContentGetResponse`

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

**Variant:** ContentGetResponse

- `activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `fingerprint`: `string` (required)
  A hash of the values, to pass back as the expected fingerprint of an update.
- `platform`: `string` (required)
  The normalized platform name; empty when the row names none.
- `preview`: `string` (required)
- `problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `validation_errors`: `array of string` (required)
- `values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `values.Amplify`: `string` (required)
- `values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `values.Approved?`: `string` (required)
- `values.Comment on`: `string` (required)
- `values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Date Promoted`: `string` (required)
- `values.Destination`: `string` (required)
- `values.Encoded Post`: `string` (required)
- `values.GDrive Link`: `string` (required)
- `values.Image URL`: `string` (required)
- `values.Message Text`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Promote On`: `string` (required)
- `values.Promotion Link`: `string` (required)
- `values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Title`: `string` (required)
- `values.Video URL`: `string` (required)
- `values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]

### POST /cli/content/list

List the content queue's activities with their state and, for each, the profiles a post run would select it for right now ('Pending for' -- the same selection 'blowhorn post --check-queue' prints, read from the profiles roster). One read of the store; nothing is written and no browser opens.

List the content queue's activities with their state and, for each, the profiles a post run would select it for right now ('Pending for' -- the same selection 'blowhorn post --check-queue' prints, read from the profiles roster). One read of the store; nothing is written and no browser opens.

--profile keeps activities addressed to those profiles or to 'all'; --platform keeps one platform; --pending keeps only activities some profile would pick up now. --json is the shape the desktop app's Content screen reads, fingerprints included.

--limit reads that many activities from where --offset starts (0 when omitted), at most 500, instead of the whole queue. A larger number is read as 500. A filter still applies after that window, so the list can be shorter than the limit while more remain. With --json the answer carries window.nextOffset. --offset without --limit is an error.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content list`, one property per parameter.

**Schema:** `ContentListRequest`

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
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `limit`: `integer`
  Read at most this many activities from where --offset starts, instead of the whole queue. At most 500; a larger number is read as 500. A filter still applies after that window, so the list can be shorter while more remain. With --json the answer carries window.nextOffset.
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `offset`: `integer`
  Where a --limit window starts, in activities. Defaults to 0. Requires --limit.
- `pace`: `string`
  Accepted by 'blowhorn content list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `pending`: `boolean`
  Only posts some profile would pick up right now: the posts 'blowhorn post --check-queue' lists
  Default: false
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn content list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the content queue, optionally filtered, with each activity's state and the profiles it is still waiting on.

**Schema:** `ContentListResponse`

- `activities`: `array of object` (required)
- `activities[].activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `activities[].fingerprint`: `string` (required)
- `activities[].pending_for`: `array of string` (required)
  Profiles that have not posted this activity yet.
- `activities[].platform`: `string` (required)
- `activities[].preview`: `string` (required)
- `activities[].problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `activities[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `activities[].thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `activities[].thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `activities[].thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `activities[].thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `activities[].thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `activities[].values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `activities[].values.Amplify`: `string` (required)
- `activities[].values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `activities[].values.Approved?`: `string` (required)
- `activities[].values.Comment on`: `string` (required)
- `activities[].values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `activities[].values.Date Promoted`: `string` (required)
- `activities[].values.Destination`: `string` (required)
- `activities[].values.Encoded Post`: `string` (required)
- `activities[].values.GDrive Link`: `string` (required)
- `activities[].values.Image URL`: `string` (required)
- `activities[].values.Message Text`: `string` (required)
- `activities[].values.Platform`: `string` (required)
- `activities[].values.Profile`: `string` (required)
- `activities[].values.Promote On`: `string` (required)
- `activities[].values.Promotion Link`: `string` (required)
- `activities[].values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `activities[].values.Title`: `string` (required)
- `activities[].values.Video URL`: `string` (required)
- `activities[].values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]
- `count`: `integer` (required)
- `extra_columns`: `array of string` (required)
- `generated_at`: `string` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `missing_columns`: `array of string` (required)
- `missing_required_columns`: `array of string` (required)
- `ok`: `any` (required)
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)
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

**Schema:** `any of Problem, ContentListResponse`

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

**Variant:** ContentListResponse

- `activities`: `array of object` (required)
- `activities[].activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `activities[].fingerprint`: `string` (required)
- `activities[].pending_for`: `array of string` (required)
  Profiles that have not posted this activity yet.
- `activities[].platform`: `string` (required)
- `activities[].preview`: `string` (required)
- `activities[].problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `activities[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `activities[].thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `activities[].thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `activities[].thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `activities[].thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `activities[].thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `activities[].values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `activities[].values.Amplify`: `string` (required)
- `activities[].values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `activities[].values.Approved?`: `string` (required)
- `activities[].values.Comment on`: `string` (required)
- `activities[].values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `activities[].values.Date Promoted`: `string` (required)
- `activities[].values.Destination`: `string` (required)
- `activities[].values.Encoded Post`: `string` (required)
- `activities[].values.GDrive Link`: `string` (required)
- `activities[].values.Image URL`: `string` (required)
- `activities[].values.Message Text`: `string` (required)
- `activities[].values.Platform`: `string` (required)
- `activities[].values.Profile`: `string` (required)
- `activities[].values.Promote On`: `string` (required)
- `activities[].values.Promotion Link`: `string` (required)
- `activities[].values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `activities[].values.Title`: `string` (required)
- `activities[].values.Video URL`: `string` (required)
- `activities[].values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]
- `count`: `integer` (required)
- `extra_columns`: `array of string` (required)
- `generated_at`: `string` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `missing_columns`: `array of string` (required)
- `missing_required_columns`: `array of string` (required)
- `ok`: `any` (required)
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)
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

### POST /cli/content/posts

List the posts as one list: every post in the content queue with its own schedule inline (its 'Promote On', or not scheduled), then the schedule's jobs as rows of their own, labelled by their command. A job does not point at a post: a 'post' job drains the queue at run time, selecting by profile, platform, approval and 'Promote On', so the jobs are shown unlinked rather than joined to posts they do not name.

List the posts as one list: every post in the content queue with its own schedule inline (its 'Promote On', or not scheduled), then the schedule's jobs as rows of their own, labelled by their command. A job does not point at a post: a 'post' job drains the queue at run time, selecting by profile, platform, approval and 'Promote On', so the jobs are shown unlinked rather than joined to posts they do not name.

--profile and --platform filter both halves; --pending keeps only the posts some profile would pick up now (the jobs are not filtered by it). --json is the shape the desktop app's posts list reads, each post carrying its schedule and the jobs unlinked. One read of each half of the store; nothing is written and no browser opens.

--limit reads that many posts and that many jobs from where --offset starts (0 when omitted), at most 500 of each, instead of the whole queue and schedule. A larger number is read as 500. A filter still applies after that window, so either half can be shorter than the limit while more remain. With --json the answer carries window.nextOffset for the posts and jobs_window.nextOffset for the jobs. --offset without --limit is an error.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content posts`, one property per parameter.

**Schema:** `ContentPostsRequest`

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
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `limit`: `integer`
  Read at most this many activities from where --offset starts, instead of the whole queue. At most 500; a larger number is read as 500. A filter still applies after that window, so the list can be shorter while more remain. With --json the answer carries window.nextOffset.
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `offset`: `integer`
  Where a --limit window starts, in activities. Defaults to 0. Requires --limit.
- `pace`: `string`
  Accepted by 'blowhorn content posts' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `pending`: `boolean`
  Only posts some profile would pick up right now: the posts 'blowhorn post --check-queue' lists
  Default: false
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `risk_profile`: `string`
  Accepted by 'blowhorn content posts' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the one posts list: every post with its schedule inline (its own
`Promote On`), then the schedule's jobs as unlinked rows in their
`schedule list` shape. `ok` is false when either read reports missing columns.

**Schema:** `ContentPostsResponse`

- `count`: `integer` (required)
- `extra_columns`: `array of string` (required)
- `generated_at`: `string` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `job_count`: `integer` (required)
- `jobs`: `array of ScheduleActivity` (required)
  The schedule's jobs, unlinked: no job names a post, because a `post` job
  selects its content at run time; each job is labelled by its own command.
- `jobs[].activity`: `integer` (required)
- `jobs[].command`: `string` (required)
- `jobs[].connection`: `one of ScheduleConnection, null`
  The activity's Google Chrome connection, from the tick's gate (#1600): null when a run may start. Absent from older engines.
- `jobs[].driver_mode`: `string` (required)
- `jobs[].due`: `string` (required)
  `yes` when the activity's time has come: it is enabled and valid, no machine holds a live claim on it, and its `next_run` has passed. Always `no` when `next_run` is empty. A paused activity still reads `yes`, and `paused` says the tick is holding it.
  Allowed values: ["yes","no"]
- `jobs[].enabled`: `string` (required)
  Allowed values: ["yes","no"]
- `jobs[].errors`: `string` (required)
  Validation errors joined by a semicolon; empty when the activity is valid.
- `jobs[].held_here`: `boolean` (required)
  The claim is this install's own: this macOS user on this computer. Never decided by the hostname alone, which every macOS user on a Mac shares.
- `jobs[].last_error`: `string` (required)
- `jobs[].last_log_path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach.
- `jobs[].last_run_at`: `string` (required)
- `jobs[].lock_stale`: `boolean` (required)
- `jobs[].locked`: `boolean` (required)
- `jobs[].locked_at`: `string` (required)
- `jobs[].locked_by`: `string` (required)
- `jobs[].max_retries`: `integer` (required)
  The retry budget for each arming; see `Max Retries` in the activity's values.
- `jobs[].next_run`: `string` (required)
  When the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `jobs[].params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `jobs[].pause_reason`: `string` (required)
- `jobs[].paused`: `string` (required)
  Allowed values: ["yes","no"]
- `jobs[].paused_at`: `string` (required)
- `jobs[].paused_by`: `string` (required)
- `jobs[].platform`: `string` (required)
  The platform, or `all`.
- `jobs[].profile`: `string` (required)
  The profile, or a hyphen when the activity names none.
- `jobs[].quiet_hours`: `string` (required)
  `yes` when the activity is inside its quiet hours now (see `quiet_hours_window`): the tick holds it, unclaimed, and runs it when the window ends. Computed, never stored.
  Allowed values: ["yes","no"]
- `jobs[].quiet_hours_tz`: `string` (required)
  The zone `quiet_hours_window` is read in: an IANA name, or this computer's zone; empty when no window is set.
- `jobs[].quiet_hours_until`: `string` (required)
  When the current window ends, in local time; empty when the activity is not in quiet hours now.
- `jobs[].quiet_hours_window`: `string` (required)
  The quiet-hours window in force for the activity's profile, `HH:MM-HH:MM` like `22:00-07:00`; empty when no window is set anywhere for it.
- `jobs[].recurrence`: `string` (required)
- `jobs[].retry_count`: `integer` (required)
  Failed attempts since the activity was last armed; see `Retry Count` in the activity's values.
- `jobs[].retry_delay_minutes`: `integer` (required)
- `jobs[].risk_hold`: `string` (required)
  Why a Run now would be held, including while the profile is warming up. Empty when the activity may run. A confirmation passes this hold except when `risk_hold_source` is `published`.
- `jobs[].risk_hold_source`: `string` (required)
  Where the hold comes from. `published` is a limit the platform states, which a confirmation does not pass. Empty when `risk_hold` is empty.
- `jobs[].risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty for an activity without one profile and one platform, which names no single preset.
- `jobs[].risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen; empty with `risk_profile`.
- `jobs[].risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did, `builtin` when nothing chose one); empty with `risk_profile`.
- `jobs[].risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform names no single preset).
  Allowed values: ["yes","no",""]
- `jobs[].run_at`: `string` (required)
- `jobs[].status`: `string` (required)
  The activity's stored status, such as pending, scheduled, running, retrying or failed. Never a lock.
- `jobs_window`: `ListWindow`
  The jobs' window: the same --limit and --offset over the schedule. Present when --limit was
  given, omitted when the command reads the whole schedule.
- `jobs_window.limit`: `integer` (required)
  How many rows this window asked for. At most 500; a larger --limit is read as 500.
- `jobs_window.more`: `boolean` (required)
  Whether rows remain past this window.
- `jobs_window.nextOffset`: `one of integer, null` (required)
  Where the next window starts, or null when more is false.
- `jobs_window.offset`: `integer` (required)
  Where this window started, in rows. 0 when --offset is omitted.
- `jobs_window.total`: `one of integer, null` (required)
  How many rows the queue reports in all, or null when the page did not say.
- `missing_columns`: `array of string` (required)
  Schedule columns the store is missing, as `schedule list` reports them.
- `missing_required_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `pause`: `one of PauseState, null` (required)
  The pause every machine honours, or null.
- `posts`: `array of PostWithSchedule` (required)
- `posts[].activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `posts[].fingerprint`: `string` (required)
- `posts[].pending_for`: `array of string` (required)
  Profiles that have not posted this activity yet.
- `posts[].platform`: `string` (required)
- `posts[].preview`: `string` (required)
- `posts[].problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `posts[].schedule`: `PostSchedule` (required)
  The schedule a post carries on itself: when it is set to go out, from its own
  `Promote On`, and whether that time is still ahead. A job never supplies it -
  no job points at a post - so an empty `promote_on` is the "not scheduled" case.
- `posts[].schedule.promote_on`: `string` (required)
  The post's `Promote On`, formatted as YYYY-MM-DD HH:MM:SS; empty when the post carries none.
- `posts[].schedule.scheduled`: `boolean` (required)
  `true` when the post is in the `scheduled` state: approved, not yet promoted, and its `Promote On` is still ahead.
- `posts[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `posts[].thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `posts[].thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `posts[].thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `posts[].thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `posts[].thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `posts[].values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `posts[].values.Amplify`: `string` (required)
- `posts[].values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `posts[].values.Approved?`: `string` (required)
- `posts[].values.Comment on`: `string` (required)
- `posts[].values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `posts[].values.Date Promoted`: `string` (required)
- `posts[].values.Destination`: `string` (required)
- `posts[].values.Encoded Post`: `string` (required)
- `posts[].values.GDrive Link`: `string` (required)
- `posts[].values.Image URL`: `string` (required)
- `posts[].values.Message Text`: `string` (required)
- `posts[].values.Platform`: `string` (required)
- `posts[].values.Profile`: `string` (required)
- `posts[].values.Promote On`: `string` (required)
- `posts[].values.Promotion Link`: `string` (required)
- `posts[].values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `posts[].values.Title`: `string` (required)
- `posts[].values.Video URL`: `string` (required)
- `posts[].values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)
- `window`: `ListWindow`
  The posts' window. Present when --limit was given, omitted when the command reads the whole queue.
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

**Schema:** `any of Problem, ContentPostsResponse`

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

**Variant:** ContentPostsResponse

- `count`: `integer` (required)
- `extra_columns`: `array of string` (required)
- `generated_at`: `string` (required)
  Local time, formatted as YYYY-MM-DD HH:MM:SS.
- `job_count`: `integer` (required)
- `jobs`: `array of ScheduleActivity` (required)
  The schedule's jobs, unlinked: no job names a post, because a `post` job
  selects its content at run time; each job is labelled by its own command.
- `jobs[].activity`: `integer` (required)
- `jobs[].command`: `string` (required)
- `jobs[].connection`: `one of ScheduleConnection, null`
  The activity's Google Chrome connection, from the tick's gate (#1600): null when a run may start. Absent from older engines.
- `jobs[].driver_mode`: `string` (required)
- `jobs[].due`: `string` (required)
  `yes` when the activity's time has come: it is enabled and valid, no machine holds a live claim on it, and its `next_run` has passed. Always `no` when `next_run` is empty. A paused activity still reads `yes`, and `paused` says the tick is holding it.
  Allowed values: ["yes","no"]
- `jobs[].enabled`: `string` (required)
  Allowed values: ["yes","no"]
- `jobs[].errors`: `string` (required)
  Validation errors joined by a semicolon; empty when the activity is valid.
- `jobs[].held_here`: `boolean` (required)
  The claim is this install's own: this macOS user on this computer. Never decided by the hostname alone, which every macOS user on a Mac shares.
- `jobs[].last_error`: `string` (required)
- `jobs[].last_log_path`: `string` (required)
  The last run's log, relative to the log folder, when this computer holds it. Empty for an activity that has not run, one whose last run was on another computer or whose log is gone, and one whose last run the history read does not reach.
- `jobs[].last_run_at`: `string` (required)
- `jobs[].lock_stale`: `boolean` (required)
- `jobs[].locked`: `boolean` (required)
- `jobs[].locked_at`: `string` (required)
- `jobs[].locked_by`: `string` (required)
- `jobs[].max_retries`: `integer` (required)
  The retry budget for each arming; see `Max Retries` in the activity's values.
- `jobs[].next_run`: `string` (required)
  When the tick next takes the activity, in local time. Empty when it never will: a completed once-only activity, or a completed or failed activity with no Next Run At. Never the activity's old Run At.
- `jobs[].params`: `ScheduleParams` (required)
  The parsed Params of a schedule activity, keyed by the command's own parameter names. A value is a string, a number or a boolean as the activity's text parses.
- `jobs[].pause_reason`: `string` (required)
- `jobs[].paused`: `string` (required)
  Allowed values: ["yes","no"]
- `jobs[].paused_at`: `string` (required)
- `jobs[].paused_by`: `string` (required)
- `jobs[].platform`: `string` (required)
  The platform, or `all`.
- `jobs[].profile`: `string` (required)
  The profile, or a hyphen when the activity names none.
- `jobs[].quiet_hours`: `string` (required)
  `yes` when the activity is inside its quiet hours now (see `quiet_hours_window`): the tick holds it, unclaimed, and runs it when the window ends. Computed, never stored.
  Allowed values: ["yes","no"]
- `jobs[].quiet_hours_tz`: `string` (required)
  The zone `quiet_hours_window` is read in: an IANA name, or this computer's zone; empty when no window is set.
- `jobs[].quiet_hours_until`: `string` (required)
  When the current window ends, in local time; empty when the activity is not in quiet hours now.
- `jobs[].quiet_hours_window`: `string` (required)
  The quiet-hours window in force for the activity's profile, `HH:MM-HH:MM` like `22:00-07:00`; empty when no window is set anywhere for it.
- `jobs[].recurrence`: `string` (required)
- `jobs[].retry_count`: `integer` (required)
  Failed attempts since the activity was last armed; see `Retry Count` in the activity's values.
- `jobs[].retry_delay_minutes`: `integer` (required)
- `jobs[].risk_hold`: `string` (required)
  Why a Run now would be held, including while the profile is warming up. Empty when the activity may run. A confirmation passes this hold except when `risk_hold_source` is `published`.
- `jobs[].risk_hold_source`: `string` (required)
  Where the hold comes from. `published` is a limit the platform states, which a confirmation does not pass. Empty when `risk_hold` is empty.
- `jobs[].risk_profile`: `string` (required)
  The preset the activity resolves to, from the tick's gate; empty for an activity without one profile and one platform, which names no single preset.
- `jobs[].risk_profile_effective`: `string` (required)
  What the tick enforces: cautious while warming, whatever was chosen; empty with `risk_profile`.
- `jobs[].risk_profile_source`: `string` (required)
  The layer that chose the preset (`schedule` when the activity's own value did, `builtin` when nothing chose one); empty with `risk_profile`.
- `jobs[].risk_profile_warming`: `string` (required)
  `yes` while the profile or this computer is warming up; empty with `risk_profile` (an activity on every platform names no single preset).
  Allowed values: ["yes","no",""]
- `jobs[].run_at`: `string` (required)
- `jobs[].status`: `string` (required)
  The activity's stored status, such as pending, scheduled, running, retrying or failed. Never a lock.
- `jobs_window`: `ListWindow`
  The jobs' window: the same --limit and --offset over the schedule. Present when --limit was
  given, omitted when the command reads the whole schedule.
- `jobs_window.limit`: `integer` (required)
  How many rows this window asked for. At most 500; a larger --limit is read as 500.
- `jobs_window.more`: `boolean` (required)
  Whether rows remain past this window.
- `jobs_window.nextOffset`: `one of integer, null` (required)
  Where the next window starts, or null when more is false.
- `jobs_window.offset`: `integer` (required)
  Where this window started, in rows. 0 when --offset is omitted.
- `jobs_window.total`: `one of integer, null` (required)
  How many rows the queue reports in all, or null when the page did not say.
- `missing_columns`: `array of string` (required)
  Schedule columns the store is missing, as `schedule list` reports them.
- `missing_required_columns`: `array of string` (required)
- `ok`: `boolean` (required)
- `pause`: `one of PauseState, null` (required)
  The pause every machine honours, or null.
- `posts`: `array of PostWithSchedule` (required)
- `posts[].activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `posts[].fingerprint`: `string` (required)
- `posts[].pending_for`: `array of string` (required)
  Profiles that have not posted this activity yet.
- `posts[].platform`: `string` (required)
- `posts[].preview`: `string` (required)
- `posts[].problem`: `ContentActivityProblem`
  Why a content activity could not be read as stored, present only when it could not: its stored
  Promote On is no time Blowhorn can read. The activity's state is `invalid`, its Promote On shows the
  stored text as is, and it is never posted; the rest of the queue is read and posted as usual. Fix
  the time and it reads again.
- `posts[].schedule`: `PostSchedule` (required)
  The schedule a post carries on itself: when it is set to go out, from its own
  `Promote On`, and whether that time is still ahead. A job never supplies it -
  no job points at a post - so an empty `promote_on` is the "not scheduled" case.
- `posts[].schedule.promote_on`: `string` (required)
  The post's `Promote On`, formatted as YYYY-MM-DD HH:MM:SS; empty when the post carries none.
- `posts[].schedule.scheduled`: `boolean` (required)
  `true` when the post is in the `scheduled` state: approved, not yet promoted, and its `Promote On` is still ahead.
- `posts[].state`: `ContentActivityState` (required)
  Where a content activity stands. `pending` is ready to post, `scheduled` waits for its Promote On time,
  `draft` is not marked ready (Approved? no), `held` is marked ready and held for approval in your
  Blowhorn account (an approval request is open on it), `partial` has posted for some profiles, `done`
  for all, `unread` was clicked with its outcome never read, `invalid` has a Promote On that cannot be
  read and `unsupported` names no known platform. Only `pending` (and `partial`, for the profiles it
  still owes) is posted: an activity is posted only when it is marked ready and not held.
  Allowed values: ["pending","scheduled","draft","held","partial","done","unread","invalid","unsupported"]
- `posts[].thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `posts[].thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `posts[].thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `posts[].thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `posts[].thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `posts[].values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `posts[].values.Amplify`: `string` (required)
- `posts[].values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `posts[].values.Approved?`: `string` (required)
- `posts[].values.Comment on`: `string` (required)
- `posts[].values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `posts[].values.Date Promoted`: `string` (required)
- `posts[].values.Destination`: `string` (required)
- `posts[].values.Encoded Post`: `string` (required)
- `posts[].values.GDrive Link`: `string` (required)
- `posts[].values.Image URL`: `string` (required)
- `posts[].values.Message Text`: `string` (required)
- `posts[].values.Platform`: `string` (required)
- `posts[].values.Profile`: `string` (required)
- `posts[].values.Promote On`: `string` (required)
- `posts[].values.Promotion Link`: `string` (required)
- `posts[].values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `posts[].values.Title`: `string` (required)
- `posts[].values.Video URL`: `string` (required)
- `posts[].values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]
- `roster`: `AvailabilityStatus` (required)
  Whether a source a command reads (the store's credentials, the roster) could be read, and the one sentence why not.
- `roster.available`: `boolean` (required)
- `roster.error`: `string | null` (required)
- `window`: `ListWindow`
  The posts' window. Present when --limit was given, omitted when the command reads the whole queue.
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

### POST /cli/content/save

Create a post, or update one in place, from a JSON object of column: value pairs in the queue's own column names. Without --activity a new activity is created and given the next activity number; with --activity the payload is merged over that activity, and every column it does not name is left as it was.

Create a post, or update one in place, from a JSON object of column: value pairs in the queue's own column names. Without --activity a new activity is created and given the next activity number; with --activity the payload is merged over that activity, and every column it does not name is left as it was.

Platform must be one 'blowhorn post' publishes to (bluesky, github, hn, layer5, linkedin, meshery, reddit, slack, x, youtube); Approved? takes yes or no (JSON true/false are written as yes/no); Promote On must parse (YYYY-MM-DD HH:MM:SS); Profile must name a profile the store knows, or 'all'. Visibility (private, unlisted or public), Short and Community (yes or no) are YouTube settings, kept beside the columns: blank leaves one unset, and any other platform refuses them. Unknown fields are refused rather than written. --expected-fingerprint refuses the write if the activity changed since 'content get' or 'content list' read it. --dry-run prints the payload and touches nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn content save`, one property per parameter.

**Schema:** `ContentSaveRequest`

- `activity`: `integer`
  Activity number to update in place; omit to create a new activity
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
  Refuse the write if the post's fingerprint (from 'content get' or 'content list') no longer matches
- `headed`: `boolean`
  Keep the browser window visible and in front (overrides --headless) so a person can finish a sign-in or challenge
  Default: false
- `headless`: `boolean`
  Run unattended in a background browser window: never headless (Chrome would announce the run as HeadlessChrome to every site) and no waiting for a person at a sign-in or challenge. When the run attaches to your running Chrome (--chrome-launch cdp, or auto while 'blowhorn chrome status' says ready) the tab opens in its own visible Chrome window instead: a hidden tab is throttled, so the previous app is only re-activated once
  Default: false
- `json_output`: `boolean`
  Emit machine-readable JSON output (the shape the desktop app's Content screen reads)
  Default: false
- `log_dir`: `string`
  Directory where daily rotated stdout/stderr logs are persisted while still streaming to the console
- `pace`: `string`
  Accepted by 'blowhorn content save' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `payload`: `string` (required)
  JSON object of Content column: value pairs in the queue's own column names, for example '{"Platform":"x","Profile":"company","Message Text":"hello","Approved?":"yes"}'
- `platform`: `string`
  Platform filter for 'blowhorn content': 'content list' keeps the activities whose Platform column names this platform, and no other content subcommand reads it. One of: bluesky, github, hn, layer5, lfx, linkedin, meshery, reddit, slack, x, youtube, all ('all' applies no filter, so every activity is listed)
  Default: "all"
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
  Default: "all"
- `reply_to_id`: `string`
  Item this new activity answers directly, by item id; needs --thread-id
- `risk_profile`: `string`
  Accepted by 'blowhorn content save' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `thread_id`: `string`
  Thread this new activity joins, as the root item's id (the id the root's save returned)
- `thread_index`: `integer`
  Position of this new activity in its thread, counting from 1 (the root carries no thread fields and counts as 0); needs --thread-id
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Prints the content row that was created or updated, with its resulting state and fingerprint; with --dry-run, the payload, activity, fingerprint and thread it would write.

**Schema:** `ContentSaveResponse`

**Variant:** ContentSaveWritten

- `activity`: `ActivityNumber` (required)
  An activity's number as the store issues it: a positive integer, counted from 1 per organization,
  stable for the life of the activity and never a position. A fresh organization's first activity is 1.
- `created`: `boolean` (required)
- `fingerprint`: `string` (required)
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
- `thread`: `ContentThread` (required)
  One content item's thread identity, beside its values. Always present: an item
  stored with no thread reads as a standalone item (item_id empty, the rest null).
- `thread.item_id`: `string` (required)
  The item's own id, which a reply names as replyToId.
- `thread.reply_to_id`: `string | null` (required)
  Id of the item this item answers directly, or null on an item that carries no thread.
- `thread.thread_id`: `string | null` (required)
  Id of the thread's root item, or null on an item that carries no thread.
- `thread.thread_index`: `integer | null` (required)
  Position of the item in its thread from 1, or null on an item that carries no thread.
- `values`: `ContentValues` (required)
  A content activity's columns, each a string (empty when unset): the post's platform, profile, text and
  media, whether it is approved, when it is promoted and where it landed. A YouTube activity also carries
  its YouTube settings (Visibility, Short, Community), each present only when set.
- `values.Amplify`: `string` (required)
- `values.Approved by`: `string` (required)
  Who approved the activity and when ("<who> at <when>"), recorded by 'blowhorn content approve'; empty until then. A record, never set from a payload.
- `values.Approved?`: `string` (required)
- `values.Comment on`: `string` (required)
- `values.Community`: `string`
  A YouTube setting, present only when set - whether the activity is a post on the channel's Posts tab rather than an upload. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Date Promoted`: `string` (required)
- `values.Destination`: `string` (required)
- `values.Encoded Post`: `string` (required)
- `values.GDrive Link`: `string` (required)
- `values.Image URL`: `string` (required)
- `values.Message Text`: `string` (required)
- `values.Platform`: `string` (required)
- `values.Profile`: `string` (required)
- `values.Promote On`: `string` (required)
- `values.Promotion Link`: `string` (required)
- `values.Short`: `string`
  A YouTube setting, present only when set - whether the upload is a Short. Absent means no. Any other platform refuses it.
  Allowed values: ["yes","no"]
- `values.Title`: `string` (required)
- `values.Video URL`: `string` (required)
- `values.Visibility`: `string`
  A YouTube setting, present only when set - who can see the upload. Absent means private. Any other platform refuses it.
  Allowed values: ["private","unlisted","public"]

**Variant:** ContentSaveDryRun

- `activity`: `integer | null` (required)
- `dry_run`: `boolean` (required)
- `expected_fingerprint`: `string | null` (required)
- `ok`: `boolean` (required)
- `payload`: `object` (required)
  The --payload document as given.
- `thread`: `one of null, object` (required)
  The thread flags given, or null when none was.

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ContentSaveResponse`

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

**Variant:** ContentSaveResponse


