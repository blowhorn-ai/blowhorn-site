# Approvals API reference

> The Approvals operations Blowhorn defines, with their request fields and responses.

These are the Approvals operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Approvals

### POST /cli/approvals/approve

Approve one approval request, named by its id (as approvals list prints it). Approving

Approve one approval request, named by its id (as approvals list prints it). Approving
lifts the hold on its post and nothing else: a post that is not marked ready stays a
draft until you mark it ready (content approve). --note keeps a note with the decision.
Deciding needs the Decide Content Item Approvals permission, and without it the
decision is refused. --dry-run reads the request and says what would happen, and
decides nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn approvals approve`, one property per parameter.

**Schema:** `ApprovalsApproveRequest`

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
- `note`: `string`
  A note kept with the decision (1 to 2000 characters)
- `pace`: `string`
  Accepted by 'blowhorn approvals approve' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn approvals': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `request_id`: `string` (required)
  The approval request's id, as approvals list prints it
- `risk_profile`: `string`
  Accepted by 'blowhorn approvals approve' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `approvals approve` prints with --json: the request after the decision (`approveRequest`),
with its post read again. `decided` is false for --dry-run, which sends nothing and shows the
request as it is. Approving lifts the hold and nothing else: a post whose `content.marked_ready` is false stays a draft until it is marked ready.

**Schema:** `ApprovalsApproveResponse`

- `approval`: `Approval` (required)
  One approval request as the `approvals` commands print it: a decision your Blowhorn account asks
  a person to make about a post it holds (meshery/schemas v1beta3 `Request` of kind
  `content_item_approval`), with the post it is about and who wrote it. A post is posted only when
  two gates agree: it is marked ready (`content.marked_ready`, the `Approved?` column) and no
  request holds it. Approving a request lifts the hold and nothing else; denying it leaves the post
  held. `requester` is the person whose session or AI app made the write, and `ai_app` the OAuth
  client ID of the AI app that made it, or null when the person wrote it themselves.
- `approval.ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approval.content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approval.decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approval.decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approval.id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approval.note`: `string | null` (required)
  The note the decider left, or null.
- `approval.requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approval.requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approval.requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approval.requester.id`: `string` (required)
  The member's user id.
- `approval.requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approval.status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `decided`: `boolean` (required)
  True when the request was approved now; false for a dry run.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ApprovalsApproveResponse`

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

**Variant:** ApprovalsApproveResponse

- `approval`: `Approval` (required)
  One approval request as the `approvals` commands print it: a decision your Blowhorn account asks
  a person to make about a post it holds (meshery/schemas v1beta3 `Request` of kind
  `content_item_approval`), with the post it is about and who wrote it. A post is posted only when
  two gates agree: it is marked ready (`content.marked_ready`, the `Approved?` column) and no
  request holds it. Approving a request lifts the hold and nothing else; denying it leaves the post
  held. `requester` is the person whose session or AI app made the write, and `ai_app` the OAuth
  client ID of the AI app that made it, or null when the person wrote it themselves.
- `approval.ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approval.content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approval.decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approval.decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approval.id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approval.note`: `string | null` (required)
  The note the decider left, or null.
- `approval.requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approval.requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approval.requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approval.requester.id`: `string` (required)
  The member's user id.
- `approval.requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approval.status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `decided`: `boolean` (required)
  True when the request was approved now; false for a dry run.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)

### POST /cli/approvals/deny

Deny one approval request, named by its id. Its post stays held and is never posted

Deny one approval request, named by its id. Its post stays held and is never posted
as it is: edit it to ask again, or delete it. --note keeps a note with the decision.
Deciding needs the Decide Content Item Approvals permission, and without it the
decision is refused. --dry-run reads the request and says what would happen, and
decides nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn approvals deny`, one property per parameter.

**Schema:** `ApprovalsDenyRequest`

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
- `note`: `string`
  A note kept with the decision (1 to 2000 characters)
- `pace`: `string`
  Accepted by 'blowhorn approvals deny' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn approvals': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `request_id`: `string` (required)
  The approval request's id, as approvals list prints it
- `risk_profile`: `string`
  Accepted by 'blowhorn approvals deny' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `approvals deny` prints with --json: the request after the decision (`denyRequest`),
with its post read again. `decided` is false for --dry-run, which sends nothing and shows the
request as it is. Denying leaves the post held: it is never posted as it is.

**Schema:** `ApprovalsDenyResponse`

- `approval`: `Approval` (required)
  One approval request as the `approvals` commands print it: a decision your Blowhorn account asks
  a person to make about a post it holds (meshery/schemas v1beta3 `Request` of kind
  `content_item_approval`), with the post it is about and who wrote it. A post is posted only when
  two gates agree: it is marked ready (`content.marked_ready`, the `Approved?` column) and no
  request holds it. Approving a request lifts the hold and nothing else; denying it leaves the post
  held. `requester` is the person whose session or AI app made the write, and `ai_app` the OAuth
  client ID of the AI app that made it, or null when the person wrote it themselves.
- `approval.ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approval.content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approval.decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approval.decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approval.id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approval.note`: `string | null` (required)
  The note the decider left, or null.
- `approval.requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approval.requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approval.requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approval.requester.id`: `string` (required)
  The member's user id.
- `approval.requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approval.status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `decided`: `boolean` (required)
  True when the request was denied now; false for a dry run.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ApprovalsDenyResponse`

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

**Variant:** ApprovalsDenyResponse

- `approval`: `Approval` (required)
  One approval request as the `approvals` commands print it: a decision your Blowhorn account asks
  a person to make about a post it holds (meshery/schemas v1beta3 `Request` of kind
  `content_item_approval`), with the post it is about and who wrote it. A post is posted only when
  two gates agree: it is marked ready (`content.marked_ready`, the `Approved?` column) and no
  request holds it. Approving a request lifts the hold and nothing else; denying it leaves the post
  held. `requester` is the person whose session or AI app made the write, and `ai_app` the OAuth
  client ID of the AI app that made it, or null when the person wrote it themselves.
- `approval.ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approval.content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approval.decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approval.decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approval.id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approval.note`: `string | null` (required)
  The note the decider left, or null.
- `approval.requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approval.requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approval.requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approval.requester.id`: `string` (required)
  The member's user id.
- `approval.requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approval.status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `decided`: `boolean` (required)
  True when the request was denied now; false for a dry run.
