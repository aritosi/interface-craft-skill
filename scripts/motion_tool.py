#!/usr/bin/env python3
"""Motion tokens, spring physics and duration validation.

Commands:
  tokens   emit a consistent duration/easing/stagger token set (CSS or JSON)
  spring   derive spring metrics and code snippets (CSS/JS/SwiftUI/Compose/Flutter)
  check    validate durations in a token file against reference ranges

Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

# (name, label, default ms, min ms, max ms)
CATEGORIES = [
    ("click", "点击反馈", 120, 80, 150),
    ("fade", "淡入淡出", 160, 120, 200),
    ("state", "局部状态切换", 200, 150, 250),
    ("reorder", "列表重排", 280, 200, 350),
    ("tabs", "标签切换", 280, 200, 350),
    ("overlay", "菜单/弹窗/抽屉", 320, 250, 400),
    ("nav", "页面导航", 380, 300, 450),
    ("shared", "共享元素展开", 500, 400, 600),
    ("stagger", "列表交错间隔", 30, 20, 40),
]

CATEGORY_BY_NAME = {name: (label, low, high) for name, label, _, low, high in CATEGORIES}

ALIASES = {
    "click": ("click", "press", "tap", "feedback", "ripple"),
    "fade": ("fade", "opacity", "blur-in", "fadein"),
    "state": ("state", "toggle", "hover", "select", "check"),
    "reorder": ("reorder", "list", "move", "swap", "sort", "flip"),
    "tabs": ("tab", "segment", "indicator"),
    "overlay": ("overlay", "modal", "dialog", "drawer", "sheet", "menu", "popover", "tooltip"),
    "nav": ("nav", "page", "route", "screen", "transition-page", "push"),
    "shared": ("shared", "hero", "expand", "morph", "zoom", "container"),
    "stagger": ("stagger", "delay", "interval"),
}

EASINGS = {
    "out": "cubic-bezier(.2, 0, 0, 1)",
    "expand": "cubic-bezier(.32, .72, 0, 1)",
    "exit": "cubic-bezier(.4, 0, 1, 1)",
}

SPRING_PRESETS = {
    "snappy": (500.0, 35.0, 1.0),
    "gentle": (210.0, 20.0, 1.0),
    "playful": (400.0, 22.0, 1.0),
    "bouncy": (600.0, 18.0, 1.0),
}

RE_CSS_DECL = re.compile(r"(--[\w-]+)\s*:\s*([^;{}]+)")
RE_MS = re.compile(r"^\s*(\d*\.?\d+)\s*(ms|s)?\s*$", re.I)
RE_EASING = re.compile(r"cubic-bezier\(|linear\(|\bspring\(", re.I)


def fmt_ms(value: float) -> str:
    if abs(value - round(value)) < 0.05:
        return f"{int(round(value))}ms"
    return f"{value:.1f}ms"


def cmd_tokens(args: argparse.Namespace) -> int:
    prefix = args.prefix
    durations = {name: default for name, _, default, _, _ in CATEGORIES}
    if args.json:
        payload = {
            "duration": {f"{prefix}{name}": f"{ms}ms" for name, ms in durations.items()},
            "stagger": f"{durations['stagger']}ms",
            "easing": {f"{prefix}{key}": value for key, value in EASINGS.items()},
            "ranges": {
                name: {"min": low, "max": high, "label": label}
                for name, label, _, low, high in CATEGORIES
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print("/* Motion tokens — global source of truth. Components reference these only. */")
    print(":root {")
    print("  /* duration: keep each interaction type in its band */")
    for name, label, default, low, high in CATEGORIES:
        print(f"  --{prefix}{name}: {default}ms; /* {label} {low}-{high}ms */")
    print()
    print("  /* easing: expansion/exit curves; prefer platform springs for motion */")
    for key, value in EASINGS.items():
        print(f"  --{prefix}ease-{key}: {value};")
    print("}")
    return 0


def simulate(t: float, stiffness: float, damping: float, mass: float) -> float:
    """Damped step response of a unit spring from 0 to 1."""
    omega_n = math.sqrt(stiffness / mass)
    zeta = damping / (2 * math.sqrt(stiffness * mass))
    if zeta < 1e-4:
        zeta = 1e-4
    if zeta < 1.0:
        omega_d = omega_n * math.sqrt(1 - zeta * zeta)
        return 1 - math.exp(-zeta * omega_n * t) * (
            math.cos(omega_d * t) + (zeta * omega_n / omega_d) * math.sin(omega_d * t)
        )
    if abs(zeta - 1.0) < 1e-6:
        return 1 - (1 + omega_n * t) * math.exp(-omega_n * t)
    root = math.sqrt(zeta * zeta - 1)
    r1 = -omega_n * (zeta - root)
    r2 = -omega_n * (zeta + root)
    a = -r2 / (r1 - r2)
    b = r1 / (r1 - r2)
    return 1 - a * math.exp(r1 * t) - b * math.exp(r2 * t)


def spring_metrics(stiffness: float, damping: float, mass: float) -> dict:
    omega_n = math.sqrt(stiffness / mass)
    zeta = damping / (2 * math.sqrt(stiffness * mass))
    overshoot = 0.0 if zeta >= 1 else math.exp(-math.pi * zeta / math.sqrt(1 - zeta * zeta)) * 100
    settle = -math.log(0.02) / (max(zeta, 1e-4) * omega_n)
    settle_05 = -math.log(0.005) / (max(zeta, 1e-4) * omega_n)
    return {
        "omega_n": omega_n,
        "zeta": zeta,
        "overshoot_pct": overshoot,
        "settle_2pct_ms": settle * 1000,
        "settle_05pct_ms": settle_05 * 1000,
    }


def css_linear(stiffness: float, damping: float, mass: float, duration_ms: float, steps: int = 24) -> str:
    samples = []
    for i in range(steps + 1):
        t = (i / steps) * (duration_ms / 1000)
        value = simulate(t, stiffness, damping, mass)
        percent = (i / steps) * 100
        if i == 0:
            samples.append("0")
        elif i == steps:
            samples.append("1")
        else:
            samples.append(f"{value:.3f} {percent:.1f}%")
    return f"linear({', '.join(samples)})"



def cmd_spring(args: argparse.Namespace) -> int:
    if args.preset:
        stiffness, damping, mass = SPRING_PRESETS[args.preset]
    else:
        if args.stiffness is None or args.damping is None:
            raise SystemExit("provide --preset or both --stiffness and --damping")
        stiffness, damping, mass = args.stiffness, args.damping, args.mass
    if stiffness <= 0 or damping <= 0 or mass <= 0:
        raise SystemExit("stiffness, damping and mass must be positive")

    metrics = spring_metrics(stiffness, damping, mass)
    duration_ms = min(max(metrics["settle_2pct_ms"], 100.0), 1500.0)
    response = 2 * math.pi / metrics["omega_n"]

    if args.json:
        print(json.dumps({
            "stiffness": stiffness, "damping": damping, "mass": mass, **metrics,
            "suggested_duration_ms": round(duration_ms, 1),
            "response_seconds": round(response, 4),
        }, indent=2))
        return 0

    print(f"stiffness={stiffness:g} damping={damping:g} mass={mass:g}")
    print(f"  zeta (damping ratio) : {metrics['zeta']:.3f}")
    print(f"  omega_n              : {metrics['omega_n']:.2f} rad/s")
    print(f"  overshoot            : {metrics['overshoot_pct']:.1f}%")
    print(f"  settle 2%            : {metrics['settle_2pct_ms']:.0f}ms")
    print(f"  settle 0.5%          : {metrics['settle_05pct_ms']:.0f}ms")
    print(f"  suggested duration   : {duration_ms:.0f}ms")
    print()

    target = args.format
    if target == "css":
        print("/* upload as a duration + easing pair */")
        print(f"transition-duration: {round(duration_ms)}ms;")
        print(f"transition-timing-function: {css_linear(stiffness, damping, mass, duration_ms)};")
    elif target == "js":
        print("// Motion / Framer Motion")
        print(f"transition: {{ type: 'spring', stiffness: {stiffness:g}, damping: {damping:g}, mass: {mass:g} }};")
    elif target == "swift":
        print("// SwiftUI — response is an approximation of one period")
        print(f".spring(response: {response:.2f}, dampingFraction: {metrics['zeta']:.2f})")
        bounce = max(0.0, 1 - metrics["zeta"])
        print(f"// or (approximate bounce): .spring(duration: {duration_ms / 1000:.2f}, bounce: {bounce:.2f})")
    elif target == "compose":
        print("// Jetpack Compose — dampingRatio is exact; stiffness units differ from Motion,")
        print(f"// so pick Spring.Stiffness* by feel (omega_n={metrics['omega_n']:.1f}, default=StiffnessMedium)")
        print(f"spring(dampingRatio = {metrics['zeta']:.2f}f)")
    elif target == "flutter":
        print("// Flutter — mass/stiffness map directly, ratio from damping")
        print(f"SpringDescription(mass: {mass:g}, stiffness: {stiffness:g}, damping: {damping:g})")
        print(f"// or: SpringDescription.withDampingRatio(mass: {mass:g}, stiffness: {stiffness:g}, ratio: {metrics['zeta']:.3f})")
    else:
        raise SystemExit(f"unknown format: {target}")
    return 0


def infer_category(name: str) -> str | None:
    lowered = name.lower()
    for category, aliases in ALIASES.items():
        if any(alias in lowered for alias in aliases):
            return category
    return None


def parse_duration_token(value: str) -> float | None:
    match = RE_MS.match(value.strip())
    if not match:
        return None
    number = float(match.group(1))
    unit = (match.group(2) or "ms").lower()
    return number * (1000 if unit == "s" else 1)


def collect_tokens(path: Path) -> tuple[list[tuple[str, str]], list[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    durations: list[tuple[str, str]] = []
    easings: list[str] = []
    if path.suffix.lower() in {".css", ".scss", ".less"}:
        for name, value in RE_CSS_DECL.findall(text):
            normalized = value.strip()
            if parse_duration_token(normalized) is not None:
                durations.append((name, normalized))
            if RE_EASING.search(normalized):
                easings.append(normalized)
        return durations, easings

    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"invalid JSON tokens {path}: {exc}")

    def walk(node, prefix=""):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(value, f"{prefix}.{key}" if prefix else str(key))
        elif isinstance(node, list):
            for index, value in enumerate(node):
                walk(value, f"{prefix}[{index}]")
        elif isinstance(node, str):
            if parse_duration_token(node) is not None:
                durations.append((prefix, node))
            if RE_EASING.search(node):
                easings.append(node)

    walk(data)
    return durations, easings


def cmd_check(args: argparse.Namespace) -> int:
    path = Path(args.tokens)
    if not path.exists():
        raise SystemExit(f"missing token file: {path}")
    durations, easings = collect_tokens(path)
    if not durations:
        print(f"no duration tokens found in {path}", file=sys.stderr)

    violations = []
    print("| token | value | category | range | status |")
    print("|---|---|---|---|---|")
    for name, value in durations:
        ms = parse_duration_token(value)
        if ms is None:
            continue
        category = infer_category(name)
        if category is None:
            print(f"| `{name}` | {fmt_ms(ms)} | ? | - | unclassified |")
            continue
        label, low, high = CATEGORY_BY_NAME[category]
        ok = low <= ms <= high
        if not ok:
            violations.append((name, ms, low, high))
        print(f"| `{name}` | {fmt_ms(ms)} | {label} | {low}-{high}ms | {'ok' if ok else '**out of range**'} |")

    distinct_easings = sorted(set(easings))
    print()
    print(f"easings: {len(easings)} uses / {len(distinct_easings)} distinct")
    for value in distinct_easings:
        print(f"- {value}")

    if violations:
        print()
        print("out of range:")
        for name, ms, low, high in violations:
            print(f"- {name}: {fmt_ms(ms)} (expected {low}-{high}ms)")
        if not args.no_fail:
            return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Motion tokens, spring physics, duration validation.")
    sub = parser.add_subparsers(dest="command", required=True)

    tokens = sub.add_parser("tokens", help="emit duration/easing/stagger tokens")
    tokens.add_argument("--format", choices=["css", "json"], default="css")
    tokens.add_argument("--prefix", default="motion-")
    tokens.set_defaults(func=cmd_tokens)

    spring = sub.add_parser("spring", help="spring metrics and snippets")
    spring.add_argument("--preset", choices=sorted(SPRING_PRESETS))
    spring.add_argument("--stiffness", type=float)
    spring.add_argument("--damping", type=float)
    spring.add_argument("--mass", type=float, default=1.0)
    spring.add_argument("--format", choices=["css", "js", "swift", "compose", "flutter"], default="css")
    spring.add_argument("--json", action="store_true")
    spring.set_defaults(func=cmd_spring)

    check = sub.add_parser("check", help="validate durations and easings in a token file")
    check.add_argument("--tokens", required=True)
    check.add_argument("--no-fail", action="store_true")
    check.set_defaults(func=cmd_check)

    args = parser.parse_args(argv)
    if args.command == "tokens" and args.format == "json":
        args.json = True
    else:
        args.json = getattr(args, "json", False)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
