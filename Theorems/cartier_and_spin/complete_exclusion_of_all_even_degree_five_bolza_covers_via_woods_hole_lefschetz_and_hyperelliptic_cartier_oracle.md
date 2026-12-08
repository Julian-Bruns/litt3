# Complete Ordinary Exclusion of All \(3{,}930\) Even \(S_5\)-Covers (and All \(\iota_B\)-Invariant Degree-Five Covers) of the Bolza Curve via Woods Hole Lefschetz and the Hyperelliptic Cartier Oracle

Let \(k = \overline{\mathbf F}_5\) and let \(B : y^2 = x^5 - x\) be the Bolza curve over \(k\). By [exact Bolza Verschiebung and even \(S_5\) census](bolza_even_s5_and_sl2_f25_census_period_m_line_dynamics_and_o63_degree_three_prym.md), \(B\) admits exactly \(3{,}930 = 15 \times 262\) connected degree-\(5\) finite étale \(S_5\)-covers of even central-lifting parity \(w_2 = 0\) (corresponding to stable bundles \(E \in \mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\) with \(F_{\mathrm{abs}}^*(E) \cong E \otimes T_0\), \(T_0 \in J(B)[2] \setminus \{0\}\)).

## Theorem

1. **Exact Weierstrass-action dichotomy and Woods Hole Lefschetz exclusion of all non-hyperelliptic even \(S_5\)-covers (for any \(5\)-rank-\(0\) genus-\(2\) curve).**
   Let \(C / k\) be **any** smooth projective connected genus-\(2\) curve with \(5\)-rank \(\gamma(C) = 0\), and let \(Z_5 \to C\) be any connected degree-\(5\) finite étale \(S_5\)-cover of even lifting parity \(w_2 = 0\), with sign-character line bundle \(T_0 = \mathcal O_C(W_1 - W_2) \in J(C)[2] \setminus \{0\}\) and corresponding stable bundle \(E \in \mathcal SU_C(2, \mathcal O_C) \cong \mathbf P^3\).
   - Because \(\iota_C = \mathrm{id}\) on \(\mathcal SU_C(2, \mathcal O_C)\), \(\iota_C\) lifts to an involution \(\tilde\iota \in \operatorname{Aut}(Z_5)\), and Woods Hole Lefschetz on \(\operatorname{End}_0(E)\) forces \(\operatorname{Tr}(\operatorname{Ad}(\sigma_{W_i})) = -1\) at all six Weierstrass points \(W_1, \dots, W_6\) of \(C\). Consequently, \(\tilde\iota\) has no unramified (\([1^5]\)) Weierstrass fibre, and \(Z_5 \to C\) falls into exactly one of two parities:
     - **Parity 1 (non-hyperelliptic, elliptic quotient \(X = Z_5/\langle\tilde\iota\rangle\) of genus \(1\), \(10\) fixed points):** \(\tilde\iota\) acts as a single transposition \([2, 1, 1, 1]\) at \(W_1, W_2\) and a double transposition \([2, 2, 1]\) at \(W_3, W_4, W_5, W_6\), with Woods Hole Lefschetz eigenvalues \((+1, +1, -1)\) on \(H^1(C, \operatorname{End}_0(E) \otimes T_0)\);
     - **Parity 0 (hyperelliptic, \(Z_5/\langle\tilde\iota\rangle \cong \mathbf P^1\), \(14\) fixed points):** \(\tilde\iota = \iota_{Z_5}\) acts as a double transposition \([2, 2, 1]\) at \(W_1, W_2\) and a single transposition \([2, 1, 1, 1]\) at \(W_3, W_4, W_5, W_6\), with Woods Hole Lefschetz eigenvalues \((-1, -1, +1)\) on \(H^1(C, \operatorname{End}_0(E) \otimes T_0)\).
   - **Unconditional Parity-1 exclusion:** Every non-hyperelliptic (Parity-1) even \(S_5\)-cover \(Z_5 \to C\) admits **no finite étale morphism \(g : Z_5 \to Y\) to any ordinary smooth projective connected curve \(Y / k\) of any genus \(g(Y) \ge 2\)**.

