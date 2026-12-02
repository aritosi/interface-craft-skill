# 设计系统与 token

目标：所有页面从同一套变量取值。改一次主题，全站一致。

## 三层 token

1. **primitive（原始值）**：`--gray-50…950`、`--blue-500`、`--space-4`、`--radius-2`、`--font-size-3`。只描述数值，不含语义。
2. **semantic（语义）**：`--color-bg`、`--color-surface`、`--color-text`、`--color-text-muted`、`--color-border`、`--color-accent`、`--color-danger`、`--color-success`、`--color-focus`。组件只允许引用这一层。
3. **component（组件级）**：`--button-bg`、`--card-radius`、`--nav-height`。只在组件确实需要偏离语义层时新增，并注明原因。

判断标准：组件里出现 `#hex`、`rgba()`、`12px`、`cubic-bezier(...)` 这类字面量，就是漏了 token。

## 必需的分组

| 组 | 说明 | 建议尺度 |
|---|---|---|
| 颜色 | 背景/表面/文字/边框/强调/状态 + 深色映射 | 语义名，不按颜色命名 |
| 字体 | 字族、字号、字重、行高、字距 | 8 级以内，行高 1.2–1.6 |
| 间距 | margin/padding/gap 统一取同一比例 | 4 基数：4/8/12/16/24/32/48/64 |
| 圆角 | 同一元素类型只用一个档位 | 3–5 档，如 6/10/14/full |
| 阴影 | 与层级绑定，不随手加 | 2–3 档 + 焦点环 |
| 层级 | z-index 命名分层 | base<dropdown<sticky<overlay<modal<toast |
| 动效 | 时长分档 + 缓动 + 交错 | 见 `motion.md` |
| 交互状态 | hover/active/focus-visible/disabled/loading | 每种控件必须有 |
| 反馈 | 加载/空/错误/成功 | 每页必须覆盖 |
| 无障碍 | 焦点环、减弱动效、对比度、触控尺寸 | 见下 |

## 命名与文件

- 每个 token 只在一处定义：`tokens.css` / `theme.ts` / `Theme.kt` / `AppTheme.swift`，其余文件只引用。
- 深色模式用同一语义名切换 primitive，禁止写 `.dark .card { color: #fff }` 式补丁。
- 平台差异（Web/原生）不复制两套语义名；只换下层映射。
- 新增 token 必须同时更新 `DESIGN.md`，并说明解决什么问题。

## 无障碍与降级

- 焦点：`:focus-visible` 必须可见，2px 以上、与背景对比 ≥3:1；不要 `outline: none` 了事。
- 减弱动效：`@media (prefers-reduced-motion: reduce)` 下位移/缩放归零，保留 ≤120ms 透明度或直接切换；JS 侧读 `matchMedia('(prefers-reduced-motion: reduce)')`，Motion 用 `useReducedMotion()`。
- 对比度：正文 ≥4.5:1，大字号 ≥3:1，图标/边框等非文本 ≥3:1；用 `check_contrast.py` 验证。
- 触控目标 ≥44×44（iOS）/48×48（Material）。
- 颜色不是唯一信息载体：错误、选中、状态要配图标或文字。
- 高对比模式：`@media (prefers-contrast: more)` 提高边框与文字对比。

## 收敛流程

1. `audit_ui.py` 取现况：散落颜色/圆角/间距/z-index/时长的数量与位置。
2. 按“出现频率 × 影响面”排序，把散落值映射到最近档位；只保留有语义差异的档位。
3. 一次只改一类 token，改完跑界面回归（深浅色 + 移动/桌面）。
4. 在 `docs/design-decisions.md` 记录：删了哪些值、为什么、影响了哪些页面。
5. 加约束防回流：CI 里跑 `audit_ui.py --fail-on high`，或 lint 规则禁止组件内字面量。

## 反模式

- 颜色按色相命名（`--purple-2`）而不是按用途。
- 同一圆角出现 6/7/8/10/12/16。
- 用透明叠加层伪造表面色导致深色模式错乱。
- 组件内 `style={{ padding: 13 }}` 绕过间距尺度。
- 全局 `transition: all 200ms`（动画一切属性，含布局）。
- 只有静态稿、没有 hover/active/focus/disabled/loading 状态。
