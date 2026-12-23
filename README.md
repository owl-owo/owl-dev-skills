# owl-dev-skills

个人**软件开发相关**的 **Agent Skills** 集合仓库（纯 `SKILL.md` 规范，无自定义安装器与运行时依赖），通过 **CC Switch** 按需勾选安装到 Antigravity / Claude Code / Codex CLI 等工具。

---

## Skills 分类总表

### 思维与分析

| Skill | 状态 | 说明 |
| :--- | :--- | :--- |
| [`owl-analyze`](./skills/owl-analyze/SKILL.md) | `Ready` | 基于第一性原理理性、客观剖析问题、需求与技术方案，剥离假设并给出最简替代解（[中文说明](./docs/owl-analyze/README.md)） |

### 文档与表达

| Skill | 状态 | 说明 |
| :--- | :--- | :--- |
| [`owl-beautify-readme`](./skills/owl-beautify-readme/SKILL.md) | `Ready` | 重构 GitHub README，或制作 SVG、混合合成图与可选 GIF（[中文说明](./docs/owl-beautify-readme/README.md)） |

---

## 目录设计原则

* **物理单层扁平**：所有 Skill 位于 `skills/owl-<name>/SKILL.md`，100% 兼容 CC Switch 与开放 Agent Skills 自动扫描。
* **统一 `owl-` 前缀**：一眼区分个人私有 Skill 与团队底座（`rail-*`）及社区第三方 Skill，彻底避免重名覆盖。
* **中文阅读文档**：统一以 `docs/<skill>/README.md` 为入口。单文件 Skill 可在入口写完说明，多文件 Skill 由入口列出大纲和各文件的中文译本。CC Switch 扫描 `skills/`，运行时文件不链接中文说明。
* **渐进式披露**：单个 Skill 保持 `SKILL.md` 精简，大段规则清单按需放入同目录 `references/`，确定性辅助脚本放入 `scripts/`，静态素材放入 `assets/`（不建空目录）。

---

## 使用方式（CC Switch）

1. 在 **CC Switch** 的 Skills 管理页添加本仓库地址：`https://github.com/owl-owo/owl-dev-skills`（扫描子目录 `skills`）。
2. 按需勾选状态为 `Ready` 的 Skill 一键启用到目标 AI 工具。

---

## 如何扩展（新增一个 Skill）

1. **新建目录**：在 `skills/` 下创建 `skills/owl-<name>/SKILL.md`，在顶部编写 YAML frontmatter（`name` 须以 `owl-` 开头且与目录名完全一致，填写清晰的 `description`）。
2. **登记索引**：在本 `README.md` 对应分类表中添加一行链接与状态（`WIP` 或 `Ready`）。
3. **运行校验**：
   ```bash
   python3 scripts/validate.py
   ```
   校验通过后提交即可，在 CC Switch 中刷新列表便可看到新 Skill。
