# Universal order-two differential exclusion, complete \(s=0\) and Hilbert-90 \(s=1,2\) abelian elimination, and `(2, 2, 1)` / regular \(D_4\) Roquette obstructions

Let \(k\) be an algebraically closed field of odd characteristic \(p \ge 5\), let \(q = p^a \ge p^2\), and let \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) be a smooth projective connected finite étale matched-fibre span at a single marked point \(P \in Y\) (\(f^{-1}(P) = r^{-1}(\infty)\)) with translation quotient \(W \xrightarrow{V,\, |V|=p^s} Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{G} Y\) (\(0 \le s \le a\), \(p \mid d_0\)). Assume \(d' = d_0 [Y_0 : Y] \le q - 2\) where noted.

## 1. Subcanonical-free differential ramification exclusion `(K_ord_dPhi)`

Assume \(G = A\) is finite abelian with \(p \nmid |A|\) and \(d_0 = p\), with no subcanonical, Bolza, or genus hypothesis on \((Y, P)\). For every \(\chi \in \Phi\), the order \(m := \operatorname{ord}(\chi)\) satisfies
\[
  m \;>\; \frac{p - 1}{2}.
\]
In particular, at \(p = 5\) no character of order \(2\) can lie in \(\Phi\) for any \(q = 5^a \ge 25\), any \(s \in \{0, \dots, a\}\), and any finite abelian group \(A\) of arbitrary prime-to-\(5\) order. Consequently:
1. For every elementary abelian \(2\)-group \(A = C_2^r\) (\(r \ge 1\)), \(\Phi = \emptyset\) and the Fourier support \(T \subseteq \widehat A \setminus \{0\}\) must be sum-free (\((T + T) \cap T = \emptyset\)).
2. At \(q = 125\) with \(A = C_2^4\) (\(d' = 80\)), sum-freeness together with the no-zero-sum/no-\(10\)-zero-sum condition `(F2)` collapses all \(2^{15} - 1 = 32{,}767\) nonempty supports to the single \(\operatorname{GL}_4(\mathbf F_2)\)-orbit of \(168\) five-element zero-sum cap-sets \(T = \{e_1, e_2, e_3, e_4, e_1 + e_2 + e_3 + e_4\}\).

## 2. Sub-layer additive descent \(Z^{(s)}\), complete \(s = 0\) elimination across all \(37\) abelian groups in \(1 \le |A| \le 24\), and Hilbert-90 \(s = 1, 2\) eliminations

For every \(0 \le s \le a - 1\), the separable additive polynomial \(P_V(x) = \prod_{a \in V}(x - a) \in k(Y')\) descends via trace to \(Z^{(s)} := \operatorname{Tr}_{Y'/Y_0}(P_V(x)) \in H^0(Y_0, \mathcal O_{Y_0}(2 p^s P_0))\) with zero intermediate poles between the \(u^{2 p^j}\) terms (\(0 \le j \le s\)), zero \(u^1\)-term, and exact differential \(d Z^{(s)}_\chi = 2 c_0 H_{\chi^{1/p}}^p \alpha\) (\(c_0 \in k^\times\)).

### 2.1. Complete \(s = 0\) abelian elimination (unbounded \(|A|\) and exhaustive \(1 \le |A| \le 24\))
At \(s = 0\) (\(V = \{0\}\)), \(Z^{(0)}_\chi \in H^0(Y, \mathcal L_\chi(2 P))\) exists for every \(\chi \in T\).
- **Unbounded \(|A|\), computation-free:** At \(p = 5\) with no subcanonical hypothesis, \(T\) contains no character of order \(2\) for any \(q = 5^a \ge 25\). At \(q = 125\) and a subcanonical point \(P\) (\(123 \notin \Gamma_P(Y)\)), for any finite abelian \(A\) (\(5 \nmid |A|\)) of arbitrary order:
  - \(T\) contains no character \(\chi\) whose order divides \(246 = 2 \cdot 3 \cdot 41\);
  - \(T\) contains no inverse pair \(\{\chi, -\chi\}\) with \(\operatorname{ord}(\chi) \le 98\) (even) or \(\operatorname{ord}(\chi) \le 49\) (odd).
- **Complete phase-injectivity range \(1 \le |A| \le 24\):** At \(q = 125\) and a subcanonical point \(P\), **every one of all \(37\) abelian groups of order \(1 \le |A| \le 24\)** (covering the entire phase-injectivity range \(d' = 5|A| \le 123\)) is unconditionally eliminated at \(s = 0\) (pushing the \(s = 0\) abelian frontier from \(d' \le 40\) to \(d' \le 120\)).

### 2.2. Universal Hilbert-90 ratio-nonconstancy lemma and explicit \(s = 1, 2\) eliminations at \(q = 125\)
At \(q = 125\) and \(s = 1\), for any finite abelian group \(A\) with \(5 \nmid |A|\), \(9 \le |A| \le 24\), and any support \(T \subseteq \widehat A \setminus \{0\}\) satisfying \(5 T = T\) (in particular every \(\Phi = \emptyset\) support), the leading-to-secondary ratios \(r(\chi) := v_\chi / (v_{\chi^{1/5}})^5\) (\(\chi \in T\)) cannot all be equal.

At \(q = 125\) and a subcanonical point \(P\) (\(123 \notin \Gamma_P(Y)\)), combining \(Z^{(1)}, Z^{(2)}\) monomials with Hilbert-90 clean polar cancellation (`u^{20} -> u^{12}`, `u^{35} -> u^{27}`, `u^{50} -> u^{42}`) proves:
1. **\(A = C_{16}\) (\(d' = 80\)) is unconditionally eliminated for all \(s \in \{0, 1, 2\}\)** (reducing \(C_{16}\) solely to \(s = 3\)).
2. **\(A = C_6 \times C_2\) (\(d' = 60\)), \(A = C_{13}\) (\(d' = 65\)), and \(A = C_2^4\) (\(d' = 80\)) are unconditionally eliminated for \(s \in \{0, 1\}\)**, bringing the \(s = 1\) elimination count to **\(31\) of all \(37\) abelian groups** in \(1 \le |A| \le 24\) (while cutting surviving supports on \(C_{12}\) from \(7 \to 2\) at \(s = 1\) and \(7 \to 3\) at \(s = 2\), on \(C_4^2\) from \(172 \to 112\) at \(s = 1\), on \(C_4 \times C_2^2\) from \(48 \to 32\) at \(s = 1\), on \(C_{24}\) from \(129 \to 77\) at \(s = 2\) and \(49\) at \(s = 1\), and on \(C_{12} \times C_2\) from \(327 \to 159\) at \(s \in \{1, 2\}\)).

## 3. Exhaustive \(\mu_{123}\) `(2, 2, 1)` elimination for degree-\(5\) groups and regular \(D_4\) / \(Q_8\) all-\(s\) obstructions

At \(q = 125\) across **all** \(s \in \{0, 1, 2, 3\}\) and with no Bolza or subcanonical hypothesis:
1. **Zero `(2, 2, 1)` sum-multiplicity \(5\)-tuples in \(\mu_{123}\):** Exhaustive enumeration of all \(\binom{123}{5} = 216{,}798{,}042\) five-subsets of \(\mu_{123}(\overline{\mathbf F}_5) \subset \mathbf F_{5^{20}}\) against all \(614\) targets \(3(S_0 + y)\) (\(y \in \mathcal O(S_0) \setminus \{S_0\}\)) yields zero hits. Hence no \(5\)-tuple of pairwise disjoint \(5\)-subsets of \(\mu_{123}\) summing to \(0\) has sum-multiplicity pattern `(2, 2, 1)`. Consequently, **quadratic \(\Delta\)-degree \(r = 2\) is unconditionally eliminated for every degree-\(5\) bottom step (\(F_{20}, A_5, S_5\), alongside \(D_5\)) at \(d' = 25\)**, reducing \(D_5\) and \(F_{20}\) solely to \(r \in \{1, 3\}\).
2. **Regular \(D_4\) and \(Q_8\) (\(d' = 40\), \(Y_0 \to Y\) Galois of order \(8\)):** In the single-character quotient regime on \(G / Z(G) \cong V_4\) (where \(\operatorname{Tr}_Z(h_1)\) is supported on a single nontrivial character \(\chi_a\)), projecting the \(Z\)-invariant products \((u \cdot h^*(u))^5\) (\(u = h_1 - z^*(h_1)\)) onto \(\chi_a\) and applying Part 1 (`(K_ord_dPhi)`) together with the absence of \(10\)-element zero sums in \(\mu_{123}\) **unconditionally eliminates both \(C_2^2\)-kernel characters (\(\chi_2, \chi_3\)) of regular \(D_4\)** (leaving only the \(C_4\)-kernel character \(\chi_1\) with \(d_0^2 + d_1^2 = d_2^2 + d_3^2\)), and restricts regular \(Q_8\) to the exact two-parameter locus \(d_2 = \pm 2 d_1,\, d_3 = \mp 2 d_0\) (\(d_0, d_1 \ne 0\)).

[Proof](../../Proofs/quotient_geometry/sub_layer_additive_descent_hilbert90_ramification_and_nonabelian_roquette_eliminations.md)
