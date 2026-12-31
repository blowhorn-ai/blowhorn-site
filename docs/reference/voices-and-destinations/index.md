# Voices and destinations


> What counts as a voice, how many each plan includes, what sits out when you have more, and what is never counted.


A plan counts **voices**. A voice is a profile in your organization: one name
that posts, replies and connects as one identity. A brand with several handles
on different platforms in one profile is one voice. A delegated account counts
where its profile lives, in the organization that owns that profile.

Platforms are **destinations**. They are where a voice posts, and the plan lists
which ones it includes. Destinations are not counted against voices.

## What each plan includes

| Plan | Voices included |
|---|---|
| Free | 1 |
| Solo | 2 |
| Team | 5 |

Paid plans can add voices beyond that. Prices are on
[blowhorn.ai/pricing](https://blowhorn.ai/pricing); this page names none.

## When you have more voices than your plan includes

This applies only when plan checks are on (`BLOWHORN_ENTITLEMENT=required`).

- The voices added last sit out. Voices are ordered by when their profile was
  created, oldest first, so the oldest ones keep running.
- A real run for a voice that sits out is refused by name before any browser
  opens. If a run names several profiles, the others run and the one that sits
  out is left alone.
- A scheduled activity whose profile sits out is held: it is not run, it stays
  due, and nothing is sent or deleted. `blowhorn schedule list` shows it as held
  (plan) and `blowhorn schedule why` says why in one sentence.
- Pressing **Run now** in the app does not lift it. The press covers a plan
  without scheduling, never a voice past the count.
- Dry runs are never refused or held.
- Deleting a profile, or a plan that includes more voices, lifts the hold on the
  next read of your plan.

A plan that names no voice count at all, such as one from before voices were
counted, counts none.

## Where you see the count

- `blowhorn auth status --json` shows it under `attestation.voices`: how many
  the plan includes (`null` for no cap), how many you have and which sit out.
- The Profiles screen in the app shows it above **Add profile**. See
  [See your voice count](/docs/how-to/set-up/see-your-voice-count/).

## Related

- [Plans and limits](/docs/reference/plans/) - what early access covers.
- [Plans, offline use and lapses](/docs/explanation/plans/) - why plans count voices.

