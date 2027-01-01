---
title: "Find out why a job did not run"
description: "Ask Blowhorn why one scheduled activity ran or not, in one read-only command."
weight: 152
---


One command names the reason an activity has or has not run on this computer, in the
order the scheduler itself decides it, and ends in one plain sentence:

```bash
blowhorn schedule why 7
```

```text
activity 7 · post · your-profile · linkedin

  state          in effect
  valid          yes
  paused         no - activity not paused, studio not paused, all-machines not paused
  due            yes - next_run_at 2026-08-31 06:00:00, 14 min ago
  claimed        yes - laptop:9912 since 2026-08-31 06:02:10, lease expires 2026-08-31 06:32:10
  this machine   studio · store reachable · last pass 2026-08-31 06:14:02 (2 min ago)
  last run       2026-08-30 06:03:11 on laptop · ok · 12 attempted, 12 confirmed

studio did not run activity 7 because laptop:9912 claimed it at 2026-08-31 06:02:10 and still holds the lease (expires 2026-08-31 06:32:10).
```

Read it top to bottom: state (in effect or on hold), valid, paused (naming the scope and how to lift
it), quiet hours, plan, due, claimed, this computer, last run. The closing sentence is the answer;
quote it in a bug report with `--json` for the same answer scripts can read.

## What the common answers mean

- **On hold.** The activity's `Enabled` column is no. It is a hold, not a pause: `blowhorn schedule release --activity 7` puts it back in effect.
- **Paused.** The scope is named: the activity, this computer, or all computers. Lift
  it with `blowhorn schedule resume`, with `--all` or `--activity 7` to match.
- **Quiet hours.** The window and the hour it lifts are named, including quiet
  hours inherited from the cautious Risk Profile while a profile or computer
  warms up (22:00-07:00, named as coming from your cautious risk profile). The
  activity stays due and runs when the window ends.
- **Plan.** With plan checks on (`BLOWHORN_ENTITLEMENT=required`), your plan does
  not include scheduling, or was not read in the last 72 hours. The activity
  stays due, nothing is deleted or sent, and it runs once the plan allows it.
  No flag lifts it, and `blowhorn schedule trigger-now` exits 1 naming it. A
  post held for a day or more waits for you: `trigger-now` runs it. On a plan
  without scheduling, **Run now** in the app sends that one activity once; see
  [Send a post on a plan without scheduling](/docs/how-to/publish/send-on-the-free-plan/).
  `schedule list` shows these under "Held (plan)".
- **Claimed by another computer.** A claim is a lease, not a lock: the holder
  renews it while the job runs, and a dead computer stops
  renewing, so its activities return to the pool when the lease lapses. `schedule
  list` names every holder in its Locked By column; your own claims read
  `(this machine)`. Another user's claims on the same computer do not: they
  share the computer's name, not your install.
- **Not due.** `Next Run At` has not passed yet. The service wakes for it when it
  comes; `schedule status` says whether the service is still passing over the
  schedule on this computer.
- **Run history cannot be trusted.** No limit can be checked, so nothing scheduled
  runs. The `run history` line carries the reason:
  - *could not be read*: the hold lifts when your account answers again.
  - *is missing* runs, or runs are *filed under another organization*: the hold lifts
    when the history lists them again, or once they are more than 72 hours old; the
    hold says that time ("it can run after").
  - *too long to read back*: make activities repeat less often, or turn some off.
  - *this computer's own run record could not be read*: check that you can open the
    `runs` folder, whose path `blowhorn schedule status --json` gives as `runs_dir`. If
    you can, a line in it is damaged, and the hold lifts 72 hours after the next run or
    pass recorded after it.

  [What every limit counts](/docs/reference/configuration/#the-run-history-every-limit-counts)
  has the rule.
- **Gave up.** The last run used the activity's final retry, so it is `failed`
  with no next time. For a repeating activity the whole series has stopped -
  deliberately: repeated failures usually mean a broken sign-in or a platform
  checkpoint, and retrying on the recurrence risks the account. Give the
  activity a new time to restart it (the series, if it repeats) with a fresh
  set of retries.
- **Invalid.** `blowhorn schedule validate` names what the activity breaks.
- **Out of date.** `schedule status` names the cause `app_outdated`: the
  server's minimum app version is newer than this build, so the pass
  claims nothing and every activity stays due. Update Blowhorn
  ([Update Blowhorn](/docs/how-to/manage/update-blowhorn/)) and the next pass
  claims again; nothing is lost, because due activities are not
  consumed by a pass that refuses to claim.

The command is read-only: it claims nothing, runs nothing and changes nothing,
so it is safe against an activity that is mid-flight.

## Related

- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - create activities and run passes by hand
- [Pause and resume posting](/docs/how-to/schedule/pause/) - lift the scope that holds the activity
- [Review what ran](/docs/how-to/measure/review-runs/) - the ledger behind "last run"
- [Troubleshooting](/docs/how-to/troubleshoot/troubleshooting/) - start from a symptom instead
