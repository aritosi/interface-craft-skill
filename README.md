<p align="center">
  <img src="assets/banner.svg" alt="UI Engineering — design systems, motion continuity, cross-platform implementation" width="100%">
</p>

<p align="center">
  <strong>让界面改动的每一步都可测量、可复现、可回退。</strong><br>
  <sub>一个面向 AI agent 的前端 / 应用 / 程序设计工程 skill。</sub>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/skill-ui--engineering-5B8CFF?style=flat-square" alt="skill"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="python"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-3ED6C4?style=flat-square" alt="zero dependencies"></a>
  <a href="#跨平台实现"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20iOS%20%7C%20Android%20%7C%20Desktop-8A94A6?style=flat-square" alt="platforms"></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a>
</p>

---

> **一句话**：把「让界面更好看、更顺滑」从主观判断，变成 **审计 → 调研 → 实施 → 验收** 的可重复流程；能用脚本测量的部分交给脚本，需要产品语境的判断留给模型。

| 从这里开始 | 深入阅读 |
|---|---|
| [概览](#概览) · [为什么需要它](#为什么需要它) · [工作流](#工作流) | [脚本参考](#脚本参考) · [动效参数](#动效参数) · [跨平台实现](#跨平台实现) |
| [安装](#安装) · [快速开始](#快速开始) | [设计资源库](#设计资源库) · [能力边界](#能力边界) · [常见问题](#常见问题) |

## 概览

`ui-engineering` 是一个可以直接放进 agent skills 目录的工程规范 + 工具集。它不生成一套新设计，也不替你决定审美；它做三件事：

1. **测量现状**：扫描设计系统漂移、动效反模式、渲染性能风险与无障碍缺口，输出带文件行号的清单。
2. **约束改动**：保留业务逻辑与现有组件体系，先收敛 token，再逐项修改，每项都在真实界面验证。
3. **留下记录**：设计决策、参考来源、验收证据写进项目文件，避免重复讨论和回归。

它适用于 **Web 应用、SaaS、桌面端、iOS / Android / Flutter 应用** 的界面优化、动效实现、交互审计与设计系统维护。

| 它做什么 | 它不做什么 |
|---|---|
| 审计现有 UI 的跳变、闪烁、卡顿、层级错乱 | 不经确认就更换 UI 框架或引入新依赖 |
| 建立 / 收敛颜色、间距、圆角、层级、动效 token | 为「好看」牺牲业务逻辑或数据结构 |
| 生成共享元素、列表重排、弹层、手势的实现方案 | 复制其它产品的品牌资产或整站设计 |
| 校验对比度、时长区间、token 引用完整性 | 用脚本替代审美判断和真实设备验收 |
| 按任务检索少量高质量参考，而不是全量资源 | 把 100+ 个资源一次性塞进上下文 |

## 为什么需要它

界面问题通常不是「缺少一个组件」，而是三件事同时失控：

- **空间不连续**：元素先消失再出现，返回时跳回原位，卡片展开后层级穿透。
- **参数散落**：每个组件自己写 `200ms`、`#8b5cf6`、`border-radius: 7px`，改主题时到处漏。
- **验收靠感觉**：只在开发机上点一遍，没测快速连点、手势中断、深色模式、减弱动效。

脚本能可靠回答「有多少处、在哪里、偏离多少」；模型负责回答「哪些值得改、改成什么、风险多大」。这个 skill 把两者分开，避免让模型凭印象编造审计结论。

> [!NOTE]
> 所有脚本只做确定性测量与代码生成，不联网、不上传代码、不依赖第三方包。审计结果是事实清单，不是最终方案。

## 工作流

<p align="center">
  <img src="assets/workflow.svg" alt="Workflow: audit, research, implement, verify" width="100%">
</p>

| 阶段 | 输入 | 产物 | 停止条件 |
|---|---|---|---|
| **01<br>审&#8288;计** | 项目代码、`DESIGN.md`、现有 token | 最多 10 项优先优化项：位置、原因、方案、成本、风险 | 拿到可复现的问题清单 |
| **02<br>调&#8288;研** | 问题类型、平台 | 2–4 个资源、3–5 个真实案例、适配方案 | 方案能落到现有技术栈 |
| **03<br>实&#8288;施** | 已确认的方案 | token 收敛 + 逐项改动，每项单独验证 | 单项通过视觉与交互检查 |
| **04<br>验&#8288;收** | 真实运行环境 | 验收清单、证据、遗留风险 | 功能、动效、降级、回归全部通过 |

每一步都要求：**不做无目的全站扫描，不在未确认时改整体视觉方向，不把「下一步指引」当成自动执行**。

## 安装

仓库本身就是 skill 目录。克隆后链接到 agent 的 skills 根目录即可（以 `~/.agents/skills` + `~/.claude/skills` 为例，其它 agent 换成对应目录）：

```bash
git clone https://github.com/aritosi/ui-engineering.git
cd ui-engineering

mkdir -p ~/.agents/skills
ln -sfn "$PWD" ~/.agents/skills/ui-engineering
ln -sfn "$PWD" ~/.claude/skills/ui-engineering
```

新开一个会话后，skill 名称 `ui-engineering` 生效。

```text
ui-engineering/
├── SKILL.md                     # 入口：约束、流程、参数、脚本用法
├── references/
│   ├── design-system.md         # token 分层、尺度、深浅色、无障碍
│   ├── motion.md                # 空间连续性、内容过渡、手势、性能
│   ├── platforms.md             # 各平台实现路径与坑位
│   └── audit.md                 # 审计维度、方案格式、验收清单
├── scripts/                     # 5 个零依赖脚本
├── data/design_resources.json   # 116 个参考资源 + 28 类任务
├── assets/                      # 文档模板与配图
└── README*.md
```

## 快速开始

```bash
# 1. 扫描当前项目，按严重度列出问题
python scripts/audit_ui.py . --fail-on high

# 2. 校验文本与背景的对比度
python scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# 3. 生成一套统一动效 token
python scripts/motion_tool.py tokens > src/tokens.css
```

对 agent 直接说：

```text
审计这个页面的转场与滚动性能，先给 10 项以内的优化清单，不要直接改。
把卡片展开改成共享元素过渡，保留现有组件体系。
这套深色主题的正文对比度不够，按 WCAG AA 收敛配色。
```

> [!TIP]
> 先让 agent 读 `SKILL.md` 与项目里的 `DESIGN.md`，再开始改代码。没有 `DESIGN.md` 时，用 `init_design_docs.py` 生成一份再填。

## 脚本参考

### 1. UI 审计 `audit_ui.py`

一次扫描设计系统漂移、动效反模式、渲染成本与无障碍缺口。

```bash
python scripts/audit_ui.py . --fail-on high
python scripts/audit_ui.py src --json > audit.json
python scripts/audit_ui.py . --include 'src/**/*.css' --exclude '**/*.test.tsx'
```

| 参数 | 说明 |
|---|---|
| `paths...` | 文件或目录，默认 `.` |
| `--json` | 输出结构化 JSON（`rule / severity / title / fix / count / occurrences`） |
| `--include GLOB` | 只扫描匹配文件，可重复 |
| `--exclude GLOB` | 跳过匹配文件，可重复 |
| `--fail-on high\|medium\|low` | 存在该等级及以上问题时退出码为 1，适合 CI |

覆盖的检查：

| 类别 | 具体项 |
|---|---|
| 动效 | 布局属性过渡、`transition: all`、阴影/滤镜过渡、时长 >600ms、无限动画 |
| 设计系统 | 硬编码颜色、未定义 CSS 变量、圆角/间距/z-index 发散、`!important`、Tailwind 任意值 |
| 渲染成本 | `backdrop-filter` / `blur`、常驻 `will-change`、大 z-index 魔法数 |
| 无障碍 | 缺失 `prefers-reduced-motion`、缺失 `:focus-visible`、只有 `:focus` |
| 结构 | 内联样式、Swift `withAnimation` 未指定曲线 |

输出示例：

```text
# UI audit
扫描 35 个文件 | high 2 / medium 4 / low 4

| sev    | rule                    | count | 说明                               |
|--------|-------------------------|-------|------------------------------------|
| high   | transition-layout       | 2     | 对布局属性做过渡（触发布局/重排）   |
| high   | missing-reduced-motion  | 1     | 存在动画但未处理减弱动效            |
| medium | duration-slow           | 21    | 21 处时长 >600ms                    |
```

### 2. 对比度校验 `check_contrast.py`

按 WCAG 2 计算对比度，支持 alpha 合成与达标色建议。

```bash
python scripts/check_contrast.py "#111111:#ffffff"
python scripts/check_contrast.py --pair "#6b7280:#ffffff" --pair "#3b82f6:#0b1220" --suggest
python scripts/check_contrast.py --palette src/tokens.css --on "#ffffff" --include-name text
```

| 参数 | 说明 |
|---|---|
| `FG BG` 或 `FG:BG` | 位置参数，单对颜色 |
| `--pair FG:BG` | 多组校验，可重复 |
| `--palette FILE` | 从 JSON / CSS 读取颜色 token 批量校验 |
| `--on BG` | 为 palette 指定背景，可重复 |
| `--include-name / --exclude-name` | 按 token 名过滤 |
| `--level aa\|aaa\|ui` | 阈值 4.5 / 7 / 3 |
| `--suggest` | 对失败项给出同色相、可达标的替代色 |
| `--json` / `--no-fail` | 结构化输出 / 始终退出 0 |

支持的输入：`#rgb`、`#rgba`、`#rrggbb`、`#rrggbbaa`、`rgb()`、`rgba()`、`hsl()`、`hsla()`、常用命名色。

### 3. 动效工具 `motion_tool.py`

```bash
# 生成时长 / 缓动 / 交错 token（CSS 或 JSON）
python scripts/motion_tool.py tokens
python scripts/motion_tool.py tokens --format json --prefix motion-

# 由弹簧参数推导过冲、稳定时间，并生成平台代码
python scripts/motion_tool.py spring --preset snappy --format css
python scripts/motion_tool.py spring --stiffness 400 --damping 22 --format swift

# 校验 token 是否落在参考区间
python scripts/motion_tool.py check --tokens src/tokens.css
```

- 预设：`snappy`、`gentle`、`playful`、`bouncy`
- 输出格式：`css`（含采样后的 `linear()` 缓动）、`js`（Motion）、`swift`（SwiftUI）、`compose`、`flutter`
- `check` 会按变量名推断动画类型，报告超界时长与重复缓动

真实输出（`snappy`）：

```text
zeta (damping ratio) : 0.783
omega_n              : 22.36 rad/s
overshoot            : 1.9%
settle 2%            : 224ms
suggested duration   : 224ms
```

### 4. 资源检索 `design_resources.py`

把 116 个参考资源按任务、平台、关键词切片读取，不再全量塞进上下文。

```bash
python scripts/design_resources.py --task 页面转场 --platform web
python scripts/design_resources.py --task 图标 --limit 5
python scripts/design_resources.py --search shadcn
python scripts/design_resources.py --list-tasks
python scripts/design_resources.py --agent-only --task prompts
```

支持中文别名（`转场`、`配色`、`AI 味`、`iOS`、`深色`…）、`--category` 过滤、`--json` 输出。

### 5. 文档脚手架 `init_design_docs.py`

```bash
python scripts/init_design_docs.py --project . --stack react
python scripts/init_design_docs.py --project . --stack swiftui --platform ios
python scripts/init_design_docs.py --project . --dry-run
```

生成 `DESIGN.md`、`docs/motion-guidelines.md`、`docs/design-resources.md`、`docs/design-decisions.md`；`AGENTS.md` 仅在不存在时创建。默认不覆盖已有文件，`--force` 才重写。

## 动效参数

统一参数，组件只引用 token，禁止各处硬编码。

| 类型 | 时长 | 类型 | 时长 |
|---|---|---|---|
| 点击反馈 | 80–150ms | 菜单 / 弹窗 / 抽屉 | 250–400ms |
| 淡入淡出 | 120–200ms | 页面导航 | 300–450ms |
| 局部状态切换 | 150–250ms | 共享元素展开 | 400–600ms |
| 列表重排 | 200–350ms | 列表交错间隔 | 20–40ms |
| 标签切换 | 200–350ms | | |

- 展开 / 收起：`cubic-bezier(.32, .72, 0, 1)`；优先平台原生弹簧。
- 内容过渡：旧内容在位移前 25%–35% 退场，新内容在位移完成 45%–55% 后入场。
- 桌面端时长取移动端 60%–80%；窗口缩放和响应式断点切换不加转场。

> [!WARNING]
> 不要用 `transition: all`，也不要过渡 `width / height / top / left / margin`。这些是布局属性，会触发布局重排，移动端直接掉帧。

## 跨平台实现

| 平台 | 首选方案 | 备注 |
|---|---|---|
| Web | View Transitions API、FLIP | 不支持时降级 FLIP；只动 `transform` / `opacity` |
| React | Motion：`layout`、`layoutId`、`AnimatePresence` | 列表 key 必须稳定；`useReducedMotion()` |
| Vue | `<Transition>`、`<TransitionGroup>` + `move` | 列表 key 稳定；注意 `mode="out-in"` 的串行代价 |
| Svelte | `flip`、`crossfade` | 动画 key 与元素身份一致 |
| SwiftUI | `matchedGeometryEffect`、`.navigationTransition(.zoom(...))` | iOS 18+；尊重 Reduce Motion |
| UIKit | `UIViewPropertyAnimator` + `UIPercentDrivenInteractiveTransition` | 手势驱动转场，保留系统返回 |
| Android | `SharedTransitionLayout`、`Modifier.animateItem()` | 支持 Predictive Back |
| Flutter | `Hero`、`OpenContainer`、`AnimatedList` | tag 全局唯一；`MediaQuery.disableAnimations` |
| Electron / Tauri | Web 方案 + 运行环境降级 | 注意拖拽区、无边框窗口、WebView 版本 |

更细的 API、坑位与手势中断处理见 [`references/platforms.md`](references/platforms.md)。

## 设计资源库

| 类别 | 数量 | 代表资源 |
|---|---|---|
| 真实产品与流程 | 17 | Mobbin、Page Flows、Refero、60fps |
| 视觉与创意 | 17 | Awwwards、Recent、Land-book、Minimal Gallery |
| 动效与交互组件 | 14 | Motion Primitives、Magic UI、React Bits、Kinetics |
| 图标 / 配色 / 字体 | 13 | Iconify、Radix Colors、Coolors、Typewolf |
| Agent 提示词与规范 | 11 | 21st.dev、Kage、DESIGNmd、Refero Styles |
| 基础组件库 | 8 | shadcn/ui、Base UI、Radix UI、HeroUI |
| 动画引擎 | 8 | Motion、GSAP、Rive、Lottie |
| 页面区块 | 6 | Tailark、shadcnblocks、blocks.so |
| 官方平台规范 | 5 | Apple HIG、Material 3、Fluent 2 |
| 用户体验 | 3 | Laws of UX、Checklist Design、Growth.design |

使用规则：

- 每个问题只取 2–4 个资源，找 3–5 个真实上线案例。
- 优先官方文档、`llms.txt`、`DESIGN.md`、可复制源码。
- 提取原理与参数，不复制品牌资产；无法访问时如实说明，不编造 API。
- 采用与否记进 `docs/design-decisions.md`，避免重复推荐。

## 能力边界

以下部分**刻意不写脚本**，必须由模型结合产品语境判断：

- 审美方向、视觉层级、品牌气质，以及「像不像模板化 AI 设计」。
- 参考案例取舍，以及与产品定位的适配程度。
- 转场是否自然、手势手感、动效节奏的最终裁决。
- 是否引入依赖、是否接受重构风险、优化项优先级排序。
- 真实设备上的视觉与帧率确认（脚本只提供测量数据）。

脚本给出事实，结论仍要写清依据。

## 项目文档

skill 会为接入的项目维护一套最小文档集：

| 文件 | 作用 |
|---|---|
| `AGENTS.md` | Agent 工作入口与执行规则 |
| `DESIGN.md` | 视觉设计系统：token、组件、状态、禁止事项 |
| `docs/motion-guidelines.md` | 动效参数、实现映射、验收项 |
| `docs/design-resources.md` | 资源库快照（可重新生成） |
| `docs/design-decisions.md` | 已采用 / 否决的案例与原因 |

## 常见问题

<details>
<summary><strong>和 <code>frontend-design</code> 这类 skill 有什么区别？</strong></summary>
<br>
<code>frontend-design</code> 负责从零建立页面的视觉方向，强调差异化审美；<code>ui-engineering</code> 负责在现有项目上演进：审计、收敛、实现、验收。新页面纯视觉美化优先用前者；已有界面的改造、动效与一致性用后者。
</details>

<details>
<summary><strong>会不会改我的业务逻辑？</strong></summary>
<br>
不会。skill 的硬约束是保留功能、业务逻辑与数据结构，只改视觉、交互与性能相关代码；涉及整体视觉方向、导航或新依赖时必须先给出方案。
</details>

<details>
<summary><strong>需要 Node、浏览器或 Playwright 吗？</strong></summary>
<br>
不需要。5 个脚本只依赖 Python 3.9+ 标准库。视觉验收由 agent 在你的真实运行环境中完成。
</details>

<details>
<summary><strong>原生项目能用吗？</strong></summary>
<br>
可以。审计脚本会扫描 Swift / Kotlin / Dart 中的部分模式（如动画时长、<code>withAnimation</code>），跨平台实现与陷阱在 <code>references/platforms.md</code>；<code>motion_tool.py spring</code> 直接输出 SwiftUI、Compose、Flutter 代码。
</details>

<details>
<summary><strong>脚本会联网或上传代码吗？</strong></summary>
<br>
不会。所有处理本地完成，没有网络请求、遥测或第三方依赖。资源库只是本地 JSON，点击链接是否访问由你决定。
</details>

<details>
<summary><strong>如何卸载或回滚？</strong></summary>
<br>
删除 skills 目录下的软链接即可；项目侧只新增文档文件，删掉对应文件即可完全还原。
</details>

## 环境与安全

- Python 3.9+，无第三方依赖；macOS / Linux / Windows 均可运行。
- 所有脚本通过 `--help` 提供完整参数说明。
- 不执行项目代码，不修改文件（`init_design_docs.py` 除外，且默认不覆盖）。
- 第三方设计资源、字体、图标与代码请分别遵守其许可证。

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&logo=x&logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
