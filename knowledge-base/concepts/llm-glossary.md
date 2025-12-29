# LLM 核心术语表（中英对照）

> 记录于 2025-12-28，用于中英术语对齐，方便与国内外伙伴交流。

## 使用说明

- **英文术语**：行业标准用法，与国际伙伴交流时使用
- **中文翻译**：常见的中文说法（可能有多种译法）
- **一句话解释**：用最简单的话说清楚是什么

---

## 数据与预处理

| 英文术语 | 中文翻译 | 一句话解释 | English (Say) |
|----------|---------|-----------|---------------|
| **Corpus** | 语料 / 语料库 | 训练模型用的大量文本数据 | A corpus is a large collection of text used for training. |
| **Token** | 词元 / Token | 文本处理的最小单位（不一定是完整的词） | A token is the basic unit the model reads and generates. |
| **Tokenizer** | 分词器 / Tokenizer | 把文本切成 token 的工具 | A tokenizer turns text into tokens and token IDs. |
| **Vocabulary** | 词表 / 词汇表 | Token 与 ID 的对应表 | The vocabulary is the mapping between tokens and IDs. |
| **BPE (Byte Pair Encoding)** | 字节对编码 | 一种按统计频率切分 token 的算法 | BPE is a subword tokenization method that merges frequent pairs. |

## 模型结构

| 英文术语 | 中文翻译 | 一句话解释 | English (Say) |
|----------|---------|-----------|---------------|
| **Embedding** | 嵌入 / 向量化 / 词向量 | 把 Token ID 变成向量（一串数字） | An embedding maps a token ID to a vector. |
| **Vector** | 向量 | 一串数字，可以计算距离和相似度 | A vector is a list of numbers representing a token. |
| **Dimension** | 维度 | 向量中数字的个数（如 768 维） | The dimension is the length of the vector, like 768. |
| **Self-Attention** | 自注意力 | 让每个 token 能"看到"其他所有 token | Self-attention lets each token attend to other tokens in the sequence. |
| **Multi-Head Attention** | 多头注意力 | 多个注意力机制并行，从不同角度分析 | Multi-head attention runs several attention heads in parallel. |
| **Transformer** | Transformer（通常不翻译） | LLM 的核心架构 | A Transformer is the core architecture behind modern LLMs. |
| **Encoder** | 编码器 | Transformer 的一部分，负责理解输入 | An encoder reads the input and builds contextual representations. |
| **Decoder** | 解码器 | Transformer 的一部分，负责生成输出 | A decoder generates the output token by token. |
| **Feed-Forward Network (FFN)** | 前馈网络 | Transformer 中的全连接层 | The FFN is the MLP block applied to each token independently. |
| **Layer Normalization** | 层归一化 | 稳定训练的技术 | LayerNorm normalizes each token's hidden vector to stabilize training. |
| **Residual Stream** | 残差主干 / 残差流 | Transformer 每层都在更新的那条“主向量通道” | The residual stream is the main vector pathway updated layer by layer. |
| **Positional Encoding** | 位置编码 | 告诉模型每个 token 的位置 | Positional encoding provides information about token order. |
| **Context Window** | 上下文窗口 | 模型一次能"看到"的最大 token 数 | The context window is the maximum number of tokens the model can see. |
| **Linear Layer** | 线性层 / 全连接层 | \(y=xW+b\)，最常见的可学习映射 | A linear layer applies a learned matrix projection, \(y=xW+b\). |
| **Logits** | Logits / 未归一化分数 | Softmax 之前对每个候选 token 的打分（不是概率） | Logits are unnormalized scores before softmax. |
| **Unembedding / Output Projection** | 反嵌入 / 输出投影层 | 把 hidden 映射回词表 logits 的线性层 | The output projection maps hidden states back to vocabulary logits. |
| **Weight Tying** | 权重共享/绑定 | 让输出层权重与输入 embedding 权重共享（常见技巧） | Weight tying shares the input embedding and output projection weights. |
| **Pre-LN / Post-LN** | 前置/后置层归一化 | LayerNorm 放在子层之前还是残差相加之后的两种结构 | Pre-LN and Post-LN differ in where LayerNorm is placed in the block. |
| **RMSNorm** | 均方根归一化 | 一种 LayerNorm 的变体（只按 RMS 做缩放） | RMSNorm normalizes by the root-mean-square instead of full variance. |

