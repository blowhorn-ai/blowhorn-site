# Invite connections to follow a LinkedIn Page


> Invite your LinkedIn connections to follow a Page you manage, with a preview first and a bound on how many.


Send Page-follow invitations with `blowhorn invite`. It takes your
connections from the Page's invitation dialog, or from a LinkedIn
`Connections.csv` export placed in the profile's cache folder, and invites them
to follow a Page you manage.

```bash
blowhorn invite --page my-page --dry-run          # preview: invites nobody
blowhorn invite --page my-page --limit 25         # examine at most 25 connections
```

## Preview first

`--dry-run` walks your connections list for real and prints the name and
profile address of everyone a real run would take to the invite page, then
stops. The invite page is never opened and nothing is selected or sent. The
preview needs `--page`, because it leaves out people already recorded in that
Page's ledger, and it exits non-zero when sourcing failed instead of reporting
an empty list as success.

## Bounds

`--limit N` bounds the work: at most N candidates are collected and examined,
and the number you type is never multiplied. A run reads the Page's own monthly
invite-credit budget and never attempts more invitations than there are
credits, reporting the shortfall. A budget it cannot read is reported as
unknown and bounds nothing.

Your Risk Profile bounds a run too. When it holds one (outreach turned off, a
daily or hourly cap, quiet hours), the run says why and sends nothing. To run
that once anyway, add `--ignore-risk`:

```bash
blowhorn invite --page my-page --limit 25 --ignore-risk
```

Only that run skips the checks, and your Risk Profile stays as it is. The
Page's invite credits and any limit LinkedIn publishes still apply.

## Held people

Once Invite was clicked for someone and nothing read afterwards says whether it
went out, that person is held: recorded as clicked, outcome not read, never
invited again by any run, and listed at the start of every run. Settle them
with `--requeue` and their profile address, or `--dismiss` and their profile
address. `--held` lists them. All three open no browser and need `--page`.

A run that reaches the invite page and confirms none sent exits non-zero, so a
session that walks candidates and invites nobody cannot pass for a successful
one.

## Related

- [`blowhorn invite`](/docs/reference/cli/invite/) - every flag.
- [LinkedIn](/docs/reference/platforms/linkedin/) - everything Blowhorn does on LinkedIn.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - how LinkedIn's own rules grade invitations.

