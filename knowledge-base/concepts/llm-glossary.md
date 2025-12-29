# LLM 核心术语表（中英对照）

> 记录于 2025-12-28，用于中英术语对齐，方便与国内外伙伴交流。

## 使用说明

- **英文术语**：行业标准用法，与国际伙伴交流时使用
- **美式英标发音（IPA, AmE）**：用于正确发音（若未核验会标注“未验证”）
- **中文翻译**：常见的中文说法（可能有多种译法）
- **一句话解释**：用最简单的话说清楚是什么

---

## 数据与预处理

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Corpus** | /ˈkɔrpəs/（未验证） | 语料 / 语料库 | 训练模型用的大量文本数据 |
| **Token** | /ˈtoʊkən/（未验证） | 词元 / Token | 文本处理的最小单位（不一定是完整的词） |
| **Tokenizer** | /ˈtoʊkəˌnaɪzər/（未验证） | 分词器 / Tokenizer | 把文本切成 token 的工具 |
| **Vocabulary** | /vəˈkæbjəˌlɛri/（未验证） | 词表 / 词汇表 | Token 与 ID 的对应表 |
| **BPE (Byte Pair Encoding)** | /ˌbiː piː ˈiː/（未验证）；/ˈbaɪt pɛr ˌɛnˈkoʊdɪŋ/（未验证） | 字节对编码 | 一种按统计频率切分 token 的算法 |

## 模型结构

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Embedding** | /ɛmˈbɛdɪŋ/（未验证） | 嵌入 / 向量化 / 词向量 | 把 Token ID 变成向量（一串数字） |
| **Vector** | /ˈvɛktər/（未验证） | 向量 | 一串数字，可以计算距离和相似度 |
| **Dimension** | /dəˈmɛnʃən/（未验证） | 维度 | 向量中数字的个数（如 768 维） |
| **Self-Attention** | /ˌsɛlf əˈtɛnʃən/（未验证） | 自注意力 | 让每个 token 能看到序列中其他 token |
| **Multi-Head Attention** | /ˌmʌlti hɛd əˈtɛnʃən/（未验证） | 多头注意力 | 多个注意力头并行，从不同角度建模关系 |
| **Transformer** | /trænsˈfɔrmər/（未验证） | Transformer（通常不翻译） | 现代 LLM 的核心网络架构 |
| **Encoder** | /ɛnˈkoʊdər/（未验证） | 编码器 | Transformer 的一部分，负责理解输入 |
| **Decoder** | /diˈkoʊdər/（未验证） | 解码器 | Transformer 的一部分，负责生成输出 |
| **Feed-Forward Network (FFN)** | /ˌfid ˈfɔrwərd ˈnɛtˌwɝk/（未验证）；/ˌɛf ɛf ˈɛn/（未验证） | 前馈网络 | Transformer 中对每个 token 独立应用的 MLP 子层 |
| **Layer Normalization** | /ˈleɪər ˌnɔrməlaɪˈzeɪʃən/（未验证） | 层归一化 | 稳定训练的归一化技术 |
| **Residual Stream** | /rɪˈzɪdʒuəl strim/（未验证） | 残差主干 / 残差流 | Transformer 每层都在更新的主向量通道 |
| **Positional Encoding** | /pəˈzɪʃənəl ɛnˈkoʊdɪŋ/（未验证） | 位置编码 | 告诉模型 token 的位置信息 |
| **Context Window** | /ˈkɑnˌtɛkst ˈwɪndoʊ/（未验证） | 上下文窗口 | 模型一次能看到的最大 token 数 |
| **Linear Layer** | /ˈlɪniər ˈleɪər/（未验证） | 线性层 / 全连接层 | 最常见的可学习映射 \(y=xW+b\) |
| **Logits** | /ˈloʊdʒɪts/（未验证） | Logits / 未归一化分数 | Softmax 之前对每个候选 token 的打分（不是概率） |
| **Unembedding / Output Projection** | /ˌʌnɛmˈbɛdɪŋ/（未验证）；/ˈaʊtpʊt prəˈdʒɛkʃən/（未验证） | 反嵌入 / 输出投影层 | 把 hidden 映射回词表 logits 的线性层 |
| **Weight Tying** | /weɪt ˈtaɪɪŋ/（未验证） | 权重共享/绑定 | 让输出层权重与输入 embedding 权重共享 |
| **Pre-LN / Post-LN** | /ˌpriː ɛl ˈɛn/（未验证）；/ˌpoʊst ɛl ˈɛn/（未验证） | 前置/后置层归一化 | LayerNorm 放在子层前或残差相加后的两种结构 |
| **RMSNorm** | /ˌɑr ɛm ˈɛs nɔrm/（未验证） | 均方根归一化 | LayerNorm 的变体：按 RMS 做缩放（通常不减均值） |