## 训练过程

| 英文术语 | 中文翻译 | 一句话解释 | English (Say) |
|----------|---------|-----------|---------------|
| **Initialization** | 初始化 | 给模型参数一个随机起点 | Initialization sets the starting values of model parameters. |
| **Forward Pass** | 前向传播 | 输入 → 模型 → 输出预测 | In the forward pass, the model produces logits from the input. |
| **Loss Function** | 损失函数 | 衡量预测与正确答案的差距 | The loss function measures how wrong the prediction is. |
| **Cross-Entropy Loss** | 交叉熵损失 | LLM 常用的损失函数 | Cross-entropy loss trains the model to assign higher probability to the correct token. |
| **Teacher Forcing** | 教师强制 | 训练时用真实前缀预测下一个 token（而不是用模型自己生成的前缀） | Teacher forcing uses the ground-truth prefix when predicting the next token. |
| **Backpropagation** | 反向传播 | 计算每个参数对损失的影响 | Backpropagation computes gradients for all parameters. |
| **Gradient** | 梯度 | 参数应该调整的方向和幅度 | A gradient tells you how to change a parameter to reduce the loss. |
| **Gradient Descent** | 梯度下降 | 按梯度方向调整参数的方法 | Gradient descent updates parameters in the direction that reduces loss. |
| **Learning Rate** | 学习率 | 每次调整参数的步长 | The learning rate controls the size of each update step. |
| **Batch** | 批次 | 一次训练用的样本组 | A batch is a group of examples used in one training step. |
| **Epoch** | 轮次 | 完整遍历一次训练数据 | An epoch means one full pass over the training data. |
| **Optimizer** | 优化器 | 具体的参数更新算法（如 Adam） | An optimizer updates parameters using gradients, like Adam. |

## 训练阶段

| 英文术语 | 中文翻译 | 一句话解释 | English (Say) |
|----------|---------|-----------|---------------|
| **Pre-training** | 预训练 | 用海量文本训练基础语言能力 | Pre-training teaches the model general language patterns from large-scale text. |
| **Fine-tuning** | 微调 | 用特定数据调整模型 | Fine-tuning adapts a model to a specific task or domain. |
| **SFT (Supervised Fine-Tuning)** | 监督微调 | 用标注的对话数据微调 | SFT trains the model on instruction-response pairs to follow instructions. |
| **RLHF** | 人类反馈强化学习 | 用人类偏好优化模型 | RLHF optimizes the model toward human preferences. |
| **Preference Data** | 偏好数据 | 同一 prompt 多个回答，让人类选更喜欢哪个/排序 | Preference data contains ranked or chosen responses for the same prompt. |
| **Reward Model** | 奖励模型 | 预测人类对回答的评分 | A reward model predicts which answers humans prefer. |
| **PPO (Proximal Policy Optimization)** | 近端策略优化 | RLHF 常用的强化学习算法 | PPO updates the policy in small, constrained steps. |
| **KL Penalty** | KL 约束/惩罚项 | 约束 RLHF 更新不要离原策略太远（防止学歪） | A KL penalty keeps the updated model close to the reference model. |
| **DPO (Direct Preference Optimization)** | 直接偏好优化 | 一种偏好优化替代路线（不显式跑 RL） | DPO directly optimizes preferences without running full RL. |
| **Alignment** | 对齐 | 让模型行为符合人类期望 | Alignment aims to make model behavior match human intent and values. |

## 推理与使用

