# Proof of universal order-two differential exclusion, complete \(s=0\) and Hilbert-90 \(s=1,2\) abelian elimination, and `(2, 2, 1)` / regular \(D_4\) Roquette obstructions

[Statement](../../Theorems/quotient_geometry/sub_layer_additive_descent_hilbert90_ramification_and_nonabelian_roquette_eliminations.md).

## 1. Proof of the subcanonical-free differential ramification exclusion `(K_ord_dPhi)`

Let \(\chi \in \Phi\) have order \(m = \operatorname{ord}(\chi)\) with \(p \nmid m\) and \(2 m < p\). By Part 1 of [differential factorization obstruction](../../Theorems/quotient_geometry/differential_factorization_obstruction_eliminates_c8_and_c8xc2_all_s_roquette.md), \(\Phi_\chi \in H^0(Y, \mathcal L_\chi(2 P))\) satisfies
\[
  d(\Phi_\chi) \;=\; -2 \, H_{\chi^{1/p}}^p \, \alpha,
\]
where \(\alpha \in H^0(Y, \Omega^1_Y)\) is holomorphic everywhere on \(Y\) (with no subcanonical assumption on \(P\)) and \(H_{\chi^{1/p}} \in H^0(Y, \mathcal L_{\chi^{1/p}}((q/p) P))\) has exact pole order \(q/p\) at \(P\) and no other poles.

Since \(\chi^m = 1\), the function \(x := \Phi_\chi^m \in H^0(Y, \mathcal O_Y(2 m P))\) descends to \(Y\) and defines a nonconstant morphism \(x : Y \to \mathbf P^1\) of degree \(\deg(x) = 2 m < p\). Because \(p \nmid m\), differentiating gives
\[
  d x \;=\; m \, \Phi_\chi^{m - 1} \, d\Phi_\chi \;=\; -2 m \, \Phi_\chi^{m - 1} \, H_{\chi^{1/p}}^p \, \alpha.
\]
Since \(\deg(\operatorname{div}_0(H_{\chi^{1/p}})) = q/p \ge p > 0\), \(H_{\chi^{1/p}}\) admits at least one zero \(W \in Y \setminus \{P\}\). On the right-hand side, \(\Phi_\chi\) and \(\alpha\) are holomorphic at \(W\), so
\[
  \operatorname{ord}_W(d x) \;=\; (m - 1)\operatorname{ord}_W(\Phi_\chi) + p \operatorname{ord}_W(H_{\chi^{1/p}}) + \operatorname{ord}_W(\alpha) \;\ge\; p.
\]
On the left-hand side, \(x\) is holomorphic at \(W\) and has degree \(2 m < p\), so its ramification index \(e_W\) at \(W\) satisfies \(1 \le e_W \le 2 m < p\) (automatically tame). Therefore
\[
  \operatorname{ord}_W(d x) \;=\; e_W - 1 \;\le\; 2 m - 1 \;\le\; p - 2 \;<\; p,
\]
a contradiction. Thus \(m > (p - 1)/2\).

At \(p = 5\), this excludes \(m = 2\) from \(\Phi\). If \(A = C_2^r\) (\(r \ge 1\)), every nontrivial character has order \(2\), so \(\Phi = \emptyset\); since \(q \equiv 1 \pmod 2\), \(q T = T\) holds automatically, and \(\Phi = \emptyset\) is equivalent to \((T + T) \cap T = \emptyset\) (sum-freeness). For \(A = C_2^4\) at \(q = 125\), a sum-free subset \(T \subseteq \mathbf F_2^4 \setminus \{0\}\) satisfying `(F2)` (\(\ker(T) \le 2\) and no \(h \ne 0\) with \(\chi(h) = -1\) for all \(\chi \in T\)) cannot lie in any affine hyperplane and cannot contain a sum \(a + b \in T\). Every such subset is a five-element zero-sum cap-set \(\{e_1, e_2, e_3, e_4, e_1 + e_2 + e_3 + e_4\}\) with \(e_1, \dots, e_4\) a basis of \(\mathbf F_2^4\), forming a single \(\operatorname{GL}_4(\mathbf F_2)\)-orbit of size \((15 \cdot 14 \cdot 12 \cdot 8)/5! = 168\) (verified exhaustively over all \(32{,}767\) nonempty masks in `/tmp/litt3_exp/exp325_k_ord2_dphi_all_remaining.c`).