2. **Exact enumeration (\(1{,}350\) hyperelliptic \(+ 2{,}580\) non-hyperelliptic) and complete Cartier-oracle exclusion of all \(1{,}350\) even hyperelliptic \(S_5\)-covers of Bolza \(B\).**
   On the Bolza curve \(B : y^2 = x^5 - x\):
   - Every degree-\(5\) rational map \(p : \mathbf P^1_u \to \mathbf P^1_x\) with branch profile \([2, 2, 1]\) at two points of \(\mathbf P^1(\mathbf F_5)\) and \([2, 1, 1, 1]\) at the other four has full monodromy \(S_5\) and lifting parity \(w_2 = 0\) (since every \(\iota_B\)-fixed bundle in the odd moduli space \(\mathcal SU_B(2, \mathcal O_B(\infty)) \cong Q_1 \cap Q_2\) lies on a coordinate hyperplane \(Z_i = 0\) and therefore has an unramified \([1^5]\) Weierstrass fibre).
   - For fixed \(T_0 = \mathcal O_B(0 - \infty)\), normalizing \(p(u) = c u (u^2 + a u + b)^2 / ((u - 1)^2 (u - r)^2)\) yields a zero-dimensional saturated ideal of degree \(45\) in \((a, b, r)\) whose elimination polynomial in \(r\) factors over \(\mathbf F_5\) into \(7\) irreducible factors of degrees \((1, 4, 4, 4, 4, 14, 14)\). Quotienting by the \(u \mapsto u/r\) symmetry and multiplying by the \(4\) scalings \(c^4 = -e_4/e_0\) yields **exact count \(90 = 2 + 88\)** Parity-0 (hyperelliptic) and **\(172\)** Parity-1 (non-hyperelliptic) even \(S_5\)-covers per \(T_0\), hence
     \[
       3{,}930 \;=\; 1{,}350\ \text{(hyperelliptic, Parity 0)} \;+\; 2{,}580\ \text{(non-hyperelliptic, Parity 1)}
     \]
     across all \(15\) nontrivial \(T_0 \in J(B)[2] \setminus \{0\}\).
   - Across **all \(7\)** Galois factors and all \(4\) scaling roots \(c\) (covering all \(1{,}350\) even hyperelliptic \(S_5\)-covers), exact \(6 \times 6\) Cartier–Manin computation gives \(\gamma(Z_5) = 2\) throughout, with the canonical Cartier-semisimple pencil \(q = \omega_1/\omega_2 : \mathbf P^1_u \to \mathbf P^1_z\) satisfying:
     - \(\deg(q) = 1 \ne 5\) on the \(30 = 15 \times 2\) covers above \(r = -1\) (Factor 1);
     - \(\deg(q) = 5\) with **all \(13\) finite Weierstrass points mapping to \(13 > 6\) distinct values** in \(\mathbf P^1_z\) on all \(1{,}320 = 15 \times 88\) covers above Factors 2–7.
     Since any degree-\(5\) finite étale map \(Z_5 \to Y\) to an ordinary genus-\(2\) curve forces \(\deg(q) = 5\) and \(|q(W_{Z_5})| \le 6\), **all \(1{,}350\) even hyperelliptic \(S_5\)-covers of \(B\) are unconditionally excluded**.

3. **Complete exclusion of the entire even (\(w_2 = 0\)) degree-\(5\) universe and all \(\iota_B\)-invariant degree-\(5\) covers of Bolza \(B\).**
   Combining Parts 1–2 with [universal degree-five bound and all-\(250\) \(A_5\) exclusion](universal_degree_five_five_rank_bound_odd_bolza_verschiebung_and_all_a5_ordinary_exclusion.md):
   - **Every** connected degree-\(5\) finite étale cover \(Z_5 \to B\) of **even central-lifting parity \(w_2 = 0\)** (all \(4{,}120 = 190 + 3{,}930\) non-solvable covers, plus all solvable covers \(C_5, D_{10}, F_{20}\)), as well as **every \(\iota_B\)-invariant** degree-\(5\) cover of either parity (including all \(60\) odd \(A_5\)-covers and all \(900\) one-zero odd \(S_5\)-covers — \(5{,}080\) of the \(6{,}640\) non-solvable degree-\(5\) covers of \(B\)), admits **no finite étale morphism to any ordinary smooth projective connected curve of any genus \(g \ge 2\)**.
   - The sole remaining degree-\(5\) stratum on Bolza \(B\) consists of the \(1{,}560\) non-\(\iota_B\)-invariant (no-zero) odd \(S_5\)-covers (\(13\) \(\mathrm{PGL}_2(\mathbf F_5)\)-orbits).

## Scope

Part 1 holds over \(\overline{\mathbf F}_5\) for every \(5\)-rank-\(0\) smooth genus-\(2\) curve \(C\) (with a purely conceptual proof). Parts 2 and 3 hold unconditionally over \(\overline{\mathbf F}_5\) for the Bolza curve \(B\), with Part 2 certified exhaustively in Sage (`exp84.sage`, `exp84b.sage`, `exp84c.sage`).

[Proof](../../Proofs/cartier_and_spin/complete_exclusion_of_all_even_degree_five_bolza_covers_via_woods_hole_lefschetz_and_hyperelliptic_cartier_oracle.md)
