# README 图片审计脚本

[Python 原件](../../../skills/owl-beautify-readme/scripts/audit_readme.py)

只需要 Python 3 标准库。从 Skill 目录运行，参数是待审计的 README。

```bash
python3 scripts/audit_readme.py /path/to/repository/README.md
```

脚本收集 Markdown 图片和 HTML `<img>` 的引用，检查 HTML 图片的 alt，并以 README 所在目录解析本地路径。HTTP(S)、数据 URI 和页面锚点跳过本地文件检查。本地 SVG 会额外检查 XML 结构、`viewBox`、`<title>`、`<script>` 和 `foreignObject`。渲染预览用于检查实际可读性和对比度。

退出码 `0` 表示通过，`1` 表示发现问题，`2` 表示参数错误或 README 不存在。