## 训练过程

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Initialization** | /ɪˌnɪʃələˈzeɪʃən/（未验证） | 初始化 | 给模型参数一个随机起点 |
| **Forward Pass** | /ˈfɔrwərd pæs/（未验证） | 前向传播 | 输入 → 模型 → 输出预测 |
| **Loss Function** | /lɔs ˈfʌŋkʃən/（未验证） | 损失函数 | 衡量预测与正确答案的差距 |
| **Cross-Entropy Loss** | /ˌkrɔs ˈɛntrəpi lɔs/（未验证） | 交叉熵损失 | LLM 常用的损失函数 |
| **Teacher Forcing** | /ˈtitʃər ˈfɔrsɪŋ/（未验证） | 教师强制 | 训练时用真实前缀预测下一个 token |
| **Backpropagation** | /ˌbækˌprɑpəˈɡeɪʃən/（未验证） | 反向传播 | 计算每个参数对损失的影响 |
| **Gradient** | /ˈɡreɪdiənt/（未验证） | 梯度 | 参数应该调整的方向和幅度 |
| **Gradient Descent** | /ˈɡreɪdiənt dɪˈsɛnt/（未验证） | 梯度下降 | 按梯度方向调整参数的方法 |
| **Learning Rate** | /ˈlɝnɪŋ reɪt/（未验证） | 学习率 | 每次调整参数的步长 |
| **Batch** | /bætʃ/（未验证） | 批次 | 一次训练用的样本组 |
| **Epoch** | /ˈiːpɑk/（未验证） | 轮次 | 完整遍历一次训练数据 |
| **Optimizer** | /ˈɑptəˌmaɪzər/（未验证） | 优化器 | 具体的参数更新算法（如 Adam） |

## 训练阶段

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Pre-training** | /ˌpriːˈtreɪnɪŋ/（未验证） | 预训练 | 用海量文本训练基础语言能力 |
| **Fine-tuning** | /ˈfaɪn ˌtunɪŋ/（未验证） | 微调 | 用特定数据调整模型 |
| **SFT (Supervised Fine-Tuning)** | /ˌɛs ɛf ˈtiː/（未验证）；/ˈsuːpərˌvaɪzd ˈfaɪn ˌtunɪŋ/（未验证） | 监督微调 | 用标注的对话数据微调 |
| **RLHF (Reinforcement Learning from Human Feedback)** | /ˌɑr ɛl eɪtʃ ˈɛf/（未验证） | 人类反馈强化学习 | 用人类偏好优化模型 |
| **Preference Data** | /ˈprɛfərəns ˈdeɪtə/（未验证） | 偏好数据 | 同一 prompt 多个回答，让人类选更喜欢哪个/排序 |
| **Reward Model** | /rɪˈwɔrd ˈmɑdəl/（未验证） | 奖励模型 | 预测人类对回答的评分 |
| **PPO (Proximal Policy Optimization)** | /ˌpiː piː ˈoʊ/（未验证） | 近端策略优化 | RLHF 常用的强化学习算法 |
| **KL Penalty** | /ˌkeɪ ˈɛl ˈpɛnəlti/（未验证） | KL 约束/惩罚项 | 约束更新不要离参考策略太远（防止学歪） |
| **DPO (Direct Preference Optimization)** | /ˌdiː piː ˈoʊ/（未验证） | 直接偏好优化 | 一种偏好优化替代路线（不显式跑 RL） |
| **Alignment** | /əˈlaɪnmənt/（未验证） | 对齐 | 让模型行为更符合人类期望 |

