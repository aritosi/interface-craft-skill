<p align="center">
  <img src="assets/readme-cover.svg" alt="Interface Craft — 更好的界面，从细节开始" width="100%">
</p>

<p align="center">
  <strong>让现有界面更统一，让每一次交互更自然。</strong><br>
  一个帮助 AI 编程助手改进界面、动效和设计系统的 skill。
</p>

<p align="center">
  <a href="#快速开始">快速开始</a> &nbsp;·&nbsp;
  <a href="#能做什么">能做什么</a> &nbsp;·&nbsp;
  <a href="#工具箱">工具箱</a> &nbsp;·&nbsp;
  <a href="#参考文档">参考文档</a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/project-interface--craft-4285F4?style=flat-square" alt="Project: Interface Craft"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.9 or newer"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-34A853?style=flat-square" alt="No third-party dependencies"></a>
  <a href="#支持的平台"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20Mobile%20%7C%20Desktop-5F6368?style=flat-square" alt="Web, mobile and desktop"></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a>
</p>

---

## 好的界面，体现在使用的每一刻

按钮点下去是否有回应，页面切换是否连贯，深色模式下的文字是否清晰——这些细节共同决定了产品的使用体验。

**Interface Craft** 为 AI 编程助手提供一套界面开发指南和本地工具。它帮助你在已有项目上改进视觉、交互和动效，整理重复的样式，并根据项目使用的技术选择合适的实现方式。

适用于 Web、桌面应用，以及 iOS、Android 和 Flutter 项目。你可以用自然语言描述需求，也可以单独使用附带的 Python 工具。

<p align="center">
  <img src="assets/readme-journey.svg" alt="了解项目、完善细节、检查效果" width="100%">
</p>

## 快速开始

### 1. 安装 skill

克隆仓库，并将它链接到你的 AI 编程助手使用的 skills 目录。下面以 `~/.agents/skills` 为例：

```bash
git clone https://github.com/aritosi/interface-craft-skill.git
cd interface-craft-skill
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/ui-engineering
```

如果你的助手使用其他目录，将最后一行的目标路径替换为对应目录。例如，Claude Code 可使用 `~/.claude/skills/ui-engineering`；请先确保其父目录存在。重新打开会话后，即可使用这个 skill。项目名称是 Interface Craft，skill 的调用名称仍为 `ui-engineering`。

> [!TIP]
> 如果目标位置已经存在同名目录或链接，先检查它指向哪里，再决定是否替换。

### 2. 告诉助手你想改进什么

在项目目录中打开支持 skills 的 AI 编程助手，然后直接描述你的需求。例如：

> 使用 Interface Craft（ui-engineering），帮我优化这个页面的布局和视觉层级，保留现有功能和整体风格。

也可以从一个具体问题开始：

- “页面切换时有点生硬，帮我调整转场。”
- “统一一下项目里的颜色、圆角和间距。”
- “检查深色模式下的文字是否清晰，并修复不易阅读的地方。”
- “先看看这个页面有哪些体验问题，给我一份修改建议。”

助手会结合项目现有代码和设计来处理。涉及整体视觉方向、新依赖或导航调整时，skill 会先提出方案。

### 3. 查看效果

运行你的项目，在实际界面中检查修改后的布局、交互和动效。也可以让助手说明改了哪些文件、如何验证，以及还有哪些地方需要继续处理。

## 能做什么

| | 能力 | 适用场景 |
|---|---|---|
| ◇ | **优化现有界面** | 调整布局、视觉层级和组件细节，让页面更清晰、一致。 |
| ↗ | **改善动效与转场** | 处理页面切换、卡片展开、列表变化和手势反馈。 |
| ◈ | **整理设计系统** | 统一颜色、间距、圆角和动效参数，减少重复样式。 |
| ◐ | **照顾不同使用场景** | 检查深色模式、键盘操作、文字对比度和减弱动效。 |
| ⌘ | **查找实现参考** | 根据任务和平台查找设计资源、组件库及官方指南。 |

### 适合现有项目

这个 skill 主要用于改进已经在使用的界面。它会参考项目原有的组件、主题和业务逻辑，在此基础上调整。如果你要从零探索一张新页面的视觉方向，可以配合 `frontend-design` 使用。

