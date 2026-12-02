# 设计工程规则（Agent）

- 改 UI 前先读 `DESIGN.md`、`docs/motion-guidelines.md`、`docs/design-decisions.md`。
- 保留现有功能、业务逻辑与数据结构；只改视觉/交互/性能。
- 复用现有组件与 token；禁止在组件内新增颜色、时长、圆角字面量。
- 禁止 `transition: all` 与对 `width/height/top/left/margin` 做过渡。
- 新增动效必须包含 `prefers-reduced-motion` 降级。
- 参考案例记录进 `docs/design-decisions.md`，不得复制品牌资产。
- 完成前：真实运行界面，覆盖快速连点、中途返回、深浅色、长文本、空列表。
- 汇报：改动文件、解决的问题、验证方式、遗留风险。

## 常用命令

```bash
python ~/.agents/skills/interface-craft-skill/scripts/audit_ui.py . --fail-on high
python ~/.agents/skills/interface-craft-skill/scripts/check_contrast.py --palette <tokens.json> --on "#ffffff"
python ~/.agents/skills/interface-craft-skill/scripts/motion_tool.py check --tokens <tokens.css>
```
