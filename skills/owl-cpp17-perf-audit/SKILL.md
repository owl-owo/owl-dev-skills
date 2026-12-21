---
name: owl-cpp17-perf-audit
description: >-
  [WIP Placeholder] Audit C++ codebases for missed C++17 performance idioms,
  zero-overhead abstractions, and modern optimization opportunities.
---

# C++17 性能优势写法检查（owl-cpp17-perf-audit）

> **状态**：`WIP`（占位目录，待后续补充检查清单与可选预扫脚本）

## 规划方向

- 检查项目是否充分利用 C++17 带来的性能优势写法（如 `std::string_view`、`if constexpr`、结构化绑定、保证复制消除、`std::optional` / `std::variant`、`try_emplace`、`std::filesystem` 等）。
- 区分真正热路径收益与过度优化，输出带 `file:line` 与前后对比的改造建议。
