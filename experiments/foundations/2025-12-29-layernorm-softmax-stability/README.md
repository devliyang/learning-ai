# LayerNorm / Softmax 的“数值稳定”直觉（最小实验）

> 记录于 2025-12-29  
> 路径：`experiments/foundations/2025-12-29-layernorm-softmax-stability/`

## 假设（Hypothesis）

> 如果 logits 很大（例如上千），直接做 `exp(logits)` 会溢出；用 “减去最大值” 的 stable softmax 可以避免溢出，并且不改变概率结果。LayerNorm 通过把向量拉回稳定尺度，能缓解“尺度漂移”导致的数值不稳定风险。

## 方法（Method）

- **设置**：只用 Python 标准库实现 softmax 与 layernorm（无第三方依赖）
- **对照组**：
  - naive softmax：`softmax(x) = exp(x)/sum(exp(x))`
- **实验组**：
  - stable softmax：先减去最大值 `m=max(x)`，再算 `exp(x-m)`
  - layernorm：对一个向量做 mean/var 标准化（观察 mean≈0、std≈1）
- **变量**：只改变 softmax 的实现方式；以及是否对向量做 LN

## 指标（Metrics）

- **主指标**：
  - 是否发生溢出（OverflowError / inf / nan）
  - softmax 输出是否满足“和为 1”
- **护栏指标**：
  - stable softmax 与“整体加常数”的不变性（shift invariance）
  - layernorm 后 mean/std 是否接近 0/1

## 结果（Results）

运行：

```bash
python3 experiments/foundations/2025-12-29-layernorm-softmax-stability/demo.py
```

预期观察：

- naive softmax 在 `logits=[1000,1001,1002]` 上会溢出（或产生 inf）
- stable softmax 能正常输出概率且和为 1
- `softmax([2,1,-1]) == softmax([102,101,99])`
- LayerNorm 会把向量拉到 mean≈0、std≈1 的尺度

## 结论（Conclusion）

- **是否支持假设**：支持。稳定版 softmax 的“减去最大值”不会改变结果，但能避免溢出；LayerNorm 的作用可以直觉化为“稳压器”，降低尺度漂移带来的数值风险。
- **下一步**：
  - 把这个实验与 `knowledge-base/foundations/layer-norm.md`、`knowledge-base/foundations/output-layer-softmax-logits.md` 互相链接（在读文档时随手能跑起来）。

## 参考（可选）

- Ba, Kiros, Hinton, *Layer Normalization*, 2016 - [arXiv](https://arxiv.org/abs/1607.06450)（Checked: 2025-12-29）
