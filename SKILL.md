---
name: interface-craft-skill
description: 前端 / 应用 / 程序的设计工程规范：在现有项目上做 UI 与动效改造、共享元素转场、交互审计、设计系统与 token 维护、跨平台实现选型、消除模板化 AI 设计。用于“页面跳变/闪烁/卡顿/操作割裂”“动效怎么做”“统一设计风格”“UI 审计/走查”“选动效库”“Web/React/Vue/Svelte/iOS/Android/Flutter 转场实现”等任务；新建单个页面纯视觉美化优先用 frontend-design。
---

# UI 工程设计（设计工程）

把“看起来更好”变成可审计、可复现、可回退的改动。判断留在模型/人，测量交给脚本。

## 适用与不适用

适用：现有项目 UI/UX 优化、动效连续性、页面转场、交互审计、设计系统建立与收敛、跨平台实现选型、去 AI 味。

不适用：只要求生成一张新页面视觉稿（→ `frontend-design`）；纯业务逻辑/后端；游戏内 UI（→ `game-ui-*`）。

## 硬约束（先读）

1. 保留现有功能、业务逻辑、数据结构；不因视觉改动改接口。
2. 复用现有组件、主题变量、动画系统、平台原生 API。不为用某个参考组件而换框架。
3. 新增依赖需确认；集中管理 token，禁止在组件里新增硬编码时长/缓动/语义色。
4. 不做无意义渐变、发光、毛玻璃、装饰动画和模板化卡片网格。
5. 涉及整体视觉方向、全局导航、新依赖的改动，先给方案再动手。
6. 验收必须真实运行：无白屏/闪烁/跳帧/重影/穿透；减弱动效、深色模式、极端内容、快速连点、手势中断都要测。

## 脚本（机械部分，直接用）

脚本只做确定性测量与生成，不做审美判断。全部仅依赖 Python 3.9+ 标准库。

| 命令 | 用途 |
|---|---|
| `python scripts/audit_ui.py <paths> [--json] [--fail-on high]` | 扫描设计系统漂移、动效反模式、渲染性能风险，输出按严重度排序的清单 |
| `python scripts/check_contrast.py --pair "#111:#fff" --pair "#8a8a8a:#fff"` | WCAG 对比度校验；`--suggest` 给出达标色；`--palette tokens.json --on "#fff"` 批量 |
| `python scripts/motion_tool.py tokens [--format css\|json]` | 生成统一动效 token（时长分档 + 缓动 + 交错间隔），直接粘进设计系统 |
| `python scripts/motion_tool.py spring --preset snappy [--format css\|js\|swift\|compose]` | 由刚度/阻尼推导过冲、稳定时间，生成 CSS `linear()`、Motion、SwiftUI、Compose 代码 |
| `python scripts/motion_tool.py check --tokens <tokens.json\|tokens.css>` | 校验时长是否落在参考区间、缓动是否重复散落 |
| `python scripts/design_resources.py --task page-transition --platform web` | 按任务/平台检索参考资源（避免把整份资源库读进上下文） |
| `python scripts/init_design_docs.py --project . --stack react` | 生成 `DESIGN.md`、`docs/motion-guidelines.md`、`docs/design-resources.md`、`docs/design-decisions.md` |

脚本路径相对本 skill 目录。先 `--help` 看完整参数，再调用。

## 工作流

### 1. 审计（先测量，后判断）

1. 读项目的 `AGENTS.md`、`DESIGN.md`、`docs/motion-guidelines.md`、现有 token / 主题文件。
2. 跑 `audit_ui.py`，拿到事实：布局属性过渡、散落时长、颜色/圆角/间距/z-index 发散、缺失 `prefers-reduced-motion`、缺失 `:focus-visible`、内联样式、无限动画、高成本模糊。
3. 人工补齐脚本测不到的部分：视觉一致性、层级、真实交互流程、平台习惯（见 `references/audit.md`）。
4. 输出**最多 10 项**优先优化项，每项字段：问题、位置、原因、参考方案、涉及文件、成本、风险。不要列 30 条噪音。

### 2. 调研（按需，不全量）

1. `design_resources.py --task <task>` 只为当前问题取 2–4 个资源，取 3–5 个真实上线案例。
2. 优先官方文档 / `llms.txt` / `DESIGN.md` / 可复制源码；先读版本对应的官方 API，再写代码。
3. 提取原理与参数，不照搬品牌资产；不可访问就如实说明，不编造组件 API。

### 3. 实施

1. 先建/收敛设计系统与动效 token（用 `motion_tool.py tokens` 起步），再逐项改。
2. 顺序：高频 → 高价值 → 低风险；一次一项，改完立即在真实界面验证。
3. 转场与手势遵循 `references/motion.md` 的空间连续性/内容过渡/手势规则。
4. 平台方案查 `references/platforms.md`，只选一套主路径 + 降级。

### 4. 验收

按 `references/audit.md` 的验收清单逐条过：白屏/闪烁/跳帧/重影、层级、快速连点与中途返回、手势取消与反转、长文本/缺图/空列表、深浅色、`prefers-reduced-motion`、键盘与读屏、原有测试。汇报：改动文件、解决的问题、测试结果、遗留问题。

## 动效参考参数（全局一份，禁止各处硬编码）

| 类型 | 时长 | 类型 | 时长 |
|---|---|---|---|
| 点击反馈 | 80–150ms | 菜单/弹窗/抽屉 | 250–400ms |
| 淡入淡出 | 120–200ms | 页面导航 | 300–450ms |
| 局部状态切换 | 150–250ms | 共享元素展开 | 400–600ms |
| 列表重排 | 200–350ms | 列表交错间隔 | 20–40ms |
| 标签切换 | 200–350ms | | |

- 展开/收起曲线：`cubic-bezier(.32, .72, 0, 1)`；优先平台弹簧。
- 内容过渡：旧内容在位移前 25%–35% 退出，新内容在位移完成 45%–55% 后进入。
- 桌面端时长取移动端 60%–80%；窗口缩放/响应式断点切换不加转场。

## 按需阅读

- `references/design-system.md`：token 分类、命名、尺度、语义色、深浅色、降级。
- `references/motion.md`：空间连续性、内容过渡、手势、性能、参数与平台 API。
- `references/platforms.md`：Web/React/Vue/Svelte/SwiftUI/UIKit/Android/Flutter/Electron 具体方案与坑。
- `references/audit.md`：审计项、10 项输出格式、验收清单、去 AI 味清单。

## 不可脚本化的部分（不要试图自动化）

- 审美方向、视觉层级、品牌气质、“像不像 AI 生成”的判定。
- 参考案例取舍、与产品定位的适配判断。
- 转场是否“自然”、手势手感、动效节奏的最终裁决。
- 是否引入依赖、是否接受重构风险、方案优先级排序。
- 视觉回归与真实设备帧率的主观确认（脚本只能给数据，不能替验收）。

脚本给出事实后，结论必须由你基于产品语境给出，并写清依据。

## 项目文件维护

- `AGENTS.md`：Agent 入口与执行规则（缺失时用 `init_design_docs.py` 生成，已有则追加片段，不覆盖）。
- `DESIGN.md`：视觉设计系统（token、组件、状态）。
- `docs/motion-guidelines.md`：动效规范与参数。
- `docs/design-resources.md`：资源库（可按需重新生成）。
- `docs/design-decisions.md`：已采用/否决的案例与原因，避免重复推荐。
