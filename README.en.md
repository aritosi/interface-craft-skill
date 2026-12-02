<p align="center">
  <img src="assets/banner.svg" alt="UI Engineering — design systems, motion continuity, cross-platform implementation" width="100%">
</p>

<p align="center">
  <strong>Every interface change should be measurable, reproducible, and reversible.</strong><br>
  <sub>A design-engineering skill for AI agents working on front ends, apps, and software.</sub>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/skill-ui--engineering-5B8CFF?style=flat-square" alt="skill"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="python"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-3ED6C4?style=flat-square" alt="zero dependencies"></a>
  <a href="#cross-platform-implementation"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20iOS%20%7C%20Android%20%7C%20Desktop-8A94A6?style=flat-square" alt="platforms"></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <strong>English</strong> · <a href="README.ja.md">日本語</a>
</p>

---

> **In one line:** turn "make the UI feel better" into a repeatable **audit → research → implement → verify** loop. Scripts measure what can be measured; the model judges what needs product context.

| Start here | Go deeper |
|---|---|
| [Overview](#overview) · [Why it exists](#why-it-exists) · [Workflow](#workflow) | [Script reference](#script-reference) · [Motion parameters](#motion-parameters) · [Cross-platform](#cross-platform-implementation) |
| [Install](#install) · [Quickstart](#quickstart) | [Resource library](#design-resource-library) · [Boundaries](#boundaries) · [FAQ](#faq) |

## Overview

`ui-engineering` is an engineering playbook plus a small toolchain that drops into an agent's skills directory. It does not invent a new design language, and it does not decide aesthetics for you. It does three things:

1. **Measure the current state** — scan for design-system drift, motion anti-patterns, render-cost risks, and accessibility gaps, with file and line references.
2. **Constrain the change** — preserve business logic and the existing component system; converge tokens first, then change one thing at a time, verified on the real surface.
3. **Leave a record** — decisions, sources, and verification evidence go into project files, so the same debate does not happen twice.

It targets **web apps, SaaS, desktop, and iOS / Android / Flutter** interface work: motion, transitions, interaction audits, and design-system maintenance.

| What it does | What it does not |
|---|---|
| Audits jumps, flicker, jank, and layering bugs | Swap UI frameworks or add dependencies without confirmation |
| Builds and converges color, spacing, radius, z-index, and motion tokens | Trade business logic or data structures for visuals |
| Produces implementation plans for shared elements, reordering, overlays, gestures | Copy another product's brand assets or full design |
| Validates contrast, duration bands, and token references | Replace aesthetic judgement or on-device verification |
| Pulls a few high-quality references per task | Dump 100+ resources into the context window |

## Why it exists

Interface problems are rarely "a missing component". Usually three things fail together:

- **Spatial discontinuity** — elements disappear and reappear, back navigation snaps to the wrong place, expanded cards leak through layers.
- **Scattered parameters** — every component hardcodes `200ms`, `#8b5cf6`, `border-radius: 7px`, so theme changes leak everywhere.
- **Vibes-based acceptance** — tested once on a dev machine, never with rapid taps, gesture interruption, dark mode, or reduced motion.

Scripts can answer *how many, where, and by how much*. The model answers *what is worth changing, into what, and at what risk*. This skill separates the two so the model cannot invent audit findings from memory.

> [!NOTE]
> Every script is deterministic and local: no network, no uploads, no third-party packages. The audit is a factual inventory, not the final plan.

## Workflow

<p align="center">
  <img src="assets/workflow.svg" alt="Workflow: audit, research, implement, verify" width="100%">
</p>

| Stage | Input | Output | Stop condition |
|---|---|---|---|
| **01<br>Audit** | Codebase, `DESIGN.md`, existing tokens | Up to 10 prioritized items: location, cause, approach, cost, risk | A reproducible problem list |
| **02<br>Research** | Problem type, platform | 2–4 sources, 3–5 real products, adaptation plan | The plan fits the current stack |
| **03<br>Implement** | An approved plan | Token convergence, one change at a time, verified individually | Each item passes visual and interaction checks |
| **04<br>Verify** | The real runtime | Acceptance checklist, evidence, known gaps | Function, motion, fallbacks, and regression all pass |

Every stage follows the same rules: **no aimless full-site scanning, no global visual changes before confirmation, and a "next step" is never executed automatically.**

## Install

The repository *is* the skill directory. Clone it, then link it into your agent's skills root (`~/.agents/skills` + `~/.claude/skills` here; use the equivalent path for other agents):

```bash
git clone https://github.com/aritosi/ui-engineering.git
cd ui-engineering

mkdir -p ~/.agents/skills
ln -sfn "$PWD" ~/.agents/skills/ui-engineering
ln -sfn "$PWD" ~/.claude/skills/ui-engineering
```

Start a new session and the skill is available as `ui-engineering`.

```text
ui-engineering/
├── SKILL.md                     # Entry point: constraints, workflow, parameters, scripts
├── references/
│   ├── design-system.md         # Token layers, scales, dark mode, accessibility
│   ├── motion.md                # Spatial continuity, content transitions, gestures, performance
│   ├── platforms.md             # Per-platform APIs and pitfalls
│   └── audit.md                 # Audit dimensions, plan format, acceptance checklist
├── scripts/                     # 5 zero-dependency scripts
├── data/design_resources.json   # 116 resources mapped to 28 task types
├── assets/                      # Doc templates and artwork
└── README*.md
```

## Quickstart

```bash
# 1. Scan the project and list issues by severity
python scripts/audit_ui.py . --fail-on high

# 2. Check text/background contrast
python scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# 3. Generate a consistent motion token set
python scripts/motion_tool.py tokens > src/tokens.css
```

Or ask the agent directly:

```text
Audit the transitions and scroll performance of this page. Give me at most 10 items; do not change code yet.
Turn the card expansion into a shared-element transition, keeping the existing component system.
The body text contrast in this dark theme is too low. Converge the palette to WCAG AA.
```

> [!TIP]
> Have the agent read `SKILL.md` and the project's `DESIGN.md` before touching code. If `DESIGN.md` is missing, generate one with `init_design_docs.py` and fill it in.

## Script reference

### 1. UI audit — `audit_ui.py`

One pass over design-system drift, motion anti-patterns, render costs, and accessibility gaps.

```bash
python scripts/audit_ui.py . --fail-on high
python scripts/audit_ui.py src --json > audit.json
python scripts/audit_ui.py . --include 'src/**/*.css' --exclude '**/*.test.tsx'
```

| Flag | Meaning |
|---|---|
| `paths...` | Files or directories; defaults to `.` |
| `--json` | Structured output (`rule / severity / title / fix / count / occurrences`) |
| `--include GLOB` | Only scan matching files; repeatable |
| `--exclude GLOB` | Skip matching files; repeatable |
| `--fail-on high\|medium\|low` | Exit 1 when a finding at or above that level exists (CI-friendly) |

What it detects:

| Group | Checks |
|---|---|
| Motion | Layout-property transitions, `transition: all`, shadow/filter transitions, durations over 600ms, infinite animations |
| Design system | Hardcoded colors, undefined CSS variables, radius/spacing/z-index sprawl, `!important`, Tailwind arbitrary values |
| Render cost | `backdrop-filter` / `blur`, permanent `will-change`, large magic z-index values |
| Accessibility | Missing `prefers-reduced-motion`, missing `:focus-visible`, `:focus` only |
| Structure | Inline styles, Swift `withAnimation` without a curve |

Example output:

```text
# UI audit
Scanned 35 files | high 2 / medium 4 / low 4

| sev    | rule                    | count | Description                          |
|--------|-------------------------|-------|--------------------------------------|
| high   | transition-layout       | 2     | Animates layout properties           |
| high   | missing-reduced-motion  | 1     | Motion without a reduced-motion path |
| medium | duration-slow           | 21    | 21 durations over 600ms              |
```

### 2. Contrast — `check_contrast.py`

WCAG 2 contrast with alpha compositing and passing-color suggestions.

```bash
python scripts/check_contrast.py "#111111:#ffffff"
python scripts/check_contrast.py --pair "#6b7280:#ffffff" --pair "#3b82f6:#0b1220" --suggest
python scripts/check_contrast.py --palette src/tokens.css --on "#ffffff" --include-name text
```

| Flag | Meaning |
|---|---|
| `FG BG` or `FG:BG` | Positional single pair |
| `--pair FG:BG` | Additional pairs; repeatable |
| `--palette FILE` | Batch-check color tokens from JSON or CSS |
| `--on BG` | Backgrounds for `--palette`; repeatable |
| `--include-name / --exclude-name` | Filter tokens by name |
| `--level aa\|aaa\|ui` | Threshold 4.5 / 7 / 3 |
| `--suggest` | Suggest a passing color at the same hue for failures |
| `--json` / `--no-fail` | Structured output / always exit 0 |

Accepted input: `#rgb`, `#rgba`, `#rrggbb`, `#rrggbbaa`, `rgb()`, `rgba()`, `hsl()`, `hsla()`, and common named colors.

### 3. Motion — `motion_tool.py`

```bash
# Emit duration / easing / stagger tokens (CSS or JSON)
python scripts/motion_tool.py tokens
python scripts/motion_tool.py tokens --format json --prefix motion-

# Derive overshoot and settling time, then emit platform code
python scripts/motion_tool.py spring --preset snappy --format css
python scripts/motion_tool.py spring --stiffness 400 --damping 22 --format swift

# Validate token values against reference bands
python scripts/motion_tool.py check --tokens src/tokens.css
```

- Presets: `snappy`, `gentle`, `playful`, `bouncy`
- Formats: `css` (sampled `linear()` easing), `js` (Motion), `swift` (SwiftUI), `compose`, `flutter`
- `check` infers the interaction type from variable names, then reports out-of-range durations and duplicate easings

Real output (`snappy`):

```text
zeta (damping ratio) : 0.783
omega_n              : 22.36 rad/s
overshoot            : 1.9%
settle 2%            : 224ms
suggested duration   : 224ms
```

### 4. References — `design_resources.py`

Slices the 116-resource library by task, platform, or keyword instead of loading all of it.

```bash
python scripts/design_resources.py --task page-transition --platform web
python scripts/design_resources.py --task icons --limit 5
python scripts/design_resources.py --search shadcn
python scripts/design_resources.py --list-tasks
python scripts/design_resources.py --agent-only --task prompts
```

Chinese aliases work too (`转场`, `配色`, `AI 味`, `iOS`, `深色`, …). Filter with `--category`, or emit `--json`.

### 5. Docs scaffold — `init_design_docs.py`

```bash
python scripts/init_design_docs.py --project . --stack react
python scripts/init_design_docs.py --project . --stack swiftui --platform ios
python scripts/init_design_docs.py --project . --dry-run
```

Creates `DESIGN.md`, `docs/motion-guidelines.md`, `docs/design-resources.md`, and `docs/design-decisions.md`; `AGENTS.md` is created only when absent. Existing files are never overwritten without `--force`.

## Motion parameters

One global set. Components reference tokens; no hardcoding.

| Type | Duration | Type | Duration |
|---|---|---|---|
| Press feedback | 80–150ms | Menu / modal / drawer | 250–400ms |
| Fade | 120–200ms | Page navigation | 300–450ms |
| Local state change | 150–250ms | Shared-element expansion | 400–600ms |
| List reorder | 200–350ms | List stagger interval | 20–40ms |
| Tab switch | 200–350ms | | |

- Expand / collapse: `cubic-bezier(.32, .72, 0, 1)`; prefer platform springs.
- Content: outgoing content leaves within the first 25%–35% of the movement; incoming content enters after 45%–55%.
- Desktop durations are 60%–80% of mobile; never animate window resizes or responsive breakpoint changes.

> [!WARNING]
> Do not use `transition: all`, and do not transition `width / height / top / left / margin`. Those trigger layout; mobile drops frames immediately.

## Cross-platform implementation

| Platform | Primary approach | Notes |
|---|---|---|
| Web | View Transitions API, FLIP | Fall back to FLIP; animate `transform` / `opacity` only |
| React | Motion: `layout`, `layoutId`, `AnimatePresence` | Stable list keys; `useReducedMotion()` |
| Vue | `<Transition>`, `<TransitionGroup>` + `move` | Stable keys; `mode="out-in"` serializes animations |
| Svelte | `flip`, `crossfade` | Animation key must match element identity |
| SwiftUI | `matchedGeometryEffect`, `.navigationTransition(.zoom(...))` | iOS 18+; respect Reduce Motion |
| UIKit | `UIViewPropertyAnimator` + `UIPercentDrivenInteractiveTransition` | Gesture-driven transitions; keep the system back gesture |
| Android | `SharedTransitionLayout`, `Modifier.animateItem()` | Predictive Back support |
| Flutter | `Hero`, `OpenContainer`, `AnimatedList` | Globally unique tags; `MediaQuery.disableAnimations` |
| Electron / Tauri | Web approach + runtime fallbacks | Drag regions, frameless windows, WebView version |

Deeper API notes and gesture-interruption handling live in [`references/platforms.md`](references/platforms.md).

## Design resource library

| Category | Count | Examples |
|---|---|---|
| Real products & flows | 17 | Mobbin, Page Flows, Refero, 60fps |
| Visual & creative | 17 | Awwwards, Recent, Land-book, Minimal Gallery |
| Motion & interaction components | 14 | Motion Primitives, Magic UI, React Bits, Kinetics |
| Icons / color / type | 13 | Iconify, Radix Colors, Coolors, Typewolf |
| Agent prompts & specs | 11 | 21st.dev, Kage, DESIGNmd, Refero Styles |
| Base component libraries | 8 | shadcn/ui, Base UI, Radix UI, HeroUI |
| Animation engines | 8 | Motion, GSAP, Rive, Lottie |
| Page blocks | 6 | Tailark, shadcnblocks, blocks.so |
| Platform guidelines | 5 | Apple HIG, Material 3, Fluent 2 |
| UX | 3 | Laws of UX, Checklist Design, Growth.design |

Rules of use:

- Pick 2–4 sources per problem and study 3–5 shipping products.
- Prefer official docs, `llms.txt`, `DESIGN.md`, and copyable source.
- Extract principles and parameters; never copy brand assets. If a source is unreachable, say so instead of inventing an API.
- Record adopted and rejected cases in `docs/design-decisions.md`.

## Boundaries

These are deliberately **not** scripted; they require product context:

- Aesthetic direction, visual hierarchy, brand character, and whether something reads as template-generated AI design.
- Which references to trust and how well they fit the product.
- Whether a transition feels natural, how a gesture feels, and the final motion rhythm.
- Whether to add a dependency, accept refactor risk, or reorder priorities.
- Visual and frame-rate confirmation on real devices (scripts only supply measurements).

Scripts provide facts. Conclusions still need stated reasoning.

## Project docs

The skill maintains a minimal doc set in each adopted project:

| File | Purpose |
|---|---|
| `AGENTS.md` | Agent entry point and working rules |
| `DESIGN.md` | Visual system: tokens, components, states, prohibitions |
| `docs/motion-guidelines.md` | Motion parameters, implementation map, acceptance items |
| `docs/design-resources.md` | Resource library snapshot (regenerable) |
| `docs/design-decisions.md` | Adopted / rejected cases and reasons |

## FAQ

<details>
<summary><strong>How is this different from skills like <code>frontend-design</code>?</strong></summary>
<br>
<code>frontend-design</code> establishes a visual direction for new pages and pushes for distinctive aesthetics. <code>ui-engineering</code> evolves an existing codebase: audit, converge, implement, verify. Use the former for brand-new visual work; use this one for existing interfaces, motion, and consistency.
</details>

<details>
<summary><strong>Will it change my business logic?</strong></summary>
<br>
No. A hard constraint is to preserve features, business logic, and data structures. It only touches visual, interaction, and performance code, and must present a plan before changing global visual direction, navigation, or dependencies.
</details>

<details>
<summary><strong>Do I need Node, a browser, or Playwright?</strong></summary>
<br>
No. All five scripts rely only on the Python 3.9+ standard library. Visual verification happens in your real runtime, by the agent.
</details>

<details>
<summary><strong>Does it work for native apps?</strong></summary>
<br>
Yes. The audit scans selected Swift / Kotlin / Dart patterns (animation durations, <code>withAnimation</code>), platform guidance lives in <code>references/platforms.md</code>, and <code>motion_tool.py spring</code> emits SwiftUI, Compose, and Flutter code directly.
</details>

<details>
<summary><strong>Does it call the network or upload code?</strong></summary>
<br>
No. Everything runs locally: no requests, no telemetry, no third-party dependencies. The resource library is a local JSON file; whether you open its links is up to you.
</details>

<details>
<summary><strong>How do I uninstall or roll back?</strong></summary>
<br>
Remove the symlink from your skills directory. On the project side it only adds documentation files; delete them to restore the previous state.
</details>

## Requirements & safety

- Python 3.9+, no third-party dependencies; runs on macOS, Linux, and Windows.
- Every script documents its full interface via `--help`.
- Does not execute project code or modify files (except `init_design_docs.py`, which never overwrites by default).
- Third-party design resources, fonts, icons, and code remain under their own licenses.

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&logo=x&logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
