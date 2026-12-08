# Exact differential identity \(d\Phi_\chi = -2 H_{\chi^{1/p}}^p \alpha\), Cartier relation, and unconditional all-\(s\) elimination of \(C_8\) (\(d' = 40\)) and \(C_8 \times C_2\) (\(d' = 80\))

Let \(p \ge 5\) be prime, \(q = p^a \ge p^2\), \(k = \overline{\mathbf F}_p\), and \(R_q : y^2 = x^q - x\) (genus \((q - 1)/2\)). Let \(Y\) be any smooth projective connected curve of genus \(g(Y) = (q - 1)/2\) over \(k\) with a point \(P \in Y(k)\), and let \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) be any single-point matched-fibre span (\(f^{-1}(P) = r^{-1}(\infty)\)) such that \(r^* dy = f^* \alpha\) descends to \(Y\), with arbitrary translation layer \(s \in \{0, \dots, a\}\) and ordinate factorization \(Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{A} Y\) where \(p \mid d_0\) and \(A\) is finite abelian of prime-to-\(p\) order.

## Statement

1. **Universal differential and Cartier identities (all \(q = p^a \ge p^2\), arbitrary \(s\), no subcanonical assumption).**
   On \(Y_0\), the quadratic symmetric reduction \(F = 2 e_2(Y'/Y_0) - h_1^{2p}\) of [all-\(s\) quadratic symmetric reduction](all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md) satisfies the exact global differential identity
   \[
     d F \;=\; -2 \, h_1^p \, \alpha \qquad \text{on } Y_0.
   \]
   Taking \(A\)-eigencomponents yields, for every character \(\chi \in \widehat A \setminus \{1\}\):
   \[
     d(F_\chi) \;=\; -2 \, H_{\chi^{1/p}}^p \, \alpha,
     \qquad\text{and for every } \chi \in \Phi:\quad
     d(\Phi_\chi) \;=\; -2 \, H_{\chi^{1/p}}^p \, \alpha,
   \]
   because every \(H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p\) and \(\Phi_\eta^q\) added in constructing \(\Phi_\chi\) is a \(p\)-th power and has identically zero exterior derivative in characteristic \(p\). Applying the Cartier operator \(\mathcal C_p\) to \(\Phi_\chi^{p-1} d\Phi_\chi\) (and \(F_\chi^{p-1} d F_\chi\)) further yields
   \[
     \mathcal C_p\bigl(F_\chi^{p-1} \alpha\bigr) \;=\; H_{\chi^{1/p}}^{p-1} \alpha \quad (\forall \chi \in T),
     \qquad
     \mathcal C_p\bigl(\Phi_\chi^{p-1} \alpha\bigr) \;=\; H_{\chi^{1/p}}^{p-1} \alpha \quad (\forall \chi \in \Phi).
   \]

2. **Two universal differential obstructions to global \(p\)-th root factorizations.**
   - **Single-character obstruction `(K_dPhi)` (no subcanonical assumption):** For any \(\eta \in \Phi\), the supports \(\operatorname{supp}(\operatorname{div}_0(\Phi_\eta))\) and \(\operatorname{supp}(\operatorname{div}_0(H_{\eta^{1/p}}))\) are **disjoint**. In particular, it is impossible to have both \(q \eta \notin T \cup \{0\}\) and \((q - 1)\eta \in T\): otherwise [recursive \(\Phi\)-closure](recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md) gives \(\Phi_\eta^{q/p} = c H_{\eta^{1/p}} H_{((q-1)\eta)^{1/p}}\), forcing every zero \(Q \ne P\) of \(H_{\eta^{1/p}}\) to be a zero of \(\Phi_\eta\) of order \(1\) or \(2\), hence \(\operatorname{ord}_Q(d\Phi_\eta) \in \{0, 1\}\), contradicting \(\operatorname{ord}_Q(-2 H_{\eta^{1/p}}^p \alpha) \ge p\).
   - **Coupled-pair tame ramification obstruction `(K_coupled_dPhi)` (subcanonical \(P\)):** Assume \(\omega_Y \cong \mathcal O_Y((q - 3) P)\) (so \(\operatorname{div}(\alpha) = (q - 3) P\)). It is impossible to have two distinct characters \(\chi_1, \chi_2 \in \Phi\) with \(m := \operatorname{ord}(\chi_1 - \chi_2) \in \{2, \dots, p - 1\}\) and a character \(\delta \in T\) satisfying
     \[
       q \chi_1 = \delta + \chi_2 \notin T \cup \{0\},
       \qquad
       q \chi_2 = \delta + \chi_1 \notin T \cup \{0\}.
     \]
     Otherwise the coupled factorizations \(\Phi_{\chi_1}^{q/p} = c_1 H_{\delta^{1/p}} H_{\chi_2^{1/p}}\) and \(\Phi_{\chi_2}^{q/p} = c_2 H_{\delta^{1/p}} H_{\chi_1^{1/p}}\) force three pairwise distinct points \(Q, Q_1, Q_2 \in Y \setminus \{P\}\) with \(g := \Phi_{\chi_1} / \Phi_{\chi_2}\) of divisor \(Q_1 - Q_2\), a tame degree-\(m\) map \(x := g^m : Y \to \mathbf P^1\) whose finite ramification divisor \(R_{\mathrm{fin}}\) has degree \(2 g(Y) = q - 1\), and the identity \(-2 H_{\chi_2^{1/p}}^p \alpha (\lambda g^{-q} - g) = \Phi_{\chi_2} dg\) (\(\lambda \in k^\times\)), which forbids every tame ramification point \(W \notin \{P, Q\}\) (since \(e_W - 1 \notin \{0, e_W\}\)) and forces \(q - 1 \le 2(m - 1) \le 2p - 4\), contradiction for every \(q = p^a \ge p^2\).

3. **Unconditional all-\(s\) elimination of \(A = C_8\) (\(d' = 40\)) and \(A = C_8 \times C_2\) (\(d' = 80\)), and reduction of \(C_{16}\) to a single orbit at \(q = 125\).**
   At \(q = 125\) and any subcanonical point \(P \in Y(k)\) (arbitrary \(s \in \{0, 1, 2, 3\}\), arbitrary monodromy on \(Y'/Y_0\), no Bolza hypothesis):
   - **\(A = C_8\) (\(d' = 40\)) is unconditionally eliminated** by `(K_dPhi)` (on the sole surviving orbit \(T = \{1, 4\}\), \(\eta = 1 \in \Phi\) satisfies \(125 \cdot 1 = 5 \notin T \cup \{0\}\) and \(124 \cdot 1 = 4 \in T\)). Thus **all three** abelian groups of order \(8\) (\(C_8, C_4 \times C_2, C_2^3\)) and **all \(14\) abelian groups of order \(1 \le |A| \le 11\)** (\(d' \le 55\)) are unconditionally eliminated.
   - **\(A = C_8 \times C_2\) (\(d' = 80\)) is unconditionally eliminated:** `(K_dPhi)` reduces the \(48\) recursive-\(\Phi\) survivors to \(8\) supports (one \(\operatorname{Aut}(C_8 \times C_2)\)-orbit, represented by \(T = \{(1, 0), (1, 1), (4, 1)\}\) with \(\chi_1 = (1, 0), \chi_2 = (1, 1), \delta = (4, 1), m = 2\)), all \(8\) of which are killed by `(K_coupled_dPhi)`.
   - **On \(A = C_{16}\) (\(d' = 80\)):** `(K_dPhi)` reduces the \(40\) survivors to \(12\), and `(K_coupled_dPhi)` eliminates the \(4\) coupled supports \(T = \{u, u + 8, 4u\}\) (\(m = 2\)), leaving only the single \(\operatorname{Aut}(C_{16})\)-orbit \(T = \{1, 4\}\) (\(8\) supports). On \(C_{24}\), `(K_dPhi)` + `(K_coupled_dPhi)` reduce survivors from \(245\) to \(129\).

   Combining with [geometric-progression bounds](mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md), **\(26\) of all \(35\) abelian groups \(A\)** across the complete phase-injectivity range \(1 \le |A| \le 24\) — covering **\(20\) of the \(24\) possible orders** (every \(|A| \notin \{12, 13, 16, 24\}\), including every \(|A| \le 11\)) — are unconditionally eliminated across all \(s \in \{0, 1, 2, 3\}\).

## Scope

Parts 1 and 2 are purely conceptual and require zero computation. Part 3 combines Parts 1–2 with the exhaustive finite-group support lists of [recursive \(\Phi\)-closure](recursive_phi_closure_complete_small_abelian_and_nonabelian_all_s_roquette_elimination.md) and [geometric-progression bounds](mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md), independently verified in C and Python (`/tmp/litt3_exp/exp296_dphi_kill_filter.c`, `/tmp/litt3_exp/exp297_inspect_c8xc2_c16_c12.py`, `/tmp/litt3_exp/exp298_all_dphi_24.c`). No Bolza hypothesis is placed on \(Y\).

[Proof](../../Proofs/quotient_geometry/differential_factorization_obstruction_eliminates_c8_and_c8xc2_all_s_roquette.md)
