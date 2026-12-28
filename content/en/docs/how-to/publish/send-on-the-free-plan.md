---
title: "Send a post on a plan without scheduling"
description: "On a plan that does not include scheduling, a real send waits for your press in the app. Where the press is, and what waits."
weight: 41
---

A plan that does not include scheduling, the Free plan, sends when you press **Run now** in the Blowhorn
app. Anything else that tries to send, whether you typed it in a terminal, a script started it or an AI app asked
for it through the MCP server, waits unsent until you press. This applies only when plan checks are on
(`BLOWHORN_ENTITLEMENT=required`); with them off, nothing waits for a press. Dry runs never wait.

## What waits

A real `blowhorn post`, `comment`, `follow`, `invite`, `connect` or `accept` on such a plan stops before
anything is sent and exits 1 with this sentence:

```text
post: your plan sends when you press Run now in the Blowhorn app, so this waits, unsent and unchanged, until you do
```

The queue is unchanged, so what you queued is still there. Scheduled activities are held as well, as
[Find out why a job did not run](/docs/how-to/schedule/why-not-run/) shows. An AI app that asks the MCP server to post
gets the same sentence as its answer: it should tell you the post is waiting for your press, not retry it.

## Send it

1. Open the app and go to **Jobs** (or the post's row in **Content**).
2. Press **Run now** on the activity. The app runs that one activity once, in the foreground, and its row
   shows the result as for any run.

The press sends only that activity, once. The next one waits for its own press. If the plan could not be read in
the last 72 hours, the press still sends: a press is yours, and it never needs the plan.

## What the press is

The app marks the one run your click starts. A command you type, a script and the MCP server never carry the
mark, so none of them counts as your press. `blowhorn schedule trigger-now` typed in a terminal on a plan without
scheduling still exits 1 and names the hold.

## Related

- [Plans, offline use and lapses](/docs/explanation/plans/) - why a plan without scheduling holds and waits.
- [Find out why a job did not run](/docs/how-to/schedule/why-not-run/) - the plan hold on a scheduled activity.
- [Dry run](/docs/how-to/publish/post-content/) - a dry run never waits.
