# Fixed-Width Attention Spectral Correction

**Boundary-regime clarification of the spectral-gap claim in Nait Saada, Naderi & Tanner (ICML 2025)**  
James Paul Jackson · v1.0.0 · 2026-12-01

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![arXiv](https://img.shields.io/badge/arXiv-2410.07799-b31b1b.svg)](https://arxiv.org/abs/2410.07799)

> Under fixed Gaussian head dimension \(h > 16\) and growing context length \(T\), the nonleading singular value \(s_2(A_T)\) of the softmax attention matrix does not satisfy the claimed finite limiting value for \(\sqrt{T}\,s_2(A_T)\). Instead \(\liminf s_2(A_T) > 0\) almost surely, so \(\sqrt{T}\,s_2(A_T)\to\infty\).

## Concise Statement

For independent standard Gaussian queries and keys of fixed dimension \(h>16\), the row-stochastic attention matrix \(A_T\) satisfies
\[
\liminf_{T\to\infty}s_2(A_T)\ge c_h>0
\]
almost surely. Consequently the paper’s stated finite limit for \(\sqrt{T}\,s_2(A_T)\) does not hold in the fixed-width regime.

## Independence Gap

The exact independence assumption used to invoke the random-Markov-matrix theorem fails: for distinct columns,
\[
\operatorname{Cov}(Z_{ij},Z_{il})=\operatorname{Var}\bigl(\exp(\|q_i\|^2/(2h))\bigr)>0.
\]
This is a proof gap, not a refutation of every spectral conclusion.

## Scope

This is a boundary-regime counterexample. It does not invalidate the paper’s proportional-width results, empirical observations, or the practical utility of removing the Perron component when a spectral gap is present. Hayase et al. (AISTATS 2026) already correct the bulk for the neglected dependence; Jerschow (2026) treats the proportional edge.

## Directory

```
docs/          research note
code/          verification scripts
evidence/      numerical results
audit/         independent review and author draft
```

## Reproduction

```bash
pip install -r code/requirements.txt
python code/verify.py
```

## Citation

```bibtex
@misc{jackson2026fixedwidth,
  title={Fixed-Width Gaussian Attention Does Not Universally Exhibit Vanishing Nonleading Singular Values},
  author={Jackson, James Paul},
  year={2026},
  url={https://github.com/jacksonjp0311-gif/Fixed-Width-Attention-Spectral-Correction}
}
```
