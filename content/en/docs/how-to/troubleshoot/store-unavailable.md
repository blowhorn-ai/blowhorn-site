---
title: "Fix cannot reach your account"
description: "What to do when a command says it cannot reach your Blowhorn account and exits 3."
weight: 195
---

Every command that needs your Blowhorn account prints one sentence and exits 3
when it cannot use the account. When the cause is a missing or refused sign-in,
the command also prints ``Run `blowhorn auth login` to sign in.`` and its summary
says `error: not signed in` rather than `error: store unavailable`. Your
profiles, content items, schedules and run history live in your account, not on
this computer, so there is no local copy to fall back to. A tick in that state claims nothing and runs nothing, but still
writes its heartbeat, so `blowhorn schedule status` keeps answering with your
account as the last tick saw it.

## Check the connection

Ask now. `schedule status` never asks, because the app polls it every 15
seconds:

```bash
blowhorn store
```

Its `cloud` line either says `Connected to Blowhorn.` and the command exits 0,
or names the cause and the command exits 3. Find that sentence below.

## Fix the cause

| `blowhorn store` says | Do this |
| --- | --- |
| `Not signed in to Blowhorn. Sign in to continue.` | Run `blowhorn auth login`, or sign in from the app. |
| `Blowhorn refused the sign-in. Sign in again to continue.` | Your sign-in expired or was revoked. Run `blowhorn auth login` again. |
| `Your Blowhorn account is not a member of the selected organization.` | Sign in with the account that belongs to the organization, or run `blowhorn auth switch-organization` to pick one of yours. |
| `Update Blowhorn ...` or `Blowhorn's server speaks contract ...` | This build is too old for the server. [Update Blowhorn](/docs/how-to/manage/update-blowhorn/). |
| `Blowhorn is unreachable.` or `Blowhorn answered HTTP ...` | Check this computer's network, then run `blowhorn store` again until it answers. |
| `This Blowhorn server does not serve the store routes yet.` | The server you are signed in to is older than this build. Nothing on this computer fixes it; tell your Blowhorn contact. |

Once `blowhorn store` answers, ticks resume claiming on their next pass. Due
times carried forward while your account was out of reach, so a recurring
activity runs once, not once per missed interval.

Blowhorn no longer offers a local or self-hosted store. Settings for one left
in `.blowhorn.yaml` or `~/.config/blowhorn/store.yaml` by an older version are
not read, and nothing stored there is brought into your account.

## When your account answers but refuses

A successful `blowhorn store --json` check (`ok: true`, `reachable: true`)
means Blowhorn could reach your account and read the selected organization's
membership. It does not test permission to read content or use the posting
queue. If a content command reports `blowhorn-engine-1030`,
check the organization in `blowhorn auth status --json`. If you meant to
work in a different organization, run
`blowhorn auth switch-organization ORGANIZATION_ID` with that organization's
ID, then repeat the same content command. If the original organization is
the right one, ask an admin there for access instead.

Your account can be reachable and still refuse one read or write. The
command exits 3 with one of these sentences, and the app shows the same
cause where the page would have been, such as Performance or Activity.

| The command says | What it means | Do this |
| --- | --- | --- |
| `The selected organization's plan does not include ...` | The organization has no Blowhorn plan, or one without this feature. Your permissions are not the problem. | The sentence names the plans that include it and who can change the plan. Ask an organization admin or owner to choose one on the plans page it names, or run `blowhorn auth switch-organization` to work in an organization whose plan includes it. |
| `The signed-in Blowhorn account lacks permission in the selected organization.` | The organization's plan allows it, but your role there does not. | Ask an organization admin or owner for the permission, or switch organization. |
| `Blowhorn's server does not serve '...' yet. It is not available on Blowhorn until then.` | Your account answered, but the server you are signed in to does not have the step named in quotes yet, such as `upsert_metric_subjects` when analytics stores a new page's readings. Nothing was written for that step. | Nothing on this computer fixes it, and running the command again gives the same answer. Tell your Blowhorn contact the name in quotes. |

`blowhorn auth status --json` shows the selected organization's plan and the
permissions your account holds there. These refusals are codes
[blowhorn-engine-1029](/docs/reference/error-codes/blowhorn-engine-1029/)
and [blowhorn-engine-1030](/docs/reference/error-codes/blowhorn-engine-1030/).

## When Blowhorn asks you to slow down

Blowhorn limits how many requests each account makes per minute. Over
that rate it asks for a pause instead of answering. Your account is not down.
Blowhorn waits the time it is asked to, up to a minute, and tries again on its
own. A command that is still refused after that prints

```text
Blowhorn is rate limiting this account (schedules); retrying in 5s.
```

and exits 3. With `--json` the answer also carries the code
[`blowhorn-engine-1031`](/docs/reference/error-codes/blowhorn-engine-1031/)
and `retry_after`, the whole seconds to wait.

In the app, a save or a list that your account refuses this way says "Your
Blowhorn account is being rate limited. Try again in 5 seconds." A list's
notice has a Try again button: wait that long, then press it. A save keeps
what you typed in the form: wait that long, then save again. For the scheduler's own passes the app says "Blowhorn
asked this computer to slow down for a moment. It will retry on its own."
There is nothing to fix: the next pass tries again. Run records waiting in the spool go back a few at a time, in the
order they were written, and stop at the first refusal, so the records behind
it wait their turn rather than being lost or reordered.

## What the run did while your account was out of reach

Run records waited in the local spool and replay on the next pass or run that
reaches your account, which prints how many it replayed. To send them now:

```bash
blowhorn store --replay-spool
```

Commands that never need your account kept running throughout.

## Related

- [Create a Blowhorn account](/docs/how-to/set-up/create-an-account/) - sign up or sign in
- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - what a tick does when your account answers
- [Find out why a job did not run](/docs/how-to/schedule/why-not-run/) - read one activity after the outage
- [Troubleshooting](/docs/how-to/troubleshoot/troubleshooting/) - start from a symptom instead
