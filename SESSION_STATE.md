# 当前会话存档 (Session State)

> 💡 **AI 导师指令**: 每次开启新对话时，**必须**首先读取此文件，以恢复上下文。

## 📍 当前状态 (Current Status)
- **Last Updated**: 2025-12-29
- **Roadmap Phase**: Phase 2: 落地范式探索 (Application Paradigms)
- **Focus Topic**: **应用层概念地图与模式库** (Application Concept Map & Patterns)
- **Current Goal**: 用“关键概念 → 模式（Pattern）→ 最小实验 → 评测”作为主线推进（原理作为按需补课）

## ⚙️ 用户偏好 (User Preferences)
- **Project Goal**: AI Theory + Intuition -> Application Exploration.
- **Not Goal**: API Engineering, CI/CD, Production Ops.
- **Proactive Documentation**: ✅ 开启。
- **学习风格**：
  - 必须先给出概念地图，再逐一讲解
  - 每个概念需确认理解后再继续
  - 详细内容直接写入正式文档，INBOX 只做索引
  - 需要中英术语对照

## ⏭️ 待办接力 (Next Action)
- [ ] 建立并维护应用主线概念地图：`knowledge-base/patterns/application-concept-map.md`
- [ ] 完成 3 个核心 pattern 条目（每个必须链接 1 个最小实验）：
  - [ ] RAG：`knowledge-base/patterns/rag-core-mechanism.md`
  - [ ] Agents：`knowledge-base/patterns/agentic-workflow-basics.md`
  - [ ] Prompt/Context：`knowledge-base/patterns/prompt-and-context-basics.md`
- [ ] 做 1 份评测记录：`experiments/evals/`（把“变好”写成指标与对照）
- [ ] Phase 1 按需补课（仅在应用受阻时补）：推理流程 / Scaling Laws 等

## 🧠 活跃上下文 (Active Context)
- 用户以“应用层概念与模式库”为主线学习（RAG/Agent/Prompt/Context/Tools/Evals）
- 已完成概念：Token、Embedding、Self-Attention、Multi-Head、FFN、残差连接、LayerNorm、输出层/Softmax/Logits、权重矩阵/线性层
- 已入门概念：训练过程（前向→损失→反向→更新）、三阶段训练（Pretrain→SFT→RLHF）
- 已创建概念地图：`knowledge-base/foundations/llm-concept-map.md`
- 已创建术语表：`knowledge-base/concepts/llm-glossary.md`

## 📚 已产出文档
- `knowledge-base/foundations/token-and-tokenization.md`
- `knowledge-base/foundations/embedding.md`
- `knowledge-base/foundations/self-attention.md`
- `knowledge-base/foundations/transformer-architecture.md`
- `knowledge-base/foundations/nlp-evolution-to-transformer.md`
- `knowledge-base/foundations/llm-concept-map.md`
- `knowledge-base/concepts/llm-glossary.md`
- `ai-intuition/01-llm-as-probability-model.md`
- `ai-intuition/02-transformer-intuition.md`
- `ai-intuition/03-llm-as-intern.md`
