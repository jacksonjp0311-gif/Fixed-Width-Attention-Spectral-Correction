#!/usr/bin/env python3
"""Fixed-width verification for softmax attention singular values."""
import numpy as np
from numpy.linalg import svd

def attention_s2(T, h, seed=0):
    rng = np.random.default_rng(seed)
    Q = rng.normal(size=(T, h))
    K = rng.normal(size=(T, h))
    scores = Q @ K.T / np.sqrt(h)
    scores -= scores.max(axis=1, keepdims=True)
    Z = np.exp(scores)
    A = Z / Z.sum(axis=1, keepdims=True)
    s = svd(A, compute_uv=False)
    return s[0], s[1], np.sqrt(T) * s[1]

if __name__ == "__main__":
    print("T\th\ts1\ts2\tsqrtT_s2")
    for T in [32, 64, 128]:
        for h in [17, 32, T]:
            s1, s2, st = attention_s2(T, h, seed=42)
            print(f"{T}\t{h}\t{s1:.4f}\t{s2:.4f}\t{st:.4f}")
