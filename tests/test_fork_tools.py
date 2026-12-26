"""Contract tests for this fork's maintenance tooling and governance files."""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_check_links():
    path = ROOT / "tools" / "check_links.py"
    spec = importlib.util.spec_from_file_location("check_links", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_check_links_accepts_valid_external_and_anchor_links(tmp_path: Path):
    mod = _load_check_links()
    (tmp_path / "target.md").write_text("# Target\n", encoding="utf-8")
    doc = tmp_path / "README.md"
    doc.write_text(
        "[ok](target.md) [ext](https://example.com) [mail](mailto:a@b.c) [sec](#intro)\n",
        encoding="utf-8",
    )
    assert mod.check_document(doc, tmp_path) == []


def test_check_links_flags_missing_and_escaping_relative_links(tmp_path: Path):
    mod = _load_check_links()
    doc = tmp_path / "README.md"
    doc.write_text(
        "[missing](does-not-exist.md) [escape](../outside.md)\n",
        encoding="utf-8",
    )
    problems = mod.check_document(doc, tmp_path)
    assert len(problems) == 2
    assert any("找不到" in p for p in problems)
    assert any("逃出 repo 根目錄" in p for p in problems)


def test_upstream_baseline_has_required_watermarks_and_existing_decision_log():
    baseline_path = ROOT / "tools" / "upstream_baseline.json"
    data = json.loads(baseline_path.read_text(encoding="utf-8"))
    for key in (
        "repo",
        "branch",
        "reviewed_through",
        "reviewed_date",
        "reviewed_pr_through",
        "reviewed_issue_through",
        "decision_log",
    ):
        assert key in data, f"missing baseline key: {key}"
    assert re.fullmatch(r"[0-9a-fA-F]{40}", str(data["reviewed_through"]))
    assert isinstance(data["reviewed_pr_through"], int) and data["reviewed_pr_through"] >= 0
    assert isinstance(data["reviewed_issue_through"], int) and data["reviewed_issue_through"] >= 0
    assert (ROOT / data["decision_log"]).is_file()


def test_dependency_freshness_config_lists_existing_manifests():
    cfg_path = ROOT / "tools" / "dependency-freshness.json"
    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    listed = 0
    for key in ("pypi", "npm", "cargo", "go"):
        entries = data.get(key, [])
        assert isinstance(entries, list)
        for rel in entries:
            listed += 1
            assert (ROOT / rel).is_file(), f"missing manifest: {rel}"
    assert listed > 0


def test_governance_files_present_and_no_upstream_pr_rule_scoped():
    required = [
        "AGENTS.md",
        "FORK.md",
        "NOTICE.md",
        "ROADMAP.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "REVIEW.md",
        "README.en.md",
        "docs/DECISIONS.md",
        "docs/DEVELOPMENT.md",
        "docs/UPSTREAM.md",
        "docs/DIVERGENCE.md",
        ".cursor/rules/no-upstream-pr.mdc",
    ]
    for rel in required:
        assert (ROOT / rel).is_file(), f"missing governance file: {rel}"
    rule_text = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
    assert "SanHsien/voice-advisor" in rule_text
    assert not (ROOT / "CLAUDE.md").exists()
    assert not (ROOT / "GEMINI.md").exists()
