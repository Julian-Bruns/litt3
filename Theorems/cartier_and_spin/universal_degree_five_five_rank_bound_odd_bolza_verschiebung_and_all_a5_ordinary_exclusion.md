# Universal Degree-Five \(5\)-Rank Bound, Exact Odd-Degree Bolza Verschiebung on \(Q_1 \cap Q_2 \subset \mathbf P^5\), and Complete Exclusion of All \(250\) \(A_5\)-Covers of the Bolza Curve

Let \(k = \overline{\mathbf F}_5\) and let \(B : y^2 = x^5 - x\) be the Bolza curve over \(k\) (and \(D = \mathcal O_B(\infty)\)).

## Theorem

1. **Universal degree-\(5\) \(5\)-rank bound \(\gamma(Z_5) \le 2\) and conceptual supersingularity of even \(A_5\) complements.**
   Let \(C/k\) be **any** smooth projective connected curve of genus \(2\) with \(5\)-rank \(\gamma(C) = 0\), and let \(Z_5 \to C\) be **any** connected finite étale cover of degree \(5\) (across all five transitive permutation groups \(C_5, D_{10}, F_{20}, A_5, S_5\) and both central-lifting parities \(w_2 \in \{0, 1\}\)). Then
   \[
   \gamma(Z_5) \;\le\; 2.
   \]
   More precisely, when the Galois closure of \(Z_5 \to C\) has group \(G \in \{A_5, S_5\} \subseteq \mathrm{PGL}_2(\mathbf F_5)\) corresponding via Lange–Stuhler to a stable rank-\(2\) bundle \(E\) on \(C\) with determinant-character line bundle \(\mathcal L_{\mathrm{sgn}} \in J(C)[2]\) (trivial for \(A_5\), nontrivial for \(S_5\)), the mod-\(5\) permutation local system \(\mathbf F_5[Z_5/C]\) has invariant filtration \(0 \subset \mathbf 1 \subset I \subset \mathbf F_5[Z_5/C]\) with middle heart \(I/\mathbf 1 \cong \operatorname{Ad}(\mathcal E) \otimes \mathcal L_{\mathrm{sgn}}\), yielding an exact sequence
   \[
   0 \longrightarrow \mathbf F_5 \longrightarrow H^1_{\text{ét}}\bigl(C, \operatorname{Ad}(\mathcal E) \otimes \mathcal L_{\mathrm{sgn}}\bigr) \longrightarrow H^1_{\text{ét}}(Z_5, \mathbf F_5) \longrightarrow 0
   \]
   and \(\gamma(Z_5) = \dim_{\mathbf F_5} H^1(C, \operatorname{Ad}(E) \otimes \mathcal L_{\mathrm{sgn}})^{F = \mathrm{id}} - 1 \le 3 - 1 = 2\). On Bolza \(B\) in the even (\(w_2 = 0\)) \(A_5\) case, because the hyperelliptic involution \(\iota_B\) acts as the identity on \(\mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\), its derivative acts as \(+1\) on the tangent space \(H^1(B, \operatorname{Ad} E)\), forcing the \(\tilde\iota\)-anti-invariant part of \(H^1_{\text{ét}}(Z_5, \mathbf F_5)\) to vanish and giving a conceptual proof (independent of point counts) that the \(2\)-dimensional complement \(\mathrm{Comp} \subset \operatorname{Prym}(Z_5/B)\) is supersingular across all \(190\) even \(A_5\)-covers of [Explicit Jacobians for all \(190\) even \(A_5\)-covers](bolza_all_sl2_f5_a5_covers_explicit_jacobians_and_ordinary_exclusion.md).

