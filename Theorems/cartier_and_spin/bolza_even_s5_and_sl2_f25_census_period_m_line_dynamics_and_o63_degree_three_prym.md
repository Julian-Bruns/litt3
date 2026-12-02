# Exact Even \(S_5\) and \(\mathrm{SL}_2(\mathbf F_{25})\) Censuses of Bolza, All-Period Rational-Line Dynamics of the Bolza Verschiebung, and \(5\)-Rank Collapse of the \(C_{63}\)-Invariant Cubic Cover of \(O_{63}\)

Let \(k = \overline{\mathbf F}_5\), let \(B : y^2 = x^5 - x\) be the Bolza curve with generalized Verschiebung \(V(X) = [X_i^5 - X_i K_5(X)]\) and absolute Frobenius pullback \(F_{\mathrm{abs}}^*(X) = V(X^{(5)})\) on \(\mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\) from [Exact Bolza Verschiebung on \(\mathbf P^3\)](exact_bolza_verschiebung_on_p3_and_complete_census_of_all_sl2_f5_covers.md), and let \(O_{63} : y^2 = x^{126} + x^{63} + 1\) be the ordinary genus-\(62\) Roquette companion.

## Theorem

1. **Exact even \(S_5\) census (\(3{,}930\)), total \(S_5\) census (\(6{,}390\)), and complete \(\mathrm{SL}_2(\mathbf F_{25})\) / \(\mathrm{PSL}_2(\mathbf F_{25})\) census of Bolza \(B\).**
   On the blowup of \(\mathbf P^3\) at the \(80\) simple \(\mathbf F_5\)-rational base points \(b\) of \(V\) (each exceptional \(\mathbf P^2\) mapping linearly isomorphically onto the rational plane \(P_b = \{\nabla K_5(b) \cdot y = 0\}\), with \(b \notin P_b\)), the graph of \(f = F_{\mathrm{abs}}^*\) has multidegrees \((1, 25, 625, 5625)\).
   - **Even \(S_5\) census:** For each nontrivial \(T \in J(B)[2] \setminus \{0\}\), the graph of \(f\) meets the graph of translation by \(T\) with gross intersection number \(6{,}276\). Exactly \(16\) base points \(b\) satisfy \(T b \in P_b\) (each contributing local multiplicity \(25\)), and the translated Kummer locus contributes \((4^4 + 6^4)/2 = 776\) points, leaving \(6{,}276 - 16 \cdot 25 - 776 = 5{,}100\) stable solutions of \(F_{\mathrm{abs}}^*(E) = E \otimes T\). Subtracting the proper subgroups (\(3 \cdot 4\) \(V_4\)-lifts, \((4 + 12 + 24) \cdot 8\) dihedral lifts, and \(36 \cdot 16\) even \(S_4\)-lifts, total \(908\)) leaves \((5{,}100 - 908)/16 = 262\) even \(S_5\)-covers per \(T\), hence **exactly \(3{,}930\) even (\(w_2 = 0\)) \(S_5\)-covers** of \(B\). Combined with [Universal degree-5 \(5\)-rank bound and odd Bolza Verschiebung](universal_degree_five_five_rank_bound_odd_bolza_verschiebung_and_all_a5_ordinary_exclusion.md) (\(2{,}460\) odd \(S_5\)-covers), Bolza \(B\) admits **exactly \(6{,}390\) connected finite étale \(S_5\)-covers** in total.
   - **Complete period-two (\(\mathrm{SL}_2(\mathbf F_{25})\)) census:** The graph of \(f\) meets its transpose with gross intersection number \(1 + 25^2 + 625^2 + 5625^2 = 32{,}031{,}876\). There are exactly \(240\) ordered mutual boundary pairs \((b, c)\) of base points with \(c \in P_b\) and \(b \in P_c\) (three per base point), each contributing local multiplicity \(5^4 = 625\), and the Kummer locus contributes \((24^4 + 26^4)/2 = 394{,}376\) points, leaving **exactly \(31{,}487{,}500\)** absolutely irreducible \(\mathrm{SL}_2(\mathbf F_{25})\)-bundle classes (of which \(5{,}500\) have period \(1\) and \(31{,}482{,}000\) have exact period \(2\)). Subtracting the proper Dickson subgroups of \(\mathrm{PSL}_2(\mathbf F_{25})\) (\(18{,}540\) dihedral bundles on the \(30\) Prym lines, plus \(16(120 + 540 + 190 + 3{,}930)\) for even \(A_4, S_4, A_5, S_5\)) leaves:
     - **\(31{,}392{,}480\)** surjective \(\mathrm{SL}_2(\mathbf F_{25})\)-bundle classes,
     - **\(15{,}696{,}240\)** unmarked connected finite étale \(\mathrm{SL}_2(\mathbf F_{25})\)-covers of \(B\),
     - **\(981{,}015\)** unmarked connected \(\mathrm{SL}_2(\mathbf F_{25})\)-liftable \(\mathrm{PSL}_2(\mathbf F_{25})\)-covers of \(B\).
   - **Coordinate \(\mathbf F_5\)-span stratification at period two:** Partitioning the \(31{,}487{,}500\) stable period-dividing-two bundle classes by the \(\mathbf F_5\)-vector-space dimension \(r \in \{1, 2, 3, 4\}\) spanned by their homogeneous coordinates in \(\mathbf P^3\) gives the exact counts:
     \[
     r = 1 : 60, \qquad r = 2 : 100{,}240, \qquad r = 3 : 8{,}022{,}720, \qquad r = 4 : 23{,}364{,}480.
     \]

