import os

import harvest


def _make_repo(base, name, files):
    """Create a repo dir `name` under `base` containing the given relative files."""
    root = os.path.join(base, name)
    for rel, body in files.items():
        full = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(body)
    return root


def test_sibling_repos_excludes_self_and_includes_self_assembly(tmp_path):
    sci = tmp_path / "science-projects"
    portfolio = sci / "physical-learning-substrates"
    for n in ("00-commons", "01-foo", "02-bar"):
        (portfolio / n).mkdir(parents=True)
    (sci / "self-assembly").mkdir(parents=True)

    repos = harvest.sibling_repos(str(portfolio / "00-commons"))
    names = [os.path.basename(r) for r in repos]
    assert names == ["01-foo", "02-bar", "self-assembly"]


def test_scan_repo_categorizes_docs_and_modules(tmp_path):
    files = {
        "solver.py": "x = 1\n",
        "conftest.py": "\n",
        "tests/test_solver.py": "\n",
        "docs/superpowers/specs/2026-01-01-foo-design.md": "# design\n",
        "DEVLOG.md": "# devlog\n",
        "README.md": "# readme\n",
    }
    repo = _make_repo(str(tmp_path), "01-foo", files)
    result = harvest.scan_repo(repo)
    assert result["modules"] == ["solver.py"]
    assert os.path.join("docs", "superpowers", "specs", "2026-01-01-foo-design.md") in result["docs"]
    assert "DEVLOG.md" in result["docs"]
    assert "README.md" not in result["docs"]


def test_scan_repo_detects_findings_dir_without_marker_filename(tmp_path):
    # Regression: a doc under a findings/ dir whose NAME lacks a marker word
    # (e.g. 04's docs/findings/2026-06-18-initial-verdict.md) must still be found.
    repo = _make_repo(str(tmp_path), "04-foo", {
        "docs/findings/2026-06-18-initial-verdict.md": "# verdict\n",
    })
    result = harvest.scan_repo(repo)
    assert os.path.join("docs", "findings", "2026-06-18-initial-verdict.md") in result["docs"]


def test_scan_repo_ignores_skip_dirs(tmp_path):
    files = {
        "stage2_solver.py": "\n",
        ".git/objects/findings.md": "# not real\n",
        "__pycache__/cache.py": "\n",
    }
    repo = _make_repo(str(tmp_path), "self-assembly", files)
    result = harvest.scan_repo(repo)
    assert result["modules"] == ["stage2_solver.py"]
    assert result["docs"] == []


def test_harvest_aggregates(tmp_path):
    a = _make_repo(str(tmp_path), "01-foo", {"solver.py": "\n"})
    b = _make_repo(str(tmp_path), "02-bar", {"DEVLOG.md": "\n"})
    report = harvest.harvest([a, b])
    assert set(report) == {"01-foo", "02-bar"}
    assert report["01-foo"]["modules"] == ["solver.py"]
    assert report["02-bar"]["docs"] == ["DEVLOG.md"]


def test_format_report_lists_repos_and_counts():
    report = {"01-foo": {"docs": [], "modules": ["solver.py"]}}
    text = harvest.format_report(report)
    assert "01-foo" in text
    assert text.splitlines()[-1].split() == ["01-foo", "0", "1"]
