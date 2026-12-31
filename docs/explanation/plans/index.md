# Plans, offline use and lapses


> Why plans count voices and destinations, the 72-hour offline grace, and why dry runs stay free.



Plans count what costs: voices and destinations. A voice is a profile in
your organization, one posting identity; each platform is a destination with
its own rules and risk, so "how many voices, where" is the honest meter. A brand
with several handles in one profile is one voice, and a delegated account counts
where its profile lives.
Actions are never the meter: counting clicks would punish checking
before publishing, which is the behavior the whole product exists to
protect.

During early access there is one plan and it is free, with no tiers
and no limits. When tiers arrive they will differ in voices and
destinations, and dry runs will stay free in all of them: a dry run
publishes nothing, and refusing it would charge for caution. See
[Plans and limits](/docs/reference/plans/).

The plan is checked at the moment of publishing, from an attestation
your account issued after sign-in. Enforcement is
off unless `BLOWHORN_ENTITLEMENT=required` is set in the environment
on your computer; it is a local switch, not an organization setting. With
it on, a real run without
a current attestation, or outside what the plan covers, refuses before
any browser opens. The check reads no queue and no browser: the answer
is already held, in your computer's credential store, before the run starts.

With enforcement off, being offline changes nothing and nothing is
ever refused for it. With it on, offline use degrades by the clock,
not by features: a held attestation keeps publishing for 72 hours
while your account is unreachable; past that, publishing refuses until the
connection returns. Nothing else changes
offline: reading the queue, dry runs, and reports never needed the
plan and never ask for it. A lapse therefore reads as "not entitled,
reconnect", never as lost work: the activities wait, the ledger waits, and
the next connected run carries on where the last one stopped.

## What happens past your voice count

With plan checks on, a plan includes a number of voices, and the ones added
last sit out when you have more: the oldest profiles keep running. A hand run
for one that sits out is refused by name, and a scheduled activity for it is held,
left due and unsent. Pressing **Run now** never lifts this hold, because the press
covers a plan without scheduling, not a voice past the count. The engine counts the
voices itself from your organization's profile list and the plan's voice count, so a
plan that names no voice count counts none. See [Voices and destinations](/docs/reference/voices-and-destinations/).

## What a lapse does to scheduled work

With plan checks on, a scheduled activity whose plan does not include
scheduling, or whose plan could not be read in the last 72 hours, is
held: it is not run, it stays due, and nothing is deleted or sent.
`blowhorn schedule list` shows it as held (plan) and `blowhorn schedule why`
says why in one sentence. Dry-run schedules are never held. No flag lifts a
plan hold, and `schedule trigger-now` on a held activity exits 1 and names it;
renewing the plan, or letting Blowhorn read it again, lifts it.

After a renewal
a once-only post that was held and came due up to a day before the plan
returned goes out. One that came due longer before waits for you: it is held
as "late after a lapse", and `schedule trigger-now` runs it when it still
makes sense. Repeating routines resume at their next run, and a post that is
late for another reason, such as a computer that was off, is not held by the plan.

## What a plan without scheduling sends

A plan without scheduling sends only on your press. With plan
checks on, a real send from the command line, a
script or an AI app through the MCP server waits, unsent and unchanged, until you press **Run now** in the app,
which runs that one activity once in the foreground. A command you type in a terminal does not count as the
press, and neither does `schedule trigger-now` typed there.

Dry runs never wait, and a plan whose last
reading is older than 72 hours waits the same way, since Blowhorn cannot tell the plan includes scheduling.
The press never needs the plan: it is yours. The mark that says so is set by the app on the one run your click
starts, and by nothing else. See [Send a post on a plan without scheduling](/docs/how-to/publish/send-on-the-free-plan/).

## Related

- [Voices and destinations](/docs/reference/voices-and-destinations/) - what counts as a voice and what sits out.
- [Plans and limits](/docs/reference/plans/) - what early access covers.
- [Send a post on a plan without scheduling](/docs/how-to/publish/send-on-the-free-plan/) - the press in the app.
- [Get help](/docs/reference/support/) - questions about access and billing.
- [How Blowhorn avoids repeat posts](/docs/explanation/never-twice/) - why dry runs stay free.
- [Where your data lives](/docs/explanation/your-data/) - where the attestation is kept on your computer.

