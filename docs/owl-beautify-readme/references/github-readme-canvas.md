# GitHub README 画布

[英文原件](../../../skills/owl-beautify-readme/references/github-readme-canvas.md)

## 稳定的组成块

使用 Markdown、表格、链接、代码块、折叠详情和本地图片。HTML 用于简单对齐与图片尺寸。GitHub 可播放 GIF。SVG 内嵌动画不会播放，每个动画保留静态 SVG 源和备用图。制作前阅读 [GIF 动效](motion-production.md)。

```html
<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="Project name and plain-language value">
</p>
```

混合合成发布已经渲染的 PNG/WebP，避免依赖 SVG 内的栅格引用。

```html
<p align="center">
  <img src="./assets/readme/hero.png" width="100%" alt="Project name and plain-language value">
</p>
```

## SVG 默认规格

- 全宽模块使用宽 `1200` 单位的 `viewBox`。主视觉高 `300–420`，章节横幅高 `120–170`，图解高 `320–760`。
- 重要模块提供 `<title>` 和 `<desc>`，使用 `-apple-system`、`BlinkMacSystemFont`、`Segoe UI`、`PingFang SC`、`sans-serif` 等系统字体。
- 全宽桌面验收以 `900` CSS 像素为参考。图中关键信息至少 `20` SVG 单位（约 `15px`），辅助标签至少 `18`（约 `13.5px`），章节标题至少 `40`（约 `30px`）。小于 `18` 的文字只放非必要元信息或装饰。
- 保持 `rx` 一致，重要内容远离画布边缘。

## SVG 兼容性

避免依赖 `<script>`、`foreignObject`、外部样式表或网络字体、必需的悬停和动画、嵌入 SVG 的远程图片，以及范围过大或浑浊的阴影滤镜。使用路径、形状、文本、图案、渐变、裁剪路径和简单变换。

## 响应式预览

GitHub 等比缩放整张图。在 `900px` 和 `360px` 预览全宽素材。手机上标签过小就简化或拆分图形，并把完整说明保留在 Markdown。避免用多列 Markdown 表格装长段落。全宽图板可以分栏，前提是图内字号足够。

## 素材组织

```text
assets/readme/
├── hero.svg
├── hero.png
├── hero.gif
├── showcase.png
├── section-*.svg
├── workflow.svg
└── source/
    ├── hero-layout.svg
    ├── hero-subject.png
    └── hero-prompt.txt
```

用小写连字符命名。发布前去掉废弃版本，用户要求保留探索稿时除外。

## 可访问性和可信度

用替代文本说明图片用途，安装命令和关键步骤保留在正文。用真实输出，概念图明确标注。检查深浅两种页面背景下的可读性，全宽 SVG 可自带背景。
