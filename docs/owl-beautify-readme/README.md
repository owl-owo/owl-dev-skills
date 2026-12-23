# owl-beautify-readme 中文阅读目录

这个 Skill 可重构 GitHub README，也可单独制作首屏主视觉（Hero）、章节标题、流程图、徽章及经确认的 GIF。Markdown 承载正文和命令，SVG 负责可复现的布局，PNG/WebP 承载截图和混合合成图。

本目录用于人工阅读。CC Switch 的扫描入口位于仓库的 `skills/`，英文运行时文件没有指向本目录的引用。规则或示例更新时，先修改英文原件，再同步对应译本。

| 文件 | 阅读内容 |
| --- | --- |
| [guide-zh.md](guide-zh.md) | 工作模式、人工确认点、九步流程、验收标准与调用示例 |
| [内容架构](references/content-architecture.md) | 首屏三问、信息顺序和文案删减 |
| [视觉方向](references/visual-direction.md) | 从项目语义推导配色、字体、母题与构图 |
| [项目原生主视觉](references/project-native-hero.md) | 首屏信息结构、构图和真实证据的摆放 |
| [GitHub README 画布](references/github-readme-canvas.md) | 嵌入格式、屏幕尺寸、可访问性和平台限制 |
| [SVG 制作](references/svg-production.md) | 画布、字号换算、组件示例与渲染验收 |
| [混合 SVG 合成](references/hybrid-svg-production.md) | 生图、透明主体、发布格式和源文件 |
| [GIF 动效](references/motion-production.md) | 动效确认、参数、JSON 示例、编码和验收 |
| [抠图与合成脚本](scripts/hybrid.md) | 本地抠图与 PNG/WebP 合成 |
| [README 审计脚本](scripts/audit_readme.md) | 调用方式、检查项和退出码 |
| [GIF 渲染脚本](scripts/render_motion_gif.md) | 依赖、参数和输出 |
| [Codex 界面配置](agents/openai.md) | 显示名称、简介和默认调用提示的中文对照 |

改编自 [oil-oil/beautify-github-readme](https://github.com/oil-oil/beautify-github-readme)。