| 英文术语 | 中文翻译 | 一句话解释 | English (Say) |
|----------|---------|-----------|---------------|
| **Inference** | 推理 | 使用训练好的模型生成输出 | In inference, we use the trained model to generate outputs. |
| **Prompt** | 提示词 / Prompt | 给模型的输入文本 | The prompt is the text we send to the model as input. |
| **Completion** | 补全 / 生成内容 | 模型生成的输出文本 | A completion is the text the model generates in response. |
| **Sampling** | 采样 | 从概率分布中选择下一个 token | Sampling selects the next token from a probability distribution. |
| **Temperature** | 温度 | 控制输出的随机性 | Temperature controls how random or deterministic the output is. |
| **Top-K Sampling** | Top-K 采样 | 只从概率最高的 K 个中选 | Top-k sampling limits choices to the k most likely tokens. |
| **Top-P Sampling (Nucleus)** | Top-P 采样 / 核采样 | 从累积概率达到 P 的最小集合中选 | Top-p sampling chooses from the smallest set whose total probability exceeds p. |
| **Greedy Decoding** | 贪婪解码 | 总是选概率最高的（Temperature=0） | Greedy decoding always picks the highest-probability token. |
| **Hallucination** | 幻觉 | 模型自信地输出错误或编造的内容 | A hallucination is a confident answer that is incorrect or fabricated. |

## 应用模式

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **RAG (Retrieval-Augmented Generation)** | /ræɡ/（缩写，未验证）；/rɪˈtriːvəl ɔɡˈmɛntɪd ˌdʒɛnəˈreɪʃən/（全称，未验证） | 检索增强生成 | 先检索相关文档，再让 LLM 基于它生成 |
| **Agent (Agent)** | /ˈeɪdʒənt/（未验证） | 智能体 / Agent | 能自主规划和调用工具的 LLM 应用 |
| **Function Calling (Function Calling)** | /ˈfʌŋkʃən ˈkɔlɪŋ/（未验证） | 函数调用 | LLM 输出结构化的函数调用指令 |
| **Chain-of-Thought (CoT)** | /ˌsiː oʊ ˈtiː/（缩写，未验证） | 思维链 | 让模型逐步推理的提示技术 |
| **In-Context Learning (ICL)** | /ˌaɪ siː ˈɛl/（缩写，未验证） | 上下文学习 | 在 prompt 中给例子，模型就能模仿 |
| **Few-Shot (Few-Shot)** | /ˌfjuː ˈʃɑt/（未验证） | 少样本 | 给几个例子 |
| **Zero-Shot (Zero-Shot)** | /ˌzɪroʊ ˈʃɑt/（未验证） | 零样本 | 不给例子，直接问 |

---

## 应用层核心术语（带发音 + What/Why/How）

> 说明：IPA（AmE）需要用权威词典/发音源核验；若未核验，会标注 **“未验证”** 并在 INBOX 留 TODO。

### LLM → Large Language Model
- **IPA (AmE)**：/ˌɛl ɛl ˈɛm/（缩写，未验证）；/lɑrdʒ ˈlæŋɡwɪdʒ ˈmɑdəl/（全称，未验证）
- **中文术语**：大语言模型
- **中文解释**：输入文本后生成后续文本的通用模型（核心是“预测下一个 token”）。
- **English (Say)**：A large language model generates text by predicting the next token given a context.
- **What**：能把自然语言输入变成文本/结构化输出/代码草案的生成模型。
- **Why**：很多任务可统一成“在给定上下文下生成合适的后续内容”。
- **How**：提供 prompt + context，模型输出 logits→采样→逐 token 生成。

### Prompt → Prompt
- **IPA (AmE)**：/prɑmpt/（未验证）
- **中文术语**：提示词 / 提示
- **中文解释**：你给模型的任务说明、约束、材料与输出格式。
- **English (Say)**：A prompt is the instruction and input we give the model, including constraints and the desired output format.
- **What**：一次调用的“任务定义接口”。
- **Why**：不改权重时，主要靠输入来设定任务与边界。
- **How**：写清任务、输入、限制、输出格式；必要时给示例（few-shot）。

### Context → Context
- **IPA (AmE)**：/ˈkɑnˌtɛkst/（未验证）
- **中文术语**：上下文
- **中文解释**：本次调用里模型能看到的全部文本（系统提示/历史/资料/用户输入）。
- **English (Say)**：Context is everything the model can see in a single request, such as system instructions, conversation history, and retrieved documents.
- **What**：模型“这一次能用的工作台”。
- **Why**：模型推理时无跨会话记忆，且只能基于可见输入工作。
- **How**：把必须的信息放入窗口；长材料用摘要/检索/RAG 控制长度与相关性。

