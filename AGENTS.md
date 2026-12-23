# owl-dev-skills 仓库路由（AGENTS.md）

> 个人软件开发相关 Agent Skills 集合仓库，遵循开放 Agent Skills 规范，通过 CC Switch 按需安装。

| 路径 | 职责 | 约束 |
| :--- | :--- | :--- |
| `skills/owl-<name>/SKILL.md` | 正式与在建 Skill 目录（供 CC Switch 扫描） | 严格单层扁平；`name` 须以 `owl-` 开头且与目录名一致 |
| `docs/owl-<name>/README.md` | 人类阅读用中文说明入口 | 单文件 Skill 使用一份说明，多文件 Skill 在入口列出大纲并链接逐文件译本。保持在 `skills/` 外，运行时文件不引用；中文文档不得命名为 `SKILL.md` |
| `scripts/validate.py` | 零第三方依赖 0-Token 静态校验器 | 仅用 Python 3 标准库 |
| `README.md` | 分类索引总表（含 `WIP`/`Ready` 状态）与扩展指南 | 增删 Skill 时须同步更新索引表链接 |

## 验收命令
- 全量静态自检：`python3 scripts/validate.py`
