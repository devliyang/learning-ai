# 2025-12-28 学习日志：LLM 底层原理

## 📍 学习主题

从零理解 LLM 的底层原理和 Transformer 架构

## ✅ 今日完成

### 概念理解（按顺序）

| 序号 | 概念 | 状态 | 说明 |
|------|------|------|------|
| 1 | 语料（Corpus） | ✅ | 训练用的大量文本 |
| 2 | Token / Tokenizer | ✅ | 文本处理最小单位，按统计频率切分 |
| 3 | 词表（Vocabulary） | ✅ | Token ↔ ID 对应表，大小是超参数 |
| 4 | 初始化（Initialization） | ✅ | 给参数随机起点，不能全 0 |
| 5 | Embedding | ✅ | Token ID → 向量，让相似词距离近 |
| 6 | Self-Attention | ✅ | 让每个词看到上下文，动态更新向量 |
| 7 | Multi-Head Attention | ✅ | 多个角度同时关注，头数人定，功能自动学 |
| 8 | Positional Encoding | ✅ | 告诉模型词的顺序 |
| 9 | FFN（前馈网络） | ✅ | 引入非线性，768→3072→768 |
| 10 | 残差连接 | ✅ | 输出=处理结果+原始输入，防止梯度消失 |
| 11 | Layer Norm | 🔄 存疑 | 标准化数值范围，需进一步理解 |
| 12 | 输出层 + Softmax | 🔄 | 768维→10万维→概率，讲了但需确认理解 |
| 13 | 权重矩阵 | 🔄 | 模型参数，训练出来的数字，需进一步理解 |

### 背景知识

- ✅ NLP 演进史：规则 → 统计 → Word2Vec → RNN → Transformer
- ✅ RNN 的三大问题：顺序执行、长距离依赖丢失、梯度消失
- ✅ "Attention is All You Need" 的含义

### 工作流改进

- ✅ 新增规则：学习复杂主题前必须先给出"概念地图"
- ✅ 新增规则：详细内容直接写入正式文档，INBOX 只做索引
- ✅ 创建了中英术语对照表

## 📄 产出文档

| 文档 | 路径 |
|------|------|
| Token 详解 | `knowledge-base/foundations/token-and-tokenization.md` |
| Embedding 详解 | `knowledge-base/foundations/embedding.md` |
| Self-Attention 详解 | `knowledge-base/foundations/self-attention.md` |
| Transformer 架构 | `knowledge-base/foundations/transformer-architecture.md` |
| NLP 演进史 | `knowledge-base/foundations/nlp-evolution-to-transformer.md` |
| 超参数概览 | `knowledge-base/foundations/llm-hyperparameters-overview.md` |
| 概念地图 | `knowledge-base/foundations/llm-concept-map.md` |
| 中英术语表 | `knowledge-base/concepts/llm-glossary.md` |

## ⏭️ 下次继续

1. 确认理解：Layer Norm、输出层、权重矩阵
2. 训练过程：前向传播 → 损失函数 → 反向传播
3. 三阶段训练：Pre-training → SFT → RLHF
4. 完成后：把 LLM 角色定位写成正式文档

## 💡 学习心得

- 从基础概念开始，一个一个确认理解，比跳跃式学习更扎实
- 用自己的话复述概念，是验证理解的好方法
- 历史背景（为什么这么设计）和技术细节同样重要

---

## 📊 Mentor 反馈

### ✅ 做得好的地方

1. **从本质出发理解问题**
   - 一开始就抓住 "LLM 是静态概率模型"，而不是停留在表面功能

2. **用自己的类比验证理解**
   - "开门的开 vs 开车的开" 解释 Self-Attention
   - "从人类知识库中选择有意义的文本进行归纳" 解释语料
   - 能用自己的例子复述，说明在内化而非死记

3. **敢于打断和追问**
   - "你这个学习机制是不是有问题"
   - "你又引入了新概念但没解释"
   - 主动发现问题并要求改进，是高效学习者的特质

4. **要求结构化学习**
   - "你应该先列出关键概念，按流程顺序作为学习路线"
   - 意识到跳跃式学习的问题，主动要求系统化

### 🔧 可改进的地方

1. **存疑概念可以多追问**
   - Layer Norm、权重矩阵等说"先存疑"后跳过
   - 建议：让 Mentor 换角度解释或用具体例子演示

2. **增加"输出"环节**
   - 今天大部分是 Mentor 讲、Learner 确认
   - 下次可以尝试：Learner 完整解释一个概念，Mentor 补充纠正

3. **数学基础可能需要补充**
   - 矩阵运算、梯度等概念理解有困难
   - 如需要，可专门安排"神经网络数学基础"专题

### 📈 系统改进建议

| 已实施 | 改进内容 |
|--------|---------|
| ✅ | 学习复杂主题前先给概念地图 |
| ✅ | 详细内容直接写入正式文档 |
| ✅ | 创建中英术语对照表 |
| ✅ | 每次会话结束加入 Mentor 反馈 |
| 待实施 | 存疑概念追踪机制 |
| 待实施 | Phase 完成度可视化报告 |
