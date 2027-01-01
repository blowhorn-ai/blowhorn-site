---
title: "Report a problem from Chrome"
description: "Send the Blowhorn team a report from the side panel when a run stops or gets stuck, after reading exactly what it holds."
weight: 186
---


When a run stops on a step or gets stuck, the Blowhorn side panel says what
happened and lets you send the team a report. You read the whole report before
anything is sent, and it carries no names, no message text and no sign-in
details.

## Read what happened

A run that ends on a failed step reads **Could not finish**. A run that is
waiting for you to show it a step keeps its status line. In both, the panel
shows three lines under the status:

- the step, by number, such as "Step 4: Clicked on the page";
- the page Blowhorn was on;
- what went wrong in plain words, such as "Blowhorn could not find what this
  step needs on the page."

**Report a problem** is under those lines, and in the panel's header at any
time.

## Send a report

1. Click **Report a problem**.
2. Write what happened in **What happened (optional)**, up to 2,000
   characters. Leave out names and passwords: the note is sent as you write it.
3. Open **See exactly what will be sent** and read the report. It is the whole
   report, with your note in it as you type.
4. Click **Send report**.

The panel reads "Report sent. Quote this reference when you write to us." and
shows the reference. Click **Done** to go back.

**Cancel**, or the Escape key, closes the report with nothing sent. Reporting
never pauses, stops or changes a run: the run goes on while you write, and the
**Stop**, **Pause** and **Take over** buttons work as before.

## What a report holds

| Part | What it is |
|---|---|
| Activity | The activity's title and platform |
| Step | The failed step's number, its plain wording and its error code |
| Page | The site and the kind of page, such as `linkedin.com/company/*/admin`. A handle, name, workspace or id in the address is replaced with `*`, and the query is dropped |
| Versions | The extension, the Blowhorn app, Google Chrome and the operating system |
| Trace | The run's steps so far: each step's kind, whether it worked, its error code and how long it took |
| Errors | Up to 10 errors of the extension's own scripts, each cut to its kind and the extension file and line, never its words |
| Note | What you wrote |

A report never holds a page's text, what Blowhorn typed, a full page address,
an account name, a cookie or a password. It has no screenshot.

The report goes to the Blowhorn team as a support case with no name or email
on it, through the Blowhorn app on this computer. The extension itself contacts
no server.

## If a report does not send

The panel keeps your note, says why, and **Try again** sends the same report.

| The panel says | What to do |
|---|---|
| "Not sent. Check your connection, then try again." | Check the connection, then click **Try again** |
| "Not sent. Open the Blowhorn app, then try again." | Open the Blowhorn app so the extension can reach it. See [Fix the Chrome extension connection](/docs/how-to/troubleshoot/extension-connection/) |
| "Not sent. Update the Blowhorn app to send reports from here." | [Update Blowhorn](/docs/how-to/manage/update-blowhorn/) |
| "This build cannot send reports. Write to support@blowhorn.ai instead." | Write to [support@blowhorn.ai](mailto:support@blowhorn.ai) |

A try that ran out of time may still have reached the team, so a second try
can open a second case. That is fine: quote either reference.

## Related

- [Watch, pause or take over a run in Chrome](/docs/how-to/manage/watch-and-take-over-a-run/) - the side panel during a run, and teaching a step.
- [Get help](/docs/reference/support/) - every way to reach the team.
- [Reviewed support packages](/docs/reference/support-packages/) - send evidence from this computer with the desktop app.
- [Where your data lives](/docs/explanation/your-data/) - what never belongs in a report.
