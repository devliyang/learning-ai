# 学习路线图 (Roadmap)

## 🎯 愿景 (Vision)
**学习 AI 基础理论，建立独有的 AI 认知体系，并基于此探索 AI 的落地应用方向。**

---

## 📊 当前进度概览

| Phase | 状态 | 完成度 |
|-------|------|--------|
| Phase 1: 理论与认知 | ✅ 足够可用 | 85% |
| Phase 2: 落地范式探索 | 🔄 进行中（主线） | 10% |
| Phase 3: 实验与原型 | ⏳ 待开始 | 0% |

**概念级详细进度（原理）**：→ `knowledge-base/foundations/llm-concept-map.md`  
**概念级详细进度（应用主线）**：→ `knowledge-base/patterns/application-concept-map.md`

**最近更新**：2025-12-29

---

## 阶段规划

> 命名约定：统一使用 **Phase 1/2/3**（避免 P0/P1 混用导致坐标系漂移）。

### Phase 1: 理论与认知 (Foundations & Intuition) 🔄

**完成标准 (Definition of Done)**：

| 指标 | 要求 | 当前 | 状态 |
|------|------|------|------|
| knowledge-base/foundations/ 条目 | ≥3 篇 | 12 篇 | ✅ 超额完成 |
| ai-intuition/ 心智模型 | ≥2 篇 | 4 篇 | ✅ 超额完成 |
| experiments/ 最小实验 | ≥1 个 | 1 个 | ✅ |

**学习主题**：

| 主题 | 进度 | 说明 |
|------|------|------|
| Transformer 架构直觉 | ✅ 100% | Self-Attention ✅, Multi-Head ✅, FFN ✅, 残差连接 ✅, LayerNorm ✅, 输出层 ✅ |
| 模型训练范式 | 🔄 70% | Pre-training / SFT / RLHF 已入门（后续可补 DPO、数据配方） |
| Scaling Laws | ⏳ 0% | 涌现 (Emergence) 待学习 |
| 最小实验 | ✅ 100% | LayerNorm/Softmax 数值稳定最小实验已完成 |

---

### Phase 2: 落地范式探索 (Application Paradigms) 🔄（主线）

**完成标准 (Definition of Done)**：
- `knowledge-base/patterns/application-concept-map.md`：应用概念地图持续维护（状态✅/🔄/⏳）
- 至少 3 篇 `knowledge-base/patterns/` 条目（每篇必须链接 1 个最小实验）
- 至少 1 份 `experiments/evals/` 评测记录（把"变好"写成指标与对照）
- 每个核心主张至少 1 个权威来源（官方/论文/标准文档），争议点 2 个来源交叉验证

**进度仪表盘（Phase 2）**：

| 主题 | 概念地图 | Pattern 条目 | 最小实验 | Eval | 状态 |
|------|----------|--------------|----------|------|------|
| Prompt/Context | ✅ | 🔄 | ⏳ | ⏳ | 🔄 |
| RAG | ✅ | 🔄 | ⏳ | ⏳ | 🔄 |
| Agents/Tools/Skills | ✅ | 🔄 | ⏳ | ⏳ | 🔄 |
| Guardrails/Evals/Observability | ✅ | ⏳ | ⏳ | ⏳ | ⏳ |

**学习主题**：
- [ ] **RAG 本质**: 它是外挂知识库，还是某种形式的 Long-term Memory？
- [ ] **Agentic Workflow**: 它是自动化脚本，还是具备规划能力的实体？
- [ ] **Interaction Design**: AI Native 的交互应该是什么样的？
- [ ] **评测与护栏**: 如何把“好用”写成指标，并持续监控失败模式？

> 主线策略：Phase 2 先跑通“概念地图 → pattern 条目 → 最小实验 → eval”，Phase 1 作为按需补课的工具箱。

---

### Phase 3: 实验与原型 (Experiments & Prototypes) ⏳

**完成标准 (Definition of Done)**：
- 产出 1 个 MVP（可以很小），并有可复现的 `experiments/evals/` 结果
- 写清楚"失败模式清单"（至少 5 条）与对应护栏/缓解策略

**学习主题**：
- [ ] 结合具体场景，构建 MVP (Minimum Viable Prototype) 来验证认知

---

## 📁 相关文件

| 文件 | 用途 |
|------|------|
| `knowledge-base/foundations/llm-concept-map.md` | LLM 概念级学习进度 |
| `SESSION_STATE.md` | 会话断点，下次从哪继续 |
| `learning-log/` | 每日学习记录 |
