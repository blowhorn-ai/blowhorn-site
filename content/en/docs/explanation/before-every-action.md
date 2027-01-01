---
title: "What Blowhorn checks before it acts"
description: "The checks every activity passes before its first action in Chrome, why they run in a fixed order, and what you see when one stops a run."
weight: 293
---

Before an activity does anything in your Chrome, Blowhorn asks a short list of questions. If any answer is wrong, the activity stops before its first click, and nothing is sent.

{{< major >}}Before I act as you, I check that it really is you, in the right place.{{< /major >}}

## The list, in order

Every activity that works through the Blowhorn Chrome extension passes the same list, in the same order:

1. **The Chrome profile.** The extension drives one Chrome profile at a time. If a run already opened one profile and is asked to use another, it is refused and told to run the second on its own.
2. **The extension's version.** If the extension in the mapped Chrome profile is older than your Blowhorn needs, the run stops and says which version it found and how to update it.
3. **The selector bundle.** Blowhorn finds buttons and fields on a platform's page with a bundle of selectors that ships with it. Before the activity acts, Blowhorn checks that the bundle loaded can serve it: it covers this version of Blowhorn, it holds every selector the activity uses, and none of those selectors, nor their whole platform, has been withdrawn because the page changed. A withdrawal stops the activity even if you pinned the bundle.

   If a newer bundle is on your computer and replaces a selector the activity uses, the activity stops and asks you to update Blowhorn. A newer bundle that leaves those selectors alone does not stop it. Blowhorn reads this from files on your computer, never from your account, and the bundle cannot change while a run is going. The run's log names the bundle version and a short fingerprint of each selector group the activity used, which a failure report carries too.
4. **The signed-in account.** The account signed in to the platform in that Chrome profile must be the one the Blowhorn profile records for that platform. A different account, or nobody, stops the run. A signed-out session is signed in first, once, with the sign-in saved for that profile.
5. **The place the session acts in.** On LinkedIn, Reddit, Facebook and YouTube, one account can act as itself or as a company page, a community, a group or a brand channel. Blowhorn reads the address of the page the session stands on and compares the place it names with the place the activity is for: the destination recorded on the profile's connection for that platform, or your own account when none is recorded. A different place stops the run.

   A page whose place Blowhorn cannot read stops it too, and so does a recorded destination it cannot understand. On Slack and GitHub the place is a workspace, channel or repository named in the request itself, so there is no page to read; Slack's workspace is already held by the account check, and a channel or repository is not yet compared. Where a destination is recorded, every publish press is held to it as well, and a press in another place is not made.

   These readings have not yet been captured on the live platforms, so they are marked unverified in the platform capabilities (`accounts` and `destinations`), and until a destination is recorded on a connection the check only guards the account's own place at the start of a run.

Each of these runs once, before the first action. Blowhorn also looks at the signed-in account again right before every publish press, and after you hand a paused run back, because the account can change while a run is going (an account switcher, a sign-in in another tab). If it is not the account the run started as, that press is not made, the post stays queued, the run stops with "account switched during the run" and names the account now signed in, and nothing is sent.

On LinkedIn, Reddit and Hacker News, Blowhorn also opens the platform's own page once at the start of each post after the first, before typing, and stops there if another account (or none it can read) is signed in. The look right before the press only confirms: a page that names no signed-in account, or only another handle, does not stop the run, and the run says it was not rechecked for that press.

The order matters. A later check can act, because signing in is an action, so it never runs after an earlier check has already refused the run.

## What you see when a check stops a run

You see one sentence that names the cause, for example the account Blowhorn expected and the one it found, and the words "nothing was sent". The summary line says the same few words, such as `error: wrong account`. The run is recorded with that sentence, so you can read it later in your history.

A stopped run is never retried with a guess. If the account moved to another Chrome profile on your computer, the sentence names that profile and the command that maps it. Blowhorn never changes a mapping for you.

## What the list leaves to other parts

Reconnecting a Chrome profile whose pairing was lost, and repairing a missing extension install, are not checks: they are repairs the extension makes while it connects, and they have their own messages. A check only decides whether the activity may start.

## Related

- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission and a handle is not
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place
- [How Blowhorn avoids repeat posts](/docs/explanation/never-twice/) - one click per run
