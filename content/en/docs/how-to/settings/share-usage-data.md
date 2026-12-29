---
title: "Turn anonymous usage data on or off"
description: "Choose whether your Blowhorn account shares anonymous usage data for product improvement, in the app or from the command line."
weight: 190
---


Your Blowhorn account has one setting for anonymous usage data. When it is
on, Blowhorn may share anonymous usage data, such as which features run and
how often, to help us decide what to improve; with it off, none is shared.
Today that is a count of the help pages and web links you open from the app,
sent with a random install ID made only for this. It is **on** until you turn
it off. What it covers, and
what it never covers, is under
[Anonymous usage data](/docs/explanation/your-data/#anonymous-usage-data).

The setting belongs to your account, not to one computer, so every computer
you sign in to Blowhorn on follows it.

## In the app

1. Open **Settings** from the account menu.
2. In the Privacy card, switch **Usage sharing** off (or back on).

The line under the switch says your choice is saved and that Blowhorn sends counts of the help and web links you open, with a random install ID. The info button beside Usage sharing explains the choice, and that failure reports are a separate choice: the Send failure reports switch below it in the same card.

The switch saves to your account straight away. While your account cannot
be read (you are signed out or offline) the switch is disabled and shows the
default, on; nothing is saved later on your behalf. To change it, sign in and
get online, then come back to Settings and use the switch.

## From the command line

Show the current setting and whether your account holds it or it is the
default:

```bash
blowhorn auth anonymous-usage-stats
```

Turn it off, or back on:

```bash
blowhorn auth anonymous-usage-stats --off
blowhorn auth anonymous-usage-stats --on
```

Both need you to be signed in (`blowhorn auth login`). Add `--dry-run` to see
what would change without saving anything.

## What is sent, and how to stop it

When sharing is on, the app sends a day-by-day count for each help page or
site you open, plus a random install ID that is made on your computer for this
purpose only. Switching sharing off stops the counting, deletes counts not yet
sent, and stops the install ID being made. Counts the app spooled while you were
offline are sent the next time the app starts or the next day. If this computer has not yet seen your choice (for example right after signing in), the daily send reads it from your account first, and holds the counts if it cannot.

## Not the same as failure reports

Failure reports are a separate setting, **Send failure reports**, in the same
Privacy card in Settings, described under
[Failure reports](/docs/explanation/your-data/#failure-reports). While it is
on, a report is sent to Blowhorn in the background when something fails, with
nothing shown. A failed Reddit post can also send a scrubbed copy of the page,
where names and text you typed can remain. Turning it off sends nothing more and
deletes any report or page copy still waiting to be sent. The same choice is `blowhorn config set
defaults.diagnostics.enabled false`. Turning one off leaves the other as it is.

## Related

- [What Blowhorn keeps, and where](/docs/explanation/your-data/)
- [`blowhorn auth`](/docs/reference/cli/auth/) - every flag of `auth anonymous-usage-stats`.
