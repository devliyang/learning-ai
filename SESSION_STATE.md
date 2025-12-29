# 当前会话存档 (Session State)

> 💡 **AI 导师指令**: 每次开启新对话时，**必须**首先读取此文件，以恢复上下文。

## 📍 当前状态 (Current Status)
- **Last Updated**: 2025-12-29
- **Roadmap Phase**: Phase 1: 理论与认知 (Foundations & Intuition)
- **Focus Topic**: **训练与对齐入门** (Training & Alignment)
- **Current Goal**: 在理解 Transformer 的基础上，打通“训练过程 + 三阶段训练”的直觉闭环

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
- [ ] 自测巩固：完成各条目末尾的 Socratic Check（LayerNorm / 输出层 / 训练过程 / 三阶段训练）
- [ ] 继续学习：Scaling Laws（含“算力/数据/参数”的直觉与常见误解）
- [ ] 继续学习：推理流程（Inference pipeline：logits→采样→生成循环；以及常见解码策略）
- [ ] 收敛应用侧待办：完成 RAG 条目 `knowledge-base/patterns/rag-core-mechanism.md`

## 🧠 活跃上下文 (Active Context)
- 用户正在从零学习 LLM 底层原理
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
