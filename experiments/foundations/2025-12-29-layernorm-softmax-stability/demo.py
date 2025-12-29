from __future__ import annotations

import math
from typing import List


def softmax_naive(xs: List[float]) -> List[float]:
    exps = [math.exp(x) for x in xs]  # may overflow
    s = sum(exps)
    return [e / s for e in exps]


def softmax_stable(xs: List[float]) -> List[float]:
    m = max(xs)
    exps = [math.exp(x - m) for x in xs]
    s = sum(exps)
    return [e / s for e in exps]


def mean(xs: List[float]) -> float:
    return sum(xs) / len(xs)


def variance(xs: List[float]) -> float:
    mu = mean(xs)
    return sum((x - mu) ** 2 for x in xs) / len(xs)


def layer_norm(xs: List[float], eps: float = 1e-5) -> List[float]:
    mu = mean(xs)
    var = variance(xs)
    denom = math.sqrt(var + eps)
    return [(x - mu) / denom for x in xs]


def pretty(xs: List[float], n: int = 6) -> str:
    return "[" + ", ".join(f"{x:.{n}f}" for x in xs) + "]"


def main() -> None:
    print("== Softmax overflow demo ==")
    logits_big = [1000.0, 1001.0, 1002.0]
    print("logits:", logits_big)

    try:
        p_naive = softmax_naive(logits_big)
        print("naive softmax:", pretty(p_naive), "sum=", sum(p_naive))
    except OverflowError as e:
        print("naive softmax overflowed:", repr(e))

    p_stable = softmax_stable(logits_big)
    print("stable softmax:", pretty(p_stable), "sum=", sum(p_stable))

    print("\n== Softmax shift invariance demo ==")
    a = [2.0, 1.0, -1.0]
    b = [x + 100.0 for x in a]
    pa = softmax_stable(a)
    pb = softmax_stable(b)
    print("a:", a, "softmax(a):", pretty(pa))
    print("b:", b, "softmax(b):", pretty(pb))

    print("\n== LayerNorm scale demo ==")
    x = [0.2, 0.1, 0.0, 0.3]
    x_scaled = [v * 1000.0 for v in x]
    for name, vec in [("x", x), ("x_scaled", x_scaled)]:
        mu = mean(vec)
        std = math.sqrt(variance(vec))
        print(f"{name}: {vec}  mean={mu:.6f}  std={std:.6f}")

        ln = layer_norm(vec)
        ln_mu = mean(ln)
        ln_std = math.sqrt(variance(ln))
        print(f"  layer_norm({name}) = {pretty(ln)}  mean={ln_mu:.6f}  std={ln_std:.6f}")


if __name__ == "__main__":
    main()

