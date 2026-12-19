#!/usr/bin/env python3
"""Set the main/proposals switch at the top right of every page that both branches have.

Usage: python3 scripts/branch-switch.py main|proposals   (the branch you are working on)
"""
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
URL = "https://github.com/florian-asche/ohf-voice"
START = '<p align="right">🔀 '
LABELS = {"main": "📍 Today (main)", "proposals": "🎯 Target (proposals)"}


def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).splitlines()


def shared(path):
    return path in ("README.md", "behavior.md") or (path.startswith("docs/") and path.endswith(".md"))


def switch(branch, path):
    # The README is linked as the branch's start page: only there GitHub shows the box on the right.
    target = lambda name: f"{URL}/tree/{name}" if path == "README.md" else f"{URL}/blob/{name}/{path}"
    parts = [f"<b>{label}</b>" if name == branch else f'<a href="{target(name)}">{label}</a>'
             for name, label in LABELS.items()]
    return START + " · ".join(parts) + "</p>"


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in LABELS:
        sys.exit(__doc__)
    branch = sys.argv[1]
    pages = [p for p in git("ls-files") if shared(p)]
    if branch == "proposals":
        on_main = set(git("ls-tree", "-r", "--name-only", "origin/main"))
        pages = [p for p in pages if p in on_main]
    changed = 0
    for page in pages:
        path = REPO / page
        if not path.exists():
            continue
        text = path.read_text()
        lines = text.split("\n")
        if lines[0].startswith(START):
            lines = lines[2:] if len(lines) > 1 and not lines[1] else lines[1:]
        new = "\n".join([switch(branch, page), "", *lines])
        if new != text:
            path.write_text(new)
            changed += 1
    print(f"{changed} of {len(pages)} pages changed")


if __name__ == "__main__":
    main()
