#!/usr/bin/env python3
"""Scaffold the design-engineering docs for a project.

Writes DESIGN.md, docs/motion-guidelines.md, docs/design-resources.md,
docs/design-decisions.md and (only if missing) AGENTS.md. Never overwrites
without --force.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_DIR / "assets" / "templates"
RESOURCE_DATA = SKILL_DIR / "data" / "design_resources.json"

CATEGORY_LABELS = {
    "index": "综合设计索引",
    "products": "真实产品界面与用户流程",
    "visual": "视觉审美与创意",
    "prompts": "Agent 提示词与设计规范",
    "base-ui": "基础组件与设计系统",
    "motion-components": "动效与交互组件",
    "engines": "动画引擎与技术文档",
    "blocks": "页面区块与商业设计",
    "platform": "官方平台设计规范",
    "assets": "图标、配色、字体与视觉资产",
    "ux": "用户体验与产品设计",
    "skills": "Skills 与专项工具",
}


def render_template(name: str, values: dict[str, str]) -> str:
    path = TEMPLATES / name
    if not path.exists():
        raise SystemExit(f"missing template: {path}")
    text = path.read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def render_resources(today: str) -> str:
    data = json.loads(RESOURCE_DATA.read_text(encoding="utf-8"))
    labels = data.get("task_labels", {})
    lines = [
        "# 设计参考资源库",
        "",
        f"> 生成于 {today} · 来源：interface-craft-skill skill · 数据更新：{data.get('updated', '?')}",
        "> 按任务查表，不做全站扫描；优先官方文档与真实上线产品。",
        "",
    ]
    by_category: dict[str, list[dict]] = {}
    for resource in data["resources"]:
        by_category.setdefault(resource.get("category", "other"), []).append(resource)
    for category in sorted(by_category, key=lambda c: list(CATEGORY_LABELS).index(c) if c in CATEGORY_LABELS else 99):
        lines.append(f"## {CATEGORY_LABELS.get(category, category)}")
        lines.append("")
        lines.append("| 资源 | 用途 | 链接 |")
        lines.append("|---|---|---|")
        for resource in by_category[category]:
            lines.append(f"| {resource['name']} | {resource.get('use', '')} | {resource['url']} |")
        lines.append("")

    lines.append("## 按任务选用")
    lines.append("")
    lines.append("| 任务 | 优先资源 |")
    lines.append("|---|---|")
    for key, label in labels.items():
        matches = [r["name"] for r in data["resources"] if key in r.get("tasks", [])]
        if matches:
            lines.append(f"| {label} | {', '.join(matches[:6])} |")
    lines.append("")
    lines.append("## 使用规则")
    lines.append("")
    lines.append("- 每次只选 2–4 个资源，找 3–5 个真实案例，提取原理与参数，不照搬资产。")
    lines.append("- 无法访问或为付费内容时如实说明，不编造组件 API。")
    lines.append("- 引入外部代码/字体/图标前检查许可证与技术栈兼容性。")
    lines.append("- 采用/否决记录写进 `docs/design-decisions.md`。")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold DESIGN.md and docs/ design-engineering files.")
    parser.add_argument("--project", default=".", help="project root (default: .)")
    parser.add_argument("--stack", default="未填写", help="e.g. react, vue, swiftui, compose, flutter")
    parser.add_argument("--platform", default="web", help="web / ios / android / macos / desktop / flutter")
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    parser.add_argument("--dry-run", action="store_true", help="print target paths without writing")
    args = parser.parse_args(argv)

    root = Path(args.project).resolve()
    if not root.is_dir():
        raise SystemExit(f"not a directory: {root}")

    today = date.today().isoformat()
    values = {
        "PROJECT": root.name,
        "DATE": today,
        "STACK": args.stack,
        "PLATFORM": args.platform,
    }

    targets: list[tuple[Path, str]] = [
        (root / "DESIGN.md", render_template("DESIGN.md", values)),
        (root / "docs" / "motion-guidelines.md", render_template("motion-guidelines.md", values)),
        (root / "docs" / "design-resources.md", render_resources(today)),
        (root / "docs" / "design-decisions.md", render_template("design-decisions.md", values)),
    ]
    agents_path = root / "AGENTS.md"
    if not agents_path.exists():
        targets.append((agents_path, render_template("agents.md", values)))

    written, skipped = [], []
    for path, content in targets:
        if path.exists() and not args.force:
            skipped.append(path)
            continue
        if args.dry_run:
            print(f"would write {path.relative_to(root)}")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(path)

    if args.dry_run:
        return 0
    for path in written:
        print(f"wrote {path.relative_to(root)}")
    for path in skipped:
        print(f"skip (exists) {path.relative_to(root)}", file=sys.stderr)
    if not agents_path.exists() and skipped and agents_path not in written:
        print("note: AGENTS.md already exists; append assets/templates/agents.md manually", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
