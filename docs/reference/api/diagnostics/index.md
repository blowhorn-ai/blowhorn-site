# Diagnostics API reference

> The Diagnostics operations Blowhorn defines, with their request fields and responses.

These are the Diagnostics operations from the [API reference](/docs/reference/api/), with the fields each one takes and returns.

> **Not an HTTP API:** Blowhorn provides a CLI and MCP server, not an HTTP REST listener.

## Diagnostics

### POST /cli/diagnostics/bundle

Collect a private, redacted support package locally. Nothing is uploaded. Read only the log root you name (or one scoped folder in it), never other accounts or browser profiles.

Collect a private, redacted support package locally. Nothing is uploaded. Read only the log root you name (or one scoped folder in it), never other accounts or browser profiles.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn diagnostics bundle`, one property per parameter.

**Schema:** `DiagnosticsBundleRequest`

- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `log_dir`: `string` (required)
  The log root to inspect (or one scoped folder in it); the error log and tee files are read from the scoped folder the log layout resolves.
- `output`: `string` (required)
  New private directory to create; must not exist.
- `pace`: `string`
  Accepted by 'blowhorn diagnostics bundle' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

A private local support archive, its preview manifest and approval checksum. No data has been uploaded.

**Schema:** `DiagnosticsBundleResponse`

- `compressedBytes`: `integer` (required)
- `file`: `string` (required)
- `manifest`: `object` (required)
- `manifest.createdAt`: `string (date-time)` (required)
- `manifest.files`: `array of object` (required)
- `manifest.files[].bytes`: `integer` (required)
- `manifest.files[].name`: `string` (required)
- `manifest.files[].sha256`: `string` (required)
- `manifest.missing`: `array of object` (required)
- `manifest.missing[].source`: `string` (required)
- `manifest.missing[].status`: `string` (required)
- `manifest.packageId`: `string (uuid)` (required)
- `manifest.privacy`: `string` (required)
- `manifest.schema`: `string` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, DiagnosticsBundleResponse`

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

**Variant:** DiagnosticsBundleResponse

- `compressedBytes`: `integer` (required)
- `file`: `string` (required)
- `manifest`: `object` (required)
- `manifest.createdAt`: `string (date-time)` (required)
- `manifest.files`: `array of object` (required)
- `manifest.files[].bytes`: `integer` (required)
- `manifest.files[].name`: `string` (required)
- `manifest.files[].sha256`: `string` (required)
- `manifest.missing`: `array of object` (required)
- `manifest.missing[].source`: `string` (required)
- `manifest.missing[].status`: `string` (required)
- `manifest.packageId`: `string (uuid)` (required)
- `manifest.privacy`: `string` (required)
- `manifest.schema`: `string` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)

### POST /cli/diagnostics/bundle-preview

Show every JSON file in a local support archive and its approval checksum. No upload. Inspect this exact preview before approving a transfer.

Show every JSON file in a local support archive and its approval checksum. No upload. Inspect this exact preview before approving a transfer.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn diagnostics bundle-preview`, one property per parameter.

**Schema:** `DiagnosticsBundlePreviewRequest`

- `file`: `string` (required)
  Local support.tgz to inspect.
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn diagnostics bundle-preview' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Every included JSON document in the local support archive, plus its approval checksum. No upload occurs.

**Schema:** `DiagnosticsBundlePreviewResponse`

- `compressedBytes`: `integer` (required)
- `files`: `object` (required)
- `files.environment.json`: `object` (required)
- `files.failures.json`: `array of object` (required)
- `files.logs.json`: `array of object` (required)
- `files.manifest.json`: `object` (required)
- `files.service.json`: `object` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, DiagnosticsBundlePreviewResponse`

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

**Variant:** DiagnosticsBundlePreviewResponse

- `compressedBytes`: `integer` (required)
- `files`: `object` (required)
- `files.environment.json`: `object` (required)
- `files.failures.json`: `array of object` (required)
- `files.logs.json`: `array of object` (required)
- `files.manifest.json`: `object` (required)
- `files.service.json`: `object` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)

### POST /cli/diagnostics/case-prepare

Prepare one feedback point and bind it to the exact reviewed package checksum. Writes private retry state; sends nothing.

