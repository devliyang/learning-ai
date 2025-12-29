# 2025-12-29 Phase 2 主线：LLM → Prompt → Context → RAG → Tool Calling

## 🎯 核心问题 (The Problem)
> 如何用“关键概念 → Pattern → 最小实验 → Eval”的主线，把 AI 应用层从“会聊”推进到“可控、可复用、可评测”？

## 📝 会话途中快照 (In-Session Captures)

- **主线切换（重要决策）**：选择路线 **B（应用概念主线）**，Phase 1 作为按需补课工具箱。
- **学习系统升级**：
  - 新增 `learning-log/mastery/`：把“我真的懂了什么”作为一等资产沉淀（掌握证据 + 双链）。
  - 新增“导师反馈与放行闸门”：每次回答后必须给反馈；✅ 才进入下一个概念。
  - 新增“Learner 信号捕捉”：出现新坐标系/载体/框架必须落盘（例如 Chat vs IDE vs CLI）。
- **术语格式纠偏**：`llm-glossary.md` 统一为 4 列（英文术语｜IPA AmE｜中文｜一句话解释），删除错误字段设计。

## 🧭 概念地图更新 (Concept Map Update) ✅/🔄/⏳

- **应用概念地图**：`knowledge-base/patterns/application-concept-map.md`
  - 已推进到可落盘的核心概念：LLM、Prompt、Context、RAG、Tool Calling
  - mastery 状态（以掌握证据为准）：
    - ✅ `learning-log/mastery/llm.md`
    - 🔄 `learning-log/mastery/prompt.md`（仍在练“可验收约束+schema”）
    - ✅ `learning-log/mastery/context.md`
    - ✅ `learning-log/mastery/rag.md`
    - ✅ `learning-log/mastery/tool-calling.md`
    - 🔄 `learning-log/mastery/skill.md`
    - ⏳ `learning-log/mastery/agent.md`
    - ⏳ `learning-log/mastery/mcp.md`

## 🧠 模式与策略 (Patterns & Strategies)

- **Pattern 骨架已建立**：
  - `knowledge-base/patterns/prompt-and-context-basics.md`
  - `knowledge-base/patterns/rag-core-mechanism.md`
  - `knowledge-base/patterns/agentic-workflow-basics.md`
- **关键策略**：优先把概念写成“可验收契约”，再谈技巧（Prompt/Context/Tool/RAG 都落到 schema/护栏/评测）。

## 💡 直觉构建 (Intuition Builder)

- _Before_：以为学新领域主要是记名词和看解释。
- _After_：用“关键概念→自测→掌握证据（mastery）”把学习变成可追溯的能力增长；并且通过 Pattern/实验/Eval 把概念落地。

## 🔬 实验与验证 (Experiments & Evals)

- **已有最小实验**：`experiments/foundations/2025-12-29-layernorm-softmax-stability/`（Phase 1 遗留补齐）
- **Phase 2 的最小 eval**：尚未开始（下一步需要在 `experiments/evals/` 建立一份能衡量“变好”的对照评测）。

## 🧱 待办与复习 (Next Steps)

- [ ] 完成 `prompt` 的 mastery：把“可验收约束 + schema + 最小例子”做完并标 ✅
- [ ] 开始 `agent` 的 mastery：回答 `learning-log/mastery/agent.md` 的 Q1–Q3
- [ ] 继续 `skill`：补齐一个具体例子与输入/输出契约（把 🔄 推到 ✅）
- [ ] 选择是否深入 `mcp`（工程选型层，可放后）
- [ ] 建立 Phase 2 最小评测：在 `experiments/evals/` 写一份对照指标（如引用命中率/一致性/拒答正确率/任务完成率）

## 📌 Mentor 反馈（教学侧）

- ✅ **做得好的地方**：
  - 你持续追问“为什么会引入这个概念/解决什么旧问题”，这是构建应用层直觉的关键。
  - 你能把概念落到“可验收规则”（schema、null、护栏），这会直接决定系统可靠性。
- 🔧 **可改进的地方**：
  - 遇到不熟术语（如 Retrieve/Augment/Generate）时，先抓“最小闭环”再补词义，会更快。
  - Prompt 这一关建议坚持把“3 条可检查约束 + 1 个最小例子”做完再放行，避免后面概念叠加后返工。