2. **Exact odd-degree Bolza Verschiebung on \(\mathcal SU_B(2, \mathcal O_B(\infty)) \cong Q_1 \cap Q_2 \subset \mathbf P^5\) and complete odd projective census.**
   In split Desale–Ramanan diagonal coordinates \([Z_0 : Z_1 : Z_2 : Z_3 : Z_4 : Z_\infty]\) on \(\mathcal SU_B(2, D) \cong \{\sum_{i \in \mathbf P^1(\mathbf F_5)} v_i Z_i^2 = 0\} \subset \mathbf P^5\) (with \(v_i = (i, 1)^T\) for \(i \in \mathbf F_5\), \(v_\infty = (1, 0)^T\)), writing \(W_i = Z_i^2 = C(v_i)\) for the unique binary cubic \(C(U, V) = a U^3 + b U^2 V + c U V^2 + d V^3\) and \(H(C) = (3ac - b^2) U^2 + (9ad - bc) U V + (3bd - c^2) V^2\) for its normalized Hessian quadratic, the normalized relative Frobenius pullback \(V_{\mathrm{odd}} : E \mapsto F_{\mathrm{rel}}^*(E) \otimes D^{-2}\) on \(\mathcal SU_B(2, D)\) is **uniquely** given by the Hessian quintic
   \[
   V_{\mathrm{odd}}\bigl([Z_i]\bigr) \;=\; \bigl[\,Z_i \, H(C)(v_i)\,\bigr]_{i \in \mathbf P^1(\mathbf F_5)}.
   \]
   On cubic-coefficient \(\mathbf P^3 = \mathcal SU_B(2, D)/\{\pm 1\}^5\), the base scheme of the induced map \(C(v_i) \mapsto C(v_i) H(C)(v_i)^2\) is the exact square of the ideal of the twisted cubic of cubes of linear forms, resolving via \(5H - 2E\) to exact topological degree
   \[
   \deg(V_{\mathrm{odd}}) \;=\; (5H - 2E)^3 \;=\; 125 - 180 + 80 \;=\; 25
   \]
   (separable, restricting on each of the \(6 \times 16\) lines in \(Z_i = 0\) to a cubic Veronese map and on each two-zero elliptic Prym quotient line to \([s : t] \mapsto [s^5 - 2 s t^4 : t^5 - 2 s^4 t]\) of degree \(5\)). Exact fixed-point resolution of \(F_{\mathrm{abs,odd}}^*(E) = E \otimes T\) across all coordinate strata yields **exactly \(3{,}700\)** odd-degree (\(w_2 = 1\)) irreducible projective \(\mathrm{PGL}_2(\mathbf F_5)\)-representations of \(\pi_1^{\text{ét}}(B)\) (up to \(\mathrm{PGL}_2(\mathbf F_5)\)-conjugacy):
   - \(20\) even-\(V_4\), \(60\) odd-\(V_4\), \(180\) \(D_8\), \(480\) \(D_{12}\), \(0\) \(S_3\), \(80\) \(A_4\), \(360\) \(S_4\),
   - **exactly \(60\) odd (\(w_2 = 1\)) \(A_5\)-covers**,
   - **exactly \(2{,}460\) odd (\(w_2 = 1\)) \(S_5\)-covers**.

