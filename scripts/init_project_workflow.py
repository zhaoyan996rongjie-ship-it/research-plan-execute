#!/usr/bin/env python3
"""Initialize research-plan-execute workflow documents in a project."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

FILES = {
    "project-brief-template.md": "01-project-brief.md",
    "research-report-template.md": "02-research-report.md",
    "execution-plan-template.md": "03-execution-plan.md",
    "progress-template.md": "04-progress.md",
    "decisions-template.md": "05-decisions.md",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create standard research, planning, execution, and progress documents."
    )
    parser.add_argument("--project-name", required=True, help="Project display name")
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Project root where docs/project-workflow will be created",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing workflow documents",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    assets_dir = skill_dir / "assets"
    output_root = Path(args.output_dir).resolve()
    target_dir = output_root / "docs" / "project-workflow"
    target_dir.mkdir(parents=True, exist_ok=True)

    created: list[Path] = []
    skipped: list[Path] = []

    for template_name, output_name in FILES.items():
        source = assets_dir / template_name
        target = target_dir / output_name
        if not source.exists():
            raise FileNotFoundError(f"Missing template: {source}")
        if target.exists() and not args.force:
            skipped.append(target)
            continue
        shutil.copyfile(source, target)
        text = target.read_text(encoding="utf-8")
        if output_name == "01-project-brief.md":
            text = text.replace("- 项目名称：", f"- 项目名称：{args.project_name}", 1)
        target.write_text(text, encoding="utf-8")
        created.append(target)

    print(f"Workflow directory: {target_dir}")
    for path in created:
        print(f"CREATED {path}")
    for path in skipped:
        print(f"SKIPPED {path} (already exists; use --force to overwrite)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
