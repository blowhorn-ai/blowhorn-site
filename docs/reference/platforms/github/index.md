# GitHub


> What Blowhorn can do on GitHub, and how each action behaves there.


<!-- BEGIN generated opening: cargo xtask capabilities-docs; do not edit -->

Blowhorn works on GitHub.

- **Reach:** API, never the browser.
- **Signs in with:** Pasted GitHub token (`GH_TOKEN`, `GH_USERNAME`); Personal access token beside the app (for organizations that refuse the app) (`GH_PERSONAL_ACCESS_TOKEN`), kept in your Blowhorn account.

<!-- END generated opening -->

Connect it with `blowhorn profile auth --platform github` (a one-time code you
enter on github.com, nothing to paste) or paste a token; a connected token
renews itself and a pasted one is never renewed. A personal access token
kept beside the app's connection (`GH_PERSONAL_ACCESS_TOKEN`) reads the
organizations that refuse the app, and reads analytics and `source` for a profile
with no app connection; it never follows, stars or reacts. A token that signs
in as another account than the profile records is refused when it is saved and
reads nothing if it was stored earlier. See
[Sign a profile in to each platform](/docs/how-to/set-up/platform-accounts/#github).

Follows accounts with `blowhorn follow` and lists an audience with
`blowhorn source --platform github --repo`. GitHub shows the stargazers and
watchers lists only to a repository's admins and collaborators; see
[Build a GitHub audience](/docs/how-to/grow/build-a-github-audience/#repositories-you-do-not-administer). Searches issues and pull
requests with `blowhorn find --platform github`, read-only through
GitHub's search API: `--repo`, `--type`, and `--state` narrow it, and
the other find filters translate to search qualifiers. See
[Find issues and pull requests on GitHub](/docs/how-to/grow/find-on-github/).
Under `post`, GitHub
amplifies only: it adds all five uplifting reactions (+1, laugh,
hooray, heart, rocket) to the issue or pull request the `--amplify`
flag or the activity's "Amplify" column names, from every selected profile
under its own token. Re-running adds none of them twice. Your Risk
Profile counts each amplified issue or pull request as one reaction, so a
`post` run, scheduled or by hand, shares GitHub's reaction caps with
`star`.

One command group works differently: `blowhorn github` runs through
GitHub's GraphQL API instead of the REST API, with no CLI to install
and nothing vendored. Its squatter sweep
(`blowhorn github squatters --repo owner/name`) finds assigned-but-stalled
issues and, on a fixed grace-period progression, posts a nudge, then a
final warning, then releases the assignment -- never reassigning to
another person, never closing the issue. It runs with the store's
GitHub token, never a second credential, and a token that is missing
or unauthenticated is a hard error, never a silent fallback.
A dry run is the default: without `--apply` nothing is
written. See [Sweep stalled GitHub assignments](/docs/how-to/grow/squatter-sweep/).

<!-- BEGIN generated limits: cargo xtask capabilities-docs; do not edit -->

## Limits

No limits are recorded for GitHub.

<!-- END generated limits -->

## Supported actions


- **[Amplify a post (repost, quote, like, upvote or react)](#action-amplify)**: Adds the five upbeat reactions (+1, laugh, hooray, heart, rocket) to an issue or pull request from each of your profiles. Running it again adds none of them twice. Limits: GitHub doesn't publish posts; it needs an issue or pull request link.
- **[Star a repository](#action-star)**: Stars each named repository from every selected profile, over the REST API. A repository already starred is counted apart, never starred twice. Limits: GitHub only. Repositories are named on the command line; star cannot be scheduled.
- **[Follow accounts](#action-follow)**: Name a target account. With --limit 0, follow that account, or several comma-separated. With a positive limit, follow up to that many of the target's followers, never the target itself.
- **[Find posts (find and watch)](#action-find)**: Searches issues and pull requests by query, with repository, type, and state filters. Limits: Read-only. Issues and pull requests only, not repositories or code.
- **[List a repository's audience](#action-source)**: Lists one audience of one or more repositories, stargazers unless you name another, and stores one row per login. Limits: GitHub shows the stargazers and watchers lists only to a repository's admins and collaborators.
- **[Collect performance statistics](#action-analytics)**: Reads your account's follower and following counts through the GitHub API with the profile's own token, one reading a day, and records them in your Blowhorn account. For each repository you name as owner/repo, it also reads visits, unique visitors, clones and unique cloners per day, the repository's star count and the stars it gained each day (back two years on the first run), and the downloads of its releases, in total and for each release. It also reads its forks, watchers, open issues and pull requests, the issues and pull requests opened, closed and merged each day, the forks gained each day (back two years on the first run), the commits each day (back 52 weeks on the first run), its contributors and its community health. Limits: Read-only. Repository traffic needs a token with write access to the repository, and GitHub keeps only the last 14 days: a gap longer than that shows as missing days, never zero. Stars and release downloads need no more than the token's own access to the repository (Metadata and Contents read), never list stargazers, and stars are never shown as followers. GitHub gives downloads as a running total, so downloads per day are the difference between two readings, marked derived. GitHub computes commit and contributor statistics on demand and answers 202 until they are ready: that part shows as waiting and is read on the next run, never waited for. A profile with no token is skipped under all.
- **[Sweep stale issue assignees](#action-squatters)**: Finds issues whose assignee has gone quiet, posts a polite fixed-template nudge, and after a grace period with no reply releases the assignment so someone else can pick the issue up. Limits: Never reassigns to another person and never closes an issue.


## Related

- [All platforms](/docs/reference/platforms/) - every platform, side by side.
- [Preview and publish queued posts](/docs/how-to/publish/post-content/) - the posting run.
- [Content queue columns and activity states](/docs/reference/content-queue/) - every column each platform reads.
- [Messages and exit codes](/docs/reference/messages/) - what a refusal means.
- [Who can post as whom](/docs/explanation/eligibility/) - why a credential is permission.
- [Why Blowhorn uses your own browser](/docs/explanation/your-own-chrome/) - browser versus API.
- [You're in control](/docs/explanation/youre-in-control/) - every safety control in one place.
- [Platform action matrix](https://blowhorn.ai/field-manual/action-matrix/) - safe versus risky actions, per platform.
- [Developer distribution](https://blowhorn.ai/solutions/developer-distribution/) - GitHub reactions beside the other developer channels, for a launch.

