# 学习 INBOX（会话中即时沉淀）

> 用途：在**对话进行中**，一旦出现值得记录的思考/结论/坑/取舍，Mentor 直接追加到这里。
> 会话结束时，再把关键内容收敛进当天的 `learning-log/YYYY-MM-DD-*.md`、`knowledge-base/`、`ai-intuition/` 或 `experiments/`。

## 收敛规则（把“临时记录”变成“可复用资产”）

- **INBOX 是缓冲区，不是终点**：每次会话结束必须收敛；每周复盘必须清空/归档本周 INBOX。
- **一条 INBOX 至少要有一个去向**（写明目标路径/类别）：
  - `learning-log/YYYY-MM-DD-*.md`：当天发生了什么（过程、决策、结论、TODO）
  - `knowledge-base/**`：可复用的“定义/步骤/对比/最佳实践/检查清单”
  - `ai-intuition/**`：一句话心智模型 + 类比 + 适用边界
  - `experiments/**`：需要通过实验验证的假设、脚本、评测与结果
- **收敛时的“最小可用标准”**：
  - **KB 条目**：必须包含“定义/要点/反例或边界/参考”
  - **直觉条目**：必须包含“一句话类比 + Before/After + 误用警告”
  - **实验条目**：必须包含“假设 + 方法 + 指标 + 结果 + 结论”

## 记录格式（每条尽量短）

- **结论一句话**：
- **适用场景**：
- **边界/反例（可选）**：
- **下一步（可选）**：
- **参考（可选，建议带检索日期）**：

---

## 2025-12-28 LLM 本质认知

### 条目 1: LLM 是静态概率模型
- **结论一句话**：LLM 不是在"回忆事实"，而是在"预测下一个最可能的 token"。幻觉是其内在属性，不可消除只能缓解。
- **适用场景**：理解 LLM 输出的本质、设计容错机制、选择是否用 LLM 解决问题
- **边界/反例**：Temperature=0 时输出趋于确定性，但仍不保证"事实正确"
- **下一步**：→ `ai-intuition/01-llm-as-probability-model.md`

### 条目 2: RAG 改变的是输入，不是模型
- **结论一句话**：RAG 通过把检索到的文本"塞进 prompt"来增强 context，LLM 本身不知道 RAG 的存在。
- **适用场景**：设计 RAG pipeline、理解 RAG 的能力边界
- **边界/反例**：检索不准或 context 过长时，RAG 效果会大打折扣（Lost in the Middle）
- **下一步**：→ `knowledge-base/patterns/rag-core-mechanism.md`
- **待查证据**：Lost in the Middle 论文

### 条目 3: Temperature/Top-K/Top-P 控制确定性
- **结论一句话**：LLM 的"不确定性"是可调参数。Temperature=0 或 Top-K=1 时，输出趋于确定性。
- **适用场景**：需要稳定输出（如结构化数据提取）时调低；需要创意时调高
- **边界/反例**：即使 Temperature=0，不同 LLM 实现可能因浮点精度有微小差异

### 条目 4: Attention is All You Need 核心主张
- **结论一句话**：Transformer 证明了不需要循环/卷积，只用 Attention 就能处理序列，且可大规模并行。
- **适用场景**：理解为什么现代 LLM 都基于 Transformer；理解 LLM 的可扩展性来源
- **边界/反例**：Attention 的计算复杂度是 O(n²)，超长序列仍是挑战（各种优化如 Flash Attention）
- **参考**：Vaswani et al., "Attention Is All You Need", 2017

### 条目 5: Self-Attention 直觉
- **结论一句话**：Self-Attention 让每个 token 能"看到"序列中所有其他 token，并学习该关注谁。
- **适用场景**：理解 LLM 如何处理长距离依赖（如指代消解）
- **类比**：全班同学互相看，每人决定重点关注谁
- **下一步**：→ `ai-intuition/02-transformer-intuition.md`

### 条目 6: GPT = Decoder-only Transformer + Next Token Prediction
- **结论一句话**：GPT 类模型只用 Transformer 的 Decoder 部分，训练目标是预测下一个 token。这解释了为什么 LLM 是"概率预测器"。
- **适用场景**：理解 LLM 的生成行为、幻觉来源
- **边界/反例**：BERT 是 Encoder-only，目标不同（Masked LM），不擅长生成

---

## TODO（待查/待补证据/待实验）

- [ ] 查找 "Lost in the Middle" 论文，验证 context 长度对 RAG 效果的影响
- [ ] 查找 OpenAI/Anthropic 官方文档关于 Temperature 的说明

