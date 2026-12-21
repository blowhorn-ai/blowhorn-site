# Adding a platform action example

Every supported action on every supported platform has a tabbed example on its
docs page (`/docs/reference/platforms/<id>/#action-<id>`). The tabs are App,
CLI, REST API, MCP, then Skill. Content lives in data, not in the Markdown
page. Hyphens, never em dashes.

## Where the data lives

| File | What it is |
|---|---|
| [`data/routes.json`](../data/routes.json) | The public projection of the product's routes registry: every action's id, name, description, status and limits per platform. Copied by the docs sync; never edited here. Templates never hand-list action names. |
| [`data/action_examples.json`](../data/action_examples.json) | One entry per supported platform+action. Each surface is `available` or `placeholder`. |
| [`schemas/action_examples.schema.json`](../schemas/action_examples.schema.json) | `make check-schemas` validates the examples, then [`.github/scripts/check_action_examples.py`](../.github/scripts/check_action_examples.py) fails if coverage dropped. |

Every platform docs page calls `{{< supported-actions "<id>" >}}`. That
shortcode renders the actions table (Action, What it does, Limits / notes)
and the example tabs from this data. Each action name links to its example
section on the same page (`#action-<id>`); there is no separate Example
column. You do not edit the page to add an example or to list the actions.
`make check-platform-docs` fails a hand-written action list, a page that skips
the shortcode, a dead `#action-<id>` link, an action name without one, or an
Example column coming back. A listed action is supported, so the table shows
no Supported label and no check mark (the check fails either); a platform
with no actions listed yet shows one plain "None listed" row with no status
icon. A Status column with no exception in it fails too.

When every surface of an example is `placeholder`, its tabs open on
`defaultSurface` (`cli`), which reads "Not in the CLI yet" with the CLI notes.

## Add or fill an example

1. A new action, or a change to what one does, is made in the product's routes
   registry and arrives with the docs sync. Nothing about it is typed here.
2. A `cliRef` links the CLI reference page, or a how-to under
   `/docs/how-to/grow/` when the reference has no page for the command; the
   how-to must show the command verbatim.
3. Add a matching object to `data/action_examples.json`:

   ```json
   {
     "platform": "linkedin",
     "action": "comment",
     "surfaces": {
       "app": {
         "status": "placeholder",
         "screenshot": "assets/docs/actions/linkedin/comment.png"
       },
       "cli": {
         "status": "available",
         "command": "blowhorn comment --platform linkedin --target \"https://www.linkedin.com/feed/update/urn:li:activity:123/\" --message \"Great post!\"",
         "cliRef": "/docs/reference/cli/comment/"
       },
       "rest": {
         "status": "available",
         "notes": "Every Blowhorn action is on the REST API, from the same schema as the CLI. Parameters match the CLI reference."
       },
       "mcp": {
         "status": "available",
         "prompt": "Comment on this LinkedIn post as me: https://www.linkedin.com/feed/update/urn:li:activity:123/ with the message Great post!",
         "notes": "The prompt to give an AI assistant connected to the Blowhorn MCP server."
       },
       "skill": {
         "status": "available",
         "notes": "The Blowhorn skill teaches your agent this action: read first, rehearse, then ask before it fires."
       }
     }
   }
   ```

4. CLI: copy a command from [`content/en/docs/reference/cli/`](../content/en/docs/reference/cli/).
   Do not invent flags. If the action has no CLI command, set `cli.status` to
   `placeholder` and say so in `notes`. The check script requires every
   `--flag` in an available command to appear on the `cliRef` page.
5. App screenshot: keep `status` as `placeholder` until the PNG exists. Put
   the file at `static/assets/docs/actions/<platform>/<action>.png` (the path
   in `screenshot` without the `static/` prefix). The pane fills itself when
   that file is present; you do not have to change the JSON.
6. Run `make check-schemas`, then `make check`.

## When a platform ships

A platform the registry marks `coming-soon` says so on every page and counts
nowhere. When the registry marks it shipped and the docs sync brings that in,
YouTube's change is the model:

1. Its `data/integrations.json` row holds only `id`, `logo` and `exampleLink`;
   set the example link.
2. Add one `data/action_examples.json` entry per action (above).
3. Copy: never count the networks ("seven networks", "N fronts"); use
   uncountable phrasing ("every network you post on", "more networks than a
   count can hold"). Every list that names all of Blowhorn's networks names
   the new one too (compare Networks and "Where it acts" rows, the home
   description, role leads, FAQ answers) and reads as non-exhaustive, ending
   "and more". The compare logo strips (`logos`, `network_logos`, platform
   ids) gain its id and keep their "+ many more" item, and the home fan keeps
   its cut-off logos. Curated lists, such as the developer networks, stay as
   they are. `check_theme.py` fails a countable network phrase, and a
   sentence that lists every network, or every network but one, without
   "and more" right after a network name (`check_open_network_lists`; an
   "and more" elsewhere in the sentence, as in "follow and more on ...",
   does not open the list).
4. The Field Manual: a platform briefing (`content/en/field-manual/<id>.md`)
   quoting the platform's own rules, a row in the action matrix with
   sourced grades, and its section out of `other-feeds.md` (keep the old
   anchor with `anchor_redirects`).
5. The privacy page, if the platform stores a new credential or figure.

The docs pages themselves arrive by the docs sync, never by hand.
`check_theme.py` fails any sentence of site copy that still calls a listed
platform coming soon, and any data or front matter record, such as a compare
row, that names the platform in one field and says "Coming soon" in another.

## Tabs shortcode

For a one-off tabset in Markdown, not an action example:

```
{{< tabs id="unique" group="surface" label="Examples" >}}
{{< tab id="cli" name="CLI" >}}
command here
{{< /tab >}}
{{< /tabs >}}
```

`group="surface"` shares the chosen tab across the page (localStorage), so
switching to CLI switches every grouped set. Without JavaScript every pane
stays visible, stacked. Action examples use this through
`{{< action-examples platform="linkedin" action="comment" >}}`.
