# Subleading Laurent terms with distinct Roquette phases

Work at \(q = 125\) (with Parts 1 and 2 stated for general prime powers \(q = p^a \ge p^2\), \(p \ge 5\)) over an algebraically closed field \(k\) of characteristic \(p\). Let \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) be a single-point matched-fibre span (\(f^{-1}(P) = r^{-1}(\infty)\), \(g(Y) = (q - 1)/2\)) at a subcanonical point \(P \in Y\) (\(q - 2 \notin \Gamma_P(Y)\)), factoring as \(W \xrightarrow{p^s} Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{\deg k} Y\) with \(p \mid d_0\).

For the finite group exclusions below, assume that the \(d'\) ordinate conjugates have **pairwise distinct leading phases at one lift** of \(P\) to the Galois closure. This is an extra hypothesis. It gives \(d'\le q-2\). The [full-fibre argument](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md) explains the distinction. The sheet expansions in Part 1 hold without this assumption.

## 1. Universal zero-gap Laurent expansion and exact global \(F\)–\(Z^{(s)}\) relation (all \(p \ge 5\), \(q = p^a \ge p^2\))

Let \(t = u^{-1} \in \widehat{\mathcal O}_{Y, P}\) be the formal uniformizer normalized so that \(\alpha = d(-\frac{1}{2} t^{q - 2})\) holds to all orders in \(t\). Then:
1. **Exact sheet expansions:** Every conjugate pair \((x_i, y_i)\) of \((r^* x, r^* y)\) over \(k(Y)\) satisfies
   \[
     y_i \;=\; c_i u^q \;-\; \frac{1}{2} u^{-(q - 2)} \;+\; \sum_{n \ge q / p} b_{i, n} u^{-p n},
     \qquad
     x_i \;=\; c_i u^2 \;+\; \sum_{n = 0}^{\lfloor (2 q - 5) / p \rfloor} a_{i, -p n} u^{-p n} \;-\; \frac{1}{4} u^{-(2 q - 4)} \;+\; O\bigl(u^{-(2 q - 3)}\bigr),
   \]
   with \(c_i \in \mu_{q - 2}(k)\). In particular, \(x_i - c_i u^2 \in k((u^{-p}))\) up to \(u^{-(2 q - 5)}\), and on \(Y_0\) the \(p\)-th root \(h_1 = \operatorname{Tr}_{Y'/Y_0}(r^* y)^{1/p}\) has exact expansion \(h_{1, j} = S_j^{1/p} u^{q/p} + O(u^{-q/p})\) with zero intermediate terms in \((-q/p, q/p)\).
2. **Exact \(s = 1\) expansion and global \(F\)–\(Z^{(s)}\) identity:** At \(q = 125\) and \(s = 1\) (\(V = \mathbf F_5 \beta\), \(P_V(t) = t^5 - \beta^4 t\), \(\varepsilon := -\beta^4 \in k^\times\)),
   \[
     Z^{(1)}_j \;=\; \operatorname{Tr}_{Y'/Y_0}\bigl(P_V(x)\bigr)_j \;=\; S_j^5 u^{10} \;+\; \varepsilon S_j u^2 \;+\; d_j \;+\; \sum_{n = 1}^{49} e_{-5 n, j} u^{-5 n} \;+\; O(u^{-246})
   \]
   and globally on \(Y_0\), \(F = 2 e_2(Y'/Y_0) - h_1^{10} = -(Z^{(1)})^{25} - \beta^{100} (Z^{(1)})^5 - \beta^{120} Z^{(1)}\) (and at \(s = 2\), \(F = -(Z^{(2)})^5 + \gamma Z^{(2)}\)). Consequently, in any polynomial of pole order \(N\) in \(\{e_r(Z^{(1)}), W_{m, a}\}\) (or in abelian eigencomponents \(\{Z^{(1)}_\chi, H_\psi\}\)), the subleading terms at \(u^{N - 8}\), \(u^{N - 16}\), \(u^{N - 24}\), \(u^{N - 32}\) depend **solely** on the leading data \((S_1, \dots, S_k)\) (respectively on the Hilbert-90 ratios \(r(\chi) = v_\chi / v_{\chi^{1/5}}^5\)), with zero dependence on \(d_j, e_{-5n, j}\), or \(h_1\)-tails; and every clean drop-\(8 r\) (\(r \in \{1, 2, 3, 4\}\)) isolates \(N - 8 r \in \Gamma_P(Y)\) once all intermediate poles of lower drops \(\{10, 15, 18, 20, 23, \dots\}\) lie in \(\Gamma_P(Y)\).
3. **Global \(5\)-th root differential descent on \(\Phi\):** For any abelian bottom step \(Y_0 \xrightarrow{A} Y\) and any \(\chi \in \Phi\) (\(d\Phi_\chi = -2 H_{\chi^{1/5}}^5 \alpha\)):
   - at \(s = 1\), \(d(Z^{(1)}_\chi + \beta^4 \Phi_\chi) = 0\), so \(Z^{(1)}_\chi + \beta^4 \Phi_\chi = \Theta_\chi^5\) for a global section \(\Theta_\chi \in H^0(Y, \mathcal L_{\chi^{1/5}}(2 P))\) with leading term \(v_{\chi^{1/5}} u^2\);
   - at \(s = 2\) (\(P_V(t) = t^{25} + c_1 t^5 + c_0 t\)), \(d(Z^{(2)}_\chi - c_0 \Phi_\chi) = 0\), so \(Z^{(2)}_\chi - c_0 \Phi_\chi = (\Theta^{(2)}_\chi)^5\) for \(\Theta^{(2)}_\chi \in H^0(Y, \mathcal L_{\chi^{1/5}}(10 P))\).

## 2. Complete arbitrary-monodromy \(s = 1\) elimination for degree \(3\) (\(d' = 15\)) and degree \(4\) (\(d' = 20\))

At \(q = 125\) with \(s = 1\), \(d_0 = 5\), and \(P \in Y\) subcanonical (\(g(Y) = 62\), \(123 \notin \Gamma_P(Y)\)):
1. **All degree-\(3\) covers eliminated at \(s = 1\) (\(C_3\) and \(S_3\), \(d' = 15\)):** No \(s = 1\) matched-fibre span factors as \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg 3} Y\). Off the \(e_2 = 0\) and aligned \((v_\omega^{1/5})^{123} = (v_{\omega^2}^{1/5})^{123}\) loci (already eliminated for all \(s\) by [recursive \(\Phi\)-closure](recursive_pole_cancellation_and_the_distinct_phase_group_tests.md)), \(W_{1, 2}\) forces \(45 \in \Gamma_P(Y)\) (since its non-degenerate factors over \(\mathbf F_5\) all have degree \(16 \nmid 20\)), and the \(3 \times 3\) pole-\(60 \to 44\) determinant of \((e_2(Z^{(1)})^3, e_3(Z^{(1)})^2, W_{2, 1})\) factors identically as
   \[
     \det(M_{60}) \;=\; \pm \, e_3^3 \, \Delta^3 \, e_2^{27/5} \cdot \Bigl((v_\omega^{1/5})^{123} - (v_{\omega^2}^{1/5})^{123}\Bigr) \;\ne\; 0,
   \]
   forcing \(44 + 44 + 35 = 123 \in \Gamma_P(Y)\) (or \(3 \cdot 27 + 42 = 123\) when \(W_{11, 35} = 0\)).
2. **All degree-\(4\) covers eliminated at \(s = 1\) (\(C_4, C_2^2, D_4, A_4, S_4\), \(d' = 20\)):** No \(s = 1\) matched-fibre span factors as \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg 4} Y\). Every such span satisfies \(e_3 = -(S_1 + S_2)(S_1 + S_3)(S_2 + S_3) \ne 0\), \(e_2 = 0\) forces \(B_2 = 2 e_3^2 \ne 0\) and \(4 \cdot 12 + 75 = 123\), and on \(e_2, e_3 \ne 0\) (\(e_4 = 1\)) the three drop-\(16\) ideals \(I_{80}\) (\(64\)), \(I_{90}\) (\(74\)), and \(I_C\) (\(49\) or \(59\) on \(p_{26} \ne 0\)) all have exact radical equal to the impossible triple-root ideal \((e_2^2 + 2, e_3^2 + 2 e_2)\) (contradicting \(\mu_r \le 2\)), while \(p_{26} = 0, p_6 \ne 0\) forces \(27 + 3 \cdot 32 = 123\) or \(3 \cdot 27 + 42 = 123\), and \(p_{26} = p_6 = 0\) forces either an irreducible degree-\(6\) factor over \(\mathbf F_5\) (impossible in \(\mathbf F_{5^{40}}\)) or an irreducible cubic factor of \(F(T)\) over \(\mathbf F_{5^4}\) (impossible in \(\mathbf F_{5^{80}}\)).

## 3. Complete \(s = 1\) elimination of \(36\) of all \(37\) abelian groups in \(1 \le |A| \le 24\) (and \(15\) of \(16\) \(\operatorname{Aut}\)-orbits of \(C_{24}\))

At \(q = 125\) with \(s = 1\), \(d_0 = 5\), and \(P \in Y\) subcanonical (\(g(Y) = 62\), \(123 \notin \Gamma_P(Y)\)), for every abelian group \(A\) with \(1 \le |A| \le 24\):
1. **Translation invariance and projective dehomogenization:** At every trivial-character pole \(P = 10 a + 25 b = 10 a' + 25 b'\), \(5 \mid (a - a')\), so every drop-\(8\) difference and drop-\(16\) \(3 \times 3\) minor in the Hilbert-90 ratios \(r(\chi) = v_\chi / v_{\chi^{1/5}}^5\) is invariant under \(r_\chi \mapsto r_\chi + \lambda\) and homogeneous in \((r_\chi - r_{\chi_0})\), reducing the \(\overline{\mathbf F}_5\) non-constancy verification to exact affine charts on \(\mathbf P^{d' - 1}(\overline{\mathbf F}_5)\).
2. **Elimination of \(36\) of \(37\) abelian groups across \(1 \le |A| \le 24\) at \(s = 1\):** Combining exact \(\overline{\mathbf F}_5\) drop-\(8\)/\(16\)/\(24\)/\(32\) elimination, \(2\)-value Hilbert-90 pigeonhole against the \(\mu_{123}\) axioms `(M1)`–`(M3)` of [\(\mu_{123}\) zero-sum obstructions](zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md), and the exact pole-\(27\) cancellation section \(\Psi_{\chi_1^5 \chi_2} \in H^0(Y, \mathcal L_{\chi_1^5 \chi_2}(27 P))\) eliminates **every** abelian group of order \(1 \le |A| \le 23\) (newly closing \(C_{12}\), \(C_4^2\), \(C_4 \times C_2^2\)), together with \(C_6 \times C_2^2\) (\(7/7\) \(\operatorname{Aut}\)-orbits, \(399/399\) supports) and \(C_{12} \times C_2\) (\(35/35\) \(\operatorname{Aut}\)-orbits, \(159/159\) supports), and \(15\) of the \(16\) \(\operatorname{Aut}\)-orbits (\(41/49\) supports) of \(C_{24}\). Across all \(37\) abelian groups in the distinct-phase range \(1 \le |A| \le 24\) at \(s = 1\), **only one single \(\operatorname{Aut}\)-orbit survives**: \(A = C_{24} \cong C_8 \times C_3\) with \(T = \{(1, 1), (2, 0)\}\) (\(8\) supports).

The [single-residue obstruction](a_single_residue_excludes_cyclic_roquette_phase_support.md) excludes the remaining support using just the expansion of Part 1, even when phases repeat. Thus the group calculation together with that obstruction covers **all 37 abelian groups** under the distinct-phase hypothesis.

[Proof](../../Proofs/quotient_geometry/subleading_laurent_terms_with_distinct_roquette_phases.md)
