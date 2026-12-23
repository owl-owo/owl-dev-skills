# SVG 图层动效渲染脚本

[Python 原件](../../../skills/owl-beautify-readme/scripts/render_motion_gif.py)

脚本从带稳定 `id` 的 SVG 提取图层，根据 JSON 规格渲染帧并编码 GIF。需要 Python 和 Pillow、`ffmpeg`、`rsvg-convert` 或 macOS `sips`。节奏、JSON 示例、透明轮廓及发布验收见 [GIF 动效](../references/motion-production.md)。

```bash
python3 /path/to/skill/scripts/render_motion_gif.py \
  assets/readme/hero.svg \
  assets/readme/hero.gif \
  --spec assets/readme/hero-motion.json
```

输入依次为 SVG、输出 GIF 路径及必填的 `--spec` JSON 文件。调试时可加 `--keep-frames /tmp/readme-motion-frames`，指定目录必须尚未创建或为空。

JSON 可指定 `reveals` 和 `layers`，每个动画元素的 `id` 必须唯一。脚本默认宽 `1200`、`30 FPS`、时长 `5 秒`、`192` 色、`dither: none`、`transparent_color: "#ff00ff"`、`alpha_threshold: 128`、`clip_to_base_alpha: false`，目标体积字段 `max_size_mb` 默认为 `2.0`。FPS 支持 `1–60`、颜色数支持 `2–256`，宽度和时长均需为正。
