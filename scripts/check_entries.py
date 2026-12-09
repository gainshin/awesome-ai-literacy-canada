#!/usr/bin/env python3
"""Fail when a listed source has no publisher, language, or review date.

Resource entry:

- **Title**
  - url: https://...
  - source: Publisher — document title
  - lang: en | fr | zh-Hant
  - reviewed: YYYY-MM-DD
  - canada: true | false

Handout entry (handouts/ only):

- **sheet.pdf**
  - file: sheet.pdf
  - source: Publisher — document title
  - lang: en | fr | zh-Hant
  - reviewed: YYYY-MM-DD
  - human: true

Code fences and HTML comments are ignored.
`reviewed` is the day a person opened the page, not the publication date.
A date older than 365 days fails until someone opens it again.
The same URL must carry the same four fields everywhere.
Inside one section, canada: true comes before canada: false.
The English, French, and Traditional Chinese copies of a file must list
the same entries.
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW_WINDOW = dt.timedelta(days=365)
LANGS = {"en", "fr", "zh-Hant"}
RESOURCE_KEYS = ("url", "source", "lang", "reviewed", "canada")
HANDOUT_KEYS = ("file", "source", "lang", "reviewed", "human")

FENCE = re.compile(r"```.*?```", re.DOTALL)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
HEADING = re.compile(r"^#{2,3} \S")
ENTRY = re.compile(r"^- \*\*(.+)\*\*\s*$")
FIELD = re.compile(r"^  - ([a-z]+): (.*)$")
PDF_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]*\.pdf$")

MIRRORS = (
    ("resource", ("README.md", "README.zh-Hant.md", "README.fr.md")),
    ("resource", ("lists/parents.md", "lists/parents.zh-Hant.md", "lists/parents.fr.md")),
    ("resource", ("lists/kids.md", "lists/kids.zh-Hant.md", "lists/kids.fr.md")),
    ("resource", ("lists/self.md", "lists/self.zh-Hant.md", "lists/self.fr.md")),
    ("handout", ("handouts/README.md", "handouts/README.zh-Hant.md", "handouts/README.fr.md")),
)


def strip(text: str) -> str:
    return COMMENT.sub("", FENCE.sub("", text))


def parse(path: Path):
    rel = path.relative_to(ROOT).as_posix()
    lines = strip(path.read_text(encoding="utf-8")).splitlines()
    section = "(top)"
    entries = []
    errors = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if HEADING.match(line):
            section = line.lstrip("#").strip()
            i += 1
            continue
        matched = ENTRY.match(line)
        if not matched:
            i += 1
            continue
        title = matched.group(1).strip()
        i += 1
        keys = {}
        while i < len(lines):
            field = FIELD.match(lines[i])
            if not field:
                break
            key, value = field.group(1), field.group(2).strip()
            if key in keys:
                errors.append(f"{rel}: '{title}' repeats '{key}'")
            keys[key] = value
            i += 1
        if not keys:
            continue
        if "file" in keys and "url" in keys:
            errors.append(f"{rel}: '{title}' has both url and file")
            continue
        if "file" in keys:
            kind = "handout"
        elif "url" in keys:
            kind = "resource"
        else:
            errors.append(f"{rel}: '{title}' has fields but no url or file")
            continue
        entries.append(
            {
                "path": rel,
                "section": section,
                "title": title,
                "kind": kind,
                "keys": keys,
            }
        )
    return entries, errors


def parse_date(value: str, where: str, errors: list) -> dt.date | None:
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        errors.append(f"{where}: reviewed must be YYYY-MM-DD, got '{value}'")
        return None


def check_reviewed(entry, today: dt.date, errors: list) -> None:
    where = f"{entry['path']}: '{entry['title']}'"
    raw = entry["keys"].get("reviewed", "")
    reviewed = parse_date(raw, where, errors)
    if reviewed is None:
        return
    if reviewed > today:
        errors.append(f"{where}: reviewed date {raw} is in the future")
    elif today - reviewed > REVIEW_WINDOW:
        errors.append(
            f"{where}: reviewed date {raw} is older than 365 days; open the page and update it"
        )


def check_lang(entry, errors: list) -> None:
    lang = entry["keys"].get("lang", "")
    if lang not in LANGS:
        errors.append(
            f"{entry['path']}: '{entry['title']}' lang must be en, fr, or zh-Hant, got '{lang}'"
        )


def check_source(entry, errors: list) -> None:
    source = entry["keys"].get("source", "")
    where = f"{entry['path']}: '{entry['title']}'"
    if len(source) < 3:
        errors.append(f"{where}: source must name the publisher")
    elif source.startswith("http://") or source.startswith("https://"):
        errors.append(f"{where}: source is the publisher, not a URL")


def check_resource(entry, today: dt.date, errors: list) -> None:
    keys = entry["keys"]
    where = f"{entry['path']}: '{entry['title']}'"
    missing = [key for key in RESOURCE_KEYS if not keys.get(key)]
    extra = [key for key in keys if key not in RESOURCE_KEYS]
    if missing:
        errors.append(f"{where}: missing {', '.join(missing)}")
    if extra:
        errors.append(f"{where}: unknown field {', '.join(extra)}")
    url = keys.get("url", "")
    if url and (not url.startswith("https://") or len(url) < len("https://a.co")):
        errors.append(f"{where}: url must be an https link")
    check_source(entry, errors)
    check_lang(entry, errors)
    check_reviewed(entry, today, errors)
    if keys.get("canada") not in {"true", "false"}:
        errors.append(f"{where}: canada must be true or false")


def check_handout(entry, today: dt.date, errors: list) -> None:
    keys = entry["keys"]
    where = f"{entry['path']}: '{entry['title']}'"
    missing = [key for key in HANDOUT_KEYS if not keys.get(key)]
    extra = [key for key in keys if key not in HANDOUT_KEYS]
    if missing:
        errors.append(f"{where}: missing {', '.join(missing)}")
    if extra:
        errors.append(f"{where}: unknown field {', '.join(extra)}")
    file_name = keys.get("file", "")
    if file_name and (not PDF_NAME.match(file_name) or ".." in file_name):
        errors.append(f"{where}: file must be a pdf path inside handouts/")
    elif file_name and not (ROOT / "handouts" / file_name).is_file():
        errors.append(f"{where}: missing handouts/{file_name}")
    check_source(entry, errors)
    check_lang(entry, errors)
    check_reviewed(entry, today, errors)
    if keys.get("human") != "true":
        errors.append(f"{where}: human must be true — an unreviewed PDF stays out")


def check_order(entries, errors: list) -> None:
    seen_non_canadian = set()
    for entry in entries:
        if entry["kind"] != "resource":
            continue
        marker = (entry["path"], entry["section"])
        flag = entry["keys"].get("canada")
        if flag == "false":
            seen_non_canadian.add(marker)
        elif flag == "true" and marker in seen_non_canadian:
            errors.append(
                f"{entry['path']}: '{entry['title']}' is Canadian but sits below a non-Canadian entry in '{entry['section']}'"
            )


def check_same_url(entries, errors: list) -> None:
    seen = {}
    for entry in entries:
        if entry["kind"] != "resource":
            continue
        url = entry["keys"].get("url")
        if not url:
            continue
        signature = tuple(entry["keys"].get(key) for key in ("source", "lang", "reviewed", "canada"))
        previous = seen.get(url)
        if previous is None:
            seen[url] = (entry, signature)
            continue
        if previous[1] != signature:
            errors.append(
                f"{entry['path']}: '{url}' does not match {previous[0]['path']} on source, lang, reviewed, or canada"
            )


def check_repeat(entries, errors: list) -> None:
    seen = set()
    for entry in entries:
        if entry["kind"] == "resource":
            identity = (entry["path"], entry["section"], entry["keys"].get("url"))
        else:
            identity = (entry["path"], entry["section"], entry["keys"].get("file"))
        if identity in seen:
            errors.append(
                f"{entry['path']}: '{entry['title']}' repeats a URL or file in '{entry['section']}'"
            )
        seen.add(identity)


def check_mirrors(by_path: dict, errors: list) -> None:
    for kind, group in MIRRORS:
        missing = [name for name in group if name not in by_path]
        for name in missing:
            errors.append(f"missing mirror file {name}")
        if missing:
            continue
        signatures = []
        for name in group:
            if kind == "resource":
                current = {
                    tuple(entry["keys"].get(key) for key in RESOURCE_KEYS)
                    for entry in by_path[name]
                    if entry["kind"] == "resource"
                }
            else:
                current = {
                    tuple(entry["keys"].get(key) for key in HANDOUT_KEYS)
                    for entry in by_path[name]
                    if entry["kind"] == "handout"
                }
            signatures.append(current)
        for name, current in zip(group[1:], signatures[1:]):
            if current != signatures[0]:
                errors.append(
                    f"{name} lists different entries than {group[0]} — keep the three language copies in sync"
                )


def check_pdfs(entries, errors: list) -> None:
    declared = {
        entry["keys"]["file"]
        for entry in entries
        if entry["kind"] == "handout" and entry["keys"].get("file")
    }
    handouts = ROOT / "handouts"
    if not handouts.is_dir():
        return
    for path in handouts.rglob("*.pdf"):
        rel = path.relative_to(handouts).as_posix()
        if rel not in declared:
            errors.append(f"handouts/{rel} has no human-reviewed entry")


def markdown_files():
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def expected_kind(rel: str) -> str:
    for kind, group in MIRRORS:
        if rel in group:
            return kind
    if rel.startswith("handouts/"):
        return "handout"
    return "resource"


def main() -> int:
    today = dt.date.today()
    errors = []
    entries = []
    by_path = {}
    for path in markdown_files():
        found, parse_errors = parse(path)
        errors.extend(parse_errors)
        rel = path.relative_to(ROOT).as_posix()
        by_path[rel] = found
        entries.extend(found)

    for entry in entries:
        wanted = expected_kind(entry["path"])
        if entry["kind"] != wanted:
            errors.append(
                f"{entry['path']}: '{entry['title']}' is a {entry['kind']} entry in a {wanted} file"
            )
        if entry["kind"] == "resource":
            check_resource(entry, today, errors)
        else:
            check_handout(entry, today, errors)

    check_order(entries, errors)
    check_same_url(entries, errors)
    check_repeat(entries, errors)
    check_mirrors(by_path, errors)
    check_pdfs(entries, errors)

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"provenance ok: {sum(1 for entry in entries if entry['kind'] == 'resource')} sources, {sum(1 for entry in entries if entry['kind'] == 'handout')} handouts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
