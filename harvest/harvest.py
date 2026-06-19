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
_DOC_DIRS = ("specs", "plans")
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
