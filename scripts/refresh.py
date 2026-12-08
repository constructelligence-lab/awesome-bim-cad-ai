#!/usr/bin/env python3
"""Verify every listed project and regenerate the README index.

Nothing in the index is hand-written metadata. For each GitHub project the licence, language, last commit date,
archived status and canonical address come from the GitHub API at refresh time; each plain link is requested and
must answer. The list therefore cannot quietly claim something that is not true.

Usage:
  GITHUB_TOKEN=<token> python3 scripts/refresh.py      # verify, write the index, update the README
  python3 scripts/refresh.py --check                   # verify only; fail on anything missing or moved

Without a token the GitHub API allows 60 requests an hour, which is not enough for this list.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources" / "projects.csv"
INDEX = ROOT / "index" / "projects.json"
README = ROOT / "README.md"

BEGIN = "<!-- begin:index -->"
END = "<!-- end:index -->"

CATEGORY_BLURB: dict[str, str] = {
    "Open BIM and IFC": "The core of open BIM: reading, writing, checking and viewing IFC without a commercial BIM application. IfcOpenShell is the centre of gravity; most other projects here sit on it or beside it.",
    "Blender for architecture and BIM": "Blender is a general 3D tool, so the architecture work happens in add-ons. Bonsai (inside IfcOpenShell) is the serious BIM one; the rest do massing, GIS, nodes and exchange.",
    "CAD and parametric modelling": "General CAD, from 2D drafting to code-driven solid modelling. Code-CAD (CadQuery, build123d, OpenSCAD) matters here because it is what language models can write most reliably.",
    "Computational design: Grasshopper, Dynamo and Speckle": "Visual and scripted design tools and the data-exchange layer between them. Many of these need Rhino or Revit, which are commercial.",
    "Viewers and web 3D": "Libraries for showing models and point clouds in a browser. A viewer is not a BIM tool: check what data it keeps from the model.",
    "File formats and interoperability": "Libraries for moving geometry between formats. DWG is a closed format, so support for it is reverse-engineered: always test your own files.",
    "GIS, site and cities": "Site, terrain and city-scale data around a building.",
    "Energy, daylight and fire simulation": "Engines and front ends for energy, daylight, airflow and fire. They are specialist tools: results need someone who can interpret them.",
    "Structural and engineering analysis": "Finite element and section analysis. A professional engineer still has to verify results; none of this is code-checking software unless it says so.",
    "Point clouds, scans and reality capture": "Processing scans and photos into point clouds, meshes and splats. A scan is a record of a surface, not a BIM model.",
    "AI assistants and MCP servers for CAD and BIM": "Servers that let an AI assistant drive CAD, Blender or IFC tools. Most can change an open document or run code inside it, so work on a copy. For Revit, Archicad, Tekla and construction platforms see our sibling list.",
    "Text-to-CAD and generative CAD": "Turning a description into a CAD model, mostly through code (CadQuery, build123d, OpenSCAD). Almost all of it is about mechanical parts; buildings are harder.",
    "AI for buildings: text-to-BIM, floor plans and design": "Research and early tools that generate or recognise building layouts and models. Treat outputs as sketches that a person has to check.",
    "AI image and 3D tools for architecture": "Diffusion and segmentation tools used in architectural visualisation. Output is pictures, not geometry, and every model brings its own licence.",
    "Datasets and benchmarks": "Data for training and testing floor plan, CAD and IFC tools. Each has its own terms: read them before you train or ship anything.",
    "Drawings, PDFs and takeoff": "Working with drawings as documents: markup, measuring, quantities and conversion to data.",
    "Related lists, standards and communities": "Other lists, the standards everything depends on, and the communities where this software is discussed.",
}
CATEGORY_ORDER = list(CATEGORY_BLURB)


def token() -> str | None:
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(name):
            return os.environ[name]
    return None


def api(path: str, auth: str | None) -> tuple[int, dict]:
    request = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "awesome-bim-cad-ai refresh",
            **({"Authorization": f"Bearer {auth}"} if auth else {}),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, json.loads(response.read().decode())
    except urllib.error.HTTPError as exc:
        detail = {}
        try:
            detail = json.loads(exc.read().decode())
        except Exception:
            pass
        return exc.code, detail
    except urllib.error.URLError as exc:
        return 0, {"message": str(exc)}


def fetch_status(url: str) -> int:
    """Status of a plain link. Some sites refuse automated requests with 403, 405 or 429: that means the site
    is there, so those count as reachable. Anything else that is not a success is reported."""
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0 (awesome-bim-cad-ai link check)"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.status
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 405, 429, 999):
                return 200
            if method == "GET":
                return exc.code
        except urllib.error.URLError:
            if method == "GET":
                return 0
    return 0


def slug_of(url: str) -> str:
    return url.rstrip("/").split("github.com/")[-1]


def load_sources() -> list[dict[str, str]]:
    with SOURCES.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def collect(rows: list[dict[str, str]], auth: str | None) -> tuple[list[dict], list[dict]]:
    verified, missing = [], []
    for row in rows:
        entry = dict(row)
        if row["kind"] != "github":
            status = fetch_status(row["url"])
            if not 200 <= status < 400:
                entry.update(status=f"error {status}", detail="link did not answer")
                missing.append(entry)
                continue
            entry.update(status="listed", licence="", language="", last_commit="", stars=None, archived=None)
            verified.append(entry)
            continue
        status, data = api(f"/repos/{slug_of(row['url'])}", auth)
        if status != 200:
            entry.update(status=f"error {status}", detail=data.get("message", ""))
            missing.append(entry)
            continue
        licence = (data.get("license") or {}).get("spdx_id") or "none declared"
        note = (row.get("licence_note") or "").strip()
        entry.update(
            status="verified",
            full_name=data["full_name"],
            moved=slug_of(row["url"]).lower() != data["full_name"].lower(),
            licence=note if licence == "NOASSERTION" and note else licence.replace("NOASSERTION", "custom"),
            language=data.get("language") or "unknown",
            last_commit=(data.get("pushed_at") or "")[:10],
            created=(data.get("created_at") or "")[:10],
            stars=data.get("stargazers_count"),
            archived=bool(data.get("archived")),
            description=(data.get("description") or "").strip(),
            html_url=data["html_url"],
        )
        verified.append(entry)
    return verified, missing


def is_stale(last_commit: str, today: str) -> bool:
    try:
        return (date.fromisoformat(today) - date.fromisoformat(last_commit)).days > 365
    except ValueError:
        return False


def render(entries: list[dict], missing: list[dict], generated_on: str) -> str:
    out: list[str] = []
    ok = [e for e in entries if e["status"] in ("verified", "listed")]
    repos = len([e for e in ok if e["status"] == "verified"])
    out.append(
        f"*{len(ok)} entries ({repos} GitHub projects and {len(ok) - repos} links) checked on {generated_on}. "
        f"Licence, language, last commit and archived status are read from the GitHub API, not typed by hand.*"
    )
    out.append("")
    out.append("**Contents:** " + " · ".join(f"[{c}](#{anchor(c)})" for c in CATEGORY_ORDER if any(e["category"] == c for e in ok)))
    out.append("")
    for category in CATEGORY_ORDER:
        group = [e for e in ok if e["category"] == category]
        if not group:
            continue
        group.sort(key=lambda e: (e["status"] != "verified", -(e.get("stars") or 0), e["name"].lower()))
        out.append(f"### {category}")
        out.append("")
        out.append(CATEGORY_BLURB[category])
        out.append("")
        out.append("| Project | What it is | Caveat | Licence | Language | Last commit |")
        out.append("| --- | --- | --- | --- | --- | --- |")
        for entry in group:
            name = f"[{entry['name']}]({entry['url']})"
            if entry.get("archived"):
                name += " *(archived)*"
            elif entry["status"] == "verified" and is_stale(entry.get("last_commit", ""), generated_on):
                name += " *(no commits in 12+ months)*"
            if entry["status"] == "listed":
                lic, lang, last = "n/a", "n/a", "n/a"
            else:
                lic, lang, last = entry["licence"], entry["language"], entry["last_commit"]
            out.append(f"| {name} | {entry['what_it_does'].strip()} | {entry['caveat'].strip()} | {lic} | {lang} | {last} |")
        out.append("")
    if missing:
        out.append("### Not verifiable right now")
        out.append("")
        out.append("These entries did not answer when they were checked. They stay in the list, visible, until somebody confirms whether they moved or vanished.")
        out.append("")
        for entry in missing:
            out.append(f"- **{entry['name']}** — `{entry['url']}` ({entry['status']}: {entry.get('detail', '')})")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def anchor(heading: str) -> str:
    """GitHub's heading anchor: lower case, punctuation removed, spaces to hyphens."""
    keep = "".join(ch for ch in heading.lower() if ch.isalnum() or ch in " -")
    return keep.replace(" ", "-")


