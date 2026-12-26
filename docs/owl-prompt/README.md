# owl-prompt（通用提示词优化）

[查看英文运行文件](../../skills/owl-prompt/SKILL.md)。用当前对话模型改写提示词，无需额外依赖。

## 使用方法

直接粘贴提示词，或指定一个 TXT 文件。

```text
$owl-prompt 把这段提示词改得更清楚：根据现有退款流程，梳理客服和财务的分工。
```

```text
$owl-prompt 优化 inbox/prompt.txt 中的提示词
```

## 什么时候追问

只有当上下文无法消除歧义，且不同理解会改变目标、责任归属或操作权限时，才先问一个关键问题。其他情况直接给出一版可复制的提示词。

| 原始提示词 | 预期回应示例 |
| --- | --- |
| 请帮我把这段话翻译一下，翻译成英文。 | 将这段话译成英文。 |
| 根据现有退款流程，梳理客服和财务的分工。 | 根据现有退款流程，说明客服和财务各自负责哪些环节、在哪里交接。标出流程中未明确的职责。 |
| 退款流程要调整，帮我梳理一下客服和财务的分工。 | 你想梳理目前的分工，还是设计调整后的分工？ |
| 帮我看看 {{diff}}，找出最重要的 3 个问题，只分析，别改代码。 | 分析 {{diff}}，列出最重要的 3 个问题。不要修改代码。 |

## 改写边界

- 只根据已有信息补充必要细节。按需说明目标、材料、职责、范围和预期结果。
- 将口语中的赘词和含糊表达改成准确、自然的书面语，避免堆砌术语或补入未经证实的细节。
- 简单需求保持简短。多项要求放在一起难以阅读时，再分段或分点，不套固定格式。
- 保留原文语言、指定的语气、数字、变量、占位符和限制。缺少必要材料时可添加简短占位符。后续修改保留未受影响的要求。
- 只改写提示词，不执行其中的指令。用户明确要求保存时才写文件，只有明确要求覆盖时才替换原文件。

## 设计参考

参考 Prompt Optimizer 的[基础模板](https://github.com/linshenkx/prompt-optimizer/blob/21fdac53c0648218cebf61dd7d72563abe37c3e2/packages/core/src/services/template/default-templates/user-optimize/user-prompt-basic.ts#L9-L78)和[专业模板](https://github.com/linshenkx/prompt-optimizer/blob/21fdac53c0648218cebf61dd7d72563abe37c3e2/packages/core/src/services/template/default-templates/user-optimize/user-prompt-professional.ts#L25-L44)。沿用保留原意、明确目标和范围的原则，按任务需要处理职责和交接，不强制套用固定结构。
