# owl-dev-skills

<img src="./assets/readme/hero.svg" width="100%" alt="owl-dev-skills 开发技能示例：owl-analyze 和 owl-beautify-readme">

面向软件开发的 Agent Skills 集合。按需安装 Skill，让 Agent 帮你分析技术问题、评估方案、优化文本提示词、规划学习与复盘练习，或把 GitHub README 写清楚并制作配图。

## 选一个 Skill

| Skill | 状态 | 适用任务 | 中文指南 |
| --- | --- | --- | --- |
| [`owl-analyze`](./skills/owl-analyze/SKILL.md) | Ready | 从第一性原理分析需求、方案和故障，核对关键假设，给出可行的替代方案 | [阅读指南](./docs/owl-analyze/README.md) |
| [`owl-beautify-readme`](./skills/owl-beautify-readme/SKILL.md) | Ready | 审计或改版 GitHub README，制作 SVG、混合合成图或 GIF | [阅读指南](./docs/owl-beautify-readme/README.md) |
| [`owl-learn`](./skills/owl-learn/SKILL.md) | Ready | 规划学习路线，用具体案例引导自主练习，根据结果纠偏并接续进度 | [阅读指南](./docs/owl-learn/README.md) |
| [`owl-prompt`](./skills/owl-prompt/SKILL.md) | Ready | 优化对话或 TXT 中的提示词，按需明确目标、职责和边界 | [阅读指南](./docs/owl-prompt/README.md) |

## 安装与使用

1. 在 **CC Switch → Skills → 仓库** 中添加 `https://github.com/owl-owo/owl-dev-skills`。
2. 选择 Claude Code、Codex 或 Antigravity 等目标客户端，安装需要的 Skill。
3. 在客户端的新会话中按名称调用 Skill，并说明要完成的任务。

例如，可以说「使用 `owl-analyze` 评估这两个重构方案，指出需要验证的关键假设」，也可以说「使用 `owl-beautify-readme` 优化当前仓库的 README」。

## 与 ai-engineering-rail 配合

**owl-dev-skills** 提供具体任务的做法，例如分析方案和制作项目文档。**ai-engineering-rail** 提供跨项目的研发流程，包括规划、执行、评审、质量门禁和提交规范。可以单独使用 owl Skills，也可以在 Rail 的研发流程中按需调用它们。 [ai-engineering-rail](https://github.com/owl-owo/ai-engineering-rail)

新增 Skill 的目录与索引约定见 [仓库指南](./AGENTS.md)。
