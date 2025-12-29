# LLM 核心术语表（中英对照）

> 记录于 2025-12-28，用于中英术语对齐，方便与国内外伙伴交流。

## 使用说明

- **英文术语**：行业标准用法，与国际伙伴交流时使用
- **中文翻译**：常见的中文说法（可能有多种译法）
- **一句话解释**：用最简单的话说清楚是什么

---

## 数据与预处理

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **Corpus** | 语料 / 语料库 | 训练模型用的大量文本数据 |
| **Token** | 词元 / Token | 文本处理的最小单位（不一定是完整的词） |
| **Tokenizer** | 分词器 / Tokenizer | 把文本切成 token 的工具 |
| **Vocabulary** | 词表 / 词汇表 | Token 与 ID 的对应表 |
| **BPE (Byte Pair Encoding)** | 字节对编码 | 一种按统计频率切分 token 的算法 |

## 模型结构

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **Embedding** | 嵌入 / 向量化 / 词向量 | 把 Token ID 变成向量（一串数字） |
| **Vector** | 向量 | 一串数字，可以计算距离和相似度 |
| **Dimension** | 维度 | 向量中数字的个数（如 768 维） |
| **Self-Attention** | 自注意力 | 让每个 token 能"看到"其他所有 token |
| **Multi-Head Attention** | 多头注意力 | 多个注意力机制并行，从不同角度分析 |
| **Transformer** | Transformer（通常不翻译） | LLM 的核心架构 |
| **Encoder** | 编码器 | Transformer 的一部分，负责理解输入 |
| **Decoder** | 解码器 | Transformer 的一部分，负责生成输出 |
| **Feed-Forward Network (FFN)** | 前馈网络 | Transformer 中的全连接层 |
| **Layer Normalization** | 层归一化 | 稳定训练的技术 |
| **Residual Stream** | 残差主干 / 残差流 | Transformer 每层都在更新的那条“主向量通道” |
| **Positional Encoding** | 位置编码 | 告诉模型每个 token 的位置 |
| **Context Window** | 上下文窗口 | 模型一次能"看到"的最大 token 数 |
| **Linear Layer** | 线性层 / 全连接层 | \(y=xW+b\)，最常见的可学习映射 |
| **Logits** | Logits / 未归一化分数 | Softmax 之前对每个候选 token 的打分（不是概率） |
| **Unembedding / Output Projection** | 反嵌入 / 输出投影层 | 把 hidden 映射回词表 logits 的线性层 |
| **Weight Tying** | 权重共享/绑定 | 让输出层权重与输入 embedding 权重共享（常见技巧） |
| **Pre-LN / Post-LN** | 前置/后置层归一化 | LayerNorm 放在子层之前还是残差相加之后的两种结构 |
| **RMSNorm** | 均方根归一化 | 一种 LayerNorm 的变体（只按 RMS 做缩放） |

## 训练过程

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **Initialization** | 初始化 | 给模型参数一个随机起点 |
| **Forward Pass** | 前向传播 | 输入 → 模型 → 输出预测 |
| **Loss Function** | 损失函数 | 衡量预测与正确答案的差距 |
| **Cross-Entropy Loss** | 交叉熵损失 | LLM 常用的损失函数 |
| **Teacher Forcing** | 教师强制 | 训练时用真实前缀预测下一个 token（而不是用模型自己生成的前缀） |
| **Backpropagation** | 反向传播 | 计算每个参数对损失的影响 |
| **Gradient** | 梯度 | 参数应该调整的方向和幅度 |
| **Gradient Descent** | 梯度下降 | 按梯度方向调整参数的方法 |
| **Learning Rate** | 学习率 | 每次调整参数的步长 |
| **Batch** | 批次 | 一次训练用的样本组 |
| **Epoch** | 轮次 | 完整遍历一次训练数据 |
| **Optimizer** | 优化器 | 具体的参数更新算法（如 Adam） |

## 训练阶段

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **Pre-training** | 预训练 | 用海量文本训练基础语言能力 |
| **Fine-tuning** | 微调 | 用特定数据调整模型 |
| **SFT (Supervised Fine-Tuning)** | 监督微调 | 用标注的对话数据微调 |
| **RLHF** | 人类反馈强化学习 | 用人类偏好优化模型 |
| **Preference Data** | 偏好数据 | 同一 prompt 多个回答，让人类选更喜欢哪个/排序 |
| **Reward Model** | 奖励模型 | 预测人类对回答的评分 |
| **PPO (Proximal Policy Optimization)** | 近端策略优化 | RLHF 常用的强化学习算法 |
| **KL Penalty** | KL 约束/惩罚项 | 约束 RLHF 更新不要离原策略太远（防止学歪） |
| **DPO (Direct Preference Optimization)** | 直接偏好优化 | 一种偏好优化替代路线（不显式跑 RL） |
| **Alignment** | 对齐 | 让模型行为符合人类期望 |

## 推理与使用

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **Inference** | 推理 | 使用训练好的模型生成输出 |
| **Prompt** | 提示词 / Prompt | 给模型的输入文本 |
| **Completion** | 补全 / 生成内容 | 模型生成的输出文本 |
| **Sampling** | 采样 | 从概率分布中选择下一个 token |
| **Temperature** | 温度 | 控制输出的随机性 |
| **Top-K Sampling** | Top-K 采样 | 只从概率最高的 K 个中选 |
| **Top-P Sampling (Nucleus)** | Top-P 采样 / 核采样 | 从累积概率达到 P 的最小集合中选 |
| **Greedy Decoding** | 贪婪解码 | 总是选概率最高的（Temperature=0） |
| **Hallucination** | 幻觉 | 模型自信地输出错误或编造的内容 |

## 应用模式

| 英文术语 | 中文翻译 | 一句话解释 |
|----------|---------|-----------|
| **RAG (Retrieval-Augmented Generation)** | 检索增强生成 | 先检索相关文档，再让 LLM 基于它生成 |
| **Agent** | 智能体 / Agent | 能自主规划和调用工具的 LLM 应用 |
| **Function Calling** | 函数调用 | LLM 输出结构化的函数调用指令 |
| **Chain-of-Thought (CoT)** | 思维链 | 让模型逐步推理的提示技术 |
| **In-Context Learning (ICL)** | 上下文学习 | 在 prompt 中给例子，模型就能模仿 |
| **Few-Shot** | 少样本 | 给几个例子 |
| **Zero-Shot** | 零样本 | 不给例子，直接问 |

---

## 易混淆术语辨析

| 容易混淆 | 区别 |
|----------|------|
| Token vs Word | Token 是处理单位，可能是词、子词或字符；Word 是语言学概念 |
| Training vs Inference | Training 是训练模型；Inference 是使用模型 |
| Fine-tuning vs Prompting | Fine-tuning 改变模型权重；Prompting 只改变输入 |
| Encoder vs Decoder | Encoder 双向看（理解）；Decoder 单向看（生成） |
| Temperature vs Top-K | Temperature 调整概率分布形状；Top-K 限制候选数量 |

---

*此文档持续更新*
