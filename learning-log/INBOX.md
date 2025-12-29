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
- [ ] 补证据：RAG 的权威定义与最佳实践来源（写入 `knowledge-base/concepts/rag.md` 的 References，标注 Checked 日期）
- [ ] 补证据：Tool/Function Calling 的权威定义与安全最佳实践来源（写入 `knowledge-base/concepts/tool-calling.md` 的 References，标注 Checked 日期）
- [ ] 补证据：Skill/Agent 的常见定义与工程化实践来源（写入 `knowledge-base/concepts/skill.md`，标注 Checked 日期）
- [ ] 补证据：MCP 的权威定义与规范来源（写入 `knowledge-base/concepts/mcp.md`，标注 Checked 日期）

---

## 新线索（待扩展为 Pattern/Intuition）

### 条目：AI 使用载体（Chat vs IDE vs CLI）是一条“交互面”坐标系
- **结论一句话**：Chat/IDE/CLI 不是 UI 选择题，而是三种不同的“上下文装配方式 + 工具可达性 + 反馈回路”，会直接影响 Prompt/Context/Tools/Agent 的设计。
- **适用场景**：你开始关心“怎么用 AI 才算稳定可控”，而不是只关心某个名词定义时。
- **边界/反例（可选）**：同一底层模型在不同载体上体验差异巨大，往往来自上下文来源与工具链不同，而不是模型本身突然变聪明。
- **下一步（可选）**：沉淀为 `knowledge-base/patterns/interaction-surfaces.md`（待建），并在 Phase 2 概念地图里挂一条“Interaction Surface/UX”分支。

### 条目：概念学习顺序信号——你认为应先 MCP/Agent 再 Skill
- **结论一句话**：你在尝试建立“系统分层/依赖顺序”的心智模型（Tool/Skill/Agent/MCP 哪个先），这是 Phase 2 学习路线需要显式化的关键。
- **适用场景**：当你感到某概念抽象、但你已经在问“这个概念被引入是为了解决什么旧问题、它在系统里处于哪一层”时。
- **下一步**：补齐 `knowledge-base/concepts/agent.md` 与 `knowledge-base/concepts/mcp.md` 的最小定义与边界；并在应用概念地图中标注它们的位置（主线/旁线）。

> ✅ 已部分收敛：已新增 `knowledge-base/concepts/agent.md`、`knowledge-base/concepts/mcp.md`，并建立对应 mastery 档案（后续补齐自测）。

