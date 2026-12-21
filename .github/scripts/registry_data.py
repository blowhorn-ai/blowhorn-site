"""Platform and action facts for the check scripts.

data/routes.json is the public projection of the product's routes registry,
copied in by the docs sync. data/integrations.json adds only what is the
site's own (column order, logo, example link), keyed by the registry's slug.
layouts/_partials/registry.html reads the same two files.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def projection(root: Path = ROOT) -> dict:
    return json.loads((root / "data" / "routes.json").read_text(encoding="utf-8"))


def platforms(root: Path = ROOT) -> dict[str, dict]:
    """The registry's platforms by slug, in registry order."""
    return {p["slug"]: p for p in projection(root)["platforms"]}


def action_ids(slug: str, root: Path = ROOT, status: str = "shipped") -> list[str]:
    """The platform's action ids with that status, in the registry's order."""
    platform = platforms(root).get(slug)
    if platform is None:
        return []
    return [op["id"] for op in platform["operations"] if op["status"] == status]


def vocabulary(root: Path = ROOT) -> list[str]:
    """Every action id any platform lists, in the registry's group order."""
    reg = projection(root)
    ids: list[str] = []
    for group in reg["groups"]:
        for platform in reg["platforms"]:
            for op in platform["operations"]:
                if op["group"] == group["id"] and op["id"] not in ids:
                    ids.append(op["id"])
    return ids


def shipped_platforms(root: Path = ROOT) -> list[str]:
    return [slug for slug, p in platforms(root).items() if p["availability"] == "shipped"]


def site_platforms(root: Path = ROOT) -> list[dict]:
    """data/integrations.json's rows in the site's order, each with the
    registry's docs path for it."""
    data = json.loads((root / "data" / "integrations.json").read_text(encoding="utf-8"))
    reg = platforms(root)
    return [{**row, "docs": reg.get(row["id"], {}).get("docs", "")} for row in data["platforms"]]
