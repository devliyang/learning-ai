# 学习路线图 (Roadmap) - AI Application Engineering

## 🎯 核心目标
从“应用者”视角出发，掌握如何构建高可用、高质量的 AI Native 应用。重点在于**设计模式 (Patterns)、评估 (Eval)、工程化 (Engineering)** 和 **产品直觉 (Product Intuition)**。

## 📊 进度总表 (Master Progress Table)

**状态图例**: 🔴 待开始 | 🟡 进行中 | 🟢 已完成

| 阶段 | 核心模块 (Module) | 关键知识点 (Key Topics) | 状态 | 关联笔记/项目 |
| :--- | :--- | :--- | :--- | :--- |
| **P0: AI 核心直觉** | **模型能力边界** | LLM 能做什么 vs 不能做什么 (Hallucination, Context Window) | 🔴 | - |
| | **Prompt 范式** | 从 Zero-shot 到 CoT，再到 "Prompt as Code" 的工程化思维 | 🔴 | - |
| | **Token 经济学** | Token 计费、延迟 (Latency)、上下文管理的直觉 | 🔴 | - |
| **P1: 增强型架构 (RAG)** | **数据流水线** | ETL, Chunking Strategies (语义切分 vs 固定切分) | 🔴 | - |
| | **检索增强** | Vector Search vs Keyword Search (Hybrid), Re-ranking 原理 | 🔴 | - |
| | **RAG 评估** | RAGAS 框架，如何科学衡量 "检索准不准" 和 "生成好不好" | 🔴 | - |
| **P2: 代理与工具 (Agents)** | **Tool Use 模式** | 让 AI 调用 API、查询数据库的架构设计 | 🔴 | - |
| | **Agent 规划** | ReAct, Plan-and-Solve, Reflection (反思机制) | 🔴 | - |
| | **多智能体 (Multi-Agent)** | 协作模式 (Hiring Manager pattern, Debate pattern) | 🔴 | - |
| **P3: 工程化与评估** | **LLM Ops** | 追踪 (Tracing)、调试 (Debugging)、版本管理 | 🔴 | - |
| | **Evals (至关重要)** | 建立自动化测试集，像测代码一样测 Prompt 效果 | 🔴 | - |
| | **结构化输出** | 强制 JSON 格式，与传统代码稳健集成 | 🔴 | - |
| **P4: AI UX 设计** | **交互范式** | Chat 之外的交互 (Copilot, Ghost text, Command Bar) | 🔴 | - |
| | **流式体验** | Streaming UI, 乐观更新 (Optimistic UI) | 🔴 | - |

## 📅 待办事项 (Backlog)
- [ ] 研究 OpenAI Assistants API vs LangChain 架构优劣
- [ ] 探索 DSPy (Programming Prompts) 框架
- [ ] 本地小模型在端侧应用的可能性