2. **All-period additive-polynomial iterates and exact rational-line dynamics for every \(m \ge 1\).**
   Defining \(Y_0 = X\) and \(Y_{m+1} = Y_m^{[25]} - K_5(Y_m)^5 Y_m^{[5]}\), every iterate has homogeneous coordinates
   \[
   Y_{m, i} \;=\; \sum_{j = m}^{2m} c_{m, j}(X)\, X_i^{5^j} \qquad (i = 0, 1, 2, 3),
   \]
   where the universal scalar coefficients \(c_{m, j}(X)\) (independent of \(i\)) satisfy the exact Ore recurrence \(c_{0, 0} = 1\) and \(c_{m+1, j} = c_{m, j-2}^{25} - K_5(Y_m)^5 c_{m, j-1}^5\) with \(c_{m, 2m} = 1\). Consequently, every genuine period-\(m\) point \(Y_m = \mu X\) (\(\mu \ne 0\)) has coordinates lying in the root space of a separable \(\mathbf F_5\)-linear polynomial of degree \(5^{2m}\) (hence \(\mathbf F_5\)-span dimension \(\le 2m\), and at \(m = 2\) any rank-\(4\) point has vanishing \(T^5\) Dickson coefficient). Across the union of all \(806\) \(\mathbf F_5\)-rational lines of \(\mathbf P^3\) (whose reduced relative \(V\)-degrees \(0, 1, 2, 3, 5\) occur with multiplicities \(96, 240, 160, 280, 30\)), the exact number of stable \(F_{\mathrm{abs}}^{*m}\)-fixed points for **every integer \(m \ge 1\)** is
   \[
   N_{\mathrm{lines}}(m) \;=\; 30 \cdot 25^m + 280 \cdot 15^m + 160 \cdot 10^m + 240 \cdot 5^m - 2250 - 1200\,[2 \mid m] - 960\,[4 \mid m].
   \]

3. **Exact Cartier invariants and complete \(5\)-rank collapse of \(\operatorname{Prym}(Z_0 / O_{63})\) on the \(C_{63}\)-invariant cyclic cubic cover of \(O_{63}\).**
   On \(O_{63} : y^2 = x^{126} + x^{63} + 1\) over \(k = \overline{\mathbf F}_5\), the identity \((y - x^{63} - 3)(y + x^{63} + 3) = 2\) implies \(\operatorname{div}(y - x^{63} - 3) = 3(21 P_\infty^+ - 21 P_\infty^-)\), so the Kummer equation \(t^3 = y - x^{63} - 3\) defines a connected finite étale cyclic degree-\(3\) cover \(Z_0 = O_{63} \times_{O_3} Z_{O_3} \to O_{63}\) with smooth projective model
   \[
   Z_0 :\qquad x^{63} \;=\; \frac{(2 t^3 - 1)(t^3 - 1)}{t^3} \qquad (g(Z_0) = 184).
   \]
   Decomposing \(H^0(Z_0, \Omega^1_{Z_0})\) into its \(62\) eigenspaces under \(x \mapsto \zeta_{63} x\) (grouped into \(10\) Frobenius orbits of length \(6\) and the \(Z_{O_3}\)-orbit \(\{21, 42\}\) of length \(2\)) yields exact Cartier invariants
   \[
   a(Z_0) \;=\; 50, \qquad \gamma(Z_0) \;=\; 62 \;=\; \gamma(O_{63}).
   \]
   Thus the entire \(122\)-dimensional Prym variety \(\operatorname{Prym}(Z_0 / O_{63})\) has **\(5\)-rank \(0\)** (\(\mathcal C^5 = 0\) on \(H^0(\operatorname{Prym}(Z_0/O_{63}), \Omega^1)\)) and \(a\)-number \(50\), while explicit \(\mathbf F_{5^6}\)-character sums show \(\operatorname{Tr}(\operatorname{Frob}_{5^6} \mid \operatorname{Prym}(Z_0/O_{63})) = -15{,}380\) with mixed non-supersingular fractional-slope components alongside the supersingular factor \(J(B)\) (demonstrating that cyclic degree-\(3\) covers of \(O_{63}\) genuinely escape the \(a(Z) \le 2\) hypothesis of [\(O_3\)-factorization and \(J(O_{63})\) exclusion](o3_factorization_of_cyclic_degree_three_bolza_spans_and_o63_isogeny_exclusion.md)).

[Proof](../../Proofs/cartier_and_spin/bolza_even_s5_and_sl2_f25_census_period_m_line_dynamics_and_o63_degree_three_prym.md)
