#!/usr/bin/env python3
"""Free upkeep tools for Markdown vaults. Python 3 stdlib only.

Usage: brain_tools.py <index|check|stkit|archive|changelog|health> <vault-root> [options]
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

TYPES = {"person", "project", "topic", "playbook", "spec", "journal"}
STATUSES = {"active", "paused", "done", "archived"}
REQUIRED = ["type", "status", "updated", "summary", "aliases", "links"]
SPECIAL = {"00-index.md", "AGENTS.md", "changelog.md", "health-report.md"}
SKIP_DIRS = {".git", ".github", "node_modules", "scripts", ".obsidian", ".trash"}
STALE_DAYS = 90
ARCHIVE_DAYS = 30
LINK_RE = re.compile(r"\[\[([^\]\n]+?)\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)


# ---------- file discovery / parsing ----------
def rel(root, p):
    return p.relative_to(root).as_posix()


def all_md(root):
    out = []
    for p in sorted(root.rglob("*.md")):
        parts = p.relative_to(root).parts
        if any(x in SKIP_DIRS for x in parts[:-1]):
            continue
        out.append(p)
    return out


def is_note(root, p):
    r = rel(root, p)
    if r in SPECIAL or Path(r).name in {"00-index.md", "AGENTS.md"} and "/" not in r:
        return False
    if r.split("/")[0] == "inbox":
        return False
    return True


def notes(root):
    return [p for p in all_md(root) if is_note(root, p)]


def split_fm(text):
    """Return (dict|None, body_start_line_index, raw_lines)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, 0, lines
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm = {}
            for ln in lines[1:i]:
                if ":" in ln and not ln.startswith((" ", "\t", "#")):
                    k, v = ln.split(":", 1)
                    fm[k.strip()] = v.strip()
            return fm, i + 1, lines
    return None, 0, lines


def parse_list(v):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip("'\"") for x in v.split(",") if x.strip().strip("'\"")]


