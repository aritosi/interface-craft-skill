#!/usr/bin/env python3
"""Query the design reference library by task, platform or keyword.

Keeps the 100+ resource list out of the agent context: request only the slice
needed for the current problem.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "design_resources.json"

TASK_SYNONYMS = {
    "转场": "page-transition",
    "过渡": "page-transition",
    "动效": "micro-interaction",
    "动画": "micro-interaction",
    "微交互": "micro-interaction",
    "滚动": "scroll-motion",
    "3d": "3d-landing",
    "落地页": "landing",
    "官网": "landing",
    "营销": "marketing",
    "设计系统": "design-system",
    "token": "design-system",
    "配色": "theme",
    "颜色": "theme",
    "主题": "theme",
    "图标": "icons",
    "字体": "typography",
    "排版": "typography",
    "背景": "illustration",
    "组件": "components",
    "组件库": "components",
    "提示词": "prompts",
    "规范": "prompts",
    "审计": "audit",
    "走查": "audit",
    "检查": "audit",
    "体验": "ux",
    "原则": "ux",
    "转化": "conversion",
    "增长": "conversion",
    "appstore": "appstore",
    "宣传图": "appstore",
    "演示": "slides",
    "ppt": "slides",
    "图表": "diagram",
    "架构图": "diagram",
    "复刻": "cloning",
    "复现": "cloning",
    "ai 味": "anti-ai-slop",
    "ai味": "anti-ai-slop",
    "模板化": "anti-ai-slop",
    "深色": "dark-mode",
    "暗色": "dark-mode",
    "web": "web-app",
    "网页": "web-app",
    "saas": "saas",
    "ios": "ios-app",
    "iphone": "ios-app",
    "android": "android-app",
    "安卓": "android-app",
    "mac": "mac-app",
    "桌面": "mac-app",
    "原生": "native",
}

PLATFORM_ALIASES = {
    "web": "web", "网页": "web", "browser": "web",
    "ios": "ios", "iphone": "ios", "ipad": "ios",
    "android": "android", "安卓": "android",
    "mac": "macos", "macos": "macos", "desktop": "macos", "桌面": "macos",
    "windows": "windows", "win": "windows",
    "flutter": "flutter", "react-native": "react-native",
}


def load_data() -> dict:
    if not DATA.exists():
        raise SystemExit(f"missing resource data: {DATA}")
    return json.loads(DATA.read_text(encoding="utf-8"))


def resolve_task(value: str, task_labels: dict) -> str | None:
    raw = value.strip()
    lowered = raw.lower()
    if lowered in task_labels:
        return lowered
    for key, label in task_labels.items():
        if raw == label or lowered == label.lower():
            return key
    if lowered in TASK_SYNONYMS:
        return TASK_SYNONYMS[lowered]
    for key in task_labels:
        if lowered in key:
            return key
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Query design references by task/platform/keyword.",
        epilog='Example: python scripts/design_resources.py --task 页面转场 --platform web --limit 5',
    )
    parser.add_argument("--task", action="append", default=[], help="task key or Chinese label (repeatable)")
    parser.add_argument("--platform", action="append", default=[], help="ios/android/web/macos/windows/flutter (repeatable)")
    parser.add_argument("--category", action="append", default=[], help="index/products/visual/prompts/base-ui/motion-components/engines/blocks/platform/assets/ux/skills")
    parser.add_argument("--search", help="substring match on name/use/url")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--agent-only", action="store_true", help="only resources with a machine-readable entry point")
    parser.add_argument("--list-tasks", action="store_true")
    parser.add_argument("--list-categories", action="store_true")
    args = parser.parse_args(argv)

    data = load_data()
    resources = data.get("resources", [])
    task_labels = data.get("task_labels", {})

    if args.list_tasks:
        for key, label in task_labels.items():
            print(f"{key}\t{label}")
        return 0

    if args.list_categories:
        for category in sorted({r.get("category", "") for r in resources}):
            print(category)
        return 0

    requested_tasks = []
    for value in args.task:
        key = resolve_task(value, task_labels)
        if key is None:
            print(f"unknown task: {value!r} (use --list-tasks)", file=sys.stderr)
            return 2
        requested_tasks.append(key)

    requested_platforms = []
    for value in args.platform:
        platform = PLATFORM_ALIASES.get(value.strip().lower())
        if platform is None:
            print(f"unknown platform: {value!r}", file=sys.stderr)
            return 2
        requested_platforms.append(platform)

    scored = []
    for resource in resources:
        if args.agent_only and not resource.get("agent"):
            continue
        if args.category and resource.get("category") not in args.category:
            continue
        blob = " ".join(
            [resource.get("name", ""), resource.get("use", ""), resource.get("url", "")]
        ).lower()
        if args.search and args.search.lower() not in blob:
            continue
        tasks = resource.get("tasks", [])
        if requested_tasks:
            overlap = [t for t in requested_tasks if t in tasks]
            if not overlap:
                continue
            score = len(overlap) * 2
        else:
            score = 0
        platforms = resource.get("platforms", [])
        if requested_platforms:
            platform_overlap = [p for p in requested_platforms if p in platforms]
            if platforms and not platform_overlap:
                continue
            score += len(platform_overlap) * 3
            if not platforms:
                score += 1
        scored.append((score, resource))

    scored.sort(key=lambda item: (-item[0], item[1].get("name", "")))
    selected = [resource for _, resource in scored[: args.limit]]

    if args.json:
        print(json.dumps(
            {"tasks": requested_tasks, "platforms": requested_platforms, "count": len(selected), "resources": selected},
            ensure_ascii=False, indent=2,
        ))
        return 0

    if not selected:
        hint = "try --list-tasks or broaden --task"
        if args.agent_only:
            hint = "remove --agent-only (few galleries expose llms.txt) or broaden --task"
        print(f"no matching resources; {hint}")
        return 0

    print(f"tasks: {', '.join(requested_tasks) or '-'} | platforms: {', '.join(requested_platforms) or '-'}")
    print(f"data updated: {data.get('updated', '?')}")
    print()
    print("| 资源 | 用途 | 链接 | 类别 |")
    print("|---|---|---|---|")
    for resource in selected:
        name = resource.get("name", "")
        use = resource.get("use", "")
        url = resource.get("url", "")
        category = resource.get("category", "")
        suffix = f" ([llms.txt]({resource['agent']}))" if resource.get("agent") else ""
        print(f"| {name}{suffix} | {use} | {url} | {category} |")
    print()
    print("读取顺序：官方规范/llms.txt/DESIGN.md/源码 > 真实上线产品 > 画廊概念稿。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
