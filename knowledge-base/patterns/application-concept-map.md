# 应用层关键概念地图（Phase 2 主线）

> 记录于 2025-12-29  
> 目标：用“关键概念 → Pattern → 最小实验 → Eval”驱动学习与落地，不被零散工具/细节带跑偏。

## 学习顺序总览（建议）

```
【A. 基础交互面】（让 LLM “能按你要的方式工作”）
  1) Prompt（任务/约束/输出格式）
  2) Context（上下文装配与压缩）
  3) Failure Modes（幻觉/跑偏/遗忘）

【B. 外部信息面】（让 LLM “有依据、有来源”）
  4) RAG（Retrieval-Augmented Generation）
  5) Chunking / Indexing / Retriever（把知识库变成可检索）
  6) Reranking / Citation（更相关 + 可引用）

【C. 外部动作面】（让 LLM “能做事”）
  7) Tool / Function Calling（结构化调用）
  8) Skills（可复用子能力封装）
  9) Agent Loop（计划→执行→观察→迭代）

【D. 长期运行面】（让系统 “可控、可度量、可迭代”）
  10) Memory（跨会话偏好/事实/状态）
  11) Guardrails（安全/格式/策略/校验）
  12) Evals & Observability（离线评测 + 在线指标 + 日志追踪）
```

## 关键概念清单（最小可用版）

| 概念 | 解决什么问题 | 你要记住的一句话 |
|------|--------------|------------------|
| Prompt | 把任务说清楚、把输出定型 | Prompt 是“任务定义接口”，不是聊天语气 |
| Context | 把必要信息放进窗口 | Context 是“本次请求的工作台” |
| Failure Modes | 识别失败并加护栏 | 先列失败模式，再谈优化 |
| RAG | 用外部知识减少瞎编 | RAG 改变的是输入，不是模型 |
| Retriever | 从库里找相关片段 | 检索质量决定上限 |
| Chunking | 把文档切成可检索单位 | 分块策略影响召回与引用 |
| Reranking | 在候选中选更相关 | 先“召回”，再“精排” |
| Citation | 让回答可追溯 | 没引用默认不可信（高风险场景） |
| Tool/Function Calling | 用确定性系统做确定性事 | 让模型“说要做什么”，系统“去做” |
| Skills | 把常用动作固化成组件 | 可复用 > 每次现写 prompt |
| Agent Loop | 多步任务的执行框架 | 计划→执行→观察→迭代 |
| Memory | 跨会话个性化与状态 | 记忆是外部存储 + 需要时回填 |
| Guardrails | 降低风险与跑偏 | 护栏是系统层，不靠模型自觉 |
| Evals | 把“变好”写成指标 | 没评测就只是感觉变好 |
| Observability | 看见失败与成本 | 日志/追踪是迭代的眼睛 |

## 状态追踪（Phase 2）

> 状态说明：✅ 已掌握 | 🔄 进行中 | ⏳ 待学习

| 主题 | 状态 | 对应沉淀 |
|------|------|----------|
| RAG | ⏳ | `knowledge-base/patterns/rag-core-mechanism.md`（待写） |
| Agents | ⏳ | `knowledge-base/patterns/agentic-workflow-basics.md`（待写） |
| Prompt/Context | 🔄 | `knowledge-base/patterns/prompt-and-context-basics.md`（待写） |
| Evals（最小评测） | ⏳ | `experiments/evals/`（待写） |

