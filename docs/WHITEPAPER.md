# Fixed-Width Gaussian Attention: A Boundary-Regime Counterexample

**Version:** 1.0.0  
**Author:** James Paul Jackson  
**Date:** 2026-12-01  

## Abstract

The spectral analysis of Nait Saada, Naderi & Tanner (ICML 2025) establishes a spectral gap for i.i.d. Markov attention matrices and concludes that \(\sqrt{T}\,s_2(A_T)\) converges to a finite positive constant. Under the paper’s Gaussian query/key model with fixed head dimension \(h>16\), the entries of a single row of the pre-softmax matrix are not independent. A direct second-moment argument plus a two-dimensional min-max construction yields
\[
\liminf_{T\to\infty}s_2(A_T)>0
\]
almost surely, so \(\sqrt{T}\,s_2(A_T)\to\infty\). The result is a boundary-regime clarification; it does not overturn the proportional-width theory or the empirical findings of the original work.

## 1. Independence Gap

Let \(q_i,k_j,k_l\) be independent standard Gaussians in \(\mathbb{R}^h\). The pre-softmax scores \(Z_{ij}=\exp(q_i^\top k_j/\sqrt{h})\) satisfy
\[
\operatorname{Cov}(Z_{ij},Z_{il})=\operatorname{Var}\bigl(\exp(\|q_i\|^2/(2h))\bigr)>0
\]
for \(j\neq l\). The fourth-moment condition required by the cited random-Markov theorem is therefore not met for fixed \(h\). This is a gap in the justification, not a demonstration that every spectral conclusion is false.

## 2. Fixed-Width Counterexample

Let \(f_j=\operatorname{sign}(k_{j1})\) and let \(U_T\) have columns \(1/\sqrt{T}\) and \(f/\sqrt{T}\). By the strong law, \(U_T^\top U_T\to I_2\). Gaussian exponential tilting gives the limiting conditional expectation
\[
g(q)=2\Phi(q_1/\sqrt{h})-1.
\]
Restricting to a compact query ball of radius \(M\) and applying the singular-value min-max principle on \(\operatorname{span}(U_T)\) produces
\[
\liminf_{T\to\infty}s_2(A_T)\ge\sqrt{\min\bigl(\mathbb{P}(\|Q\|\le M),\mathbb{E}[g(Q)^2\mathbf{1}_{\|Q\|\le M}]\bigr)}>0
\]
almost surely for any \(M>0\). Hence \(\sqrt{T}\,s_2(A_T)\to\infty\).

## 3. Numerical Confirmation

For fixed \(h=17\), \(\sqrt{T}\,s_2\) grows with \(T\) (approximately 2.7 at \(T=32\), 3.6 at \(T=64\), 4.3 at \(T=128\)). When \(h\) scales with \(T\) the quantity remains bounded near the bulk edge.

## 4. Prior Art and Limitations

Hayase, Collins & Karakida (AISTATS 2026) already identify the dependence and correct the bulk spectrum. Jerschow (2026) treats the proportional-growth edge. The present note supplies an explicit fixed-width counterexample and does not claim novelty for the independence observation. It does not address the paper’s empirical results or the practical effect of removing the Perron component under regimes where a gap is present.

## Bibliography

- Nait Saada, Naderi & Tanner (2025). Mind the Gap. ICML 2025 / arXiv:2410.07799.
- Hayase, Collins & Karakida (2026). arXiv:2510.06685.
- Jerschow (2026). arXiv:2609.23949.
