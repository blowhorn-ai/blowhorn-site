#!/usr/bin/env python3
"""Request on blowhorn.ai every address the product links, and keep one tracking issue.

check_product_links.py holds each build to the product's list before it
deploys. This asks the published site itself, once a day, so a link that broke
some other way (a deploy that never ran, a page removed by hand, a host
problem) is seen within a day instead of by the next person who clicks it.

An address is broken when:

- it does not answer 200;
- it is an alias page (a meta refresh) that leads, within a few hops, to a
  page that does not answer 200;
- its #anchor is not an id on the page it lands on.

The addresses in data/known_broken_links.json (`product_links`) are requested too, but
reported as notes: they were broken before the check started.

It sends plain GET requests to the public site: no secret and no token. A
network failure or a 5xx answer is tried again before it counts.

  product_links_live.py check [--report FILE]   exit 0 healthy, 1 broken
  product_links_live.py issue --report FILE --status healthy|broken|failed
      Open or update the one tracking issue when broken, note a check that
      could not run, and close the issue when healthy. Needs gh, GH_TOKEN
      and GH_REPO; RUN_URL links the workflow run.

`make product-links-live` and `make product-links-issue` run them
(product-links-live.yml).
"""

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin

from product_docs import (
    MAX_ALIAS_HOPS, SITE_ORIGIN, load_data, load_known_broken, read_page, split_anchor,
)

USER_AGENT = "blowhorn-site-product-links-check"
REQUEST_TIMEOUT = 15
ATTEMPTS = 3
RETRY_WAIT = 2
CONCURRENCY = 6
ISSUE_TITLE = "Pages the product links are broken on blowhorn.ai"
ISSUE_MARKER = "<!-- product-links-live-tracker -->"
# GitHub caps an issue body at 65,536 characters.
BODY_LIMIT = 60000


def fetch(url):
    """One GET: (status, html). Raises OSError when the site cannot be reached."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            return response.status, response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        return error.code, ""


def get_page(url, fetch_page, attempts=ATTEMPTS, wait=RETRY_WAIT):
    """(status, html, None), or (None, "", reason) once every attempt failed."""
    reason = ""
    for attempt in range(attempts):
        if attempt:
            time.sleep(wait)
        try:
            status, html = fetch_page(url)
        except OSError as error:
            reason = f"request failed: {error}"
            continue
        if status < 500:
            return status, html, None
        reason = f"answered {status}"
    return None, "", reason


def page_problem(url, fetch_page, attempts=ATTEMPTS, wait=RETRY_WAIT):
    """(reader, None) for the page an address lands on, or (None, reason)."""
    current = url
    for hop in range(MAX_ALIAS_HOPS + 1):
        status, html, reason = get_page(current, fetch_page, attempts, wait)
        if reason is None and status != 200:
            reason = f"answered {status}"
        if reason:
            return None, reason if hop == 0 else f"redirects to {current}, which {reason}"
        reader = read_page(html)
        if reader.refresh is None:
            return reader, None
        current = urljoin(current, reader.refresh)
    return None, f"goes through more than {MAX_ALIAS_HOPS} redirects"


def check_links(links, known_broken, fetch_page=fetch, attempts=ATTEMPTS, wait=RETRY_WAIT,
                concurrency=CONCURRENCY):
    """(failures, notes): each page is requested once, however many anchors link into it."""
    pages = {}
    for link in links:
        path, anchor = split_anchor(link["url"])
        pages.setdefault(path, []).append((link, anchor))
    with ThreadPoolExecutor(max_workers=concurrency) as pool:
        answers = dict(zip(pages, pool.map(
            lambda path: page_problem(SITE_ORIGIN + path, fetch_page, attempts, wait), pages)))
    failures, notes = [], []
    for path in sorted(pages):
        reader, reason = answers[path]
        for link, anchor in pages[path]:
            url = link["url"]
            problem = reason or (f"the page has no #{anchor}" if anchor and anchor not in reader.ids else None)
            if not problem:
                continue
            if url in known_broken:
                notes.append(f"{SITE_ORIGIN}{url}: {problem} (known: {known_broken[url]})")
            else:
                failures.append({"url": SITE_ORIGIN + url, "reason": problem, "from": link["from"]})
    return failures, notes


def report_text(failures, checked):
    lines = [f"{len(failures)} of {checked} addresses the product links are broken on {SITE_ORIGIN}:", ""]
    for failure in failures:
        by = ", ".join(failure["from"]) or "the product"
        lines.append(f"- {failure['url']}: {failure['reason']} (linked by {by})")
    lines += ["", "Publish the page, add the old path to the new page's `aliases:`, or keep the old anchor with "
              "`{#old-anchor}`. To change what the product links, change the product and run the docs sync."]
    return "\n".join(lines) + "\n"


def run_check(args):
    try:
        data = load_data()
        known_broken = load_known_broken("product_links")
    except (OSError, ValueError) as error:
        print(f"product links live: {error}", file=sys.stderr)
        return 2
    if not data["links"]:
        print("product links live: data/product_docs.json lists no links, so nothing would be checked",
              file=sys.stderr)
        return 2
    failures, notes = check_links(data["links"], known_broken)
    for note in notes:
        print(f"product links live note: {note}")
    text = report_text(failures, len(data["links"])) if failures else ""
    if args.report:
        Path(args.report).write_text(text, encoding="utf-8")
    if failures:
        print(text, file=sys.stderr, end="")
        return 1
    print(f"product links live: all {len(data['links']) - len(notes)} addresses the product links answer on "
          f"{SITE_ORIGIN} ({len(notes)} known broken)")
    return 0


def gh(*args, capture=True):
    result = subprocess.run(["gh", *args], capture_output=capture, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"gh {args[0]} {args[1]} failed: {(result.stderr or '').strip()}")
    return result.stdout if capture else ""


def tracking_issue(run_gh):
    """The open tracking issue's number, or None. The marker keeps a look-alike title out."""
    found = json.loads(run_gh("issue", "list", "--state", "open", "--limit", "100",
                              "--search", f"{ISSUE_TITLE} in:title", "--json", "number,title,body"))
    for issue in found:
        if issue.get("title") == ISSUE_TITLE and ISSUE_MARKER in (issue.get("body") or ""):
            return issue["number"]
    return None


