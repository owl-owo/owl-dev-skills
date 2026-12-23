# 制作 README SVG

[英文原件](../../../skills/owl-beautify-readme/references/svg-production.md)

SVG 适合确定性布局、字体、示意图和可放大的标题系统。生成栅格材料配合 SVG 布局时，读[混合合成](hybrid-svg-production.md)，默认发布渲染后的 PNG/WebP。动效保留可编辑 SVG，并按 [GIF 动效](motion-production.md) 生成播放版本。

## 画布与实际显示

主视觉从 `1200 × 300–420` 起步，章节标题 `1200 × 120–170`，示意图 `1200 × 320–760`。全宽图的 `viewBox` 宽 `1200` 单位，关键内容离边缘至少 `48–64` 单位。主视觉常用标题与证据约 58% 和 42% 的比例，视素材调整。

`实际字号 = SVG 字号 × 显示宽度 ÷ viewBox 宽度`。宽 `1200` 单位的图在 `900px` 内容列缩至 75%，`16` 单位的文字约为 `12px`。

| 用途 | SVG 字号 | 在 900px 下 |
| --- | ---: | ---: |
| 主视觉或项目标题 | `48+` | `36px+` |
| 章节标题 | `40+` | `30px+` |
| 图解或卡片关键信息 | `20+` | `15px+` |
| 辅助标签 | `18+` | `13.5px+` |
| 非必要元信息 | `16+` | `12px+` |

同比缩放画布和内容无法解决小字问题。增加字号比例、缩短标签、降低密度或拆图。另查 `360px` 手机预览，理解和使用项目所需信息保留在相邻 Markdown 与替代文本中。必须由图片承担时，用较高或窄的构图给文字留空间。

## 文件骨架
```svg
<svg xmlns="http://www.w3.org/2000/svg"
     width="1200" height="320" viewBox="0 0 1200 320"
     role="img" aria-labelledby="title desc">
  <title id="title">Repository name</title>
  <desc id="desc">Plain-language description of the visual.</desc>

  <defs>
    <!-- Add only patterns, gradients, or clips that the design needs. -->
  </defs>

  <rect width="1200" height="320" rx="26" fill="#050607"/>

  <g id="title-block" transform="translate(56 40)">
    <!-- category, name, description, metadata -->
  </g>

  <g id="project-proof" transform="translate(760 40)">
    <!-- real diagram, code, specimen, or project structure -->
  </g>
</svg>
```

给每组元素按职责命名，让文件可手工维护。

## 构建顺序

先画背景和主结构线，再放项目名与具体描述、实际项目素材、类别与元信息。到此已足够清晰就停，否则只补仍有必要的装饰。

## 字体和文本

使用系统字体。通用界面用 `-apple-system`、`BlinkMacSystemFont`、`Segoe UI`、`PingFang SC`、`sans-serif`。代码和元信息用 `ui-monospace`、`SFMono-Regular`、`Menlo`、`monospace`。编辑式或稳重风格合适时才考虑 `Georgia`、`Songti SC`、`serif`。先用大小和字重建立层级。

SVG 文本不会自动换行。每次重要文案变更后重新渲染，中英文和不同字体的实际宽度均需检查。

```svg
<text x="0" y="90">First line</text>
<text x="0" y="128">Second line</text>
```

## 绘制项目内容

用 `<rect>` 表示卡片、表格、终端、模块和设备，`<circle>` 表示节点、端口、状态和标记，`<path>` 画连接、曲线、流程和轮廓，`<g transform="…">` 组织可移动部件，仅在确有裁切时用 `<clipPath>`。简化真实架构、关系、代码、输出或界面。随机网格、圆点、光线和电路纹样容易抢占内容空间。

## 手写与布局引擎

小而紧凑、与主视觉深度融合的图可直接写坐标。关系密集且主要工作变成连线、分组和换行时，可使用现成且许可证和运行要求合适的图表引擎。保留语义 JSON 或其他源文件，使后续变化无需重算坐标。Skill 的默认流程仍可独立运行。

导出时用确定的项目配色与系统字体，关掉远程字体和外部资源，输出静态 SVG/PNG。检查 `<script>`、`foreignObject`、远程资源、文字裁切和可能被清洗的 CSS。重查 `900px` 与 `360px`。图表位于主视觉内时，布局引擎负责结构层，项目素材负责标题表达。

## 色彩与效果

先确定十六进制颜色。通常一个背景色、前景色、弱化色和一至两个强调色就够。渐变用于描述材质或纵深。叠放截图可用低透明度的错位形状，也可导出栅格合成图。避免重滤镜、重阴影和每模块重复的圆角卡片、纹样。

## 发布格式

文字、几何、图解、代码式图形保留 SVG。多截图、照片、生成图、复杂裁切合成或可能被 SVG 清洗移除的效果使用 PNG/WebP。标题与截图可合成一块栅格图。命令、链接、长说明放 Markdown。混合图保留 SVG 布局和透明主体，避免在发布的 SVG 里引用外部图片或嵌入过大的 Base64 数据。

## 嵌入与检查

```html
<p align="center">
  <img src="./assets/readme/hero.svg" width="100%"
       alt="Repository name and a plain-language description">
</p>
```

提供有意义的 alt，正文保留安装命令和关键指引。从 Skill 目录运行审计，并在 macOS 用 `sips` 预览。也可用浏览器、`rsvg-convert` 或其他 SVG 渲染器。

```bash
python3 scripts/audit_readme.py /path/to/repository/README.md
```

```bash
sips -s format png assets/readme/hero.svg --out /tmp/hero.png
```

逐图检查裁切、小字号、深浅模式对比、干扰项目名称的装饰、缺失的 `<title>`、`<desc>`、`viewBox` 或 alt，以及能否一眼看出素材属于该项目。每轮只改一项并重渲染，表达效果相同时保留更简单的版本。
