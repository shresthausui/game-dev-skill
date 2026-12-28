#!/usr/bin/env python3
"""Validate game-dev-skills suite (stdlib only, read-only).

Checks: frontmatter name==dir (<=64, lowercase-hyphen), description
(non-empty, <=1024, no <>), SKILL.md <500 lines, ## Gotchas present,
local links resolve, references linked from SKILL.md (one level),
references >100 lines have a Contents heading, catalog count in README.
Exit 0 ok, 1 issues, 2 wrong root. --json emits one object.
"""
import argparse
import json
import re
import sys
from pathlib import Path


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "no frontmatter"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "unterminated frontmatter"
    fm = {}
    cur = None
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            cur = m.group(1)
            v=m.group(2).strip()
            fm[cur] = "" if v in (">", "|", ">-", "|-") else v
        elif cur and line.startswith((" ", "\t")):
            fm[cur] += " " + line.strip()
    return fm, None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--skills-dir", default=None, help="skills container (default: <root>/skills or <root>/.opencode/skills)")
    ap.add_argument("--strict", action="store_true", help="warnings count as errors")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    root = Path(args.root)
    skills_dir = Path(args.skills_dir) if args.skills_dir else root / "skills"
    if not skills_dir.is_dir() and (root / ".opencode" / "skills").is_dir():
        skills_dir = root / ".opencode" / "skills"
    if not skills_dir.is_dir():
        print(f"ERROR wrong root: no skills/ in {root}", file=sys.stderr)
        return 2

    errors, warnings, notes = [], [], []
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    for sd in skill_dirs:
        sk = sd / "SKILL.md"
        rel = str(sk.relative_to(root))
        if not sk.is_file():
            errors.append(f"missing SKILL.md: {rel}")
            continue
        text = sk.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"{rel}: {err}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != sd.name:
            errors.append(f"{rel}: name {name!r} != directory {sd.name!r}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or ""):
            errors.append(f"{rel}: name not lowercase-hyphen: {name!r}")
        if len(name) > 64:
            errors.append(f"{rel}: name >64 chars")
        if not desc:
            errors.append(f"{rel}: empty description")
        if len(desc) > 1024:
            errors.append(f"{rel}: description >1024 chars ({len(desc)})")
        if "<" in desc or ">" in desc:
            errors.append(f"{rel}: description contains angle brackets")
        if "Not for" not in desc:
            warnings.append(f"{rel}: description lacks 'Not for...' neighbour clause")
        lines = text.splitlines()
        if len(lines) >= 500:
            errors.append(f"{rel}: {len(lines)} lines (>=500)")
        if "## Gotchas" not in text:
            warnings.append(f"{rel}: missing ## Gotchas section")
        if "## Version notes" not in text:
            warnings.append(f"{rel}: missing ## Version notes section")
        # links: markdown links to local paths
        for m in re.finditer(r"\]\(([^)]+)\)", text):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (sd / target).exists():
                errors.append(f"{rel}: broken link -> {target}")
        # backticked relative paths in Supporting files style: `references/x.md`, `templates/`
        for m in re.finditer(r"`((?:references|templates|scripts)/[^`\s]+)`", text):
            target = m.group(1).rstrip(".,;")
            if "*" in target:
                continue
            if not (sd / target).exists():
                warnings.append(f"{rel}: referenced path missing: {target}")
        # references must be reachable from SKILL.md (one level)
        refs = sd / "references"
        if refs.is_dir():
            for rf in sorted(refs.rglob("*.md")):
                if rf.name not in text and str(rf.relative_to(sd)) not in text:
                    warnings.append(f"{rel}: reference not linked from SKILL.md: {rf.relative_to(sd)}")
                if len(rf.read_text(encoding="utf-8").splitlines()) > 100:
                    head = "\n".join(rf.read_text(encoding="utf-8").splitlines()[:30])
                    if "Contents" not in head:
                        warnings.append(f"{rel}: long reference lacks Contents: {rf.relative_to(sd)}")

    readme = root / "README.md"
    if readme.is_file():
        m = re.search(r"Catalog \((\d+) skills\)", readme.read_text(encoding="utf-8"))
        if m and int(m.group(1)) != len(skill_dirs):
            errors.append(f"README catalog count {m.group(1)} != skills dirs {len(skill_dirs)}")

    result = {"tool": "validate-skills", "root": str(root),
              "skills_checked": len(skill_dirs),
              "error_count": len(errors), "warning_count": len(warnings),
              "errors": errors, "warnings": warnings}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for e in errors:
            print(f"ERROR {e}")
        for w in warnings:
            print(f"WARNING {w}")
        print(f"Summary: {len(skill_dirs)} skills, {len(errors)} errors, {len(warnings)} warnings")
    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
