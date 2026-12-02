<p align="center">
  <img src="assets/readme-cover.svg" alt="Interface Craft — a toolkit for thoughtful interfaces" width="100%">
</p>

<p align="center">
  <strong>Make interfaces more consistent and interactions feel natural.</strong><br>
  A skill that helps AI coding assistants improve interfaces, motion, and design systems.
</p>

<p align="center">
  <a href="#getting-started">Get started</a> &nbsp;·&nbsp; <a href="#what-it-does">What it does</a> &nbsp;·&nbsp; <a href="#toolbox">Toolbox</a> &nbsp;·&nbsp; <a href="#documentation">Documentation</a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/project-interface--craft-4285F4?style=flat-square" alt="Project: Interface Craft"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.9 or newer"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-34A853?style=flat-square" alt="No third-party dependencies"></a>
  <a href="#supported-platforms"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20Mobile%20%7C%20Desktop-5F6368?style=flat-square" alt="Web, mobile and desktop"></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <strong>English</strong> · <a href="README.ja.md">日本語</a>
</p>

---

## Better interfaces are in the details

A button that responds to a press, a smooth transition between pages, text that remains readable in dark mode: these details shape how a product feels to use.

**Interface Craft** gives AI coding assistants practical guidance and local tools for improving an existing interface. It helps refine visuals and interactions, bring repeated styles together, and choose an implementation that fits your project.

Use it with web and desktop apps, or iOS, Android, and Flutter projects. Describe what you want in plain language, or run the Python tools on their own.

<p align="center">
  <img src="assets/readme-journey.svg" alt="Understand your project, refine the details, and see the result" width="100%">
</p>

## Getting started

### 1. Install the skill

Clone the repository and link it to the skills directory used by your coding assistant. This example uses `~/.agents/skills`:

```bash
git clone https://github.com/aritosi/interface-craft-skill.git
cd interface-craft-skill
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/ui-engineering
```

If your assistant uses a different directory, change the destination in the last command. For example, Claude Code can use `~/.claude/skills/ui-engineering`; make sure its parent directory exists first. Start a new session to use the skill. The project is called Interface Craft; its skill name remains `ui-engineering`.

> [!TIP]
> If a directory or link with that name already exists, check it before replacing it.

### 2. Describe what you want to improve

Open a skills-enabled coding assistant in your project and describe the task. For example:

> Use Interface Craft (ui-engineering) to improve this page's layout and visual hierarchy while keeping its existing features and overall style.

You can also start with a specific problem:

- “Make the transition between these pages feel smoother.”
- “Bring the colors, corner radii, and spacing into a consistent system.”
- “Check whether the text is readable in dark mode and fix any issues.”
- “Review this page and suggest improvements before changing anything.”

The assistant works with the project's existing code and design. The skill calls for a proposal first when changing the overall visual direction, navigation, or dependencies.

### 3. Try the result

Run your project and check the updated layout, interactions, and motion. You can also ask the assistant which files changed, how it checked the result, and what still needs attention.

## What it does

| | Capability | Examples |
|---|---|---|
| ◇ | **Improve an existing interface** | Refine layouts, visual hierarchy, and component details. |
| ↗ | **Improve motion and transitions** | Work on page changes, expanding cards, lists, and gesture feedback. |
| ◈ | **Bring styles together** | Organize colors, spacing, corner radii, and motion settings. |
| ◐ | **Support different ways of using a product** | Check dark mode, keyboard use, contrast, and reduced motion. |
| ⌘ | **Find useful references** | Look up design resources, component libraries, and platform guidance. |

### Made for existing projects

This skill is intended for improving an interface that already exists. It works with the project's components, theme, and application logic. For exploring the visual direction of a completely new page, you can also use `frontend-design`.

## Toolbox

The repository includes five tools that run on Python 3.9 or later, with no third-party Python packages. Your assistant can use them as needed, or you can run them yourself.

Run these commands **from the interface-craft-skill repository directory**. Replace the example project path with the path to your own project.

| Tool | Purpose | Example |
|---|---|---|
| [`audit_ui.py`](scripts/audit_ui.py) | Find code patterns related to styles, motion, and accessibility | `python3 scripts/audit_ui.py /path/to/project` |
| [`check_contrast.py`](scripts/check_contrast.py) | Check text and background contrast | `python3 scripts/check_contrast.py "#111111:#ffffff"` |
| [`motion_tool.py`](scripts/motion_tool.py) | Generate or check motion settings | `python3 scripts/motion_tool.py tokens` |
| [`design_resources.py`](scripts/design_resources.py) | Find references by task or platform | `python3 scripts/design_resources.py --task page-transition --platform web` |
| [`init_design_docs.py`](scripts/init_design_docs.py) | Create design documents for a project | `python3 scripts/init_design_docs.py --project /path/to/project --stack react` |

The tools provide findings and reference values; judge the result in the context of your project and its running interface. Use `--help` with any tool for its full options.

<details>
<summary><strong>More examples</strong></summary>

```bash
# Suggest an alternative when a color pair lacks contrast
python3 scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# Find references for web page transitions
python3 scripts/design_resources.py --task page-transition --platform web --limit 5

# Preview the design documents without writing files
python3 scripts/init_design_docs.py --project /path/to/project --dry-run
```

`init_design_docs.py` does not overwrite existing files by default. Use `--force` only when you intend to replace them.

</details>

## Supported platforms

| Platform | Areas covered |
|---|---|
| Web / React / Vue / Svelte | Page transitions, list animation, and component states |
| iOS / SwiftUI / UIKit | Native transitions, gestures, and animation |
| Android / Compose | Shared elements, list animation, and back gestures |
| Flutter | Page transitions, shared elements, and list animation |
| Electron / Tauri | Web interface techniques and desktop window behavior |

See the [platform guide](references/platforms.md) for APIs and implementation notes. Some code checks cover Swift, Kotlin, and Dart; coverage varies by rule.

## Documentation

| Guide | What you'll find |
|---|---|
| [Skill guide](SKILL.md) | The assistant's full working guide and tool overview |
| [Design systems](references/design-system.md) | Colors, spacing, component states, and themes |
| [Motion](references/motion.md) | Transitions, gestures, timing, and performance |
| [Platforms](references/platforms.md) | Implementation options and platform-specific notes |
| [Interface checks](references/audit.md) | A checklist for reviewing existing interfaces |
| [Design resources](data/design_resources.json) | References organized by task and platform |

The guides are currently written in Chinese.

## FAQ

<details>
<summary><strong>Do I need to know how to code?</strong></summary>

No. Once installed, you can describe what you need to your coding assistant in plain language. The commands are there for people who want to run the tools themselves.

</details>

<details>
<summary><strong>Will it change existing features?</strong></summary>

The skill instructs the assistant to preserve existing features, application logic, and data structures, and to use the project's components and theme where possible. Check key interactions in the running project afterward.

</details>

<details>
<summary><strong>Do the tools upload my code?</strong></summary>

The included Python scripts process files locally and do not require a network connection. External links in the resource library can be opened when needed.

</details>

<details>
<summary><strong>How do I uninstall it?</strong></summary>

Remove the `ui-engineering` symlink created during installation. If you generated project documents, remove those you no longer need. Restore code changes through version control or another backup.

</details>

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&amp;logo=x&amp;logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
