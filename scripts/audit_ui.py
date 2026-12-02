#!/usr/bin/env python3
"""Audit UI code for design-system drift, motion anti-patterns and render-cost risks.

Deterministic measurement only: it reports facts (locations, counts, values), not
aesthetic judgement. Standard library only; works on CSS/SCSS, JS/TS/JSX/Vue/Svelte,
HTML, Dart and lightly on Swift/Kotlin.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "bower_components", "vendor", "dist", "build",
    "out", ".next", ".nuxt", ".output", ".svelte-kit", ".turbo", ".cache", "coverage",
    "Pods", "DerivedData", ".dart_tool", "target", "bin", "obj", ".venv", "venv",
    "__pycache__", ".idea", ".gradle",
}

CSS_EXT = {".css", ".scss", ".sass", ".less"}
CODE_EXT = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro"}
OTHER_EXT = {".html", ".dart", ".swift", ".kt"}
SCAN_EXT = CSS_EXT | CODE_EXT | OTHER_EXT

LAYOUT_PROPS = (
    "width", "height", "top", "left", "right", "bottom", "inset", "margin",
    "padding", "font-size", "border-width", "gap", "flex-basis",
)
COSTLY_PROPS = ("box-shadow", "filter", "backdrop-filter", "clip-path")

SEVERITY_ORDER = {"high": 3, "medium": 2, "low": 1}

RE_TRANSITION = re.compile(r"\btransition(?:-property)?\s*:\s*([^;{}]+)", re.I)
RE_ANIMATION = re.compile(r"\banimation(?:-name)?\s*:\s*([^;{}]+)", re.I)
RE_CSS_DURATION = re.compile(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b")
RE_JS_DURATION = re.compile(r"\bduration\s*[:=]\s*\{?\s*(\d*\.?\d+)")
RE_DART_DURATION = re.compile(r"Duration\s*\(\s*milliseconds\s*:\s*(\d+)")
RE_HEX = re.compile(r"#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
RE_RGB = re.compile(r"\b(?:rgba?|hsla?)\s*\(", re.I)
RE_VAR_DEF = re.compile(r"(--[\w-]+)\s*:")
RE_VAR_USE = re.compile(r"var\s*\(\s*(--[\w-]+)")
RE_SET_PROPERTY = re.compile(r"setProperty\s*\(\s*['\"](--[\w-]+)")
RE_RADIUS = re.compile(r"border-radius\s*:\s*([^;}]+)", re.I)
RE_SPACING = re.compile(r"\b(?:padding|margin|gap|row-gap|column-gap)(?:-\w+)?\s*:\s*([^;}]+)", re.I)
RE_ZINDEX = re.compile(r"z-index\s*:\s*(-?\d+)", re.I)
RE_PX = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?)(px|rem)\b")
RE_INLINE_STYLE = re.compile(r"style\s*=\s*\{\{|:style\s*=|style\s*=\s*[\"']")
RE_BLUR = re.compile(r"backdrop-filter|filter\s*:\s*[^;}]*blur", re.I)
RE_INFINITE = re.compile(r"animation[^;{}]*\binfinite\b", re.I)
RE_WILL_CHANGE = re.compile(r"will-change\s*:\s*([^;}]+)", re.I)
RE_TW_ARBITRARY = re.compile(r"\b(?:duration|delay|w|h|min-w|max-w|p[trblxy]?|m[trblxy]?|gap|rounded(?:-\w+)?|text|bg|leading|tracking|z)-\[[^\]]+\]")
RE_TW_TRANSITION_ALL = re.compile(r"\btransition-all\b")
RE_IMPORTANT = re.compile(r"!\s*important", re.I)
RE_FOCUS = re.compile(r":focus(?!-visible)\b|\bfocus:")
RE_FOCUS_VISIBLE = re.compile(r":focus-visible\b|\bfocus-visible:")
RE_MOTION_QUERY = re.compile(r"prefers-reduced-motion", re.I)
RE_ANIMATED = re.compile(r"@keyframes|\btransition\s*:|\banimation\s*:", re.I)
RE_SWIFT_WITH_ANIMATION = re.compile(r"\bwithAnimation\s*\{")
RE_SWIFT_DURATION = re.compile(r"\.animation\s*\(\s*\.\w+")

COMMENT_PREFIXES = ("//", "/*", "*", "*/", "#", "<!--")


@dataclass
class Occurrence:
    file: str
    line: int
    snippet: str


@dataclass
class Finding:
    rule: str
    severity: str
    title: str
    fix: str
    occurrences: list = field(default_factory=list)
    total: int = 0

    def add(self, path: str, line: int, text: str, sample_limit: int = 6) -> None:
        self.total += 1
        key = (path, line)
        if any((o.file, o.line) == key for o in self.occurrences):
            return
        if len(self.occurrences) < sample_limit:
            self.occurrences.append(Occurrence(path, line, text.strip()[:160]))


@dataclass
class Project:
    root: Path
    files: dict = field(default_factory=dict)  # path -> list[str] lines
    findings: dict = field(default_factory=dict)

    def finding(self, key: str, severity: str, title: str, fix: str) -> Finding:
        if key not in self.findings:
            self.findings[key] = Finding(key, severity, title, fix)
        return self.findings[key]


def iter_source_files(root: Path, include: list[str] | None, exclude: list[str] | None):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".git"))
        for name in sorted(filenames):
            path = Path(dirpath) / name
            if path.suffix.lower() not in SCAN_EXT:
                continue
            rel = str(path.relative_to(root))
            if include and not any(Path(rel).match(p) for p in include):
                continue
            if exclude and any(Path(rel).match(p) for p in exclude):
                continue
            try:
                if path.stat().st_size > 2_000_000:
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            yield rel, path.suffix.lower(), text.splitlines()


def is_comment(line: str) -> bool:
    return line.lstrip().startswith(COMMENT_PREFIXES)


def is_token_file(rel: str, lines: list[str]) -> bool:
    lowered = rel.lower()
    stem = Path(rel).name.lower()
    if any(word in lowered for word in ("token", "theme", "variable", "design-system")):
        return True
    if stem in {"globals.css", "global.css", "variables.css", "tokens.css", "root.css"}:
        return True
    defs = sum(1 for line in lines if RE_VAR_DEF.search(line))
    return defs >= 8


def parse_px_values(value: str) -> list[float]:
    out = []
    for num, unit in RE_PX.findall(value):
        try:
            n = float(num)
        except ValueError:
            continue
        if unit == "rem":
            n *= 16
        if n > 0:
            out.append(round(n, 1))
    return out


def scan(project: Project) -> None:
    var_defs: set[str] = set()
    var_uses: list[tuple[str, int, str, str]] = []
    durations: list[tuple[int, str, int, str]] = []  # ms, file, line, snippet
    color_sites: list[tuple[str, int, str, str]] = []
    color_values: set[str] = set()
    radii: set[float] = set()
    spacing: set[float] = set()
    zindex: set[int] = set()
    has_motion = False
    has_focus = False
    has_focus_visible = False
    has_motion_query = False
    css_file_count = 0

    for rel, lines in project.files.items():
        ext = Path(rel).suffix.lower()
        token_file = ext in CSS_EXT and is_token_file(rel, lines)
        if ext in CSS_EXT:
            css_file_count += 1

        for lineno, raw in enumerate(lines, 1):
            line = raw.rstrip()
            if not line.strip() or is_comment(line):
                continue

            if RE_MOTION_QUERY.search(line):
                has_motion_query = True
            if RE_ANIMATED.search(line):
                has_motion = True
            if RE_FOCUS_VISIBLE.search(line):
                has_focus_visible = True
            if RE_FOCUS.search(line):
                has_focus = True

            for match in RE_TRANSITION.finditer(line):
                value = match.group(1)
                parts = [p.strip() for p in value.split(",") if p.strip()]
                for part in parts:
                    tokens = part.split()
                    if not tokens:
                        continue
                    prop = tokens[0].lower()
                    if prop == "all":
                        project.finding(
                            "transition-all", "medium",
                            "使用了 transition: all（动画所有属性，含布局）",
                            "显式列出需要过渡的属性，例如 transition: transform 200ms, opacity 200ms",
                        ).add(rel, lineno, line)
                    elif prop.startswith(LAYOUT_PROPS):
                        project.finding(
                            "transition-layout", "high",
                            "对布局属性做过渡（触发布局/重排，容易掉帧）",
                            "改用 transform / opacity；尺寸变化用 FLIP 或固定容器后只动 transform",
                        ).add(rel, lineno, line)
                    elif prop.startswith(COSTLY_PROPS):
                        project.finding(
                            "transition-costly", "medium",
                            "过渡高成本绘制属性（阴影/滤镜/裁剪）",
                            "降低面积或层数；必要时改为预渲染/纯色降级，或只做 opacity",
                        ).add(rel, lineno, line)

            if RE_TW_TRANSITION_ALL.search(line):
                project.finding(
                    "transition-all", "medium",
                    "使用了 transition: all（动画所有属性，含布局）",
                    "显式列出需要过渡的属性，例如 transition: transform 200ms, opacity 200ms",
                ).add(rel, lineno, line)

            for match in RE_ANIMATION.finditer(line):
                value = match.group(1)
                if re.search(r"\binfinite\b", value):
                    project.finding(
                        "infinite-animation", "medium",
                        "无限循环动画（持续占用合成/绘制，需确认必要性）",
                        "仅加载指示器保留无限动画；关闭设备减弱动效，离屏时暂停",
                    ).add(rel, lineno, line)

            # durations
            duration_sites: list[int] = []
            for match in re.finditer(r"\btransition(?:-duration)?\s*:\s*([^;{}]+)", line, re.I):
                for num, unit in RE_CSS_DURATION.findall(match.group(1)):
                    duration_sites.append(round(float(num) * (1000 if unit == "s" else 1)))
            for match in re.finditer(r"\banimation(?:-duration)?\s*:\s*([^;{}]+)", line, re.I):
                for num, unit in RE_CSS_DURATION.findall(match.group(1)):
                    duration_sites.append(round(float(num) * (1000 if unit == "s" else 1)))
            for match in RE_JS_DURATION.finditer(line):
                try:
                    seconds = float(match.group(1))
                except ValueError:
                    continue
                if 0 < seconds <= 5:
                    duration_sites.append(round(seconds * 1000))
            for match in RE_DART_DURATION.finditer(line):
                duration_sites.append(int(match.group(1)))
            for ms in duration_sites:
                durations.append((ms, rel, lineno, line))

            # colors outside token files
            if not token_file:
                for match in RE_HEX.finditer(line):
                    value = match.group(0).lower()
                    if value in {"#fff", "#ffffff", "#000", "#000000"}:
                        continue
                    color_values.add(value)
                    color_sites.append((value, rel, lineno, line))
                if RE_RGB.search(line):
                    color_values.add(RE_RGB.search(line).group(0).lower())
                    color_sites.append(("rgb()", rel, lineno, line))

            for match in RE_VAR_DEF.finditer(line):
                var_defs.add(match.group(1))
            for match in RE_VAR_USE.finditer(line):
                var_uses.append((match.group(1), rel, lineno, line))
            for match in RE_SET_PROPERTY.finditer(line):
                var_defs.add(match.group(1))

            if ext in CSS_EXT:
                for match in RE_RADIUS.finditer(line):
                    radii.update(parse_px_values(match.group(1)))
                for match in RE_SPACING.finditer(line):
                    spacing.update(parse_px_values(match.group(1)))
                for match in RE_ZINDEX.finditer(line):
                    value = int(match.group(1))
                    zindex.add(value)
                    if abs(value) > 100:
                        project.finding(
                            "zindex-magic", "medium",
                            "出现很大的 z-index 魔法数字（层级体系缺失）",
                            "定义分层 token：base/dropdown/sticky/overlay/modal/toast",
                        ).add(rel, lineno, line)

            if RE_INLINE_STYLE.search(line):
                project.finding(
                    "inline-style", "medium",
                    "内联样式绕过设计系统（间距/颜色/圆角不可统一）",
                    "改为组件类名或 token；动态几何值（transform/尺寸）可保留内联",
                ).add(rel, lineno, line)

            if RE_BLUR.search(line):
                project.finding(
                    "expensive-blur", "medium",
                    "使用 backdrop-filter / blur（高成本合成，移动端易掉帧）",
                    "限制层数与面积；弱设备降级为半透明纯色；滚动容器内避免",
                ).add(rel, lineno, line)

            if RE_WILL_CHANGE.search(line):
                project.finding(
                    "will-change", "low",
                    "will-change 常驻会占用显存，需按需增删",
                    "仅在动画开始前设置、结束后移除；不要写在全局样式里",
                ).add(rel, lineno, line)

            if RE_TW_ARBITRARY.search(line):
                project.finding(
                    "tw-arbitrary", "medium",
                    "Tailwind 任意值绕过尺度（间距/圆角/时长/z-index 失控）",
                    "把常用值提升为 token/主题配置，任意值只用于一次性几何",
                ).add(rel, lineno, line)

            if RE_IMPORTANT.search(line):
                project.finding(
                    "important", "low",
                    "使用 !important 覆盖样式（优先级失控）",
                    "收敛到组件层或 token；用 :where() 降低对手写选择器的依赖",
                ).add(rel, lineno, line)

            if ext == ".swift" and RE_SWIFT_WITH_ANIMATION.search(line):
                project.finding(
                    "swift-default-animation", "low",
                    "withAnimation 未显式指定曲线/时长，使用默认值",
                    "按层级统一参数：.spring(response:dampingFraction:) 或 .easeOut(duration:)",
                ).add(rel, lineno, line)

    # ---- project-level ----
    if durations:
        values = sorted({ms for ms, _, _, _ in durations})
        slow = [d for d in durations if d[0] > 600]
        fast = [d for d in durations if d[0] < 50]
        finding = project.finding(
            "duration-sprawl", "medium" if len(values) > 10 else "low",
            f"散落时长 {len(values)} 种 / {len(durations)} 处，最长 {max(values)}ms",
            "统一到时长 token（点击/淡入/状态/重排/弹层/导航/共享元素），组件只引用 token",
        )
        for ms, rel, lineno, line in durations:
            finding.add(rel, lineno, line)
        if slow:
            f2 = project.finding(
                "duration-slow", "medium",
                f"{len(slow)} 处时长 >600ms（常规交互会显得拖沓）",
                "常规交互控制在 80–450ms；仅共享元素展开可到 600ms，需实测",
            )
            for ms, rel, lineno, line in slow:
                f2.add(rel, lineno, f"{ms}ms | {line}")
        if fast:
            f3 = project.finding(
                "duration-fast", "low",
                f"{len(fast)} 处时长 <50ms（几乎不可感知）",
                "确认是否为延迟(stagger)而非时长；点击反馈建议 80–150ms",
            )
            for ms, rel, lineno, line in fast:
                f3.add(rel, lineno, f"{ms}ms | {line}")

    if len(color_values) > 8:
        finding = project.finding(
            "color-sprawl", "medium" if len(color_values) <= 20 else "high",
            f"组件内出现 {len(color_values)} 种硬编码颜色（语义色未收敛）",
            "颜色进 token：primitive → semantic，组件只引用 var(--color-*) 或主题类",
        )
        for value, rel, lineno, line in color_sites:
            finding.add(rel, lineno, line)

    if len(radii) > 5:
        project.finding(
            "radius-sprawl", "medium",
            f"圆角出现 {len(radii)} 种取值: {sorted(radii)[:12]}",
            "收敛为 3–5 档；同类元素只用一档；full 用 9999px 或 50%",
        ).add("<css>", 0, ", ".join(str(r) for r in sorted(radii)))

    if len(spacing) > 16:
        project.finding(
            "spacing-sprawl", "low",
            f"padding/margin/gap 出现 {len(spacing)} 种像素值",
            "对齐 4 基数尺度（4/8/12/16/24/32/48/64），例外需在 DESIGN.md 说明",
        ).add("<css>", 0, ", ".join(str(s) for s in sorted(spacing)[:24]))

    if len(zindex) > 6:
        project.finding(
            "zindex-sprawl", "medium",
            f"z-index 出现 {len(zindex)} 种取值: {sorted(zindex)[:12]}",
            "定义分层 token，禁止组件内新增数字",
        ).add("<css>", 0, ", ".join(str(z) for z in sorted(zindex)))

    undefined = sorted({name for name, *_ in var_uses if name not in var_defs})
    if undefined:
        finding = project.finding(
            "undefined-var", "high",
            f"引用了 {len(undefined)} 个未定义的 CSS 变量",
            "补定义或改为已有 token；若由运行时注入，请用带 fallback 的 var()",
        )
        for name, rel, lineno, line in var_uses:
            if name in undefined:
                finding.add(rel, lineno, line)

    if has_motion and not has_motion_query:
        project.finding(
            "missing-reduced-motion", "high",
            "存在过渡/动画但文件中未处理 prefers-reduced-motion",
            "全局添加 @media (prefers-reduced-motion: reduce) 降级；JS 侧读 matchMedia",
        ).add("<project>", 0, "")

    if css_file_count and not has_focus and not has_focus_visible:
        project.finding(
            "missing-focus", "medium",
            "未检测到 :focus / :focus-visible 样式（键盘焦点可能不可见）",
            "为交互元素定义 :focus-visible 焦点环，2px 以上且对比 ≥3:1",
        ).add("<project>", 0, "")
    elif css_file_count and has_focus and not has_focus_visible:
        project.finding(
            "focus-visible", "low",
            "只有 :focus，没有 :focus-visible（鼠标点击也会出现焦点环）",
            "交互样式迁到 :focus-visible，保留键盘可达性",
        ).add("<project>", 0, "")


def sorted_findings(project: Project) -> list[Finding]:
    return sorted(
        project.findings.values(),
        key=lambda f: (-SEVERITY_ORDER.get(f.severity, 0), -f.total, f.rule),
    )


def to_json(project: Project) -> str:
    payload = {
        "root": str(project.root),
        "files_scanned": len(project.files),
        "findings": [
            {
                "rule": f.rule,
                "severity": f.severity,
                "title": f.title,
                "fix": f.fix,
                "count": f.total,
                "occurrences": [
                    {"file": o.file, "line": o.line, "snippet": o.snippet} for o in f.occurrences
                ],
            }
            for f in sorted_findings(project)
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def to_markdown(project: Project) -> str:
    findings = sorted_findings(project)
    counts = {sev: sum(1 for f in findings if f.severity == sev) for sev in SEVERITY_ORDER}
    out = [
        "# UI audit",
        f"扫描 {len(project.files)} 个文件 | high {counts['high']} / medium {counts['medium']} / low {counts['low']}",
        "",
        "| sev | rule | count | 说明 |",
        "|---|---|---|---|",
    ]
    if not findings:
        out.append("| - | - | - | 未发现机械性问题 |")
    for f in findings:
        out.append(f"| {f.severity} | {f.rule} | {f.total} | {f.title} |")
    out.append("")
    for f in findings:
        if not f.occurrences:
            continue
        out.append(f"## [{f.severity}] {f.rule} — {f.title}")
        out.append(f"修复：{f.fix}")
        out.append("")
        for o in f.occurrences:
            location = f"{o.file}:{o.line}" if o.line else o.file
            snippet = f" — `{o.snippet}`" if o.snippet else ""
            out.append(f"- {location}{snippet}")
        out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit UI code for design-system drift and motion anti-patterns.",
        epilog="Example: python scripts/audit_ui.py . --fail-on high",
    )
    parser.add_argument("paths", nargs="*", default=["."], help="files or directories (default: .)")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    parser.add_argument("--include", action="append", metavar="GLOB", help="only include matching files")
    parser.add_argument("--exclude", action="append", metavar="GLOB", help="skip matching files")
    parser.add_argument("--fail-on", choices=["none", "high", "medium", "low"], default="none",
                        help="exit 1 when a finding at this severity or above exists")
    args = parser.parse_args(argv)

    findings: dict = {}
    files: dict = {}
    roots = [Path(p) for p in args.paths]
    for target in roots:
        if not target.exists():
            print(f"skip missing path: {target}", file=sys.stderr)
            continue
        if target.is_file():
            if target.suffix.lower() not in SCAN_EXT:
                continue
            try:
                text = target.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                print(f"skip unreadable file: {target} ({exc})", file=sys.stderr)
                continue
            files[str(target)] = text.splitlines()
            continue
        for rel, ext, lines in iter_source_files(target, args.include, args.exclude):
            files[str(target / rel)] = lines

    project = Project(root=roots[0] if roots else Path("."), files=files, findings=findings)
    scan(project)

    print(to_json(project) if args.json else to_markdown(project))

    if args.fail_on != "none":
        threshold = SEVERITY_ORDER[args.fail_on]
        if any(SEVERITY_ORDER.get(f.severity, 0) >= threshold for f in project.findings.values()):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
