# Proof of exact differential identity \(d\Phi_\chi = -2 H_{\chi^{1/p}}^p \alpha\), Cartier relation, and unconditional all-\(s\) elimination of \(C_8\) and \(C_8 \times C_2\)

[Statement](../../Theorems/quotient_geometry/differential_factorization_obstruction_eliminates_c8_and_c8xc2_all_s_roquette.md).

## 1. Exact differential and Cartier identities

Let \(y_1, \dots, y_{d_0}\) be the conjugates of \(r^* y\) over \(k(Y_0)\). Since \(r^* dy = f^* \alpha\) descends to \(Y\), we have \(d y_i = \alpha_0\) (the pullback of \(\alpha\) to \(Y_0\)) for every \(i = 1, \dots, d_0\). Differentiating \(e_2(Y'/Y_0) = \sum_{1 \le i < j \le d_0} y_i y_j\) on \(Y_0\) gives
\[
  d\bigl(e_2(Y'/Y_0)\bigr) \;=\; (d_0 - 1) \Bigl(\sum_{i=1}^{d_0} y_i\Bigr) \alpha_0 \;=\; -e_1(Y'/Y_0) \alpha_0 \;=\; -h_1^p \alpha_0,
\]
since \(p \mid d_0\) and \(e_1(Y'/Y_0) = h_1^p\) by Part 1 of [all-\(s\) quadratic symmetric reduction](../../Theorems/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md). In characteristic \(p\), \(d(h_1^{2p}) = 0\), so \(F = 2 e_2(Y'/Y_0) - h_1^{2p}\) satisfies
\[
  d F \;=\; -2 \, h_1^p \, \alpha_0 \qquad \text{on } Y_0.
\]
Since \(\alpha_0\) is \(A\)-invariant, taking the \(\chi\)-eigencomponent (\(\chi \in \widehat A \setminus \{1\}\)) commutes with \(d\) and with multiplication by \(\alpha\), yielding
\[
  d(F_\chi) \;=\; -2 \, (h_1^p)_\chi \, \alpha \;=\; -2 \, H_{\chi^{1/p}}^p \, \alpha.
\]
For every \(\chi \in \Phi\), \(\Phi_\chi\) differs from \(F_\chi\) by a \(k\)-linear combination of sections of the form \(H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p\) and \(\Phi_\eta^q\) (Part 1 of [recursive \(\Phi\)-closure](../../Theorems/quotient_geometry/recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md)), every one of which is a \(p\)-th power in \(k(Y_0)\) and therefore has zero exterior derivative in characteristic \(p\). Thus
\[
  d(\Phi_\chi) \;=\; d(F_\chi) \;=\; -2 \, H_{\chi^{1/p}}^p \, \alpha \qquad (\forall \chi \in \Phi).
\]
Multiplying \(d(F_\chi) = -2 H_{\chi^{1/p}}^p \alpha\) by \(F_\chi^{p-1}\) gives \(F_\chi^p \frac{d F_\chi}{F_\chi} = -2 F_\chi^{p-1} H_{\chi^{1/p}}^p \alpha\). Applying the Cartier operator \(\mathcal C_p\) (using \(\mathcal C_p(g^p \omega) = g \mathcal C_p(\omega)\) and \(\mathcal C_p(dg/g) = dg/g\)) gives
\[
  d F_\chi \;=\; F_\chi \cdot \frac{d F_\chi}{F_\chi} \;=\; -2 H_{\chi^{1/p}} \, \mathcal C_p\bigl(F_\chi^{p-1} \alpha\bigr).
\]
Substituting \(d F_\chi = -2 H_{\chi^{1/p}}^p \alpha\) and dividing by \(-2 H_{\chi^{1/p}} \ne 0\) (for \(\chi \in T\)) yields \(\mathcal C_p(F_\chi^{p-1} \alpha) = H_{\chi^{1/p}}^{p-1} \alpha\), and the identical calculation gives \(\mathcal C_p(\Phi_\chi^{p-1} \alpha) = H_{\chi^{1/p}}^{p-1} \alpha\) for all \(\chi \in \Phi\).

## 2. Proof of the two universal differential obstructions

### 2.1. Single-character obstruction `(K_dPhi)`
Let \(\eta \in \Phi\). Then \(\Phi_\eta \in H^0(Y, \mathcal L_\eta(2 P))\) has \(\deg(\operatorname{div}_0(\Phi_\eta)) = 2\), so at any zero \(Q \in Y \setminus \{P\}\) of \(\Phi_\eta\), we have \(\operatorname{ord}_Q(\Phi_\eta) \in \{1, 2\}\). Since \(p \ge 5\), \(\operatorname{ord}_Q(\Phi_\eta)\) is prime to \(p\), whence
\[
  \operatorname{ord}_Q(d \Phi_\eta) \;=\; \operatorname{ord}_Q(\Phi_\eta) - 1 \;\in\; \{0, 1\}.
\]
On the other hand, \(\alpha \in H^0(Y, \Omega^1_Y)\) is holomorphic everywhere on \(Y\), so at any zero \(Q \in Y \setminus \{P\}\) of \(H_{\eta^{1/p}}\), Part 1 gives
\[
  \operatorname{ord}_Q(d \Phi_\eta) \;=\; \operatorname{ord}_Q\bigl(-2 H_{\eta^{1/p}}^p \alpha\bigr) \;=\; p \operatorname{ord}_Q\bigl(H_{\eta^{1/p}}\bigr) + \operatorname{ord}_Q(\alpha) \;\ge\; p \;\ge\; 5,
\]
contradicting \(\operatorname{ord}_Q(d \Phi_\eta) \le 1\). Therefore \(\operatorname{supp}(\operatorname{div}_0(\Phi_\eta)) \cap \operatorname{supp}(\operatorname{div}_0(H_{\eta^{1/p}})) = \emptyset\).

If \(q \eta \notin T \cup \{0\}\) and \((q - 1)\eta \in T\), then \(\chi := q \eta = \eta + (q - 1)\eta \in (T + T) \setminus (T \cup \{0\})\) with \(\chi^{1/q} = \eta \in \Phi\). By Part 1 of [recursive \(\Phi\)-closure](../../Theorems/quotient_geometry/recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md), \(\Phi_\eta^{q/p} = c H_{\eta^{1/p}} H_{((q-1)\eta)^{1/p}}\) (\(c \in k^\times\)). Since \(\deg(\operatorname{div}_0(H_{\eta^{1/p}})) = q/p > 0\), \(H_{\eta^{1/p}}\) has at least one zero \(Q \in Y \setminus \{P\}\), which is necessarily a zero of \(\Phi_\eta\), contradicting disjointness.

### 2.2. Coupled-pair tame ramification obstruction `(K_coupled_dPhi)`
Assume \(\operatorname{div}(\alpha) = (q - 3) P\) and suppose distinct \(\chi_1, \chi_2 \in \Phi\) with \(m := \operatorname{ord}(\chi_1 - \chi_2) \in \{2, \dots, p - 1\}\) and \(\delta \in T\) satisfy \(q \chi_1 = \delta + \chi_2 \notin T \cup \{0\}\) and \(q \chi_2 = \delta + \chi_1 \notin T \cup \{0\}\). By Part 1 of [recursive \(\Phi\)-closure](../../Theorems/quotient_geometry/recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md),
\[
  \Phi_{\chi_1}^{q/p} \;=\; c_1 \, H_{\delta^{1/p}} H_{\chi_2^{1/p}},
  \qquad
  \Phi_{\chi_2}^{q/p} \;=\; c_2 \, H_{\delta^{1/p}} H_{\chi_1^{1/p}}
  \qquad (c_1, c_2 \in k^\times).
\]
Since \(\deg(\operatorname{div}_0(H_{\delta^{1/p}})) = q/p > 0\), \(H_{\delta^{1/p}}\) has a zero \(Q \in Y \setminus \{P\}\), which lies in \(\operatorname{supp}(\operatorname{div}_0(\Phi_{\chi_1})) \cap \operatorname{supp}(\operatorname{div}_0(\Phi_{\chi_2}))\). Because \(\chi_1 \ne \chi_2\), \(\operatorname{div}_0(\Phi_{\chi_1}) \ne \operatorname{div}_0(\Phi_{\chi_2})\) (otherwise \(\Phi_{\chi_1}/\Phi_{\chi_2} \in H^0(Y, \mathcal L_{\chi_1 - \chi_2}) = 0\)), so
\[
  \operatorname{div}_0(\Phi_{\chi_1}) \;=\; Q + Q_1,
  \qquad
  \operatorname{div}_0(\Phi_{\chi_2}) \;=\; Q + Q_2
  \qquad (Q_1 \ne Q_2).
\]
Consequently \(\{Q, Q_1\} \cap \{Q, Q_2\} = \{Q\}\), forcing \(\operatorname{div}_0(H_{\delta^{1/p}}) = (q/p) Q\), \(\operatorname{div}_0(H_{\chi_2^{1/p}}) = (q/p) Q_1\), and \(\operatorname{div}_0(H_{\chi_1^{1/p}}) = (q/p) Q_2\). Moreover, \(Q \notin \{Q_1, Q_2\}\): if \(Q = Q_1\), then \(Q \in \operatorname{supp}(\operatorname{div}_0(H_{\chi_2^{1/p}})) \cap \operatorname{supp}(\operatorname{div}_0(\Phi_{\chi_2}))\), contradicting Section 2.1 (and symmetrically \(Q \ne Q_2\)). Thus \(Q, Q_1, Q_2\) are three pairwise distinct points of \(Y \setminus \{P\}\).

Put \(g := \Phi_{\chi_1} / \Phi_{\chi_2}\), which has character \(\chi_1 - \chi_2\) of order \(m\) and exact divisor \(\operatorname{div}(g) = Q_1 - Q_2\). Dividing the two factorizations gives \(g^{q/p} = (c_1/c_2) H_{\chi_2^{1/p}} / H_{\chi_1^{1/p}}\), hence \(H_{\chi_1^{1/p}}^p / H_{\chi_2^{1/p}}^p = \lambda g^{-q}\) with \(\lambda := (c_1/c_2)^p \in k^\times\). Differentiating \(\Phi_{\chi_1} = g \Phi_{\chi_2}\) and substituting Part 1 (\(d\Phi_{\chi_i} = -2 H_{\chi_i^{1/p}}^p \alpha\)) gives the exact global identity
\[
  -2 \, H_{\chi_2^{1/p}}^p \, \alpha \, \bigl(\lambda g^{-q} - g\bigr) \;=\; \Phi_{\chi_2} \, dg.
\]
Since \(\operatorname{ord}(\chi_1 - \chi_2) = m\), the function \(x := g^m \in k(Y)\) descends to \(Y\) with \(\operatorname{div}_Y(x) = m Q_1 - m Q_2\), defining a degree-\(m\) morphism \(x : Y \to \mathbf P^1\) totally ramified of tame index \(m < p\) at \(Q_1\) and \(Q_2\). Because \(dx = m g^{m-1} dg\) (\(p \nmid m\)), we have \(\operatorname{div}(dg) = R_{\mathrm{fin}} - 2 Q_2\), where \(R_{\mathrm{fin}}\) is the ramification divisor of \(x\) on \(Y \setminus \{Q_1, Q_2\}\), of exact degree
\[
  \deg(R_{\mathrm{fin}}) \;=\; \bigl(2 g(Y) - 2\bigr) + (m + 1) - (m - 1) \;=\; 2 g(Y) \;=\; q - 1.
\]
Let \(W \in \operatorname{supp}(R_{\mathrm{fin}}) \setminus \{P, Q\}\). Since \(m < p\), the ramification index \(e_W\) of \(x\) at \(W\) satisfies \(2 \le e_W \le m < p\) (tame).
- On the RHS, \(\operatorname{ord}_W(\Phi_{\chi_2}) = 0\) (as \(W \notin \{P, Q, Q_2\}\)), so \(\operatorname{ord}_W(\Phi_{\chi_2} dg) = \operatorname{ord}_W(R_{\mathrm{fin}}) = e_W - 1\).
- On the LHS, \(\operatorname{ord}_W(H_{\chi_2^{1/p}}) = 0\) (as \(W \notin \{P, Q_1\}\)), \(\operatorname{ord}_W(\alpha) = 0\) (as \(\operatorname{div}(\alpha) = (q - 3) P\) and \(W \ne P\)), and \(g(W) \in k^\times\). Since \(x = g^m\) has tame ramification index \(e_W\) at \(W\) and \(p \nmid m\), \(g = g(W) + c_W t_W^{e_W} + \dots\) with \(c_W \ne 0\). Because \(p \nmid (q + 1)\),
  \[
    \lambda - g^{q+1} \;=\; \bigl(\lambda - g(W)^{q+1}\bigr) - (q + 1) g(W)^q c_W t_W^{e_W} + \dots
  \]
  has valuation either \(0\) (if \(g(W)^{q+1} \ne \lambda\)) or \(e_W\) (if \(g(W)^{q+1} = \lambda\)).

Since \(e_W - 1 \notin \{0, e_W\}\), no such point \(W\) can exist! Hence \(\operatorname{supp}(R_{\mathrm{fin}}) \subseteq \{P, Q\}\), giving \(q - 1 = \deg(R_{\mathrm{fin}}) \le (e_P - 1) + (e_Q - 1) \le 2(m - 1) \le 2p - 4\), contradicting \(q \ge p^2 > 2p - 3\).

## 3. Elimination of \(C_8\) and \(C_8 \times C_2\), and reduction of \(C_{16}\) at \(q = 125\)

- **\(A = C_8\) (\(d' = 40\)):** By Part 3 of [recursive \(\Phi\)-closure](../../Theorems/quotient_geometry/recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md), the only surviving supports are the \(4\) elements of the \(\operatorname{Aut}(C_8)\)-orbit \(T = \{u, 4\}\) (\(u \in (\mathbf Z/8\mathbf Z)^\times\)), each with \(\Phi = \{u\}\). Since \(125 u \equiv 5 u \equiv u + 4 \notin T \cup \{0\}\) and \(124 u \equiv 4 \in T\), `(K_dPhi)` eliminates all \(4\) supports unconditionally.
- **\(A = C_8 \times C_2\) (\(d' = 80\)):** Exhaustive evaluation of `(K_dPhi)` on all \(48\) recursive-\(\Phi\) survivors (`/tmp/litt3_exp/exp296_dphi_kill_filter.c`, `/tmp/litt3_exp/exp297_inspect_c8xc2_c16_c12.py`) eliminates \(40\), leaving exactly \(8\) supports forming a single \(\operatorname{Aut}(C_8 \times C_2)\)-orbit:
  - \(T = \{(u, 0), (u, 1), (4, 1)\}\) (\(u \in \{1, 3, 5, 7\}\)), with \(\Phi = \{(u, 0), (u, 1)\}\), \(\chi_1 - \chi_2 = (0, 1)\) of order \(2\), and \(\delta = (4, 1)\) satisfying \(125(u, 0) = (u+4, 0) = (4, 1) + (u, 1) \notin T \cup \{0\}\) and \(125(u, 1) = (u+4, 1) = (4, 1) + (u, 0) \notin T \cup \{0\}\);
  - \(T = \{(u, 1), (u+4, 0), (0, 1)\}\) (\(u \in \{1, 3, 5, 7\}\)), with \(\Phi = \{(u, 1), (u+4, 0)\}\), \(\chi_1 - \chi_2 = (4, 1)\) of order \(2\), and \(\delta = (0, 1)\) satisfying \(125(u, 1) = (u+4, 1) = (0, 1) + (u+4, 0) \notin T \cup \{0\}\) and \(125(u+4, 0) = (u, 0) = (0, 1) + (u, 1) \notin T \cup \{0\}\).

  All \(8\) supports are therefore unconditionally eliminated by `(K_coupled_dPhi)` with \(m = 2\).
- **\(A = C_{16}\) (\(d' = 80\)) and \(A = C_{24}\) (\(d' = 120\)):** On \(C_{16}\), `(K_dPhi)` eliminates \(28\) of the \(40\) survivors, leaving \(12\): the \(4\) supports \(T = \{u, u+8, 4u\}\) (\(u \in \{1, 3, 5, 7\}\), with \(\Phi = \{u, u+8\}\), \(\chi_1 - \chi_2 = 8\) of order \(2\), \(\delta = 4u\), all killed by `(K_coupled_dPhi)` since \(125 u \equiv 13 u = 4u + (u + 8) \pmod{16}\)) and the \(8\) supports of the single \(\operatorname{Aut}(C_{16})\)-orbit \(T = \{u, 4u\}\) (\(u \in (\mathbf Z/16\mathbf Z)^\times\)). On \(C_{24}\), `(K_dPhi)` reduces \(245\) survivors to \(133\), and `(K_coupled_dPhi)` reduces \(133\) to \(129\) (`/tmp/litt3_exp/exp298_all_dphi_24.c`).

Combining with [geometric-progression bounds](../../Theorems/quotient_geometry/mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md), \(26\) of all \(35\) abelian groups of order \(1 \le |A| \le 24\) (all \(20\) orders \(|A| \notin \{12, 13, 16, 24\}\), including all \(14\) groups with \(|A| \le 11\)) are unconditionally eliminated across all \(s \in \{0, 1, 2, 3\}\). \(\square\)