## 工具箱

仓库内置五个工具，使用 Python 3.9 或更新版本，无需安装第三方 Python 包。通常由助手按需调用；你也可以自己运行。

以下命令在 **interface-craft-skill 仓库目录**中执行。检查其他项目时，请把示例路径替换为该项目的实际路径。

| 工具 | 用途 | 示例 |
|---|---|---|
| [`audit_ui.py`](scripts/audit_ui.py) | 查找样式、动效和无障碍方面值得检查的代码 | `python3 scripts/audit_ui.py /path/to/project` |
| [`check_contrast.py`](scripts/check_contrast.py) | 检查文字与背景的颜色对比度 | `python3 scripts/check_contrast.py "#111111:#ffffff"` |
| [`motion_tool.py`](scripts/motion_tool.py) | 生成动效参数，或检查已有参数 | `python3 scripts/motion_tool.py tokens` |
| [`design_resources.py`](scripts/design_resources.py) | 按任务或平台查找设计参考 | `python3 scripts/design_resources.py --task 页面转场 --platform web` |
| [`init_design_docs.py`](scripts/init_design_docs.py) | 为项目创建设计文档 | `python3 scripts/init_design_docs.py --project /path/to/project --stack react` |

工具提供的是检查结果和参考值；实际效果仍需要结合项目和运行中的界面判断。每个工具都可以通过 `--help` 查看完整用法。

<details>
<summary><strong>想了解更多工具用法？</strong></summary>

```bash
# 为对比度不足的颜色寻找替代建议
python3 scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# 查找适合 Web 页面的转场参考
python3 scripts/design_resources.py --task 页面转场 --platform web --limit 5

# 预览将要创建的设计文档，不写入文件
python3 scripts/init_design_docs.py --project /path/to/project --dry-run
```

`init_design_docs.py` 默认不会覆盖已有文件；需要覆盖时才使用 `--force`。如果你希望保存工具输出，建议先查看结果，再决定放入项目的哪个位置。

</details>

## 支持的平台

| 平台 | 可参考的实现方式 |
|---|---|
| Web / React / Vue / Svelte | 页面转场、列表动画、组件状态变化 |
| iOS / SwiftUI / UIKit | 原生转场、手势和动画 |
| Android / Compose | 共享元素、列表动画和返回手势 |
| Flutter | 页面过渡、共享元素和列表动画 |
| Electron / Tauri | Web 界面方案与桌面窗口体验 |

各平台的具体 API 和使用注意事项见 [跨平台实现指南](references/platforms.md)。部分代码检查适用于 Swift、Kotlin 和 Dart；检查范围随规则而异。

## 参考文档

| 文档 | 内容 |
|---|---|
| [Skill 使用指南](SKILL.md) | 助手使用的完整工作指南和工具说明 |
| [设计系统](references/design-system.md) | 颜色、间距、组件状态和主题 |
| [动效设计](references/motion.md) | 转场、手势、动画节奏和性能 |
| [跨平台实现](references/platforms.md) | 各平台的实现方式和注意事项 |
| [界面检查](references/audit.md) | 检查现有界面的参考清单 |
| [设计资源库](data/design_resources.json) | 按任务和平台组织的设计资源 |

## 常见问题

<details>
<summary><strong>需要会写代码才能使用吗？</strong></summary>

不需要。安装后可以直接用自然语言向 AI 编程助手描述问题。工具箱里的命令适合希望自行检查或接入开发流程的用户。

</details>

<details>
<summary><strong>会改变现有功能吗？</strong></summary>

Skill 的工作原则是保留现有功能、业务逻辑和数据结构，并优先使用项目已有的组件和主题。完成后建议在运行中的项目里检查关键操作。

</details>

<details>
<summary><strong>工具会上传我的代码吗？</strong></summary>

附带的 Python 脚本在本地处理文件，不需要联网。设计资源库中的外部链接由你或助手按需访问。

</details>

<details>
<summary><strong>如何卸载？</strong></summary>

删除安装时创建的 `ui-engineering` 软链接即可。如果曾运行文档生成工具，可以按需删除它在项目中创建的文件。项目代码的改动需要通过版本控制或其他备份方式恢复。

</details>

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&amp;logo=x&amp;logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
