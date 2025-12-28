# 学习路线图 (Roadmap)

## 🎯 愿景 (Vision)
**学习 AI 基础理论，建立独有的 AI 认知体系，并基于此探索 AI 的落地应用方向。**

## 📊 阶段规划

> 命名约定：统一使用 **Phase 1/2/3**（避免 P0/P1 混用导致坐标系漂移）。

### Phase 1: 理论与认知 (Foundations & Intuition)
- **Definition of Done（完成标准）**：
  - 至少 3 篇 `knowledge-base/foundations/` 条目（每篇含：边界/反例 + 参考链接）
  - 至少 2 篇 `ai-intuition/` 心智模型（每篇含：自测问题）
  - 至少 1 个最小实验 `experiments/`（验证一个“我以为 vs 现实”的差异）
- [ ] **Transformer 架构直觉**: 不仅仅是公式，而是它为什么能运作？(Self-Attention, Positional Encoding)
- [ ] **模型训练范式**: Pre-training vs Fine-tuning vs RLHF。它们分别赋予了模型什么能力？
- [ ] **Scaling Laws**: 为什么越大越好？涌现 (Emergence) 是如何发生的？

### Phase 2: 落地范式探索 (Application Paradigms)
- **Definition of Done（完成标准）**：
  - 至少 3 篇 `knowledge-base/patterns/` 条目（每篇必须链接 1 个最小实验）
  - 至少 1 份 `experiments/evals/` 评测记录（把“变好”写成指标与对照）
  - 每个核心主张至少 1 个权威来源（官方/论文/标准文档），争议点 2 个来源交叉验证
- [ ] **RAG 本质**: 它是外挂知识库，还是某种形式的 Long-term Memory？
- [ ] **Agentic Workflow**: 它是自动化脚本，还是具备规划能力的实体？
- [ ] **Interaction Design**: AI Native 的交互应该是什么样的？

### Phase 3: 实验与原型 (Experiments & Prototypes)
- **Definition of Done（完成标准）**：
  - 产出 1 个 MVP（可以很小），并有可复现的 `experiments/evals/` 结果
  - 写清楚“失败模式清单”（至少 5 条）与对应护栏/缓解策略
- [ ] 结合具体场景，构建 MVP (Minimum Viable Prototype) 来验证认知。
