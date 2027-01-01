---
title: "Change your defaults"
description: "Set pace, excluded profiles, dry-run default, notifications and logs, in the app or the config file."
weight: 170
aliases: [/docs/how-to/configure-blowhorn/]
---


Set the defaults every run starts from: pace, excluded profiles, dry-run,
notifications and logs. Change them in the app, or with `blowhorn config set`
for the whole checkout. In the app, pace, daily caps, quiet hours, how much
runs at once, approval before publishing (a Team plan feature) and dry fire are
on the Posture screen; the rest
are on Settings' **Advanced** page.

## See what is in effect

```bash
blowhorn config show
blowhorn config show --json
```

## Change a default

```bash
blowhorn config set defaults.pace slow
blowhorn config set defaults.exclude ada,company
blowhorn config set defaults.dry_run true
```

A flag beats an environment variable, which beats `.blowhorn.yaml` in the
directory you run from, which beats the built-in. Every option and its
environment variable is listed in the configuration reference.

## Slow one platform down

Pace is per platform when you want it to be: X and LinkedIn can run slow
while Slack and GitHub run at the normal pace.

```bash
blowhorn config set defaults.pace_by_platform.x slow
blowhorn config set defaults.pace_by_platform.linkedin slow
blowhorn config set defaults.pace normal
```

or, in `.blowhorn.yaml`:

```yaml
defaults:
  pace: normal
  pace_by_platform:
    x: slow
    linkedin: slow
    hn: 1.5
```

A platform with no entry runs at `defaults.pace`. A `--pace` flag (or
`BLOWHORN_PACE`) covers every platform for that run, so a one-off run can
override the standing per-platform paces. `blowhorn config show --json`
reports the effective pace for every platform and which setting supplied
it.

In the app, **By platform** on the Posture screen shows the same per-platform
paces: pick a platform by its logo, then choose **fast**, **normal** or **slow**
for it, or **default** to run at the pace for every platform again. A pace set
as a number in the file shows as its own read-only segment (such as `1.5x`);
choosing any other pace replaces it. Each choice saves as you make it. While
`BLOWHORN_PACE` is set, the window says that pace is in effect on every platform.

## Cap a day's actions

Every platform and action has a built-in daily ceiling, the safe limit. In **By
platform** on the Posture screen each action is a standing slider, named under
it (**New activity**, **Reactions**, **Comments**, **Shares**, **Outreach** and
**Accepts**, as the platform has them), with its **Safe limit** marked and the
track past it hatched as out of bounds. Slide a cap down to set your own; the
thumb stops at the safe limit. A slider you have not set stays neutral, and the
ceiling applies.

A cap saves when you let go of the thumb, and one pushed all the way to the wall
is saved at the safe limit itself. Double-click a slider, or choose **Reset to
safe limits**, to clear your caps back to unset. A cap of your own can only
lower the ceiling, never raise it.

A cap you set is coloured by how hard it pushes, with the word beside the count
so colour is never the only sign. The levels are **Safety on** (teal) up to
Safety on's share of the ceiling, **Weapons tight** (yellow) up to Weapons
tight's share, **Weapons free** (orange) above that, and **At limit** (red) at
the safe limit. Under each slider, the platform's own published daily limit is
shown beside the safe limit (for example "X allows 400"), or "publishes none"
when the platform publishes no count.

YouTube is on that row of logos, with **New activity**, **Comments** and
**Reactions** sliders. The list above the sliders is Blowhorn's own
per-activity ceilings, read from `platforms capabilities`, and the sliders do
not change that list. The outreach slider stays off for YouTube until a
subscribe command exists to enforce it. The counts and the
pages checked are on the
[YouTube reference](/docs/reference/platforms/youtube/#per-profile-daily-ceilings).

The same window draws how runs overlap under the rules in force, with one
sentence that says it in words: Safety on runs one activity at a time across
every profile, and Weapons tight lets different platforms run side by side
while profiles on one platform take turns. Weapons free lets different profiles
run side by side, even on the same platform, while each profile does one thing
at a time on that platform. A concurrency setting of your own beats the preset
in the picture, as it does in the engine; see
[Concurrency](/docs/reference/configuration/#concurrency).

```bash
blowhorn config set defaults.caps.x.post_per_day 3
```

To read one option and learn which document holds it:

```bash
blowhorn config get defaults.profile
```

Blowhorn reaches your account through `blowhorn auth login`, not through an
option. The one store option is `defaults.store.organization`, which picks the
organization Blowhorn uses when the sign-in did not choose one.

## Warm up new profiles, or turn it off

A new profile or computer runs under Safety on while it warms up: 14 days,
starting at a quarter of Safety on's daily caps. Change the length or the
starting share, or turn it off, under Posture › Limits › When and who says
yes, or from a terminal:

```bash
blowhorn config set defaults.warmup_days 7
blowhorn config set defaults.warmup false
```

Every field there shows the value in force when you have set none: quiet
hours show your preset's window (22:00-07:00 under Safety on, none
otherwise), the time zone shows this computer's, and the run limit shows the
preset's (1 under Safety on, no limit otherwise).

## Choose where output is written

```bash
blowhorn post --profile ada --log-dir ./logs      # this run only
export BLOWHORN_LOG_DIR=./logs                    # this shell
blowhorn config set defaults.logs.directory ./logs
```

## Choose how long the daily logs are kept

```bash
blowhorn config set defaults.logs.retention_days 7     # keep a week
blowhorn config set defaults.logs.retention_days 0     # keep every daily log
export BLOWHORN_LOG_RETENTION_DAYS=7                   # this shell
```

Every run deletes daily logs older than that (30 days if you set nothing),
judged by the date in the file name. Nothing else in the directory is pruned.

## Related

- [Choose how Blowhorn reaches Chrome](/docs/how-to/settings/launch-mode/) - the launch and driver settings these defaults sit above
- [Schedule a job](/docs/how-to/schedule/schedule-a-job/) - per-job parameters that beat these defaults
- [Review what ran](/docs/how-to/measure/review-runs/) - read the logs these settings keep
- [Choose your rules of engagement](/docs/how-to/settings/choose-your-rules-of-engagement/) - the preset these dials start from, and the Posture screen
- [You're in control](/docs/explanation/youre-in-control/) - how pace and dry run fit with the built-in limits
