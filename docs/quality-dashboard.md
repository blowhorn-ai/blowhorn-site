# Quality dashboard

The internal dashboard at
[internal.blowhorn.ai](https://internal.blowhorn.ai/internal/engineering/build-release/quality-dashboard/)
shows the product's recorded test results. `.github/scripts/product-ci/collect.py`
files the results on the product repository's `test-results` branch, and
`.github/scripts/internal_quality.py` builds the pages from that branch at each
internal build. It is a view, never a gate.

## How gate runs arrive

A recording gate run (`make tests-gate` in the product) reaches `test-results`
in one of two ways. A computer that may push to the branch files its run there
directly. Any other computer pushes a branch of its own,
`test-results-inbox/<run>`, with one file at the path the run takes on
`test-results`.

On each pass the collector copies every inbox file that reads as a gate run onto
`test-results`, filed as history (not on master). It deletes the inbox branch
only after that push succeeds, so a failed push loses nothing and the next pass
tries again. A run that also reached `test-results` directly is already filed:
its copy there is left as it is and its inbox branch is deleted. A branch
holding anything else stays and is named in the collector's output.

## What a result cell says

A cell such as `✅ 9/10 · healthy since Dec 22 (5 runs)` has three parts.

- **Latest result** of the case or suite. Cases count master runs only. A suite
  counts every ledger row.
- **Passes out of the last ten records.** The last ten are taken first. Ignored
  records stay in the total and are also counted apart (`8/10, 2 ignored`).
- **How long it has held**: how many records in a row had the latest result, and
  the date of the first one.

When a passed full run of master leaves a case out, the case stops counting. If
it comes back, its streak starts again. Its history keeps every run.

## Case history

A case result opens `quality-dashboard/history/?t=<target>&c=<case>`. The page
reads `/internal/quality-history/<target>.json`, one file per test target, built
into the internal site only. `<target>` is the target's name as a slug, with a
short hash added when two targets share a slug. Each file holds:

| Key | Value |
| --- | --- |
| `repo` | The product repository's URL. |
| `run_url` | The pattern a workflow link must match. |
| `runs` | One row per run: time, platform, suite, commit, workflow link, full commit SHA, whether it is on master. |
| `cases` | Each case's description, source file and `[run row, outcome]` pairs. |

## Links

A workflow link is shown only for a run of `blowhorn-ai/blowhorn-site`, whose
runners record results. The suite ledger records no workflow run.

A commit is linked only by a full SHA known to be on GitHub. Many local gate
runs name commits that were never pushed. The collector asks GitHub about each
recorded commit and writes `pushed.json.gz` on the data branch: recorded id to
full SHA. It asks again for unknown ones on each pass. If the lookup fails, the
results are still filed and those commits stay plain text.
