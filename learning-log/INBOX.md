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

## 2025-12-28 已收敛条目

以下条目已写入正式文档：
- ✅ LLM 本质 → `ai-intuition/01-llm-as-probability-model.md`
- ✅ Transformer → `ai-intuition/02-transformer-intuition.md`
- ✅ Token → `knowledge-base/foundations/token-and-tokenization.md`
- ✅ Embedding → `knowledge-base/foundations/embedding.md`
- ✅ Self-Attention → `knowledge-base/foundations/self-attention.md`
- ✅ Transformer 架构 → `knowledge-base/foundations/transformer-architecture.md`
- ✅ NLP 演进史 → `knowledge-base/foundations/nlp-evolution-to-transformer.md`

## 待收敛条目

### 条目: RAG 改变的是输入，不是模型
- **结论一句话**：RAG 通过把检索到的文本"塞进 prompt"来增强 context，LLM 本身不知道 RAG 的存在。
- **待收敛至**：→ `knowledge-base/patterns/rag-core-mechanism.md`
- **状态**：待写完整文档

---

## TODO（待查/待补证据/待实验）

- [ ] 查找 "Lost in the Middle" 论文，验证 context 长度对 RAG 效果的影响
- [ ] 查找 OpenAI/Anthropic 官方文档关于 Temperature 的说明
- [ ] 补证据：Pre-LN vs Post-LN 的训练稳定性差异（找论文/权威实现说明，写入 `knowledge-base/foundations/layer-norm.md` 参考）
- [ ] 补证据：Weight Tying 的常见动机与效果（找论文/权威实现说明，写入 `knowledge-base/foundations/output-layer-softmax-logits.md` 参考）
- [ ] 核验术语发音（IPA, AmE）：LLM / Prompt / Context / RAG / Agent / Skill / Tool / Function Calling（用权威词典或官方发音来源，写入 `knowledge-base/concepts/llm-glossary.md` 并标注 Checked 日期）
- [ ] 补证据：LLM 概念条目引用的论文链接与结论范围（写入 `knowledge-base/concepts/llm.md` 的 References，标注 Checked 日期）
- [ ] 补证据：Prompt/Instruction 的权威定义与最佳实践来源（写入 `knowledge-base/concepts/prompt.md` 的 References，标注 Checked 日期）
- [ ] 补证据：Context/Context Window 的权威定义与限制来源（写入 `knowledge-base/concepts/context.md` 的 References，标注 Checked 日期）

