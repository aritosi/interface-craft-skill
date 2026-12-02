# 交互动效规范

## 四条原则

### 1. 空间连续性
- 共享元素用稳定 ID 匹配（列表项 key、`view-transition-name`、`layoutId`、`sharedElement`），返回/关闭沿原路径可逆。
- 位置、尺寸、圆角、层级连续插值；不要先消失再出现。
- 首尾帧必须等于真实静止状态（含滚动位置、边距、安全区）。
- 关闭/取消时反向播放，且可被新操作打断。

### 2. 内容过渡
- 旧内容在位移前 25%–35% 内退场；新内容在位移完成 45%–55% 后入场（或交叉淡入但错开）。
- 共享标题/图片优先连续变形，而不是淡入淡出。
- 注意层叠：展开层在源卡片之上、目标页之下，避免重影/穿透。
- 新旧内容尺寸差异大时先定容器尺寸，避免文字回流导致跳动。

### 3. 手势
- 拖拽/侧滑返回/下拉关闭实时跟手（`transform` 跟随，不用 CSS 过渡）。
- 释放后继承速度与方向：用速度估算目标位移（`velocity × 系数`），不要固定时长。
- 支持打断、反转、中途接管；动画中不锁输入。
- 阈值明确：位移 >30% 或速度超过阈值才完成，否则回弹。
- 移动端在完成/临界点用系统触觉（iOS `UIImpactFeedbackGenerator`，Android `HapticFeedback`）。

### 4. 渲染性能
- Web 只动 `transform` / `opacity`；避免 `width/height/top/left/margin` 过渡（触发布局）。
- 避免 `transition: all`；显式列属性。
- 不做持续滚动重绘：滚动监听用 `requestAnimationFrame` 或 CSS `animation-timeline` / `ScrollTimeline`，必要时 `will-change` 只在动画期间加。
- `filter: blur()`、`backdrop-filter`、大阴影、多层透明是高成本项：限制面积与数量，必要时降级为半透明纯色。
- 列表动画只动可见项；大量条目用虚拟化。
- 目标：设备原生刷新率下稳定帧时间（60Hz 16.7ms / 120Hz 8.3ms），用 DevTools Performance 或 Xcode Instruments 实测。

## 参数

| 类型 | 时长 | 备注 |
|---|---|---|
| 点击反馈 | 80–150ms | 高频，宁短勿长 |
| 淡入淡出 | 120–200ms | 状态提示 |
| 局部状态切换 | 150–250ms | 选中、展开细节 |
| 列表重排 | 200–350ms | 位移 + 淡入 |
| 标签切换 | 200–350ms | 指示器连续移动 |
| 菜单/弹窗/抽屉 | 250–400ms | 位置可逆 |
| 页面导航 | 300–450ms | 共享元素取上限 |
| 共享元素展开 | 400–600ms | 卡片→详情 |
| 列表交错 | 20–40ms/项 | 超过 8 项截断 |

- 展开/收起：`cubic-bezier(.32, .72, 0, 1)`；退出可用 `cubic-bezier(.4, 0, 1, 1)`。
- 标准缓动：`cubic-bezier(.2, 0, 0, 1)`；避免 `linear` 用于界面位移。
- 桌面端时长 = 移动端 60%–80%；窗口缩放/断点切换不加转场。
- 所有值集中在 token，组件只引用；用 `motion_tool.py tokens` 生成，`motion_tool.py check` 校验。

## 平台 API（实现前查对应版本文档）

| 平台 | 转场/共享元素 | 手势/中断 | 减弱动效 |
|---|---|---|---|
| Web | View Transitions API（`startViewTransition`、`view-transition-name`）、FLIP | Pointer Events + `setPointerCapture` | `prefers-reduced-motion` |
| React | Motion：`layout`、`layoutId`、`AnimatePresence` | `useMotionValue` + drag | `useReducedMotion()` |
| Vue | `<Transition>` / `<TransitionGroup>` + `move` 类 | 原生事件 + 过渡钩子 | CSS 媒体查询 |
| Svelte | `flip`、`crossfade`（`svelte/animate`） | 原生事件 | CSS 媒体查询 |
| SwiftUI | `matchedGeometryEffect`、`matchedTransitionSource`、`.navigationTransition(.zoom(sourceID:in:))`（iOS 18+） | `DragGesture` + `.interactiveDismissDisabled` | `@Environment(\.accessibilityReduceMotion)` |
| UIKit | 自定义 `UIViewControllerAnimatedTransitioning` + `UIPercentDrivenInteractiveTransition`、`UIViewPropertyAnimator` | 手势驱动转场 | `UIAccessibility.isReduceMotionEnabled` |
| Android | `SharedTransitionLayout` + `Modifier.sharedElement`、`Modifier.animateItem()`、Predictive Back | `Animatable` + 手势 | `Settings.Global.ANIMATOR_DURATION_SCALE` / Compose 动画缩放 |
| Flutter | `Hero`、`OpenContainer`、`AnimatedList` | `GestureDetector` + `AnimationController` | `MediaQuery.disableAnimations` |

## 时序模板

**卡片展开（共享元素）**
1. 记录源卡片 rect/圆角；目标页先渲染但透明、不可交互。
2. 250–400ms 把容器几何 morph 到目标位置；同时源卡片内容 0–30% 淡出。
3. 目标内容 50% 起分段淡入（标题先、正文后）。
4. 关闭反向；快速返回时从当前插值状态继续，不重头播。

**标签切换**
- 指示器用 `layoutId` / `transform` 连续移动；内容按方向位移 ±8–16px + 淡入，200–250ms；不重置滚动位置除非语义要求。

**列表重排**
- key 稳定；FLIP/`layout` 自动计算旧→新坐标；200–300ms；新增项淡入 + 位移，删除项先淡出再让位。

**滚动联动**
- 顶栏高度/阴影/标题字号随滚动线性或弹簧映射，取 `scrollY` 归一化值；在 `rAF` 内写 `transform`，不要读布局属性形成抖动。

**加载**
- 骨架屏尺寸必须等于最终布局；切换时只做透明度，不做尺寸动画，避免回弹。

## 动画自检

- 慢放 0.25× 看首尾帧是否与静止态一致。
- 连点 10 次、切换中途返回、手势中途反向：无卡死、无残影、无错位。
- 断网/慢网：骨架屏与占位不塌陷。
- 弱设备（CPU 降速 4×）跑一遍，帧时间不超预算。
- `prefers-reduced-motion` 下功能完整、无位移。
