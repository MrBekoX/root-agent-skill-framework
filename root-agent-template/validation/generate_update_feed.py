# -*- coding: utf-8 -*-
"""Write updates/latest.json, the feed installed Root Agents read once a day.

Usage: python validation/generate_update_feed.py <release-commit-or-tag> [--ask-first]

Merging the new feed to main is what ships a version to every installed Bot. Run
this after the release commit exists, because the feed names that commit. Texts
are read from git, never from the working tree. Needs the full history and the
release tags locally (git fetch --tags) so that older unmodified texts can be
recognized, including those of a version that was never tagged.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PREFIX = "root-agent-template/"
FEED = ROOT / "updates" / "latest.json"


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT.parent), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def skill_names(source: str) -> list[str]:
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "SKILLS" for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError("no SKILLS list at that commit")


def summary(changelog: str, version: str) -> str:
    """First paragraph of the version's changelog entry."""
    match = re.search(rf"(?m)^## \[{re.escape(version)}\][^\n]*\n+(?![#-])(.+?)\n\s*\n", changelog, re.S)
    if not match:
        raise ValueError(f"changelog entry {version} must start with a one-paragraph summary")
    return " ".join(match.group(1).split())


def build(revision: str, ask_first: bool) -> dict:
    commit = git("rev-parse", "--verify", f"{revision}^{{commit}}").decode().strip()
    version = git("show", f"{commit}:VERSION").decode().strip()
    names = skill_names(git("show", f"{commit}:{PREFIX}validation/structural_check.py").decode())
    paths = {"description": "description.md", **{n: f"skills/{n}.md" for n in names}}
    # Not limited to ancestors: some releases were tagged outside main's history.
    tags = git("tag", "--list", "v*", "--sort=version:refname").decode().split()
    if not tags or git("rev-parse", "--is-shallow-repository").strip() == b"true":
        raise ValueError("full history and release tags are required; run git fetch --tags --unshallow")
    files = []
    for name, path in paths.items():
        body = git("show", f"{commit}:{PREFIX}{path}")
        digest = hashlib.sha256(body).hexdigest()
        previous: list[str] = []
        history = git("log", "--reverse", "--format=%H", commit, "--", PREFIX + path).decode().split()
        for old_revision in [*tags, *history]:
            try:
                old = hashlib.sha256(git("show", f"{old_revision}:{PREFIX}{path}")).hexdigest()
            except subprocess.CalledProcessError:
                continue  # the file did not exist in that revision
            if old != digest and old not in previous:
                previous.append(old)
        files.append({"name": name, "path": path, "sha256": digest, "bytes": len(body), "previous": previous})
    return {"schema": 1, "version": version, "commit": commit,
            "summary": summary(git("show", f"{commit}:CHANGELOG.md").decode(), version),
            "ask_first": ask_first, "files": files}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("revision", help="release commit or tag")
    parser.add_argument("--ask-first", action="store_true",
                        help="make every installed Bot ask its user before installing this version")
    args = parser.parse_args()
    try:
        feed = build(args.revision, args.ask_first)
    except (ValueError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: update feed not written: {exc}", file=sys.stderr)
        return 1
    FEED.parent.mkdir(exist_ok=True)
    FEED.write_text(json.dumps(feed, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"updates/latest.json: v{feed['version']} at {feed['commit']}, {len(feed['files'])} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
