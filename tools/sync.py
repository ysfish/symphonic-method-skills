#!/usr/bin/env python3
"""Copy the skills from a checkout of ysfish/ai-primer into this repo.

ai-primer is where the skills are written and shown on the website; this repo
publishes them in the layout skill registries and plugin marketplaces expect, one
folder per skill under skills/. Edit the skills in ai-primer, never here: the
next sync overwrites any change made in this repo.

  python3 tools/sync.py ../ai-primer --dry-run   # show what would change
  python3 tools/sync.py ../ai-primer             # copy the changed files
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# Each skill: its folder here, and its files (name here, path in ai-primer).
SKILLS = {
    "set-me-up": [("SKILL.md", "setup/SKILL.md"), ("WALKTHROUGH.md", "setup/WALKTHROUGH.md")],
    "new-subject": [("SKILL.md", "skills/new-subject/SKILL.md")],
    "handoff": [("SKILL.md", "skills/handoff/SKILL.md")],
    "sound-check": [("SKILL.md", "skills/sound-check/SKILL.md")],
    "tidy-notes": [("SKILL.md", "skills/tidy-notes/SKILL.md")],
}


def main():
    parser = argparse.ArgumentParser(description="Copy the skills from an ai-primer checkout.")
    parser.add_argument("source", help="a checkout of ysfish/ai-primer")
    parser.add_argument("--dry-run", action="store_true", help="show what would change, change nothing")
    args = parser.parse_args()

    src = Path(args.source)
    if not (src / "SKILL-SET.md").is_file():
        sys.exit(f"{src} doesn't look like a checkout of ysfish/ai-primer (no SKILL-SET.md).")

    changed = 0
    for skill, files in SKILLS.items():
        for name, path in files:
            new = (src / path).read_bytes()
            dest = HERE / "skills" / skill / name
            rel = dest.relative_to(HERE)
            if dest.is_file() and dest.read_bytes() == new:
                print(f"unchanged:   {rel}")
                continue
            changed += 1
            if args.dry_run:
                print(f"would write: {rel} (from {path})")
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(new)
                print(f"wrote:       {rel} (from {path})")
    print(f"{changed} file(s) {'would change' if args.dry_run else 'changed'}.")


if __name__ == "__main__":
    main()
