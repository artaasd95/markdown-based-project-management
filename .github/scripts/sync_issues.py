#!/usr/bin/env python3
"""Create GitHub issues from a YAML file (idempotent).

YAML format:
- repo: optional owner/repo (or use TARGET_REPO env var)
- sprint: optional label for metadata in body
- issues:
  - id: S1-01
    title: Example issue
    labels: [enhancement]
    acceptance: [criterion 1, criterion 2]
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import yaml

SEED_PREFIX = "vault-seed"


def run_gh(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("ERROR: GH_TOKEN or GITHUB_TOKEN must be set.", file=sys.stderr)
        sys.exit(1)
    env = {**os.environ, "GH_TOKEN": token}
    return subprocess.run(["gh", *args], check=check, capture_output=True, text=True, env=env)


def seed_label(issue_id: str) -> str:
    return f"{SEED_PREFIX}/{issue_id}"


def ensure_label(repo: str, name: str, dry_run: bool) -> None:
    if dry_run:
        print(f"[dry-run] ensure label: {name}")
        return
    res = run_gh(["label", "list", "-R", repo, "--json", "name"])
    existing = {x["name"] for x in json.loads(res.stdout)}
    if name in existing:
        return
    run_gh(["label", "create", name, "--color", "ededed", "-R", repo], check=False)


def list_issues_by_label(repo: str, label: str) -> list[dict]:
    res = run_gh(
        ["issue", "list", "-R", repo, "-l", label, "--state", "all", "--json", "number,state,title"]
    )
    return json.loads(res.stdout)


def build_body(spec: dict, sprint: str) -> str:
    lines: list[str] = [
        f"**Seed id:** `{spec['id']}`",
        f"**Sprint:** {sprint}",
        "",
    ]
    acceptance = spec.get("acceptance") or []
    if acceptance:
        lines.append("## Acceptance criteria")
        for item in acceptance:
            lines.append(f"- [ ] {item}")
        lines.append("")
    lines.extend(
        [
            "---",
            f"_Created from YAML sync. Keep label `{seed_label(spec['id'])}` for idempotent updates._",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: sync_issues.py <issues-yaml>", file=sys.stderr)
        sys.exit(2)

    dry_run = os.environ.get("DRY_RUN", "").lower() in {"1", "true", "yes"}
    yaml_path = Path(sys.argv[1])
    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))

    if not data or "issues" not in data:
        print("YAML must include 'issues' list.", file=sys.stderr)
        sys.exit(1)

    repo = (os.environ.get("TARGET_REPO") or data.get("repo") or "").strip()
    if "/" not in repo:
        print("Set TARGET_REPO=owner/repo or define repo: in YAML.", file=sys.stderr)
        sys.exit(1)

    sprint = str(data.get("sprint", "S1"))
    print(f"Target repo: {repo}")
    print(f"Dry run: {dry_run}")

    all_labels: set[str] = set()
    for issue in data["issues"]:
        all_labels.update(issue.get("labels") or [])
        all_labels.add(seed_label(issue["id"]))
    for label in sorted(all_labels):
        ensure_label(repo, label, dry_run)

    for spec in data["issues"]:
        label = seed_label(spec["id"])
        existing = list_issues_by_label(repo, label)
        if existing:
            print(f"Skip {spec['id']}: already exists as #{existing[0]['number']}")
            continue
        title = spec["title"]
        body = build_body(spec, sprint)
        labels = [*(spec.get("labels") or []), label]
        print(f"Create {spec['id']}: {title}")
        if dry_run:
            continue
        args = ["issue", "create", "-R", repo, "-t", title, "-b", body]
        for lb in labels:
            args.extend(["-l", lb])
        run_gh(args)

    print("Done.")


if __name__ == "__main__":
    main()