def parse_date(s):
    try:
        return dt.datetime.strptime(s, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def load(root):
    data = []
    for p in notes(root):
        text = p.read_text(encoding="utf-8", errors="replace")
        fm, _, _ = split_fm(text)
        data.append({"path": p, "rel": rel(root, p), "stem": p.stem, "text": text, "fm": fm})
    return data


# ---------- secrets ----------
def luhn(num):
    s = 0
    for i, ch in enumerate(reversed(num)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        s += d
    return s % 10 == 0


SECRET_PATTERNS = [
    ("password-like string", re.compile(r"(?i)\bpass(?:word|wd)\s*[:=]")),
    ("api_key string", re.compile(r"(?i)api[_-]?key")),
    ("GitHub token", re.compile(r"\b(?:ghp_[A-Za-z0-9]{10,}|github_pat_[A-Za-z0-9_]{10,})")),
    ("sk- token", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
DIGITS_RE = re.compile(r"(?<![\d])\d(?:[ -]?\d){12,18}(?![\d])")
NIK_RE = re.compile(r"(?<![\d])\d{16}(?![\d])")


def scan_secrets(text):
    """Yield (line_no, kind). Never returns the matched value."""
    found = []
    for n, line in enumerate(text.split("\n"), 1):
        for kind, rx in SECRET_PATTERNS:
            if rx.search(line):
                found.append((n, kind))
        card_hit = False
        for m in DIGITS_RE.finditer(line):
            digits = re.sub(r"\D", "", m.group())
            if 13 <= len(digits) <= 19 and luhn(digits):
                found.append((n, "card number (Luhn-valid)"))
                card_hit = True
        if not card_hit and NIK_RE.search(line):
            found.append((n, "16-digit NIK/KTP-like number"))
    return found


# ---------- check ----------
def run_check(root):
    errors, warnings, stale = [], [], []
    data = load(root)
    all_stems = {}
    for p in all_md(root):
        all_stems.setdefault(p.stem.lower(), []).append(rel(root, p))
    note_stems = {}
    for d in data:
        note_stems.setdefault(d["stem"].lower(), []).append(d["rel"])
    for s, paths in note_stems.items():
        if len(paths) > 1:
            errors.append(f"duplicate stem '{s}': {', '.join(paths)}")

    today = dt.date.today()
    alias_map = {}
    for d in data:
        fm, r = d["fm"], d["rel"]
        if fm is None:
            errors.append(f"{r}: missing front matter")
        else:
            for k in REQUIRED:
                if k not in fm:
                    errors.append(f"{r}: missing field '{k}'")
            if "type" in fm and fm["type"] not in TYPES:
                errors.append(f"{r}: invalid type '{fm['type']}'")
            if "status" in fm and fm["status"] not in STATUSES:
                errors.append(f"{r}: invalid status '{fm['status']}'")
            if "updated" in fm:
                u = parse_date(fm["updated"])
                if u is None:
                    errors.append(f"{r}: bad date '{fm['updated']}' (want YYYY-MM-DD)")
                elif fm.get("status") == "active" and (today - u).days > STALE_DAYS:
                    stale.append(d)
                    warnings.append(f"{r}: active but not updated for {(today - u).days} days")
            if "summary" in fm and not fm["summary"]:
                errors.append(f"{r}: empty summary")
            for a in parse_list(fm.get("aliases", "")):
                alias_map.setdefault(a.lower(), []).append(d["stem"])
        body = FENCE_RE.sub("", d["text"])
        for m in LINK_RE.finditer(body):
            target = re.split(r"[|#]", m.group(1))[0].strip()
            target = target[:-3] if target.lower().endswith(".md") else target
            target = target.split("/")[-1]
            if target.lower() not in all_stems:
                errors.append(f"{r}: broken link [[{m.group(1)}]]")
    # secrets: scan every md file in vault (including inbox, index)
    for p in all_md(root):
        if rel(root, p) in {"health-report.md"}:
            continue
        for n, kind in scan_secrets(p.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"{rel(root, p)}:{n}: possible secret ({kind})")
    for a, stems in alias_map.items():
        if len(set(stems)) > 1:
            warnings.append(f"alias '{a}' used by multiple notes: {', '.join(sorted(set(stems)))}")
        if a in note_stems and any(s.lower() != a for s in stems):
            warnings.append(f"alias '{a}' equals the stem of another note ({', '.join(note_stems[a])})")
    return errors, warnings, stale, data


def cmd_check(args):
    root = Path(args.root)
    errors, warnings, _, data = run_check(root)
    print(f"Checked {len(data)} notes")
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


# ---------- index ----------
def build_index(root):
    groups = {}
    for d in load(root):
        top = d["rel"].split("/")[0] if "/" in d["rel"] else "Root"
        if top == "archive":
            top = "\0archive"
        summary = (d["fm"] or {}).get("summary", "")
        groups.setdefault(top, []).append((d["stem"], summary))
    out = ["# Index", "", "Generated by script — do not edit by hand.", ""]
    for g in sorted(k for k in groups if k != "\0archive"):
        out.append(f"## {g}")
        for stem, s in sorted(groups[g], key=lambda x: x[0].lower()):
            out.append(f"- [[{stem}]] — {s}" if s else f"- [[{stem}]]")
        out.append("")
    if "\0archive" in groups:
        out.append("## Archive")
        for stem, s in sorted(groups["\0archive"], key=lambda x: x[0].lower()):
            out.append(f"- [[{stem}]] — {s}" if s else f"- [[{stem}]]")
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def cmd_index(args):
    root = Path(args.root)
    new = build_index(root)
    f = root / "00-index.md"
    if f.exists() and f.read_text(encoding="utf-8") == new:
        print("00-index.md already up to date")
    else:
        f.write_text(new, encoding="utf-8")
        print("00-index.md rebuilt")
    return 0


# ---------- stkit ----------
STK_PATTERNS = [
    ("phone number", re.compile(r"(?<![\w.])\+?62[\s-]?8\d(?:[\s-]?\d){6,11}(?!\d)")),
    ("phone number", re.compile(r"(?<![\w.])08\d(?:[\s-]?\d){6,9}(?!\d)")),
    ("phone number", re.compile(r"(?<![\w])\+\d(?:[\s-]?\d){7,14}(?!\d)")),
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")),
    ("amount (comma thousands)", re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\d])")),
    ("amount (dot thousands)", re.compile(r"(?<![\d.,])\d{1,3}(?:\.\d{3})+(?:,\d+)?(?![\d]|\.\d)")),
]
TEXT_EXT = {".md", ".txt", ".json", ".csv", ".html", ".htm", ".js", ".css", ".yml", ".yaml", ".py", ".tsv", ""}


def cmd_stkit(args):
    root = Path(args.root)
    names = []
    names_path = None
    if args.names and Path(args.names).is_file():
        names_path = Path(args.names).resolve()
        for ln in names_path.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                names.append(re.compile(r"(?<!\w)" + re.escape(ln) + r"(?!\w)", re.I))
    elif args.names:
        print(f"note: names file {args.names} not found, skipping name check")
    hits = 0
    scanned = 0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or any(x in SKIP_DIRS for x in p.relative_to(root).parts[:-1]):
            continue
        if p.suffix.lower() not in TEXT_EXT or p.resolve() == names_path or p.name == "names.txt":
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        for n, line in enumerate(text.split("\n"), 1):
            kinds = set()
            for kind, rx in STK_PATTERNS:
                if rx.search(line):
                    kinds.add(kind)
            for i, rx in enumerate(names, 1):
                if rx.search(line):
                    kinds.add(f"listed name #{i}")  # never print the name itself
            for k in sorted(kinds):
                print(f"FAIL {rel(root, p)}:{n}: {k}")
                hits += 1
    print(f"stkit scanned {scanned} files, {hits} finding(s)")
    return 1 if hits else 0


# ---------- archive ----------
def cmd_archive(args):
    root = Path(args.root)
    today = dt.date.today()
    moved = []
    for d in load(root):
        fm = d["fm"] or {}
        if d["rel"].startswith("archive/") or fm.get("status") != "done":
            continue
        u = parse_date(fm.get("updated", ""))
        if not u or (today - u).days < ARCHIVE_DAYS:
            continue
        dest = root / "archive" / d["rel"]
        if dest.exists():
            print(f"SKIP {d['rel']}: {rel(root, dest)} already exists")
            continue
        _, body_at, lines = split_fm(d["text"])
        for i in range(1, body_at):
            if re.match(r"status\s*:", lines[i]):
                lines[i] = "status: archived"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text("\n".join(lines), encoding="utf-8")
        d["path"].unlink()
        moved.append((d["rel"], rel(root, dest)))
    for a, b in moved:
        print(f"moved {a} -> {b}")
    if not moved:
        print("nothing to archive")
    cmd_index(args)
    return 0


# ---------- changelog ----------
def cmd_changelog(args):
    root = Path(args.root)
    if not args.since or set(args.since) <= {"0"}:
        print("no usable --since revision; skipping changelog")
        return 0
    r = subprocess.run(["git", "-C", str(root), "log", f"{args.since}..HEAD", "--format=%cs%x09%s"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("git log failed:", r.stderr.strip())
        return 1
    lines = []
    for ln in r.stdout.splitlines():
        date, _, subj = ln.partition("\t")
        if subj.startswith("[bot]") or not subj.strip():
            continue
        lines.append(f"{date} — {subj}")
    f = root / "changelog.md"
    old = f.read_text(encoding="utf-8").split("\n") if f.exists() else []
    header = old[0] if old and old[0].startswith("#") else "# Changelog"
    rest = [x for x in (old[1:] if old and old[0].startswith("#") else old)]
    existing = set(rest)
    lines = [x for x in lines if x not in existing]
    if not lines:
        print("changelog: no new entries")
        return 0
    rest = [x for x in rest]
    while rest and rest[0] == "":
        rest.pop(0)
    f.write_text("\n".join([header, ""] + lines + rest).rstrip("\n") + "\n", encoding="utf-8")
    print(f"changelog: added {len(lines)} line(s)")
    return 0


# ---------- health ----------
def cmd_health(args):
    root = Path(args.root)
    errors, warnings, stale, data = run_check(root)
    broken = [e for e in errors if "broken link" in e]
    dups = [e for e in errors if e.startswith("duplicate stem")]
    secrets = [e for e in errors if "possible secret" in e]
    other = [e for e in errors if e not in broken + dups + secrets]
    out = ["# Health report", "", f"Generated by script on {dt.date.today().isoformat()} — do not edit by hand.", "",
           "## Counts", f"- Notes: {len(data)}", f"- Errors: {len(errors)}", f"- Warnings: {len(warnings)}",
           f"- Stale active notes (>{STALE_DAYS} days): {len(stale)}", f"- Broken links: {len(broken)}",
           f"- Duplicate stems: {len(dups)}", f"- Possible secrets: {len(secrets)}", ""]

    def sect(title, items):
        out.append(f"## {title}")
        out.extend([f"- {i}" for i in items] or ["- none"])
        out.append("")
    sect("Stale notes", [f"[[{d['stem']}]] (updated {d['fm'].get('updated')})" for d in stale])
    sect("Broken links", broken)
    sect("Duplicate stems", dups)
    sect("Possible secrets (locations only)", secrets)
    sect("Other errors", other)
    sect("Warnings", [w for w in warnings if "not updated for" not in w])
    (root / "health-report.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    print(f"health-report.md written: {len(errors)} errors, {len(warnings)} warnings")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in [("index", cmd_index), ("check", cmd_check), ("stkit", cmd_stkit),
                     ("archive", cmd_archive), ("changelog", cmd_changelog), ("health", cmd_health)]:
        sp = sub.add_parser(name)
        sp.add_argument("root", help="vault root path")
        if name == "stkit":
            sp.add_argument("--names", help="file with one name per line")
        if name == "changelog":
            sp.add_argument("--since", required=True, help="git rev")
        sp.set_defaults(fn=fn)
    args = ap.parse_args()
    sys.exit(args.fn(args))


if __name__ == "__main__":
    main()
