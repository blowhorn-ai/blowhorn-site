#!/usr/bin/env python3
"""Fail if a built page breaks the one-install-call rule (issue #420).

Every view has one install call to action, labelled "Download" and rendered
by layouts/_partials/download-button.html, and at most one teal primary
(.button-primary) in its main content. This check reads the built site and
fails when:

- a page's <main> holds more than one .button-primary. A form's own submit
  button (the newsletter and signup forms) is not a page call to action and
  is not counted, and the header, footer and cookie banner sit outside main.
  Alternatives inside one `[data-os-switch]` element (the download page's
  step 1, Mac or Windows, of which the page shows one) count as one;
- a link or button carries an old install label ("Download free", "Download
  for Mac", "Get Blowhorn", "Download Blowhorn"), or "Install the CLI" as a
  primary;
- an "Enlist a computer" control is anything but the in-page recruit button,
  `button[type=button][data-enlist]` with no href. It never navigates; before
  #650 it linked to /download/, and that must not return (issue #720). The
  no-JS "Download" link inside `data-machines-static` is a different control
  and is allowed;
- a `.button` carries no kind, or more than one: every button is exactly one
  of primary (`.button-primary`), secondary (`.button-secondary`) or tertiary
  (`.button-ghost`). A kindless `.button` renders as boxless text, which reads
  as a link (DESIGN.md "Buttons"). A component with its own styled button
  (KIND_EXEMPT) is the one exception.

Docs pages are synced from the product repository and are skipped. The home
page (and its Reveille preview) is exempt from the single-primary limit
(PRIMARY_EXEMPT) because it holds hero, machine-panel and closing CTAs;
old install labels and the Enlist rule are checked across every page.

Usage: check_install_cta.py [BUILD_DIR]
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path

PRIMARY_CLASS = "button-primary"
BUTTON_CLASS = "button"
KINDS = ("button-primary", "button-secondary", "button-ghost")
KIND_EXEMPT = ("tells-thanks-button",)
ENLIST_LABEL = "Enlist a computer"
OLD_LABELS = (
    "Download free",
    "Download for Mac",
    "Get Blowhorn",
    "Get Blowhorn for Mac",
    "Download Blowhorn",
    "Download Blowhorn free",
)
OLD_PRIMARY_LABELS = ("Install the CLI",)
SKIP_PREFIXES = ("docs/",)
PRIMARY_EXEMPT = ("index.html", "home-reveille/index.html")


class Controls(HTMLParser):
    """Collect every link and button: its label, whether it is a primary,
    and whether it sits inside <main> and outside any <form>."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.controls: list[dict] = []
        self._open: list[dict] = []
        self._main = 0
        self._form = 0
        # Open [data-os-switch] elements: [tag, same-tag depth, group id].
        self._switches: list[list] = []
        self._next_switch = 0

    def handle_starttag(self, tag, attrs):
        for switch in self._switches:
            if switch[0] == tag:
                switch[1] += 1
        if "data-os-switch" in dict(attrs):
            self._next_switch += 1
            self._switches.append([tag, 1, self._next_switch])
        if tag == "main":
            self._main += 1
        elif tag == "form":
            self._form += 1
        elif tag in ("a", "button"):
            attributes = dict(attrs)
            classes = (attributes.get("class") or "").split()
            self._open.append({
                "tag": tag,
                "href": attributes.get("href"),
                "has_href": "href" in attributes,
                "type": attributes.get("type"),
                "enlist": "data-enlist" in attributes,
                "primary": PRIMARY_CLASS in classes,
                "button": BUTTON_CLASS in classes,
                "kinds": [c for c in classes if c in KINDS],
                "exempt": any(c in KIND_EXEMPT for c in classes),
                "in_main": self._main > 0,
                "in_form": self._form > 0,
                "switch": self._switches[-1][2] if self._switches else None,
                "text": [],
            })

    def handle_endtag(self, tag):
        for switch in self._switches:
            if switch[0] == tag:
                switch[1] -= 1
        self._switches = [s for s in self._switches if s[1] > 0]
        if tag == "main":
            self._main -= 1
        elif tag == "form":
            self._form -= 1
        elif tag in ("a", "button"):
            for i in range(len(self._open) - 1, -1, -1):
                if self._open[i]["tag"] == tag:
                    entry = self._open.pop(i)
                    entry["label"] = " ".join("".join(entry.pop("text")).split())
                    self.controls.append(entry)
                    break

    def handle_data(self, data):
        for entry in self._open:
            entry["text"].append(data)


def is_enlist_button(control: dict) -> bool:
    """The in-page recruit button: a button[type=button][data-enlist] that
    carries no href, so a click can only act on the page."""
    return (
        control["tag"] == "button"
        and control["type"] == "button"
        and control["enlist"]
        and not control.get("has_href")
    )


def enlist_problems_in(rel: str, html: str) -> list[str]:
    """Every "Enlist a computer" control must be the in-page recruit button.
    A link, or a button that is not marked data-enlist, would navigate or do
    nothing, which is the regression issue #720 guards against."""
    parser = Controls()
    parser.feed(html)
    problems = []
    for control in parser.controls:
        if control["label"] != ENLIST_LABEL or is_enlist_button(control):
            continue
        target = f" to {control['href']!r}" if control["href"] else ""
        problems.append(
            f"{rel}: {control['tag']} reads {ENLIST_LABEL!r} but is not "
            f"button[type=button][data-enlist]{target}; the Enlist control stays in-page and never navigates"
        )
    return problems


def problems_in(rel: str, html: str) -> list[str]:
    parser = Controls()
    parser.feed(html)
    problems = []
    if rel not in PRIMARY_EXEMPT:
        primaries, groups = [], set()
        for c in parser.controls:
            if not (c["primary"] and c["in_main"] and not c["in_form"]):
                continue
            if c["switch"] is not None:
                if c["switch"] in groups:
                    continue
                groups.add(c["switch"])
            primaries.append(c)
        if len(primaries) > 1:
            labels = ", ".join(repr(c["label"]) for c in primaries)
            problems.append(f"{rel}: {len(primaries)} primary buttons in main ({labels}); a view has one")
    for control in parser.controls:
        label = control["label"]
        if control["button"] and not control["exempt"] and len(control["kinds"]) != 1:
            found = " and ".join(control["kinds"]) or "no kind"
            problems.append(
                f"{rel}: {control['tag']} {label!r} is a .button with {found}; "
                "give it exactly one of button-primary, button-secondary or button-ghost"
            )
        if label in OLD_LABELS or (control["primary"] and label in OLD_PRIMARY_LABELS):
            problems.append(f"{rel}: {control['tag']} reads {label!r}, an old install label; use the Download partial")
    return problems


def check(build_dir: Path) -> list[str]:
    problems = []
    for path in sorted(build_dir.rglob("*.html")):
        rel = path.relative_to(build_dir).as_posix()
        if rel.startswith(SKIP_PREFIXES):
            continue
        html = path.read_text(encoding="utf-8", errors="replace")
        problems.extend(enlist_problems_in(rel, html))
        problems.extend(problems_in(rel, html))
    return problems


def main(argv: list[str]) -> int:
    build_dir = Path(argv[1] if len(argv) > 1 else "public")
    if not build_dir.is_dir():
        print(f"check_install_cta: {build_dir} is not a directory", file=sys.stderr)
        return 2
    problems = check(build_dir)
    for problem in problems:
        print(f"::error::{problem}")
    if problems:
        return 1
    print("check_install_cta: one primary per view, every button has one kind, no old install label, and Enlist stays in-page")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
