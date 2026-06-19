"""Harvest — scan the co-located sibling projects for promotion candidates.

The 'harvest-up' half of the commons synergy loop (see
docs/superpowers/specs/2026-06-18-meta-project-design.md, section 4). Given the
sibling project repositories, surface the files worth a human's attention when
deciding what to promote into the commons:

  * docs    — findings / spec / plan / DEVLOG / design markdown (where lessons live)
  * modules — top-level Python modules (candidate reusable code)

It surfaces candidates and makes NO judgment about what to promote; that is the
curate step (human + agent). Output: a table on stdout + harvest_results.json.

House pattern: functions return data; main() prints a table and dumps JSON.
"""
from __future__ import annotations

import json
import os

# Substrings in a .md filename that flag a lesson-bearing document.
_DOC_MARKERS = ("findings", "devlog", "design")
# A .md file whose immediate parent directory is one of these is lesson-bearing.
_DOC_DIRS = ("specs", "plans", "findings")
# Directories never worth scanning / never a sibling repo.
_SKIP = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "env", ".idea", ".vscode"}


def sibling_repos(commons_dir):
    """Default list of sibling repo paths to harvest, relative to the commons.

    Siblings are the other project dirs in the commons's parent (the portfolio
    folder), excluding the commons itself and skip-dirs, plus the self-assembly
    parent line one level up. Missing paths are omitted.
    """
    commons_dir = os.path.abspath(commons_dir)
    portfolio = os.path.dirname(commons_dir)
    repos = []
    for name in sorted(os.listdir(portfolio)):
        path = os.path.join(portfolio, name)
        if os.path.isdir(path) and path != commons_dir and name not in _SKIP:
            repos.append(path)
    self_assembly = os.path.join(os.path.dirname(portfolio), "self-assembly")
    if os.path.isdir(self_assembly):
        repos.append(self_assembly)
    return repos


def scan_repo(repo_dir):
    """Categorize a repo's files into lesson-bearing docs and top-level modules."""
    repo_dir = os.path.abspath(repo_dir)
    docs, modules = [], []
    for dirpath, dirnames, filenames in os.walk(repo_dir):
        dirnames[:] = [d for d in dirnames if d not in _SKIP]
        parent = os.path.basename(dirpath)
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), repo_dir)
            low = fn.lower()
            if low.endswith(".md"):
                if any(m in low for m in _DOC_MARKERS) or parent in _DOC_DIRS:
                    docs.append(rel)
            elif low.endswith(".py") and dirpath == repo_dir:
                if fn != "conftest.py" and not low.startswith("test_"):
                    modules.append(rel)
    return {"docs": sorted(docs), "modules": sorted(modules)}


def harvest(repos):
    """Scan each repo; return {repo_basename: scan_repo(repo)}."""
    return {os.path.basename(os.path.abspath(r)): scan_repo(r) for r in repos}


def format_report(report):
    """Render the harvest report as a plain-text table."""
    lines = [f"{'repo':<34}{'docs':>5}{'modules':>9}", "-" * 48]
    for name in sorted(report):
        r = report[name]
        lines.append(f"{name:<34}{len(r['docs']):>5}{len(r['modules']):>9}")
    return "\n".join(lines)


def main():
    commons_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    repos = sibling_repos(commons_dir)
    report = harvest(repos)
    print(format_report(report))
    out = os.path.join(commons_dir, "harvest_results.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
