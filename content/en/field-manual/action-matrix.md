---
title: Platform action matrix
linkTitle: Action matrix
heading: Platform action matrix
tag: Reference
description: Every action Blowhorn takes on each platform, and whether that platform's own rules make it safe, a matter of care, or risky.
lead: "One table, every platform. What Blowhorn can do, and how each platform's own rules grade it. Read the notes before you charge."
layout: field-manual
weight: 1
checked: 20 November 2026
lastmod: 2026-11-20
# The table, its grades and the notes under it come from the product's routes
# registry (data/routes.json, copied in by the docs sync). Change a grade there.
matrix: true

plate:
  file: fm-action-matrix-open.webp
  alt: "Open Field Manual with a woodcut of an operations risk table"
  caption: "Every action, graded by the platform's own rules."
  w: 1280
  h: 720
---

## Beyond the API

Some of these actions have no official API at all. Hacker News has no write API: every submission and comment runs through your own signed-in browser. LinkedIn offers no self-serve API for invitations, accepts, or withdrawals: outreach there is browser-only too. Everywhere else, the difference is acting as you: your own session, your own accounts, no developer app and no brand-account abstraction between you and the platform.

## What a grade covers

A grade describes the action, not the tool. LinkedIn says it doesn't permit "browser extensions that... automate activity on LinkedIn's website" ([LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341387)). Blowhorn types at human pace and hands you every CAPTCHA, but it is a browser extension acting on LinkedIn, so every LinkedIn action carries that rule with it. Weigh that before you run anything there unattended.

YouTube's Terms of Service carry the same kind of rule: you may not "access the Service using any automated means (such as robots, botnets or scrapers)" ([YouTube Terms of Service](https://www.youtube.com/static?template=terms)). Blowhorn never comments, replies or likes on YouTube from a scheduled run, but every YouTube action is still software acting on YouTube.