Prepare one feedback point and bind it to the exact reviewed package checksum. Writes private retry state; sends nothing.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn diagnostics case-prepare`, one property per parameter.

**Schema:** `DiagnosticsCasePrepareRequest`

- `api_base`: `string` (required)
  Approved HTTPS Cloud origin, without path.
- `approve_sha256`: `string` (required)
  Exact SHA256 shown by bundle-preview.
- `feedback_file`: `string` (required)
  Reviewed JSON containing one feedback point and reply preference.
- `file`: `string` (required)
  Reviewed local support.tgz.
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn diagnostics case-prepare' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `state_file`: `string` (required)
  New private retry state file, never share it.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

A local feedback preview bound to an archive and request checksum. No upload and no credentials in this output.

**Schema:** `DiagnosticsCasePrepareResponse`

- `apiBase`: `string` (required)
  The approved HTTPS destination, bound to the request checksum.
- `caseId`: `string (uuid)` (required)
- `feedback`: `object` (required)
- `feedback.contactPreference`: `string` (required)
  Allowed values: ["anonymous","reply"]
- `feedback.email`: `string`
- `feedback.message`: `string` (required)
- `feedback.name`: `string`
- `feedback.reason`: `string` (required)
  Allowed values: ["feedback","issue","product","pricing","connect"]
- `requestSha256`: `string` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)
- `stateFile`: `string` (required)

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, DiagnosticsCasePrepareResponse`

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

**Variant:** DiagnosticsCasePrepareResponse

- `apiBase`: `string` (required)
  The approved HTTPS destination, bound to the request checksum.
- `caseId`: `string (uuid)` (required)
- `feedback`: `object` (required)
- `feedback.contactPreference`: `string` (required)
  Allowed values: ["anonymous","reply"]
- `feedback.email`: `string`
- `feedback.message`: `string` (required)
- `feedback.name`: `string`
- `feedback.reason`: `string` (required)
  Allowed values: ["feedback","issue","product","pricing","connect"]
- `requestSha256`: `string` (required)
- `sha256`: `string` (required)
- `state`: `string` (required)
- `stateFile`: `string` (required)

### POST /cli/diagnostics/case-send

Upload the approved support package and feedback to Cloud. Requires both preview checksums; preserves private state for safe retry.

Upload the approved support package and feedback to Cloud. Requires both preview checksums; preserves private state for safe retry.

#### Request body

**Required.**

**Content type:** `application/json`

The flags and arguments of `blowhorn diagnostics case-send`, one property per parameter.

**Schema:** `DiagnosticsCaseSendRequest`

- `approve_feedback_sha256`: `string` (required)
  Exact request digest from case-prepare.
- `approve_sha256`: `string` (required)
  Approved archive digest.
- `json_output`: `boolean`
  Emit machine-readable JSON output
  Default: false
- `pace`: `string`
  Accepted by 'blowhorn diagnostics case-send' because --pace is a global flag, but this command does no paced work -- it sleeps between nothing -- so the value changes nothing about how it runs and appears only in the Pace column of the -v summary. Resolved as CLI flag, then BLOWHORN_PACE, then defaults.pace in .blowhorn.yaml (normal when none is set); an unrecognized value is rejected before anything runs
- `state_file`: `string` (required)
  Private case retry state file.

#### Responses

##### Response 200

What the command prints to stdout with --json when it exits 0.

**Content type:** `application/json`

Verified case upload receipt or an explicit pending error. Never contains per-case credentials or contact data.

**Schema:** `DiagnosticsCaseSendResponse`

- `caseId`: `string (uuid)` (required)
- `caseUrl`: `string`
- `error`: `string`
- `httpStatus`: `integer`
- `issueUrl`: `string`
- `packageReference`: `string`
- `retryable`: `boolean`
- `sha256`: `string` (required)
- `state`: `string` (required)
  Allowed values: ["local-only","pending","issue-created","awaiting-package","submitted"]

##### Response default

What the command prints to stdout with --json when it exits non-zero: a Problem, or, for a command that reports per-item outcomes, its own shape with `ok: false`.

**Content type:** `application/json`

**Schema:** `any of Problem, DiagnosticsCaseSendResponse`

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

**Variant:** DiagnosticsCaseSendResponse

- `caseId`: `string (uuid)` (required)
- `caseUrl`: `string`
- `error`: `string`
- `httpStatus`: `integer`
- `issueUrl`: `string`
- `packageReference`: `string`
- `retryable`: `boolean`
- `sha256`: `string` (required)
- `state`: `string` (required)
  Allowed values: ["local-only","pending","issue-created","awaiting-package","submitted"]