- `dry_run`: `boolean` (required)
- `ok`: `any` (required)

### POST /cli/approvals/list

List the approval requests in your Blowhorn account, newest first: the posts it holds

List the approval requests in your Blowhorn account, newest first: the posts it holds
for approval. A post is held when your organization's plan includes approval before
publishing and whoever wrote it, directly or through an AI app, does not hold the
Decide Content Item Approvals permission. Each one's id, its post (activity, platform,
profile and text, and whether it is marked ready), who wrote it and which AI app,
and when. --status picks pending (the default), approved, denied, superseded or all.
Needs the store: unreachable is exit 3.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn approvals list`, one property per parameter.

**Schema:** `ApprovalsListRequest`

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
  Accepted by 'blowhorn approvals list' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `platform`: `string`
  Accepted and ignored by 'blowhorn approvals': this command never acts on a platform, so --platform has no effect here -- including a value inherited from BLOWHORN_PLATFORM or defaults.platform in .blowhorn.yaml
- `profile`: `string`
  Profile context (name, comma-delimited names, or 'all' alias for all profiles)
- `risk_profile`: `string`
  Accepted by 'blowhorn approvals list' because --risk-profile is a global flag, but this command does no gated work -- no Risk Profile hold, cap or pace applies to it -- so the value changes nothing about how it runs. A value after the command word wins over one before it; an unrecognized value is rejected before anything runs
- `status`: `string`
  Which requests to list: pending (the default), approved, denied, superseded or all
  Default: "pending"
- `verbose`: `boolean`
  Enable verbose output (includes COMMAND SUMMARY)
  Default: false

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

What `approvals list` prints with --json: the approval requests your Blowhorn account holds
(`listRequests`, every page), newest first, narrowed to `--status` (pending by default), each
with its post and the people it names. `warnings` names a read that only cost detail (the
organization's members, so names are null), never one that cost a request.

**Schema:** `ApprovalsListResponse`

- `approvals`: `array of Approval` (required)
- `approvals[].ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approvals[].content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approvals[].decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approvals[].decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approvals[].id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approvals[].note`: `string | null` (required)
  The note the decider left, or null.
- `approvals[].requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approvals[].requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approvals[].requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approvals[].requester.id`: `string` (required)
  The member's user id.
- `approvals[].requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approvals[].status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `count`: `integer` (required)
- `ok`: `any` (required)
- `warnings`: `array of string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, ApprovalsListResponse`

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

**Variant:** ApprovalsListResponse

- `approvals`: `array of Approval` (required)
- `approvals[].ai_app`: `string | null` (required)
  The OAuth client ID of the AI app that made the write (`createdByClient`), or null when a person made it.
- `approvals[].content`: `one of ApprovalContent, null` (required)
  The post the request is about, or null when your Blowhorn account no longer has it (deleted).
- `approvals[].decided_at`: `string | null` (required)
  When it was decided or superseded (`decidedAt`), or null while it is pending.
- `approvals[].decided_by`: `one of ApprovalPerson, null` (required)
  Who approved or denied it, or null while it is pending or when it was superseded.
- `approvals[].id`: `string` (required)
  The request's id, the ID `approvals approve` and `approvals deny` take.
- `approvals[].note`: `string | null` (required)
  The note the decider left, or null.
- `approvals[].requested_at`: `string` (required)
  When the write that needs a decision was made (the request's `createdAt`), as Cloud answered it.
- `approvals[].requester`: `ApprovalPerson` (required)
  A member of your organization an approval request names. `name` and `email` come from the
  organization's members and are null when the member is not listed there (or the members could
  not be read; the list's `warnings` then says so).
- `approvals[].requester.email`: `string | null` (required)
  The member's email, or null when unknown.
- `approvals[].requester.id`: `string` (required)
  The member's user id.
- `approvals[].requester.name`: `string | null` (required)
  The member's first and last name, or null when unknown.
- `approvals[].status`: `RequestStatus` (required)
  pending until a person decides it; approved or denied once decided; superseded when an edit or a delete of its post closed it first. Every status but pending is final. The values are meshery/schemas v1beta3 `RequestStatus`.
  Allowed values: ["pending","approved","denied","superseded"]
- `count`: `integer` (required)
- `ok`: `any` (required)
- `warnings`: `array of string` (required)