## 推理与使用

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Inference** | /ˈɪnfərəns/（未验证） | 推理 | 使用训练好的模型生成输出 |
| **Prompt** | /prɑmpt/（未验证） | 提示词 / Prompt | 给模型的输入文本 |
| **Completion** | /kəmˈpliːʃən/（未验证） | 补全 / 生成内容 | 模型生成的输出文本 |
| **Sampling** | /ˈsæmplɪŋ/（未验证） | 采样 | 从概率分布中选择下一个 token |
| **Temperature** | /ˈtɛmprətʃər/（未验证） | 温度 | 控制输出的随机性 |
| **Top-K Sampling** | /ˌtɑp ˈkeɪ ˈsæmplɪŋ/（未验证） | Top-K 采样 | 只从概率最高的 K 个中选 |
| **Top-P Sampling (Nucleus)** | /ˌtɑp ˈpiː ˈsæmplɪŋ/（未验证） | Top-P 采样 / 核采样 | 从累积概率达到 P 的最小集合中选 |
| **Greedy Decoding** | /ˈɡridi dɪˈkoʊdɪŋ/（未验证） | 贪婪解码 | 总是选概率最高的（Temperature=0） |
| **Hallucination** | /həˌluːsəˈneɪʃən/（未验证） | 幻觉 | 模型自信地输出错误或编造的内容 |

## 应用层概念

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **LLM (Large Language Model)** | /ˌɛl ɛl ˈɛm/（未验证）；/lɑrdʒ ˈlæŋɡwɪdʒ ˈmɑdəl/（未验证） | 大语言模型 | 基于上下文生成文本的通用模型（常以“预测下一个 token”为核心目标） |
| **Context (Context)** | /ˈkɑnˌtɛkst/（未验证） | 上下文 | 一次调用里模型能看到的全部输入（系统提示/历史/资料/用户输入） |
| **RAG (Retrieval-Augmented Generation)** | /ræɡ/（缩写，未验证）；/rɪˈtriːvəl ɔɡˈmɛntɪd ˌdʒɛnəˈreɪʃən/（未验证） | 检索增强生成 | 先检索外部资料，再把资料放进上下文让模型基于它回答 |
| **Agent (Agent)** | /ˈeɪdʒənt/（未验证） | 智能体 / Agent | 能规划步骤并调用工具，多轮执行直到完成目标的 LLM 系统形态 |
| **Tool (Tool)** | /tuːl/（未验证） | 工具 | 模型可调用的外部能力（搜索、数据库、计算、执行等） |
| **Skill (Skill)** | /skɪl/（未验证） | 技能 | 对某类子任务的可复用能力封装（由 prompt/工具/流程组成） |
| **Function Calling (Function Calling)** | /ˈfʌŋkʃən ˈkɔlɪŋ/（未验证） | 函数调用 | 让模型输出结构化“调用哪个函数+参数”，由系统执行并回填结果 |
| **Chain-of-Thought (CoT)** | /ˌsiː oʊ ˈtiː/（未验证） | 思维链 | 让模型显式输出分步推理过程的提示方式 |
| **In-Context Learning (ICL)** | /ˌaɪ siː ˈɛl/（未验证） | 上下文学习 | 在 prompt 里给示例，模型在本次上下文中学会模仿 |
| **Few-Shot (Few-Shot)** | /ˌfjuː ˈʃɑt/（未验证） | 少样本 | 给少量示例引导模型输出 |
| **Zero-Shot (Zero-Shot)** | /ˌzɪroʊ ˈʃɑt/（未验证） | 零样本 | 不给示例，直接描述任务让模型完成 |
| **Memory (Memory)** | /ˈmɛməri/（未验证） | 记忆 | 把用户偏好/事实/状态存到外部系统，需要时再检索回填进上下文 |

---

## 易混淆术语辨析

| 英文术语 | IPA (AmE) | 中文翻译 | 一句话解释 |
|----------|-----------|---------|-----------|
| **Token vs Word** | /ˈtoʊkən/（未验证） vs /wɝd/（未验证） | Token vs Word（对比） | Token 是模型处理单位；Word 是语言学“词”的概念 |
| **Training vs Inference** | /ˈtreɪnɪŋ/（未验证） vs /ˈɪnfərəns/（未验证） | 训练 vs 推理（对比） | Training 更新权重；Inference 使用冻结权重生成输出 |
| **Fine-tuning vs Prompting** | /ˈfaɪn ˌtunɪŋ/（未验证） vs /ˈprɑmptɪŋ/（未验证） | 微调 vs 提示（对比） | Fine-tuning 改权重；Prompting 只改输入 |
| **Encoder vs Decoder** | /ɛnˈkoʊdər/（未验证） vs /diˈkoʊdər/（未验证） | 编码器 vs 解码器（对比） | Encoder 侧重理解输入；Decoder 侧重自回归生成 |
| **Temperature vs Top-K** | /ˈtɛmprətʃər/（未验证） vs /ˌtɑp ˈkeɪ/（未验证） | 温度 vs Top-K（对比） | Temperature 调整分布形状；Top-K 限制候选集合大小 |

---

*此文档持续更新*
