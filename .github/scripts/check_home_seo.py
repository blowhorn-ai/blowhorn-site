#!/usr/bin/env python3
"""Fail if the built home page stops naming itself for search engines (issue #1433).

Checks index.html in the build:

- the <title> carries the category keywords ("social media console") after the brand name
- one JSON-LD @graph holds an Organization named Blowhorn at https://blowhorn.ai/ whose
  sameAs is exactly the urls in data/social_links.json, and a WebSite named Blowhorn
  whose publisher points at that Organization

Usage: check_home_seo.py BUILD_DIR
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE_URL = "https://blowhorn.ai/"
ORG_ID = SITE_URL + "#organization"
CATEGORY = "social media console"


def problems(html: str, social_urls: list[str]) -> list[str]:
    found: list[str] = []
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    if not title:
        found.append("home page has no <title>")
    else:
        text = title.group(1).strip()
        if not text.startswith("Blowhorn"):
            found.append(f"title must lead with the brand name: {text!r}")
        if CATEGORY not in text.lower():
            found.append(f"title lacks the category keywords {CATEGORY!r}: {text!r}")

    graph: list[dict] = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError as err:
            found.append(f"JSON-LD block is not valid JSON: {err}")
            continue
        if isinstance(data, dict) and "@graph" in data:
            graph.extend(data["@graph"])

    orgs = [n for n in graph if n.get("@type") == "Organization"]
    sites = [n for n in graph if n.get("@type") == "WebSite"]
    if len(orgs) != 1:
        found.append(f"expected one Organization in the JSON-LD @graph, found {len(orgs)}")
    else:
        org = orgs[0]
        if org.get("name") != "Blowhorn" or org.get("url") != SITE_URL or org.get("@id") != ORG_ID:
            found.append("Organization must be named Blowhorn with url and @id on https://blowhorn.ai/")
        if not org.get("logo"):
            found.append("Organization has no logo")
        if sorted(org.get("sameAs", [])) != sorted(social_urls):
            found.append(f"Organization sameAs {org.get('sameAs')} does not match data/social_links.json {social_urls}")
    if len(sites) != 1:
        found.append(f"expected one WebSite in the JSON-LD @graph, found {len(sites)}")
    else:
        site = sites[0]
        if site.get("name") != "Blowhorn" or site.get("url") != SITE_URL:
            found.append("WebSite must be named Blowhorn at https://blowhorn.ai/")
        if site.get("publisher") != {"@id": ORG_ID}:
            found.append("WebSite publisher must reference the Organization @id")
    return found


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    page = Path(argv[1]) / "index.html"
    if not page.is_file():
        print(f"error: {page} not found; build the site first", file=sys.stderr)
        return 2
    links = json.loads((ROOT / "data" / "social_links.json").read_text())["links"]
    found = problems(page.read_text(), [link["url"] for link in links])
    for item in found:
        print(f"FAIL: {item}")
    if found:
        return 1
    print("check_home_seo: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
