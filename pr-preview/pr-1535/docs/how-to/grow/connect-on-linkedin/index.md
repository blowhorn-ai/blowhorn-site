# Send LinkedIn connection requests


> Send personal LinkedIn connection requests to the people on your roster, a small careful run at a time.


Send personal connection requests with `blowhorn connect`. It reads your
organization's roster of people to connect with, newest applicant first,
sends each one a personal request in your own signed-in Google Chrome, and
records every person it handled so no one is asked twice.

```bash
blowhorn connect --profile personal --dry-run     # preview: sends nobody
blowhorn connect --profile personal --limit 10    # examine at most 10 people
blowhorn connect --held                           # list people a run could not settle
```

## What `--limit` counts

`--limit N` bounds the work: at most N people on the roster are examined, and
the number you type is never multiplied, so a run may send fewer than N.

## When your Risk Profile holds the run

Your Risk Profile can hold a run before it opens Chrome, for example when
outreach is off under the cautious profile or the hourly cap is used up, and
it can stop a run partway at a cap. The people not reached keep their place
on the roster. To run once anyway, add `--ignore-risk`:

```bash
blowhorn connect --profile personal --limit 5 --ignore-risk
```

The run says first that the Risk Profile checks are off. Only that run is
affected, your Risk Profile stays as it is, and a limit LinkedIn itself
publishes still applies. A request sent this way cannot be taken back.

## A request nothing confirms is held

When Blowhorn clicked Send and nothing it read afterwards says the request
went out, or the text that followed matches LinkedIn's weekly cap, that person
is held: recorded as clicked, outcome not read, and never sent to again by any
run. Their roster row stays. `--held` lists them, and you settle each with
`--requeue` and their profile address, or `--dismiss` and their profile
address. None of the three opens Chrome. A click that could not be delivered
sent nothing and leaves the person on the roster.

## Clear people you already know

`blowhorn connect --reconcile` sends nothing and opens no Chrome. It drains
the people you are already connected to out of the roster by matching their
LinkedIn address against your LinkedIn connections export. It previews by
default and writes only with `--apply`.

## Where the roster comes from

`connect` reads the roster; it does not build it. The roster belongs to your
whole organization, so every computer that shares the account works the same
queue.

## Related

- [`blowhorn connect`](/docs/reference/cli/connect/) - every flag.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - how LinkedIn's own rules grade connection requests.
- [LinkedIn](/docs/reference/platforms/linkedin/) - everything Blowhorn does on LinkedIn.
- [Withdraw stale invitations](/docs/how-to/grow/withdraw-invitations/) - free room under LinkedIn's ceiling on pending invitations.

