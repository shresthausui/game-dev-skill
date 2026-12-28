#!/usr/bin/env python3
"""Install game-dev-skills into a game repo (or globally).

Stdlib only. Refuses to overwrite a differing destination skill folder
unless --force is given. Modes: copy (default) or symlink.
Agents: opencode -> <target>/.opencode/skills, claude -> .claude/skills,
agents -> .agents/skills, global -> ~/.config/opencode/skills.
"""
import argparse
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "skills"


def same_tree(a: Path, b: Path) -> bool:
    if a.is_symlink() or b.is_symlink():
        return a.resolve() == b.resolve()
    af = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
    bf = sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file())
    if af != bf:
        return False
    return all(filecmp.cmp(a / r, b / r, shallow=False) for r in af)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", help="game repo root to install into")
    ap.add_argument("--global", action="store_true", dest="global_",
                    help="install to ~/.config/opencode/skills instead")
    ap.add_argument("--agent", choices=["opencode", "claude", "agents"],
                    default="opencode")
    ap.add_argument("--mode", choices=["copy", "symlink"], default="copy")
    ap.add_argument("--force", action="store_true",
                    help="overwrite differing existing skill folders")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.global_ == bool(args.target):
        ap.error("give exactly one of --target or --global")

    if args.global_:
        if args.agent != "opencode":
            ap.error("--global currently targets OpenCode's ~/.config/opencode/skills")
        dest_root = Path.home() / ".config" / "opencode" / "skills"
    else:
        sub = {"opencode": ".opencode/skills", "claude": ".claude/skills",
               "agents": ".agents/skills"}[args.agent]
        dest_root = Path(args.target).expanduser().resolve() / sub

    if not SRC.is_dir():
        print(f"ERROR no skills/ directory at {SRC}", file=sys.stderr)
        return 2

    plan = []
    for skill in sorted(p for p in SRC.iterdir() if p.is_dir()):
        dest = dest_root / skill.name
        if dest.exists() or dest.is_symlink():
            if same_tree(skill, dest):
                plan.append((skill, dest, "skip (identical)"))
            elif args.force:
                plan.append((skill, dest, "replace (--force)"))
            else:
                plan.append((skill, dest, "REFUSE (differs; use --force)"))
        else:
            plan.append((skill, dest, args.mode))

    bad = [d for _, d, a in plan if a.startswith("REFUSE")]
    for skill, dest, action in plan:
        print(f"{action:28} {skill.name} -> {dest}")
    if bad:
        print(f"\n{len(bad)} destination(s) differ. Re-run with --force to overwrite, "
              "or remove them manually.", file=sys.stderr)
        return 1
    if args.dry_run:
        print("\ndry-run: nothing written")
        return 0

    dest_root.mkdir(parents=True, exist_ok=True)
    for skill, dest, action in plan:
        if action.startswith("skip"):
            continue
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        elif dest.exists():
            shutil.rmtree(dest)
        if args.mode == "symlink":
            dest.symlink_to(skill, target_is_directory=True)
        else:
            shutil.copytree(skill, dest)
    print(f"\ninstalled {len(plan)} skill(s) into {dest_root}")
    print("next: add the router line to the game's AGENTS.md (see README.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
