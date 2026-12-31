# How a computer joins your account


> How each computer registers with your Blowhorn account, when it tries again, and what the Fleet card shows.


Every computer that runs Blowhorn registers itself with your Blowhorn account
as a desktop connection, so the account knows which computers share your
schedule and a pass can claim work as a named computer. This page explains when
that happens, when Blowhorn tries again, and what the Fleet card on Home reads.
The scheduling side is in [How scheduling works](/docs/explanation/scheduling/).

## When a computer registers

1. **On sign-in.** Signing in registers the computer under an install id that
   stays the same for you on that computer, and remembers the connection it
   got.
2. **When the background service starts.** Each start registers the computer
   again under the same install id, so your account keeps one connection for it
   and shows its current Blowhorn version and computer name. An app update
   restarts the service, so the new version shows up by itself; a new computer
   name shows up the next time the service starts. If the sign-in's
   registration did not go through (your account was unreachable, or it refused
   the call), this is also when it is tried again. A start that cannot reach
   your account keeps the connection already remembered.
3. **At the first claim of a pass.** A scheduled pass on a computer with no
   remembered connection registers it before claiming work. If that still
   fails, the pass stops with
   [this computer is not registered](/docs/reference/messages/#this-computer-is-not-registered).
4. **When your account forgot the connection.** The service's idle check-in
   gets a not-found answer while its sign-in still works, so the computer
   registers again.

A registration that fails never fails a sign-in and prints nothing.

## When a computer leaves

Signing out and uninstalling remove the computer's connection from your
account.

Removing a computer's connection from your account's side signs that computer
out: your account revokes the token the computer signed in with. From then on
its check-ins are refused, it does not register itself again, and its scheduled
passes claim nothing and say `Blowhorn refused the sign-in. Sign in again to
continue.` `blowhorn auth status` reports the computer as not signed in, and
removes the refused token from it. The computer keeps its install id, and
joins your account again when you sign in on it.

A refused check-in on its own deletes nothing on the computer. If the same
token is accepted again later, check-ins and passes carry on by themselves,
unless `blowhorn auth status` has removed the token in the meantime.

There is one exception. A computer that is registered in more than one of your
organizations uses one token for all of them, so removing one of those
connections leaves the token working and that computer stays signed in. What
happens next depends on which connection you removed:

- **The one for the organization selected on that computer.** Its next check-in
  registers it again. To remove it, sign out on the computer.
- **The one for another organization.** It stays removed, because the computer
  checks in only for its selected organization. It registers there again only
  if you select that organization on it.

## What the Fleet card shows

The Fleet card on Home lists the computers sharing your schedule. It combines
two reads:

- **Your account's list of registered computers** (every computer registered in
  the selected organization, whoever signed it in). This is how a computer
  shows up as soon as it registers, before it has run a pass, and whether it
  is connected: a computer that sent no check-in for three minutes reads
  unreachable.
- **The last scheduler pass each computer recorded.** This is where each
  computer's on duty or off duty state comes from.

A registered computer that has recorded no pass yet is listed with its
connection state and no duty, never counted as on duty, and the card says how
many computers are reporting. If your account does not serve the list, the card
shows the computers it knows from run history alone, as before. The same data
is in [`blowhorn schedule fleet`](/docs/reference/cli/schedule/)'s
`connections` field.

