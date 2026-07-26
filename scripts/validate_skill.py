#!/usr/bin/env python3
"""Validate the qiaomu-bento-ppt package structure and local links."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "NOTICE.md",
    "THIRD_PARTY_LICENSES/bento-MIT.txt",
    "agents/interface.yaml",
    "manifest.json",
    "references/workflow.md",
    "references/upstream-contract.md",
    "references/upstream/bento-official-skill.md",
    "references/upstream/bento-agents.md",
    "references/upstream/bento-format.md",
    "assets/bento/Bento_Slides.bento.html",
    "scripts/bento_deck.py",
    "scripts/export_skill_ir.py",
    "scripts/trigger_eval.py",
    "evals/trigger_cases.json",
    "evals/fixtures/minimal-deck.json",
    "evals/output/run_fixture.py",
    "examples/build_intro_deck.py",
    "examples/qiaomu-bento-ppt-intro-deck-plan.md",
    "examples/qiaomu-bento-ppt-intro.json",
    "examples/qiaomu-bento-ppt-intro.bento.html",
    "docs/assets/qiaomu-bento-ppt-hero.png",
    "reports/intro-deck-json-validation.json",
    "reports/intro-deck-validation.json",
    "reports/publication.md",
]

BUNDLED_HASHES = {
    "assets/bento/Bento_Slides.bento.html": "53b5e26344c0d8dd2b7be89ede51082b008e1719f3600925d53602a2fc047600",
    "references/upstream/bento-agents.md": "44329896c4e1b0e5219e8f76e5bbbbd63cb11f0f85f39fde7dfaff6f6b0b5a5c",
    "references/upstream/bento-format.md": "75800db2b1b801bd28b9c362a512c7d5a0c64d29fbd9e6f72600668e89b9ffa4",
    "references/upstream/bento-official-skill.md": "b952ca3b95b44a83cec36c8b72b309a613ab4fe6e836701c638d98ace67960ba",
}


def load_yaml(path: Path) -> dict[str, Any]:
    if yaml is None:
        return {}
    payload = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return payload if isinstance(payload, dict) else {}


def frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    lines = text.splitlines()
    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        return {}
    if yaml is not None:
        payload = yaml.safe_load("\n".join(lines[1:end])) or {}
        return payload if isinstance(payload, dict) else {}
    return {}


def validate(root: Path) -> dict[str, Any]:
    root = root.resolve()
    failures: list[str] = []
    warnings: list[str] = []
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            failures.append(f"missing required file: {rel}")
    for rel, expected in BUNDLED_HASHES.items():
        path = root / rel
        if path.is_file():
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual != expected:
                failures.append(f"bundled asset checksum mismatch: {rel}")

    if (root / "SKILL.md").is_file():
        meta = frontmatter(root / "SKILL.md")
        if meta.get("name") != "qiaomu-bento-ppt":
            failures.append("SKILL.md frontmatter name must be qiaomu-bento-ppt")
        description = str(meta.get("description", "")).lower()
        for token in ("qiaomu", "bento", "presentation", "workflow", "skill"):
            if token not in description:
                failures.append(f"SKILL.md description missing routing token: {token}")
        skill_text = (root / "SKILL.md").read_text(encoding="utf-8")
        for rel in re.findall(r"\]\(([^)]+\.md)\)", skill_text):
            if not rel.startswith(("http://", "https://")) and not (root / rel).is_file():
                failures.append(f"SKILL.md links to missing file: {rel}")
        skill_text_lower = skill_text.lower()
        for label in (
            "rollback boundary",
            "missing evidence",
            "docid",
            "output contract",
            "standalone",
        ):
            if label not in skill_text_lower:
                failures.append(f"SKILL.md missing governed label: {label}")

    if (root / "agents/interface.yaml").is_file() and yaml is not None:
        interface = load_yaml(root / "agents/interface.yaml")
        fields = interface.get("interface", {})
        for key in ("display_name", "short_description", "default_prompt"):
            if not fields.get(key):
                failures.append(f"agents/interface.yaml missing interface.{key}")
        targets = interface.get("compatibility", {}).get("adapter_targets", [])
        for target in ("openai", "claude", "generic", "agent-skills-compatible"):
            if target not in targets:
                failures.append(f"agents/interface.yaml missing adapter target: {target}")

    if (root / "manifest.json").is_file():
        try:
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"manifest.json invalid: {exc}")
            manifest = {}
        for key in ("name", "version", "owner", "updated_at", "status", "maturity_tier", "release_gates"):
            if not manifest.get(key):
                failures.append(f"manifest.json missing {key}")
        if manifest.get("version") and not re.match(r"^\d+\.\d+\.\d+$", manifest["version"]):
            failures.append("manifest.json version must be semver-like")

    readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").is_file() else ""
    for token in ("npx skills add", "你可以直接这样说", "Troubleshooting", "missing evidence"):
        if token not in readme:
            warnings.append(f"README may be missing: {token}")

    return {"ok": not failures, "root": str(root), "failures": failures, "warnings": warnings}


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate qiaomu-bento-ppt skill package.")
    parser.add_argument("skill_dir", nargs="?", default=".")
    args = parser.parse_args()
    result = validate(Path(args.skill_dir))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["ok"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
