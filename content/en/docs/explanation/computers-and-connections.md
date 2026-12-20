---
title: "How a computer joins your account"
description: "How each computer registers with your Blowhorn account, when it tries again, and what the Fleet card shows."
weight: 287
---

Every computer that runs Blowhorn registers itself with your Blowhorn account
as a desktop connection, so the account knows which computers share your
schedule and a pass can claim work as a named computer. This page explains when
that happens, when Blowhorn tries again, and what the Fleet card on Home reads.
The scheduling side is in [How scheduling works](/docs/explanation/scheduling/).

## When a computer registers

1. **On sign-in.** Signing in registers the computer under an install id that
   stays the same for you on that computer, and remembers the connection it
   got.
2. **When the background service starts.** If the sign-in's registration did
   not go through (your account was unreachable, or it refused the call), the
   background service tries again each time it starts.
   It sends nothing when a connection is already remembered.
3. **At the first claim of a pass.** A scheduled pass on a computer with no
   remembered connection registers it before claiming work. If that still
   fails, the pass stops with
   [this computer is not registered](/docs/reference/messages/#this-computer-is-not-registered).
4. **When your account forgot the connection.** The service's idle check-in
   gets a not-found answer, so the computer registers again.

A registration that fails never fails a sign-in and prints nothing.

## When a computer leaves

Signing out and uninstalling remove the computer's connection from your
account. Removing a connection from your account's side does not sign the
computer out: its next check-in registers it again. Signing a computer out from
your account would need your account to revoke that computer's token when the
connection is removed, which Blowhorn does not do today.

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
