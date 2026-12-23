# 抠图与合成

[英文工作流](../../../skills/owl-beautify-readme/references/hybrid-svg-production.md)

需要新图片时，使用当前 Agent 环境提供的生图工具。抠图与合成使用随包脚本，需要 Python 3 和 Pillow，合成还需要 `rsvg-convert`。

```bash
python3 scripts/prepare_subject.py /project/source.png /project/subject.png --key '#00ff00'
python3 scripts/compose_hero.py /project/layout.svg /project/subject.png /project/hero.png
```

SVG 布局须包含唯一的 `<image id="hero-subject">`，并设置位置与尺寸。合成支持 PNG 和 WebP。布局中的其他本地栅格图片以布局所在目录为基准解析，文件缺失或引用远程图片时会报错。输出路径不能与输入文件相同，保留原始布局和素材。抠图不传 `--key` 时保留图片原有 Alpha。色键适用于纯色背景及硬边主体，需目视检查发丝和透明材质。