def issue_body(report, run_url):
    intro = f"{ISSUE_MARKER}\nThe latest [live check of the pages the product links]({run_url}) found broken links.\n\n"
    if len(intro) + len(report) > BODY_LIMIT:
        report = report[:BODY_LIMIT - len(intro)].rsplit("\n", 1)[0] + "\n\nThe list is cut here; the workflow run has all of it.\n"
    return intro + report


def update_issue(status, report, run_url, run_gh=gh):
    """What was done: 'created', 'updated', 'commented', 'closed' or 'nothing'."""
    number = tracking_issue(run_gh)
    if status == "healthy":
        if number is None:
            return "nothing"
        run_gh("issue", "close", str(number), "--comment",
               "The latest live check found every page the product links. Closing this issue.")
        return "closed"
    if status == "failed":
        # The check itself could not run, so there is no list to show. Say so on
        # the open issue and keep its last list; open nothing for a check failure alone.
        if number is None:
            return "nothing"
        run_gh("issue", "comment", str(number), "--body",
               f"The latest [live check]({run_url}) could not run, so this list was not refreshed.")
        return "commented"
    body = issue_body(report, run_url)
    if number is not None:
        run_gh("issue", "edit", str(number), "--body", body)
        return "updated"
    try:
        run_gh("issue", "create", "--title", ISSUE_TITLE, "--body", body, "--label", "kind/bug")
    except RuntimeError:
        # A renamed or deleted label must not stop the issue opening.
        run_gh("issue", "create", "--title", ISSUE_TITLE, "--body", body)
    return "created"


def run_issue(args):
    report = Path(args.report).read_text(encoding="utf-8") if Path(args.report).is_file() else ""
    status = args.status
    if status == "broken" and not report.strip():
        status = "failed"
    try:
        done = update_issue(status, report, os.environ.get("RUN_URL", ""))
    except (RuntimeError, ValueError) as error:
        print(f"product links live: {error}", file=sys.stderr)
        return 1
    print(f"product links live: tracking issue {done}")
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="request every address the product links on blowhorn.ai")
    check.add_argument("--report", help="write the list of broken addresses here (empty when healthy)")
    issue = commands.add_parser("issue", help="open, update or close the tracking issue")
    issue.add_argument("--report", required=True)
    issue.add_argument("--status", required=True, choices=("healthy", "broken", "failed"))
    args = parser.parse_args(argv)
    return run_check(args) if args.command == "check" else run_issue(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