### RAG → Retrieval-Augmented Generation
- **IPA (AmE)**：/ræɡ/（缩写，未验证）；/rɪˈtriːvəl ɔɡˈmɛntɪd ˌdʒɛnəˈreɪʃən/（全称，未验证）
- **中文术语**：检索增强生成
- **中文解释**：先检索外部资料，再把资料放进上下文让模型基于它回答。
- **English (Say)**：RAG retrieves relevant documents first, then feeds them into the context so the model can answer grounded in those sources.
- **What**：LLM + 检索系统的组合模式。
- **Why**：解决“知识更新/私有数据/可追溯引用/减少胡编”的需求。
- **How**：把问题向量化检索→取 top-k 文档片段→拼进 prompt→要求引用/约束只基于材料回答。

### Agent → Agent
- **IPA (AmE)**：/ˈeɪdʒənt/（未验证）
- **中文术语**：智能体
- **中文解释**：让模型能规划步骤、调用工具、多轮执行直到完成目标的应用形态。
- **English (Say)**：An agent uses the model to plan and take actions by calling tools, iterating until the goal is achieved.
- **What**：把“一次回答”升级为“多步完成任务”的系统。
- **Why**：现实任务往往需要查资料、计算、写入系统、反复迭代；纯对话不够。
- **How**：给目标→模型产出计划/下一步→触发工具调用→把结果回填→循环到完成/失败退出。

### Skill → Skill
- **IPA (AmE)**：/skɪl/（未验证）
- **中文术语**：技能
- **中文解释**：对某类子任务的可复用能力封装（可由 prompt、工具链、工作流组成）。
- **English (Say)**：A skill is a reusable capability or subroutine the system can invoke to solve a specific type of task reliably.
- **What**：应用层的“可复用动作/子模块”。
- **Why**：把复杂任务拆成稳定组件，提升一致性与可维护性。
- **How**：定义输入输出契约与验收标准；用模板 prompt/函数调用/固定流程实现并评测。

### Tool → Tool
- **IPA (AmE)**：/tuːl/（未验证）
- **中文术语**：工具
- **中文解释**：模型可调用的外部能力（搜索、数据库、计算、下单、代码执行等）。
- **English (Say)**：A tool is an external function or API the model can call to get verifiable results or perform actions.
- **What**：把 LLM 的“说”接到系统的“做”。
- **Why**：降低幻觉风险，提供确定性、可审计、可验证结果。
- **How**：通过 function/tool calling 输出结构化参数→系统执行→返回结果→模型再整合输出。

### Function Calling → Function Calling
- **IPA (AmE)**：/ˈfʌŋkʃən ˈkɔlɪŋ/（未验证）
- **中文术语**：函数调用
- **中文解释**：让模型输出结构化的“调用哪个函数+参数”，由系统执行。
- **English (Say)**：Function calling lets the model produce a structured tool invocation (function name and arguments) that the system executes safely.
- **What**：LLM 与外部工具的安全接口。
- **Why**：避免模型伪造执行结果，提升可控性与可观测性。
- **How**：定义函数 schema→模型选择函数并填参→运行→将返回值注入上下文继续推理。

---

## 易混淆术语辨析

| 容易混淆 | 区别 | English (Say) |
|----------|------|---------------|
| Token vs Word | Token 是处理单位，可能是词、子词或字符；Word 是语言学概念 | A token is a model unit, while a word is a linguistic unit. |
| Training vs Inference | Training 是训练模型；Inference 是使用模型 | Training updates weights; inference uses fixed weights to generate outputs. |
| Fine-tuning vs Prompting | Fine-tuning 改变模型权重；Prompting 只改变输入 | Fine-tuning changes the model; prompting only changes the input. |
| Encoder vs Decoder | Encoder 双向看（理解）；Decoder 单向看（生成） | Encoders process inputs; decoders generate outputs autoregressively. |
| Temperature vs Top-K | Temperature 调整概率分布形状；Top-K 限制候选数量 | Temperature reshapes probabilities; top-k restricts the candidate set. |

---

*此文档持续更新*
