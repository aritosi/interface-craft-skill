# 平台实现方案与坑

选型规则：项目现有技术栈 > 平台官方 API > 已有依赖 > 新依赖（需确认）。同一项目只保留一条主路径，并写清降级。

## Web（框架无关）

- **共享元素**：View Transitions API。`element.style.viewTransitionName = 'card-3'`，`document.startViewTransition(() => updateDOM())`；跨文档需 `@view-transition { navigation: auto }`。
  - 坑：同页只有唯一 `view-transition-name`；旧/新帧必须都渲染；Safari 支持滞后需降级；SPA 内需在状态更新回调里同步改 DOM。
  - 降级：FLIP（先 `getBoundingClientRect`，改 DOM，再用 `transform` 反向位移 + 过渡到 0）。
- **列表重排**：FLIP 或 CSS `transition-behavior: allow-discrete` + `@starting-style`（新元素入场）。
- **滚动联动**：`animation-timeline: scroll()` / `view()`，不支持时用 `IntersectionObserver` + `rAF`。
- **弹出层**：`<dialog>` + `::backdrop`、Popover API；注意焦点陷阱与 Esc。
- 只动 `transform/opacity`；`will-change` 只在动画期间；不要给 `body` 加全局 `transition: all`。

## React

- Motion（原 Framer Motion）：`layout` 自动 FLIP、`layoutId` 共享元素、`AnimatePresence` 处理卸载、`useReducedMotion`。
  - 坑：列表 key 必须稳定；`layout` 会读布局，滚动密集处慎用；`layoutId` 冲突会产生串场；`AnimatePresence` 需要直接子元素带 key。
- 弹簧：`transition={{ type: 'spring', stiffness, damping, mass }}`；时长型用 `duration` + `ease`。
- 状态切换动画不要触发重渲染风暴：动画值用 `MotionValue`，避免每帧 setState。
- 路由转场：优先浏览器 View Transitions，其次在路由边界包 AnimatePresence；不要给根布局加动画导致整树重排。

## Vue

- `<Transition>` 用于单元素进出（`name` + CSS 类或 JS 钩子）；`<TransitionGroup>` 用于列表，配 `move` 类做 FLIP。
  - 坑：`v-if`/`v-show` 行为不同；`mode="out-in"` 会串行等待，长动画会拖慢；列表 key 必须稳定。
- 共享元素可用 View Transitions API 或在 `onBeforeUpdate/onUpdated` 手写 FLIP。
- 动画参数放 `useMotionTokens()` 或 CSS 变量，禁止组件内写死。

## Svelte

- `flip`（`svelte/animate`）做列表重排；`crossfade` 做同 key 元素跨容器过渡；`transition:` 指令做进出。
- `{#key}` 强制重建需要过渡的块；`animate:flip={{ duration }}` 的 key 必须稳定。
- Svelte 5 runes 下过渡仍走编译器指令，不要手动操作 DOM 绕过。

## iOS SwiftUI

- 共享元素：`matchedGeometryEffect(id:in:)` + `@Namespace`；转场：`.navigationTransition(.zoom(sourceID:in:))`（iOS 18+）+ `.matchedTransitionSource(id:in:)`。
- 弹簧：`.spring(response:dampingFraction:blendDuration:)` 或 `.spring(duration:bounce:)`；不要用 `.easeInOut` 做导航。
- 手势：`DragGesture` 中更新 offset，`onEnded` 用预测终点（`predictedEndTranslation`）决定完成/回弹；`.animation(.interactiveSpring())` 让中断自然。
- 减弱动效：`@Environment(\.accessibilityReduceMotion)`，开启时改为淡入或直接切换。
- 返回手势与 `NavigationStack` 自定义转场可能冲突：优先系统返回；自定义时保留边缘手势。

## iOS UIKit

- 自定义转场：`UIViewControllerAnimatedTransitioning` + `UIPercentDrivenInteractiveTransition`；交互式返回用边缘 `UIScreenEdgePanGestureRecognizer`。
- 动画器用 `UIViewPropertyAnimator`，支持 `pauseAnimation` / `fractionComplete` 实现跟手与反转。
- 坑：转场期间 `viewDidAppear` 时序、`modalPresentationStyle`、安全区与键盘变化需单独处理。

## Android

- Compose：`SharedTransitionLayout` + `Modifier.sharedElement(rememberSharedContentState(key), animatedVisibilityScope)`；列表动画 `Modifier.animateItem()`（含位移/淡入）；导航用 Navigation Compose 的 `AnimatedContent`。
  - 坑：sharedElement 要求前后都在 `AnimatedVisibilityScope` 内；key 必须唯一且稳定。
- 返回：Predictive Back（`PredictiveBackHandler`）与系统手势对齐，不要拦截系统返回后自定义。
- 动画缩放：尊重系统关闭动画（`Settings.Global.ANIMATOR_DURATION_SCALE`）。
- 触觉：`HapticFeedbackType` / `Vibrator`，在完成阈值时触发一次。

## Flutter

- 共享元素：`Hero(tag:)`，tag 全局唯一；复杂场景用 `OpenContainer`（animations 包）做卡片→详情。
- 列表：`AnimatedList` / `AnimatedSwitcher`；大规模用 `SliverList` + 稳定 key。
- 手势：`AnimationController` + `GestureDetector`，用 `velocity` 决定 fling；`AnimationController.animateWith(SpringSimulation(...))` 继承速度。
- 减弱动效：`MediaQuery.disableAnimationsOf(context)`。

## Electron / Tauri

- 渲染层按 Web 方案；额外注意：
  - 窗口拖拽区（`-webkit-app-region: drag`）与点击区域冲突，按钮需 `no-drag`。
  - 无边框窗口的缩放/最大化动画由系统处理，不要自己缩放整个 `body`。
  - 主进程窗口尺寸变化会触发重排，断点切换不加转场。
  - 透明窗口 + `backdrop-filter` 在部分 GPU 上掉帧，提供纯色降级。
  - Tauri 的 WebView 版本随系统，View Transitions 需检测支持并降级。

## 通用坑

- 动画期间元素仍在布局流中 → 用 `position: fixed` + 记录 rect 脱离文档流。
- 圆角与 `overflow: hidden` 在 GPU 合成层可能失效 → 用 `clip-path` 或父层裁切。
- 安全区（刘海/手势条）参与转场计算，否则返回时跳动。
- 字体加载完成会改变行高 → `font-display: swap` + 预留尺寸，或 `size-adjust`。
- 图片未预载 → 展开动画开始前 `decode()` 目标图，否则中途掉帧/跳变。
