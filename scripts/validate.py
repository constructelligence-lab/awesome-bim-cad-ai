#!/usr/bin/env python3
"""Check that the sources file, the generated index and the README agree, and that the entries are written well.

Run from the repository root:  python3 scripts/validate.py

The README index block is re-rendered from index/projects.json and compared byte for byte, so a hand-edited
licence or last-commit date fails the build instead of quietly going stale. Entries are also checked for the
things that make a list worth reading: a real caveat, no duplicates, canonical GitHub addresses and no marketing
language.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import refresh  # noqa: E402  (local module, path inserted above)

SOURCES = ROOT / "sources" / "projects.csv"
INDEX = ROOT / "index" / "projects.json"

REQUIRED_COLUMNS = ["name", "kind", "url", "category", "what_it_does", "caveat"]
ALL_COLUMNS = REQUIRED_COLUMNS + ["licence_note"]
REQUIRED_FILES = [
    "README.md", "LICENSE", "NOTICE.md", "CONTRIBUTING.md",
    "sources/projects.csv", "index/projects.json",
    "scripts/refresh.py", "scripts/validate.py", ".github/workflows/validate.yml",
]
# Words that sell instead of describe. A list entry says what a thing does and what catches people out.
HYPE = re.compile(r"\b(revolutionary|game[- ]chang\w*|cutting[- ]edge|best[- ]in[- ]class|world[- ]class|seamless(ly)?|blazing|next[- ]gen(eration)?|powerful|ultimate|state[- ]of[- ]the[- ]art)\b", re.I)

errors: list[str] = []


def check_files() -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")


def check_sources() -> list[dict[str, str]]:
    if not SOURCES.exists():
        return []
    with SOURCES.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    with SOURCES.open(newline="", encoding="utf-8") as handle:
        first_line = handle.readline().strip().split(",")
    if first_line not in (REQUIRED_COLUMNS, ALL_COLUMNS):
        errors.append(f"sources/projects.csv: header is {first_line}, expected {ALL_COLUMNS}")

    names: set[str] = set()
    urls: set[str] = set()
    for index, row in enumerate(rows, start=2):
        label = f"sources/projects.csv row {index} ({(row.get('name') or '?').strip()})"
        for column in REQUIRED_COLUMNS:
            if not (row.get(column) or "").strip():
                errors.append(f"{label}: empty '{column}'")
        name = (row.get("name") or "").strip()
        if name.lower() in names:
            errors.append(f"{label}: duplicate name")
        names.add(name.lower())
        url = (row.get("url") or "").strip()
        if url.lower().rstrip("/") in urls:
            errors.append(f"{label}: duplicate url {url}")
        urls.add(url.lower().rstrip("/"))
        kind = (row.get("kind") or "").strip()
        if kind not in {"github", "link"}:
            errors.append(f"{label}: kind must be github or link, got {kind!r}")
        if kind == "github":
            if not url.startswith("https://github.com/") or url.count("/") != 4 or url.endswith("/") or url.endswith(".git"):
                errors.append(f"{label}: a github url should be https://github.com/owner/repo, got {url!r}")
        elif not url.startswith("https://"):
            errors.append(f"{label}: links must be https, got {url!r}")
        if (row.get("category") or "").strip() not in refresh.CATEGORY_ORDER:
            errors.append(f"{label}: unknown category {row.get('category')!r}")
        caveat = (row.get("caveat") or "").strip()
        what = (row.get("what_it_does") or "").strip()
        if len(caveat) < 15:
            errors.append(f"{label}: the caveat is too short to be useful")
        if len(what) < 25:
            errors.append(f"{label}: the description is too short")
        if len(what) > 330 or len(caveat) > 330:
            errors.append(f"{label}: keep the description and caveat under 330 characters")
        for field, text in (("description", what), ("caveat", caveat)):
            hype = HYPE.search(text)
            if hype:
                errors.append(f"{label}: {field} uses marketing language ({hype.group(0)!r}); say what it does")
            if "|" in text or "\n" in text:
                errors.append(f"{label}: {field} must not contain a pipe or a line break (it breaks the table)")
    return rows


def check_index(rows: list[dict[str, str]]) -> dict:
    if not INDEX.exists():
        errors.append("index/projects.json is missing; run scripts/refresh.py")
        return {}
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    if not data.get("generated_on"):
        errors.append("index/projects.json: no generated_on date")
    entries = data.get("entries", [])
    if len(entries) != len(rows):
        errors.append(f"index/projects.json has {len(entries)} entries but sources/projects.csv has {len(rows)}")
    for entry in entries:
        if entry.get("status") not in ("verified", "listed"):
            errors.append(f"index/projects.json: {entry.get('name')} did not verify ({entry.get('status')}); fix the entry or re-run scripts/refresh.py")
        if entry.get("moved"):
            errors.append(f"index/projects.json: {entry.get('name')} has moved to https://github.com/{entry.get('full_name')}; update its url")
        if entry.get("kind") == "github" and entry.get("status") == "verified" and not entry.get("licence"):
            errors.append(f"index/projects.json: {entry.get('name')} has no licence recorded")
    return data


def check_readme_matches(rows: list[dict[str, str]], data: dict) -> None:
    readme = ROOT / "README.md"
    if not readme.exists():
        return
    text = readme.read_text(encoding="utf-8")
    if refresh.BEGIN not in text or refresh.END not in text:
        errors.append("README.md: generated index markers are missing")
        return
    block = text.split(refresh.BEGIN, 1)[1].split(refresh.END, 1)[0].strip("\n")
    entries = data.get("entries", [])
    good = [e for e in entries if e.get("status") in ("verified", "listed")]
    bad = [e for e in entries if e.get("status") not in ("verified", "listed")]
    expected = refresh.render(good, bad, data.get("generated_on", "")).strip("\n")
    if block.strip() != expected.strip():
        errors.append("README.md: the generated index block is out of date; run scripts/refresh.py (do not hand-edit rows between the markers)")
    for row in rows:
        if row["name"] not in block:
            errors.append(f"README.md: {row['name']} is missing from the index block")


def main() -> int:
    check_files()
    rows = check_sources()
    data = check_index(rows)
    if data:
        check_readme_matches(rows, data)
    if errors:
        print(f"FAIL: {len(errors)} problem(s)\n")
        for error in errors:
            print(f"  - {error}")
        return 1
    entries = data.get("entries", [])
    repos = len([e for e in entries if e.get("status") == "verified"])
    print(f"OK: {len(entries)} entries ({repos} GitHub projects, {len(entries) - repos} links), index generated {data['generated_on']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
