# 输出层：Linear → Logits → Softmax（从隐藏向量到“下一个 token 概率”）

> 记录于 2025-12-29

## 一句话总结

> **LLM 的“输出层”本质是一层线性投影（把 hidden 向量映射到词表大小的向量），得到 logits；Softmax 只是把 logits 变成概率分布。**

---

## 先给一个概念地图（学习顺序）

| 概念 | 一句话解释 | 状态 |
|------|-----------|------|
| Vocabulary Size（词表大小 \(V\)） | 模型“能直接输出的 token 种类数” | ✅ |
| Hidden Dimension（隐藏维度 \(d\)） | 每个 token 的内部表示长度（如 768） | ✅ |
| Linear Layer（线性层/全连接） | \(y = xW + b\)，把一个向量映射到另一个空间 | 🔄 |
| Logits | 还没归一化的“打分”，不是概率 | 🔄 |
| Softmax | 把 logits 变成概率（和为 1） | 🔄 |
| Temperature | 调整 logits 的“尖锐程度”（影响随机性） | ✅ |
| Cross-Entropy / NLL | 训练时常用的损失：让正确 token 概率更高 | ⏳ |

---

## 输出层到底做了什么？

在 Decoder-only LLM 里，每个位置都会产生一个隐藏向量：

```
h_t  ∈ R^d
```

要预测下一个 token，我们需要对词表里的每个 token 都给一个分数（谁更像下一个）。

所以我们用一个线性层把 \(d\) 维映射到 \(V\) 维：

```
logits_t = h_t @ W_out + b

W_out:  d × V
b:      V
logits: V   （每个 token 一个分数）
```

然后 Softmax 把分数变成概率：

```
p_t = softmax(logits_t)   （长度 V，和为 1）
```

> **关键点**：模型真正“学”的是 \(W_{out}\)（以及所有层的参数）。Softmax 不负责“学习”，它只是一个固定的归一化函数。

---

## Logits vs Probabilities：为什么要先有 logits？

因为“打分”和“概率”是两件事：

- **logits**：可以是任意实数（正/负/很大/很小），表示偏好强弱
- **probability**：必须在 \([0,1]\)，并且总和为 1

Softmax 是把“任意实数打分”映射到“合法概率分布”的工具。

---

## 最小例子：3 个候选 token

假设词表里只有 3 个 token：`A, B, C`

模型算出 logits：

```
logits = [2.0, 1.0, -1.0]
```

Softmax 后会得到：

- A 概率最高（因为 2.0 最大）
- B 次之
- C 最低

这里有个非常重要的细节：**Softmax 只关心“相对差距”**，因为它对所有 logits 同时加一个常数不敏感：

```
softmax([2, 1, -1])  == softmax([102, 101, 99])
```

> 直觉：我们只在乎“谁比谁更大”，不在乎整体平移到多大。

---

## Temperature：为什么它能控制“随机性”？

采样时常见写法：

```
p = softmax(logits / T)
```

- \(T\) 小（接近 0）：分布更尖锐，更像“几乎总选第一名”
- \(T\) 大：分布更平，更容易选到非第一名

> 直觉：**Temperature 不是“加噪声”，而是把分数差距“拉大/压小”。**

---

## 训练时为什么总提 “logits + 交叉熵”，而不是 “probabilities + 交叉熵”？

训练时（以语言模型为例）会有一个“正确答案 token” \(y\)：

- 模型输出 logits（长度 \(V\)）
- 损失函数希望：正确 token 的概率更高

最常用是 **Cross-Entropy / Negative Log Likelihood**（交叉熵 / 负对数似然）：

```
loss = -log p[y]
```

但工程实现通常不会先显式算 `p = softmax(logits)` 再取 `-log(p[y])`，而是用 **log-softmax / log-sum-exp** 做数值稳定计算（避免溢出、避免 0 概率导致 -inf）。

> 你现在只需要抓住：**训练时更喜欢直接喂 logits 给“交叉熵实现”，因为它更稳定、更省一步。**

---

## 常见工程点：Weight Tying（输出层权重与 Embedding 共享）

很多语言模型会把输出层权重和输入 embedding 权重“绑在一起”（weight tying）：

```
W_out = W_embed^T
```

直觉是：输入时“把 token 映射到向量空间”，输出时“把向量空间映射回 token”，这两件事在某种程度上互为镜像；共享权重可以减少参数并常常带来更好的泛化（但不是强制）。

---

## 常见误解与边界

1. **“Softmax 就是模型在思考”**  
不是。模型的“计算与知识”都在前面 N 层 Transformer 里；Softmax 只是把最后的分数归一化成概率。

2. **“概率最高的 token 就一定会被选中”**  
只有在贪婪解码（greedy）或 \(T \to 0\) 时才接近如此；采样策略会引入随机性（Top-K / Top-P 等）。

3. **“logits 就是概率”**  
不是。logits 可以是负数、可以大于 1；概率必须在 \([0,1]\) 且总和为 1。

---

## 学习验证（Socratic Check）

1. **为什么说 logits 整体加一个常数不影响 Softmax 结果？这对“数值稳定”有什么用？**
2. **Temperature 是把分布变“尖”还是变“平”？你能用 “logits 差距被放大/缩小” 来解释吗？**
3. **输出层的 \(W_{out}\) 形状为什么是 \(d \times V\)？如果把它写反了会发生什么？**

---

## 最小实验（建议动手）

`experiments/foundations/2025-12-29-layernorm-softmax-stability/`  
用纯 Python 演示：naive softmax 在大 logits 上溢出，而 stable softmax（减去最大值）不改变结果且避免溢出。

---

## 参考

- Vaswani et al., *Attention Is All You Need*, 2017 - [arXiv](https://arxiv.org/abs/1706.03762)

