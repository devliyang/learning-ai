# Transformer 架构直觉：Attention is All You Need

> 记录于 2025-12-28，关于 Transformer 如何工作的直觉理解。

## 一句话类比（核心直觉）

> "Transformer 让每个词能'直接看到'序列中的所有其他词，并学习该重点关注谁——就像全班同学互相看，每人决定重点关注谁。"

## Before / After

- **Before**：我以为处理文本必须一个词一个词顺序处理（像 RNN），前面的信息要"传递"到后面。
- **After**：现在我理解 Transformer 用 Self-Attention 让所有词同时互相"对话"，彻底解决了长距离依赖和并行化问题。

## 历史背景：为什么需要 Transformer

### RNN/LSTM 的问题

```
输入: "我 爱 北京 天安门"

RNN 处理方式（顺序）:
  我 → [RNN] → 隐藏状态₁
                    ↓
        爱 → [RNN] → 隐藏状态₂
                          ↓
              北京 → [RNN] → 隐藏状态₃
                                  ↓
                      天安门 → [RNN] → 最终状态
```

| 缺陷 | 原因 |
|------|------|
| **慢** | 必须顺序处理，无法并行 |
| **长程依赖丢失** | 信息传了 100 步后，早期信息被"稀释" |
| **梯度问题** | 梯度消失/爆炸，难以训练深层网络 |

### 2017 年的革命

Google 论文 **"Attention is All You Need"** 提出核心主张：

> **不需要循环（Recurrence），不需要卷积（Convolution），只用 Attention 机制就够了。**

## Self-Attention 详解

### 它在做什么

让每个 token 能"看到"序列中所有其他 token，并学习该关注谁。

```
句子: "The animal didn't cross the street because it was too tired"

问题: "it" 指的是什么？

Self-Attention 做的事:
  "it" 会给每个词计算注意力权重（打分）:
    - "animal" → 高分 ✓（语义相关，it 指代 animal）
    - "street" → 低分
    - "tired" → 中等分（tired 通常形容动物）
    
  然后 "it" 的表示 = 所有词的加权组合（重点关注 "animal"）
```

### 为什么这解决了长距离依赖

```
RNN:    词₁ ─→ 词₂ ─→ 词₃ ─→ ... ─→ 词₁₀₀
        （词₁ 的信息要"传"100 步才能到词₁₀₀）

Transformer:
        词₁ ←──────────────────────→ 词₁₀₀
        （词₁ 和 词₁₀₀ 直接建立连接，一步到位）
```

### 为什么能并行

```
RNN:   词₁ → 词₂ → 词₃ → 词₄  （串行，必须等前一个算完）

Transformer:  
        词₁ ↘
        词₂ → [同时计算所有 Attention] → 输出
        词₃ ↗
        词₄

（所有词同时处理，GPU 并行加速）
```

这就是 Transformer 能用大规模 GPU 集群训练的原因——RNN 再多 GPU 也快不起来。

## Positional Encoding：解决"顺序"问题

因为 Attention 是"所有词同时看"，它天然不知道词的顺序：

> "我爱你" vs "你爱我" 在纯 Attention 看来是一样的！

**解决方案**：给每个位置加一个"位置编码"向量。

```
最终输入 = 词的语义向量 + 位置编码向量

位置 1: sin/cos 编码 → [0.0, 1.0, 0.0, 1.0, ...]
位置 2: sin/cos 编码 → [0.84, 0.54, 0.84, 0.54, ...]
...
```

> **直觉**：给每个学生一个座位号，让模型知道"谁坐在前面，谁坐在后面"。

## Transformer 架构全景图

```
输入文本: "我 爱 北京"
            │
            ▼
    ┌───────────────────┐
    │  Token Embedding   │  ← 把词变成向量（查表）
    │  + Position Enc.   │  ← 加上位置信息
    └─────────┬─────────┘
              │
              ▼
    ┌───────────────────┐
    │                   │
    │  Transformer      │  ← 重复 N 层
    │  Block × N        │    （GPT-3: 96 层, GPT-4: 未知）
    │                   │
    │  ┌─────────────┐  │
    │  │Self-Attention│  │  ← 每个词关注所有词
    │  └──────┬──────┘  │
    │         │         │
    │  ┌──────▼──────┐  │
    │  │  残差连接    │  │  ← 帮助梯度流动
    │  │  + LayerNorm │  │
    │  └──────┬──────┘  │
    │         │         │
    │  ┌──────▼──────┐  │
    │  │  前馈网络    │  │  ← 非线性变换（两层 MLP）
    │  │  (FFN)      │  │
    │  └──────┬──────┘  │
    │         │         │
    │  ┌──────▼──────┐  │
    │  │  残差连接    │  │
    │  │  + LayerNorm │  │
    │  └─────────────┘  │
    │                   │
    └─────────┬─────────┘
              │
              ▼
    ┌───────────────────┐
    │   输出概率分布     │  ← 下一个 token 的概率
    │   P(next token)   │
    └───────────────────┘
```

## 从 Transformer 到 LLM

| 概念 | 是什么 | 特点 |
|------|--------|------|
| **Transformer** | 论文提出的架构 | Encoder + Decoder |
| **BERT** | 只用 Encoder | 双向理解，适合分类/问答 |
| **GPT** | 只用 Decoder | 单向生成，适合文本生成 |
| **T5** | Encoder + Decoder | 万物皆可 seq2seq |
| **LLM** | 大规模 GPT 类模型 | 参数量巨大（数十亿~万亿） |

### 为什么 GPT 只用 Decoder

生成任务的本质是**自回归**：根据已生成的 token 预测下一个。

```
输入: "今天天气"
输出: P(真|今天天气), P(不|今天天气), P(很|今天天气), ...
      ↓
选择 "很" (假设概率最高)
      ↓
输入: "今天天气很"
输出: P(好|今天天气很), P(热|今天天气很), ...
      ↓
选择 "好"
      ↓
...以此类推
```

生成时只能看"左边"（已生成的），不能看"右边"（还没生成的），所以用 Decoder（带 Causal Mask）。

## 适用场景

- 理解为什么现代 LLM 都基于 Transformer
- 理解 LLM 的可扩展性来源（并行化）
- 理解为什么 LLM 能处理长距离依赖（如指代消解）
- 理解为什么 context window 有上限（Attention 复杂度）

## 容易误用的地方（边界/警告）

1. **Attention 复杂度是 O(n²)**：序列长度翻倍，计算量翻 4 倍。这限制了 context window。
2. **位置编码有上限**：超过训练时见过的最大长度，模型可能表现异常。
3. **层数增加不是万能的**：有 Scaling Laws 指导，但也有收益递减。

## 一个自测问题（Socratic Check）

**Q**: 为什么说 Self-Attention 的计算复杂度是 O(n²)？

**A**: 因为每个 token 都要和序列中的每个其他 token 计算注意力分数。如果序列长度是 n，那么总共需要 n × n = n² 次计算。这就是为什么超长 context（如 100K tokens）需要特殊优化（如 Flash Attention、稀疏 Attention）。

## 参考

- Vaswani et al., "Attention Is All You Need", 2017 - [arXiv](https://arxiv.org/abs/1706.03762)
- The Illustrated Transformer - Jay Alammar（强烈推荐的可视化讲解）