def update_readme(block: str) -> bool:
    text = README.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        print(f"note: {BEGIN} / {END} markers not found in README.md, block not written")
        return False
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{BEGIN}\n{block}{END}{tail}", encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify only; fail if an entry is missing or has moved")
    args = parser.parse_args(argv)

    auth = token()
    if not auth:
        print("warning: no GITHUB_TOKEN set; the API allows 60 requests an hour and this list needs more")

    rows = load_sources()
    entries, missing = collect(rows, auth)
    generated_on = date.today().isoformat()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    print(f"verified {len(entries)}/{len(rows)} entries")
    for entry in missing:
        print(f"  MISSING: {entry['name']} -> {entry['url']} ({entry['status']})")
    moved = [e for e in entries if e.get("moved")]
    for entry in moved:
        print(f"  MOVED: {entry['name']}: {entry['url']} is now https://github.com/{entry['full_name']}")

    transient = [e for e in missing if e["status"] in ("error 0", "error 403", "error 429")]
    if transient:
        print(
            f"ABORT: {len(transient)} request(s) were rate limited or unreachable ({transient[0]['status']}); "
            "nothing was written so the last good index stays in place. Set GITHUB_TOKEN and re-run."
        )
        return 2

    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(
        json.dumps({"generated_on": generated_on, "generated_at": now, "entries": entries + missing}, indent=2) + "\n",
        encoding="utf-8",
    )
    if not args.check:
        wrote = update_readme(render(entries, missing, generated_on))
        print(f"readme updated: {wrote}; index written to {INDEX.relative_to(ROOT)}")

    if args.check and (missing or moved):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
