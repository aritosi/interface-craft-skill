#!/usr/bin/env python3
"""WCAG contrast checker for token palettes and text/background pairs.

Stdlib only. Supports hex, rgb()/rgba(), hsl()/hsla(), a few named colors,
alpha compositing over the background, palette files (JSON/CSS) and suggestions.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
from pathlib import Path

NAMED = {
    "white": (255, 255, 255, 1.0),
    "black": (0, 0, 0, 1.0),
    "red": (255, 0, 0, 1.0),
    "green": (0, 128, 0, 1.0),
    "blue": (0, 0, 255, 1.0),
    "gray": (128, 128, 128, 1.0),
    "grey": (128, 128, 128, 1.0),
    "transparent": (0, 0, 0, 0.0),
}

RE_HEX = re.compile(r"^#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
RE_FUNC = re.compile(r"^(rgba?|hsla?)\(([^)]+)\)$", re.I)
RE_CSS_VAR = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")
RE_JSON_COLOR = re.compile(r"^#(?:[0-9a-fA-F]{3,8})$")


def parse_channel(text: str, maximum: float = 255.0) -> float:
    text = text.strip()
    if text.endswith("%"):
        return max(0.0, min(maximum, float(text[:-1]) * maximum / 100.0))
    return max(0.0, min(maximum, float(text)))


def parse_color(value: str) -> tuple[float, float, float, float]:
    raw = value.strip()
    lowered = raw.lower()
    if lowered in NAMED:
        return NAMED[lowered]
    if RE_HEX.match(raw):
        body = raw[1:]
        if len(body) in (3, 4):
            body = "".join(ch * 2 for ch in body)
        r, g, b = int(body[0:2], 16), int(body[2:4], 16), int(body[4:6], 16)
        a = int(body[6:8], 16) / 255.0 if len(body) == 8 else 1.0
        return (r, g, b, a)
    match = RE_FUNC.match(raw)
    if match:
        kind, args = match.group(1).lower(), [p.strip() for p in match.group(2).replace("/", ",").split(",")]
        args = [p for p in args if p]
        if kind.startswith("rgba") or kind.startswith("rgb"):
            r = parse_channel(args[0])
            g = parse_channel(args[1])
            b = parse_channel(args[2])
            a = parse_channel(args[3], 1.0) if len(args) > 3 else 1.0
            return (r, g, b, a)
        h = float(args[0].replace("deg", "")) % 360 / 360.0
        s = parse_channel(args[1], 1.0)
        l = parse_channel(args[2], 1.0)
        a = parse_channel(args[3], 1.0) if len(args) > 3 else 1.0
        r, g, b = colorsys.hls_to_rgb(h, l, s)
        return (r * 255, g * 255, b * 255, a)
    raise ValueError(f"cannot parse color: {value!r}")


def composite(fg: tuple[float, float, float, float], bg: tuple[float, float, float, float]) -> tuple[float, float, float]:
    r, g, b, a = fg
    br, bg_, bb, _ = bg
    return (r * a + br * (1 - a), g * a + bg_ * (1 - a), b * a + bb * (1 - a))


def channel_luminance(c: float) -> float:
    srgb = c / 255.0
    return srgb / 12.92 if srgb <= 0.04045 else ((srgb + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[float, float, float]) -> float:
    r, g, b = (channel_luminance(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: tuple[float, float, float, float], bg: tuple[float, float, float, float]) -> float:
    f = luminance(composite(fg, bg))
    b = luminance(bg[:3])
    lighter, darker = max(f, b), min(f, b)
    return (lighter + 0.05) / (darker + 0.05)


def to_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def suggest(fg: tuple[float, float, float, float], bg: tuple[float, float, float, float], target: float) -> str | None:
    """Return the closest hex of the same hue/sat reaching target, else black/white."""
    if contrast_ratio(fg, bg) >= target:
        return to_hex(composite(fg, bg))
    h, l, s = colorsys.rgb_to_hls(fg[0] / 255, fg[1] / 255, fg[2] / 255)
    best: tuple[float, str] | None = None
    for direction in (-1, 1):
        step = 0.0
        while 0.0 <= l + direction * step <= 1.0:
            candidate_l = max(0.0, min(1.0, l + direction * step))
            r, g, b = colorsys.hls_to_rgb(h, candidate_l, s)
            candidate = (r * 255, g * 255, b * 255, fg[3])
            ratio = contrast_ratio(candidate, bg)
            if ratio >= target:
                distance = abs(candidate_l - l)
                hex_value = to_hex(composite(candidate, bg))
                if best is None or distance < best[0]:
                    best = (distance, hex_value)
                break
            step += 0.01
    for fallback in ((255, 255, 255, 1.0), (0, 0, 0, 1.0)):
        if contrast_ratio(fallback, bg) >= target:
            hex_value = to_hex(fallback[:3])
            if best is None:
                best = (1.0, hex_value)
    return best[1] if best else None


def collect_palette(path: Path) -> list[tuple[str, str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    entries: list[tuple[str, str]] = []
    if path.suffix.lower() in {".css", ".scss", ".less"}:
        for name, value in RE_CSS_VAR.findall(text):
            entries.append((name, value.strip()))
        return entries
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"invalid JSON palette {path}: {exc}")

    def walk(node, prefix=""):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(value, f"{prefix}.{key}" if prefix else str(key))
        elif isinstance(node, list):
            for index, value in enumerate(node):
                walk(value, f"{prefix}[{index}]")
        elif isinstance(node, str) and RE_JSON_COLOR.match(node.strip()):
            entries.append((prefix or "color", node.strip()))

    walk(data)
    return entries


def verdict(ratio: float) -> str:
    passed = []
    passed.append("AA-text" if ratio >= 4.5 else ("AA-large" if ratio >= 3 else "fail"))
    if ratio >= 7:
        passed.append("AAA-text")
    if ratio >= 4.5:
        passed.append("AAA-large")
    if ratio >= 3:
        passed.append("UI-3:1")
    return ", ".join(passed)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="WCAG 2 contrast checker.",
        epilog='Example: python scripts/check_contrast.py --pair "#6b7280:#ffffff" --suggest',
    )
    parser.add_argument("colors", nargs="*", metavar="FG BG", help="positional foreground and background")
    parser.add_argument("--pair", action="append", metavar="FG:BG", help="pair, repeatable")
    parser.add_argument("--palette", metavar="FILE", help="JSON or CSS token file to test")
    parser.add_argument("--on", action="append", metavar="BG", help="background(s) for --palette, repeatable")
    parser.add_argument("--include-name", action="append", default=[], metavar="SUBSTR", help="only palette tokens whose name contains SUBSTR")
    parser.add_argument("--exclude-name", action="append", default=[], metavar="SUBSTR", help="skip palette tokens whose name contains SUBSTR")
    parser.add_argument("--level", choices=["aa", "aaa", "ui"], default="aa",
                        help="required level: aa=4.5, aaa=7, ui=3 (default aa)")
    parser.add_argument("--suggest", action="store_true", help="suggest a passing replacement for failures")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    parser.add_argument("--no-fail", action="store_true", help="always exit 0")
    args = parser.parse_args(argv)

    requirements = {"aa": 4.5, "aaa": 7.0, "ui": 3.0}
    target = requirements[args.level]
    rows = []

    pairs: list[tuple[str, str, str]] = []
    if len(args.colors) == 2:
        pairs.append(("pair", args.colors[0], args.colors[1]))
    elif len(args.colors) == 1 and ":" in args.colors[0]:
        fg, bg = args.colors[0].split(":", 1)
        pairs.append(("pair", fg, bg))
    elif args.colors:
        parser.error("positional colors must be FG BG, or one FG:BG")
    for spec in args.pair or []:
        if ":" not in spec:
            parser.error(f"--pair expects FG:BG, got {spec!r}")
        fg, bg = spec.split(":", 1)
        pairs.append(("pair", fg, bg))

    try:
        for label, fg_text, bg_text in pairs:
            fg, bg = parse_color(fg_text), parse_color(bg_text)
            ratio = contrast_ratio(fg, bg)
            row = {
                "label": label,
                "fg": fg_text,
                "bg": bg_text,
                "ratio": round(ratio, 2),
                "pass": ratio >= target,
                "levels": verdict(ratio),
            }
            if args.suggest and ratio < target:
                replacement = suggest(fg, bg, target)
                row["suggested"] = replacement
            rows.append(row)

        if args.palette:
            entries = collect_palette(Path(args.palette))
            if not entries:
                print(f"no colors found in {args.palette}", file=sys.stderr)
            backgrounds = args.on or ["#ffffff"]
            for bg_text in backgrounds:
                bg = parse_color(bg_text)
                for name, value in entries:
                    if args.include_name and not any(s in name for s in args.include_name):
                        continue
                    if any(s in name for s in args.exclude_name):
                        continue
                    try:
                        fg = parse_color(value)
                    except ValueError:
                        continue
                    ratio = contrast_ratio(fg, bg)
                    row = {
                        "label": name,
                        "fg": value,
                        "bg": bg_text,
                        "ratio": round(ratio, 2),
                        "pass": ratio >= target,
                        "levels": verdict(ratio),
                    }
                    if args.suggest and ratio < target:
                        row["suggested"] = suggest(fg, bg, target)
                    rows.append(row)
    except ValueError as exc:
        raise SystemExit(str(exc))

    if not rows:
        parser.print_help()
        return 2

    failures = [r for r in rows if not r["pass"]]
    if args.json:
        print(json.dumps({"target": target, "rows": rows, "failures": len(failures)}, ensure_ascii=False, indent=2))
    else:
        print(f"WCAG target {target}:1 | {len(rows)} pairs | {len(failures)} failing")
        print("| fg | bg | ratio | verdict | suggested |")
        print("|---|---|---|---|---|")
        for row in rows:
            mark = "" if row["pass"] else " **FAIL**"
            print(f"| `{row['fg']}` | `{row['bg']}` | {row['ratio']}:1 | {row['levels']}{mark} | {row.get('suggested', '')} |")

    if failures and not args.no_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