## 2. Sub-layer additive descent \(Z^{(s)}\), complete \(s = 0\) elimination, and Hilbert-90 \(s = 1, 2\) eliminations

Let \(W \xrightarrow{V,\, |V|=p^s} Y' \xrightarrow{\deg p} Y_0 \xrightarrow{A} Y\) with \(0 \le s \le a - 1\), where \(V \le \mathbf F_q\) acts on \(r^* x\) by translation \(x \mapsto x + a\) (\(a \in V\)). The separable additive polynomial
\[
  P_V(t) \;=\; \prod_{a \in V} (t - a) \;=\; t^{p^s} + \sum_{j=0}^{s-1} c_j t^{p^j} \qquad (c_0 \in k^\times)
\]
is \(V\)-invariant, so \(P_V(x) \in k(Y')\). Taking the trace from \(Y'\) to \(Y_0\) gives \(Z^{(s)} := \operatorname{Tr}_{Y'/Y_0}(P_V(x)) \in k(Y_0)\). At a uniformizer \(t = u^{-1}\) at \(P\) normalized so that \(\alpha = (t^{q-3} + O(t^{q-1})) dt\) (killing the \(t^{q-2}\) term as in [the marked residue criterion](../../Theorems/quotient_geometry/finite_phase_residue_criterion_for_roquette_covers.md)), each conjugate \(x_i\) of \(r^* x\) over \(k(Y_0)\) satisfies \(x_i = c_i u^2 + d_i + O(u^{-1})\) with zero \(u^1\)-term (the exact same local expansion that gives the zero-\(u^1\)-term lemma in Part 1 of [recursive \(\Phi\)-closure](../../Theorems/quotient_geometry/recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md)). Hence
\[
  Z^{(s)} \;=\; T_x^{p^s} u^{2 p^s} + \sum_{j=0}^{s-1} c_j T_x^{p^j} u^{2 p^j} + O(1),
\]
with zero intermediate poles between the \(u^{2 p^j}\) terms and zero \(u^1\)-term. Differentiating \(x_i^q - x_i = y_i^2\) gives \(-dx_i = 2 y_i \alpha_0\), whence \(d(P_V(x_i)) = c_0 dx_i = -2 c_0 y_i \alpha_0\) and summing over \(i = 1, \dots, p\) gives \(d Z^{(s)} = -2 c_0 h_1^p \alpha_0\) on \(Y_0\) (after adjusting sign of \(c_0\), \(d Z^{(s)}_\chi = 2 c_0 H_{\chi^{1/p}}^p \alpha\) on every \(\chi\)-eigencomponent).

### 2.1. Complete \(s = 0\) elimination
When \(s = 0\), \(P_V(t) = t\), so \(Z^{(0)}_\chi = v_\chi u^2 + O(1) \in H^0(Y, \mathcal L_\chi(2 P))\) exists for **every** \(\chi \in T\), with \(d Z^{(0)}_\chi = -2 H_{\chi^{1/p}}^p \alpha\).
- **Unbounded \(|A|\):** Part 1 immediately excludes any \(\chi \in T\) of order \(\le (p-1)/2\) (order \(2\) at \(p = 5\)) without assuming \(P\) subcanonical. At \(q = 125\) with \(123 \notin \Gamma_P(Y)\):
  - For any \(\chi \in T\), the monomial \((Z^{(0)}_\chi)^{49} H_{\chi^{1/5}}\) has pole order \(49 \cdot 2 + 25 = 123\) and character \((49 + 5^{-1})\chi = 5^{-1} \cdot 246 \cdot \chi\), which is trivial whenever \(\operatorname{ord}(\chi) \mid 246 = 2 \cdot 3 \cdot 41\); hence no such \(\chi\) can lie in \(T\).
  - For any inverse pair \(\{\chi, -\chi\} \subseteq T\) of order \(m\), as \(k\) ranges over \(0, \dots, 49\) the monomial \((Z^{(0)}_\chi)^{49 - k} (Z^{(0)}_{-\chi})^k H_{\chi^{1/5}}\) has pole order \(123\) and character \((49 - 2k + 5^{-1})\chi\). When \(m\) is even, \(5^{-1}\) is odd so \(49 + 5^{-1}\) is even and the \(50\) consecutive even residues \(49 - 2k + 5^{-1}\) hit \(0 \pmod m\) for all even \(m \le 98\); when \(m\) is odd, \(2\) is invertible modulo \(m\) and \(50\) consecutive steps hit \(0 \pmod m\) for all odd \(m \le 49\).
- **Complete range \(1 \le |A| \le 24\):** There are \(37\) isomorphism classes of abelian groups of order \(1 \le |A| \le 24\); \(27\) are already eliminated across all \(s \in \{0, 1, 2, 3\}\) by [differential factorization obstruction](../../Theorems/quotient_geometry/differential_factorization_obstruction_eliminates_c8_and_c8xc2_all_s_roquette.md) (including the trivial group \(|A| = 1\) and all \(20\) orders \(|A| \notin \{12, 13, 16, 24\}\) plus \(C_8 \times C_2\)). For the remaining \(10\) groups (\(C_{12}, C_6 \times C_2, C_{13}, C_{16}, C_4^2, C_4 \times C_2^2, C_2^4, C_{24}, C_{12} \times C_2, C_6 \times C_2^2\)), exhaustive dynamic-programming verification over all `(F2)`-admissible supports using \(\Phi_{\mathrm{eff}} = T\) and \(H_{\chi^{1/5}}\) (`/tmp/litt3_exp/exp324_s0_all35.c`) yields \(0\) survivors on \(9\) of the \(10\) groups and leaves only the \(12\) singletons on \(C_{13}\), which are unconditionally eliminated across all \(s\) by [geometric-progression bounds](../../Theorems/quotient_geometry/mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md). Thus all \(37\) abelian groups in \(1 \le |A| \le 24\) are unconditionally eliminated at \(s = 0\).

### 2.2. Hilbert-90 ratio-nonconstancy lemma and \(s = 1, 2\) eliminations
Assume \(q = 125\), \(s = 1\), \(9 \le |A| \le 24\) (\(5 \nmid |A|\)), and \(5 T = T\). Write \(P_V(t) = t^5 - \lambda_1 t\) (\(\lambda_1 \in k^\times\)), so
\[
  Z^{(1)}_\chi \;=\; \bigl(v_{\chi^{1/5}}\bigr)^5 u^{10} \;-\; \lambda_1 v_\chi u^2 \;+\; c_\chi \;+\; O(u^{-1}) \qquad (\forall \chi \in T),
\]
and \(H_{\chi^{1/5}} = v_\chi^{1/5} u^{25} + c'_\chi + O(u^{-1})\) (since \(H_{\chi^{1/5}}^5 = (h_1^5)_\chi = v_\chi u^{125} + O(1)\) has no poles between \(u^{125}\) and \(O(1)\)).

Suppose for contradiction that the ratios \(r(\chi) := v_\chi / (v_{\chi^{1/5}})^5\) (\(\chi \in T\)) all take the same value \(\rho \in k^\times\). Choose \(\beta \in k^\times\) with \(\beta^4 = \rho^{-1}\) and set \(w_\chi := v_\chi / \beta\). Then for every \(\chi \in T\),
\[
  w_\chi \;=\; \beta^{-1} \rho \bigl(\beta w_{\chi^{1/5}}\bigr)^5 \;=\; \bigl(w_{\chi^{1/5}}\bigr)^5.
\]
Hence for every \(x \in A\), using \(5 T = T\),
\[
  \Bigl(\frac{T_x}{\beta}\Bigr)^5 \;=\; \sum_{\chi \in T} \chi(x)^5 w_\chi^5 \;=\; \sum_{\psi \in 5 T} \psi(x) w_{\psi^{1/5}}^5 \;=\; \sum_{\psi \in T} \psi(x) w_\psi \;=\; \frac{T_x}{\beta}.
\]
Thus all \(|A| \ge 9\) block sums \(T_x\) lie in \(\beta \cdot \mathbf F_5\). By [\(\mu_{123}\) zero-sum obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), no \(5\)-subset of \(\mu_{123}\) sums to \(0\), so every \(T_x \in \beta \cdot \mathbf F_5^\times\) (cardinality \(4\)). Since \(|A| \ge 9 > 2 \cdot 4\), the pigeonhole principle forces at least three pairwise disjoint \(5\)-subsets of \(\mu_{123}\) to share the same sum, contradicting the uniqueness of equal-sum \(5\)-subset pairs in \(\mu_{123}\). Therefore \(r(\chi)\) is nonconstant on \(T\).

Note also that for any monomial \((Z^{(1)})^a H^b\) of degree \(a \ge 1\) in \(Z^{(1)}\) and \(b \ge 0\) in \(H\), its expansion at \(P\) is
\[
  (Z^{(1)})^a H^b \;=\; C \cdot u^{10 a + 25 b} \;-\; C \lambda_1 \Bigl(\sum_{\chi} m_\chi r(\chi)\Bigr) u^{10 a + 25 b - 8} \;+\; O\bigl(u^{10 a + 25 b - 10}\bigr),
\]
so the secondary pole \(10 a + 25 b - 8\) lies strictly above all \(O(1)\)-induced terms (\(\le 10 a + 25 b - 10\) and \(\le 10 a + 25 b - 25\)). Thus any two trivial-character monomials of the same leading pole \(P_0 = 10 a + 25 b\) with distinct linear forms \(\sum m_\chi r(\chi)\) cancel their leading terms to produce an element of \(\Gamma_P(Y)\) of exact pole order \(P_0 - 8\).

- **\(A = C_{16}\) (\(d' = 80\), \(s \in \{1, 2\}\)):** By [differential factorization obstruction](../../Theorems/quotient_geometry/differential_factorization_obstruction_eliminates_c8_and_c8xc2_all_s_roquette.md), the only surviving supports are \(T = \{u, 4 u\}\) (\(u \in (\mathbf Z/16\mathbf Z)^\times\)) with \(\Phi = \{u\}\). Since \(5(4 u) \equiv 4 u \pmod{16}\), the section \(H_{4 u}\) has character \(4 u\) (pole \(25\)) and \(Z^{(s)}_{4 u}\) has character \(4 u\) (pole \(10\) at \(s = 1\); pole \(50\) at \(s = 2\)). Thus
  \[
    \Phi_u^{24} \bigl(Z^{(1)}_{4 u}\bigr)^5 H_{4 u} \;\in\; H^0\bigl(Y, \mathcal O_Y(123 P)\bigr) \quad (s = 1),
    \qquad
    \Phi_u^{24} Z^{(2)}_{4 u} H_{4 u} \;\in\; H^0\bigl(Y, \mathcal O_Y(123 P)\bigr) \quad (s = 2),
  \]
  since \(24 u + 20 u + 4 u = 48 u \equiv 0\) and \(24 u + 4 u + 4 u = 32 u \equiv 0 \pmod{16}\) while \(48 + 50 + 25 = 123\), contradicting \(123 \notin \Gamma_P(Y)\). The identical monomials \(\Phi_{(u,v)}^{24} (Z^{(1)}_{(2,0)})^5 H_{(2,0)}\) and \(\Phi_{(u,v)}^{24} Z^{(2)}_{(2,0)} H_{(2,0)}\) eliminate all \(4\) supports in the \(\Phi \ne \emptyset\) orbit \(T = \{(u, v), (2, 0)\}\) of \(C_{12}\) at \(s \in \{1, 2\}\).
- **\(A = C_2^4\) (\(d' = 80\), \(s = 1\)):** Up to \(\operatorname{GL}_4(\mathbf F_2)\), \(T = \{e_1, \dots, e_5\}\) with \(e_5 = e_1 + \dots + e_4\). The five pole-\(20\) functions \((Z^{(1)}_{e_i})^2\) have secondary ratios \(2 r(e_i)\), and the five pole-\(35\) functions \(Z^{(1)}_{e_i} H_{e_i}\) have secondary ratios \(r(e_i)\). By Hilbert-90, \(r(e_i)\) is nonconstant, immediately yielding both \(12 \in \Gamma_P(Y)\) and \(27 \in \Gamma_P(Y)\), whence \(27 + 8 \cdot 12 = 123 \in \Gamma_P(Y)\), contradiction.
- **\(A = C_6 \times C_2\) (\(d' = 60\), \(s = 1\)):** Up to \(\operatorname{Aut}(C_6 \times C_2)\), the unique surviving support is \(T = \{(0, 1), (3, 1), (1, 0), (5, 0)\}\) with ratios \(s_1 = r(0,1), s_2 = r(3,1), s_3 = r(1,0), s_4 = r(5,0)\) (verified against the \(96\)-tuple exceptional locus in `/tmp/litt3_exp/exp326_s1_c6xc2_c12_c13_c16_check.sage`). The four pole-\(35\) products \(Z^{(1)}_{(0,1)} H_{(0,1)}, Z^{(1)}_{(3,1)} H_{(3,1)}, Z^{(1)}_{(1,0)} H_{(5,0)}, Z^{(1)}_{(5,0)} H_{(1,0)}\) have secondary ratios \(s_1, s_2, s_3, s_4\), which cannot all coincide by Hilbert-90, giving \(27 \in \Gamma_P(Y)\). The three pole-\(20\) products \((Z^{(1)}_{(0,1)})^2, (Z^{(1)}_{(3,1)})^2, Z^{(1)}_{(1,0)} Z^{(1)}_{(5,0)}\) have ratios \(2 s_1, 2 s_2, s_3 + s_4\): if they are not all equal we obtain \(12 \in \Gamma_P(Y)\) and \(27 + 8 \cdot 12 = 123\); if \(s_1 = s_2\) and \(s_3 + s_4 = 2 s_1\), then nonconstancy forces \(s_3 \ne s_4\), so the two pole-\(50\) products \((Z^{(1)}_{(1,0)})^3 Z^{(1)}_{(3,1)} Z^{(1)}_{(0,1)}\) and \((Z^{(1)}_{(5,0)})^3 Z^{(1)}_{(3,1)} Z^{(1)}_{(0,1)}\) have distinct ratios \(3 s_3 + 2 s_1 \ne 3 s_4 + 2 s_1\), giving \(42 \in \Gamma_P(Y)\) and \(3 \cdot 27 + 42 = 123 \in \Gamma_P(Y)\), contradiction.
- **\(A = C_{13}\) (\(d' = 65\), \(s = 1\)):** By [geometric-progression bounds](../../Theorems/quotient_geometry/mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md), the unique surviving \(\operatorname{Aut}\)-orbit is \(T = \{1, 5, 8, 12\}\). Write \(s_1 = r(1), s_2 = r(5), s_3 = r(12), s_4 = r(8)\). The four pole-\(35\) products \(Z^{(1)}_1 H_{12}, Z^{(1)}_5 H_8, Z^{(1)}_{12} H_1, Z^{(1)}_8 H_5\) have ratios \(s_1, s_2, s_3, s_4\) (not all equal by Hilbert-90), giving \(27 \in \Gamma_P(Y)\). If \(s_1 + s_3 \ne s_2 + s_4\), the two pole-\(20\) products \(Z^{(1)}_1 Z^{(1)}_{12}, Z^{(1)}_5 Z^{(1)}_8\) give \(12 \in \Gamma_P(Y)\) and \(27 + 8 \cdot 12 = 123\). If \(s_1 + s_3 = s_2 + s_4 =: \sigma\), the four pole-\(50\) products \((Z^{(1)}_1)^3 (Z^{(1)}_5)^2\), \((Z^{(1)}_5)^3 (Z^{(1)}_{12})^2\), \((Z^{(1)}_{12})^3 (Z^{(1)}_8)^2\), \((Z^{(1)}_8)^3 (Z^{(1)}_1)^2\) have ratios \(3 s_1 + 2 s_2\), \(3 s_2 + 2 s_3\), \(3 s_3 + 2 s_4\), \(3 s_4 + 2 s_1\); equating the first and third yields \(3 s_1 + 2 s_2 = -3 s_1 - 2 s_2 \pmod 5 \implies s_1 = s_2\) (hence \(s_3 = s_4\)), and equating the first and second then yields \(2 s_1 = 2 s_3 \implies s_1 = s_2 = s_3 = s_4\), contradicting Hilbert-90. Hence \(42 \in \Gamma_P(Y)\) and \(3 \cdot 27 + 42 = 123 \in \Gamma_P(Y)\), contradiction.
- **Remaining reductions at \(s \in \{1, 2\}\):** On \(C_{12}\), the same argument kills the size-\(4\) support \(T = \{(1,0), (3,0), (2,1), (2,2)\}\) at \(s = 1\) (using \((Z^{(1)}_{(1,0)})^2 (Z^{(1)}_{(2,1)})^3\), \((Z^{(1)}_{(1,0)})^2 (Z^{(1)}_{(2,2)})^3\), and \((Z^{(1)}_{(3,0)})^2 (Z^{(1)}_{(2,1)})^3\) at pole \(50\)). Exhaustive runs (`/tmp/litt3_exp/exp327_s1_s2_monomial_all_remaining.c`, `/tmp/litt3_exp/exp328b_s1_full_poles.py`) give the stated surviving counts on \(C_4^2, C_4 \times C_2^2, C_{24}, C_{12} \times C_2\).

## 3. Proof of the `(2, 2, 1)` elimination and regular \(D_4\) / \(Q_8\) obstructions

### 3.1. Zero `(2, 2, 1)` sum-multiplicity \(5\)-tuples in \(\mu_{123}\)
Suppose five pairwise disjoint \(5\)-subsets \(B_1, \dots, B_5 \subset \mu_{123}(\overline{\mathbf F}_5)\) satisfy \(\sum_{j=1}^5 S(B_j) = 0\) with multiplicity pattern `(2, 2, 1)`, i.e. \(S(B_1) = S(B_2) = x\), \(S(B_3) = S(B_4) = y\) (\(x \ne y\)), and \(S(B_5) = z = -2 x - 2 y = 3(x + y)\). By Theorem 229 ([\(\mu_{123}\) zero-sum obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md)), every equal-sum disjoint \(5\)-subset pair in \(\mu_{123}\) lies in the unique \((\mathbf Z/123\mathbf Z \rtimes \langle \times 5 \rangle)\)-orbit \(\mathcal O(S_0)\) of size \(615\). Normalizing by \(\mu_{123} \rtimes \langle \operatorname{Frob}_5 \rangle\) so that \(x = S_0\), we have \(y \in \mathcal O(S_0) \setminus \{S_0\}\) (\(614\) choices), and \(z = 3(S_0 + y)\) must occur as the sum of a \(5\)-subset \(B_5 \subset \mu_{123}\).

The exhaustive multi-threaded C scan `/tmp/litt3_exp/exp301_f20_r2_scan.c` (with targets precomputed in `/tmp/litt3_exp/exp301_f20_r2_s0_check.sage`) iterates over all \(\binom{123}{5} = 216{,}798{,}042\) five-subsets of \(\mu_{123}\) in packed \(\mathbf F_{5^{20}}\) arithmetic and tests membership in the \(614\)-element hash table \(\{3(S_0 + y) : y \in \mathcal O(S_0) \setminus \{S_0\}\}\), returning **\(0\) hits** (even without enforcing disjointness from \(B_1, \dots, B_4\)).

For any degree-\(5\) bottom step \(Y' \xrightarrow{5} Y_0 \xrightarrow{\deg 5} Y\) (\(d' = 25\)) whose five block sums \(T_j\) (\(j \in \mathbf F_5\)) form a quadratic polynomial \(T_j = a (j - j_0)^2 + c'\) (\(a \ne 0\)), we have \(T_{j_0 + 1} = T_{j_0 - 1}\), \(T_{j_0 + 2} = T_{j_0 - 2}\), and \(T_{j_0} = c'\), which is a `(2, 2, 1)` zero-sum \(5\)-tuple (all three values distinct since \(a \ne 0\) and \(\{0, 1, 4\} \subset \mathbf F_5\) are distinct). Hence \(r = 2\) is unconditionally eliminated on every degree-\(5\) group (\(D_5, F_{20}, A_5, S_5\)) across all \(s \in \{0, 1, 2, 3\}\).

### 3.2. Regular \(D_4\) and \(Q_8\) (\(d' = 40\))
Let \(Y_0 \to Y\) be a Galois cover with group \(G \in \{D_4, Q_8\}\) and center \(Z = \{1, z\}\), so \(G / Z \cong V_4\) has four cosets \(0, 1, 2, 3\) (with \(0 = Z\)) and three nontrivial characters \(\chi_1, \chi_2, \chi_3\) (\(\chi_a = +1\) on \(\{0, a\}\) and \(-1\) on the remaining pair \(\{b, c\}\)). Assume \(\operatorname{Tr}_Z(h_1)\) has support \(\{\chi_a\}\) of size \(1\) on \(G / Z\), so the coset sums \(S_k = T_{g_{k,0}} + T_{g_{k,1}}\) satisfy \(S_0 = S_a = s_0 \ne 0\) and \(S_b = S_c = -s_0\). Writing \(d_k := T_{g_{k,0}} - T_{g_{k,1}}\), for every \(i \in \{0, a\}\) and \(j \in \{b, c\}\) we have
\[
  T_{g_{i,0}} + T_{g_{j,0}} \;=\; \frac{d_i + d_j}{2},
  \qquad
  T_{g_{i,0}} + T_{g_{j,1}} \;=\; \frac{d_i - d_j}{2}.
\]
Each is the sum of a \(10\)-element subset of \(\mu_{123}\), which cannot vanish by Theorem 229; hence \(d_i^2 \ne d_j^2\) for all \(i \in \{0, a\}\), \(j \in \{b, c\}\).

Put \(u := h_1 - z^*(h_1)\) on \(Y_0\). Because \(z\) is central and \(z^*(u) = -u\), for every \(h \in G\) the product \(u \cdot h^*(u)\) is \(Z\)-invariant and descends to \(Y_0 / Z\), and its fifth power \(P_h := (u \cdot h^*(u))^5 = u^5 \cdot h^*(u^5)\) has expansion \(A_h(g) u^{250} + B_h(g) u^{125} + O(1)\) with no intermediate poles. Let \(P_{h, \chi_a}\) be its \(\chi_a\)-eigencomponent. If the leading \(u^{250}\)-coefficient \(c_h := \sum_{g \in G} \chi_a(g) (T_g - T_{z g})(T_{h g} - T_{z h g})\) is nonzero, then subtracting suitable scalar multiples of \(P_{h, \chi_a}\) and \(H_{\chi_a}^5\) from \(F_{\chi_a} = -v_{\chi_a}^{125} u^{250} + v_{\chi_a} u^2 + O(1)\) produces a nonzero section \(\Phi_{\chi_a} \in H^0(Y, \mathcal L_{\chi_a}(2 P))\) whose exterior derivative satisfies \(d(\Phi_{\chi_a}) = d(F_{\chi_a}) = -2 H_{\chi_a}^5 \alpha\) (as both \(P_{h, \chi_a}\) and \(H_{\chi_a}^5\) are global \(5\)-th powers). Since \(\operatorname{ord}(\chi_a) = 2\), this contradicts Part 1 (`(K_ord_dPhi)`).

Therefore \(c_h = 0\) for all \(h \in G\). Direct evaluation (`/tmp/litt3_exp/exp299_q8_d4_deg8.sage`, `/tmp/litt3_exp/exp300_d4_all3_and_q8.sage`) yields:
- **Regular \(D_4\) with \(\chi_2\) (kernel \(C_2^2\), cosets \(\{0, 2\}\) vs \(\{1, 3\}\)):** \(c_1 = 2(d_0^2 - d_1^2 + d_2^2 - d_3^2) = 0\), \(c_r = -d_0 d_1 + d_2 d_3 = 0\), \(c_s = -(d_0 d_2 - d_1 d_3) = 0\). Then \(d_0(d_1^2 - d_2^2) = d_1(d_0 d_1) - d_2(d_0 d_2) = d_1 d_2 d_3 - d_2 d_1 d_3 = 0\) and similarly \(d_3(d_1^2 - d_2^2) = 0\), forcing either \(d_1^2 = d_2^2\) (contradicting \(d_2^2 \ne d_1^2\)) or \(d_0 = d_3 = 0\) (contradicting \(d_0^2 \ne d_3^2\)).
- **Regular \(D_4\) with \(\chi_3\) (kernel \(C_2^2\), cosets \(\{0, 3\}\) vs \(\{1, 2\}\)):** \(c_1 = -2(-d_0^2 + d_1^2 + d_2^2 - d_3^2) = 0\), \(c_r = -(d_0 d_1 + d_2 d_3) = 0\), \(c_{s'} = -(d_1 d_2 + d_0 d_3) = 0\). Then \(d_0(d_1^2 - d_3^2) = d_1(d_0 d_1) - d_3(d_0 d_3) = -d_1 d_2 d_3 + d_3 d_1 d_2 = 0\) and \(d_2(d_1^2 - d_3^2) = 0\), forcing either \(d_1^2 = d_3^2\) or \(d_0 = d_2 = 0\), both contradicting \(d_i^2 \ne d_j^2\).
- **Regular \(Q_8\) (all three \(\chi_a\) equivalent under \(\operatorname{Aut}(Q_8)\)):** \(c_1 = 0, c_i = 0, c_j = 0\) yield \(-d_0^2 + d_1^2 + d_2^2 - d_3^2 = 0\), \(d_0 d_1 = d_2 d_3\), \(d_0 d_2 = -d_1 d_3\). Hence \(d_0(d_1^2 + d_2^2) = d_3(d_1^2 + d_2^2) = 0\). If \(d_0 = d_3 = 0\), then all four blocks in cosets \(0\) and \(3\) share the same sum \(s_0 / 2\), contradicting Theorem 229; thus \(d_1^2 + d_2^2 = 0\) and \(d_0^2 + d_3^2 = 0\), giving \(d_2 = \pm 2 d_1\) and \(d_3 = \mp 2 d_0\) with \(d_0, d_1 \ne 0\). \(\square\)