3. **Single \(\operatorname{Aut}(B)\)-orbit, explicit \(\mathbf F_{25}\)-equation, exact Jacobian, and universal nonconstant ordinary exclusion for all \(60\) odd \(A_5\)-covers.**
   The \(60\) odd (\(w_2 = 1\)) \(A_5\)-covers of Bolza \(B\) form a **single \(\operatorname{Aut}(B)\)-orbit** (corresponding to the \(10\) one-zero solutions on each of the \(6\) coordinate hyperplanes \(Z_i = 0\), forming one \(\mathrm{AGL}_1(\mathbf F_5)\)-orbit of five quadratic closed points). Over \(\mathbf F_{25} = \mathbf F_5(a)\) with \(a^2 = 3\), let
   \[
   P(u) = 2 a (u - 1)^2 (u^3 + 3 u^2 + u + 1), \qquad h(u) = \frac{u}{P(u)}.
   \]
   The smooth normalization \(Z_5\) of \(x^2 = h(u),\; y^2 = x^5 - x\) (equivalently the cyclic quartic model \(y^4 = h(u)(h(u)^2 - 1)^2\)) is an étale degree-\(5\) \(A_5\)-cover of \(B\) of odd lifting parity \(w_2 = 1\), with elliptic quotient \(X : x^2 = h(u)\) having \(j(X) = 2\) and \(\mathbf F_{25}\)-trace \(1\). Exact normalization counts over \(\mathbf F_{25}, \mathbf F_{25^2}, \mathbf F_{25^3}\) (\(\#Z_5 = 13, 591, 15{,}352\); \(\#X = 25, 675, 15{,}700\)) give the complete geometric isogeny decomposition
   \[
   J(Z_5) \;\sim_k\; E_{\mathrm{ss}}^2 \times E_{j=2} \times A_3, \qquad \gamma(Z_5) = 2,
   \]
   where \(A_3\) is a **geometrically simple abelian threefold of \(5\)-rank \(1\)** with \(\mathbf F_{25}\)-Weil polynomial
   \[
   P_{A_3/\mathbf F_{25}}(T) \;=\; T^6 + 8 T^5 + 40 T^4 + 200 T^3 + 1000 T^2 + 5000 T + 15625
   \]
   (irreducible, CM-field discriminant \(-3{,}534{,}400\), Newton slopes \((0, \tfrac12, \tfrac12, \tfrac12, \tfrac12, 1)\)). Because \(J(Z_5)\) has no ordinary abelian isogeny subfactor of dimension \(\ge 2\), **none of the \(60\) odd \(A_5\)-covers of Bolza \(B\) admits any nonconstant morphism (étale or ramified) to any ordinary curve of genus \(g \ge 2\)**.

4. **Complete exclusion of all \(250\) \(A_5\)-covers and all solvable degree-\(5\) covers of Bolza \(B\), plus explicit hyperelliptic \(S_5\) exclusions.**
   Combining [Bolza \(P \rtimes C_2\) collapse and solvable degree-\(5\) ordinary exclusion](bolza_side_five_rank_collapse_and_solvable_degree_five_ordinary_exclusion.md), [Explicit Jacobians for all \(190\) even \(A_5\)-covers](bolza_all_sl2_f5_a5_covers_explicit_jacobians_and_ordinary_exclusion.md), and Part 3:
   - **Every** connected degree-\(5\) finite étale cover \(Z_5 \to B\) whose Galois closure has group \(C_5\), \(D_{10}\), \(F_{20}\), or **\(A_5\) (all \(250 = 190 + 60\) covers, both \(w_2 = 0\) and \(w_2 = 1\))** admits **no finite étale morphism to any ordinary smooth projective connected curve of any genus \(g \ge 2\)**.
   - On the remaining \(S_5\) stratum, the Cartier-ratio oracle excludes all \(900 = 60 \times 15\) odd hyperelliptic \(S_5\)-covers of branch profile \([2, 2, 2, 1, 1, 0]\) (exhausting two Galois orbits over \(\mathbf F_{5^3}\) and \(\mathbf F_{5^{12}}\), each with \(a(Z_5) = \gamma(Z_5) = 2\)) as well as all \(\mathbf F_{25}\)-defined even hyperelliptic \(S_5\)-covers of profile \([2, 2, 1, 1, 1, 1]\), including the explicit \(\mathbf F_{25}\)-model \(x = 4b u(u^2 + 2b)^2/(u^2 + b)^2\) whose Jacobian is \(J(Z_5) \sim_k E_{\mathrm{ss}}^2 \times A_{\mathrm{simple}}^2\) (\(P_{A_{\mathrm{simple}}/\mathbf F_{25}}(T) = T^4 - 2T^3 - 5T^2 - 50T + 625\), geometrically simple of \(5\)-rank \(1\), admitting no nonconstant map to any ordinary curve of genus \(g \ge 1\)) and a supersingular (\(\gamma(Z_5) = 0\)) \(\mathbf F_{25}\)-defined even \(S_5\)-cover.

[Proof](../../Proofs/cartier_and_spin/universal_degree_five_five_rank_bound_odd_bolza_verschiebung_and_all_a5_ordinary_exclusion.md)
