# Bolza-Side \(5\)-Rank Collapse for \(P \rtimes C_2\) Towers and Solvable Degree-\(5\) Ordinary Exclusion

Let \(k = \overline{\mathbf F}_5\) and let \(B/k\) be the Bolza curve \(Y^2 = X(X^4 - 1)\).

## Theorem

1. **Exact classification of \(P \rtimes C_2\) towers on Bolza \(B\) and \(5\)-rank collapse.**
   Bolza \(B\) has \(5\)-rank \(\gamma(B) = 0\) and hence admits no nontrivial connected finite étale \(5\)-group cover. It has exactly \(15\) connected finite étale double covers, forming a single \(\operatorname{Aut}(B)\)-orbit represented by
   \[
   Z_3 : v^2 = u^8 - 1 \;\longrightarrow\; B : Y^2 = X(X^4 - 1), \qquad (X, Y) = (u^2, u v),
   \]
   with deck involution \(\sigma(u, v) = (-u, -v)\), \(J(Z_3) \sim_k J(B) \times E_{j=1728}\), and \(\gamma(Z_3) = 1\).
   For every integer \(n \ge 1\):
   - There is a unique connected finite étale \(5\)-group cover \(\widetilde Z_{2 \cdot 5^n} \to Z_3\) of degree \(5^n\), namely the pullback of the \(n\)-th Verschiebung isogeny \(V^n : E_{j=1728}^{(5^n)} \to E_{j=1728}\); it is cyclic \(C_{5^n}\) over \(Z_3\), Galois over \(B\) with dihedral group \(D_{2 \cdot 5^n} = C_{5^n} \rtimes C_2\), and has \(5\)-rank \(\gamma(\widetilde Z_{2 \cdot 5^n}) = 1\).
   - Every connected Galois finite étale cover \(\widetilde Z \to B\) whose Galois group fits in an extension \(1 \to P \to G \to Q \to 1\) with \(P\) a nontrivial finite \(5\)-group and \(Q \in \{1, C_2\}\) has \(Q = C_2\), \(G \cong D_{2 \cdot 5^n}\) (\(|P| = 5^n\)), and \(\gamma(\widetilde Z) = 1\).
   - Its degree-\(5^n\) non-Galois quotient \(Z_{5^n, D} = \widetilde Z_{2 \cdot 5^n}/C_2 \to B\) has \(5\)-rank \(\gamma(Z_{5^n, D}) = 0\) and hence admits no nonconstant morphism to any smooth projective curve \(X/k\) with \(\gamma(X) \ge 1\).
   - No intermediate subcover \(Z\) of any such \(P \rtimes C_2\) cover \(\widetilde Z \to B\) admits a nonconstant morphism to any smooth projective curve \(X/k\) with \(\gamma(X) \ge 2\) (in particular, to any ordinary curve of genus \(g \ge 2\), including \(O_{63}\), \(\mathcal S_{26} \bmod 5\), and \(X_\lambda\)).

   *(Remark: Likewise, the superspecial cubic quotient \(W_1 = H_6/\langle M_1 \rangle\) of [Complete degree-4 Bolza census](complete_degree_four_bolza_cover_census_and_all_group_degree_four_exclusions_for_s26_and_x_lambda.md) has \(\gamma(W_1) = 0\) and admits no nontrivial connected finite étale \(5\)-group cover.)*

2. **Complete census of all \(C_4\)-covers and all \(F_{20} = C_5 \rtimes C_4\) covers of Bolza \(B\).**
   Above the fixed double cover \(Z_3 : v^2 = u^8 - 1\), the \(63\) connected étale double covers split into:
   - \(7\) \(V_4\)-covers over \(B\) (yielding \(35 = 15 \cdot 7 / 3\) total \(V_4\)-covers of \(B\), all with \(J \sim_k J(B) \times E_{j=1728}^3\) and \(\gamma = 3\)),
   - \(8\) \(C_4\)-covers over \(B\) (yielding all \(120 = 15 \cdot 8 = (4^4 - 2^4)/2\) \(C_4\)-covers of \(B\)),
   - \(48\) non-Galois \(D_8\)-covers over \(B\) (\(720\) non-Galois degree-\(4\) \(D_8\)-covers and \(360\) Galois \(D_8\)-closures).

   Explicitly, each \(C_4\)-cover above \(Z_3\) corresponds to a partition \(\mu_8 = S \sqcup (-S)\) selecting one element from each opposite pair \(\{r, -r\} \subset \mu_8\) (modulo complement), with model
   \[
   W_4 : \quad v_1^2 = f_1(u) = \prod_{r \in S} (u - r), \qquad v_2^2 = f_2(u) = f_1(-u),
   \]
   deck generator \(\tau(u, v_1, v_2) = (-u, v_2, -v_1)\), Jacobian \(J(W_4) \sim_k J(B) \times E_{j=1728} \times E_1^2\), and \(\gamma(W_4) = 3\), where \(E_1 : v_1^2 = f_1(u)\) has \(j(E_1) \in \{a + 4, 4a\} \subset \mathbf F_{25} \setminus \mathbf F_5\) (with \(a^2 + 4a + 2 = 0\)). The \(120\) \(C_4\)-covers of \(B\) form two \(\operatorname{Aut}(B)\)-orbits of size \(60\) (distinguished by \(j(E_1) \in \{a + 4, 4a\}\)) swapped by \(\operatorname{Frob}_5\).

   Above each \(C_4\)-cover \(W_4\), the \(3\)-dimensional \(\mathbf F_5\)-space \(H^1_{\text{ét}}(W_4, \mathbf Z/5\mathbf Z)\) decomposes under \(\tau^*\) into the \(-1\)-eigenline (from \(E_{j=1728}\), descending to the \(D_{10}\)-cover over \(Z_3\)) and the \(+2\)- and \(-2\)-eigenlines (from \(E_1 \times E_2\)). Consequently, there are exactly \(2\) connected Galois \(F_{20}\)-covers \(\widetilde Z_{20}^\pm \to B\) above each \(W_4\) (\(240\) in total), defined over \(\mathbf F_{25}\) by
   \[
   t^5 - \gamma t = \alpha(\pi_1) \pm 2\,\alpha(\pi_2) \qquad (\gamma \in \mathbf F_{25}^*,\ \gamma^6 = 2),
   \]
   where \(t^5 - \gamma t = \alpha(X, Y)\) is the Artin–Schreier equation of the Verschiebung \(V : E_1^{(5)} \to E_1\). The involution \(\eta(u, v_1, v_2) = (u, v_1, -v_2)\) lifts the hyperelliptic involution \(\iota_B \in \operatorname{Aut}(B)\), satisfies \(\eta \tau \eta^{-1} = \tau^{-1}\), and yields \(\mathbf F_{25}\)-isomorphisms \(\widetilde Z_{20}^+ \xrightarrow{\sim} \widetilde Z_{20}^-\) and \(Z_5^+ \xrightarrow{\sim} Z_5^-\) (where \(Z_5^\pm = \widetilde Z_{20}^\pm/\langle \tau \rangle\) is the degree-\(5\) genus-\(6\) quotient). Thus all \(240\) Galois \(F_{20}\)-covers of \(B\) and all \(240\) degree-\(5\) non-Galois \(F_{20}\)-covers \(Z_5 \to B\) form a single \(\operatorname{Aut}(B) \times \operatorname{Gal}(\mathbf F_{25}/\mathbf F_5)\)-orbit.

3. **Exact Jacobian decomposition of \(Z_5\) and universal solvable degree-\(5\) exclusion of all ordinary curves.**
   For every degree-\(5\) \(F_{20}\)-cover \(Z_5 \to B\) (defined over \(\mathbf F_{25}\)), the \(4\)-dimensional Prym variety \(\operatorname{Prym}(Z_5/B)\) has twisted Lefschetz traces \((s_1, s_2, s_3, s_4) = (0, 2, 90, -3898)\) over \(\mathbf F_{25}\) and exact \(\mathbf F_{25}\)-Frobenius characteristic polynomial
   \[
   P_{\operatorname{Prym}(Z_5/B)}(T) = P_1(T)\,P_2(T),
   \]
   where
   \[
   P_1(T) = T^4 - T^3 - 15 T^2 - 25 T + 625, \qquad P_2(T) = T^4 + T^3 + 15 T^2 + 25 T + 625.
   \]
   Over \(k = \overline{\mathbf F}_5\),
   \[
   J(Z_5) \;\sim_k\; E_{\mathrm{ss}}^2 \;\times\; A_1 \;\times\; A_2,
   \]
   where \(A_1, A_2\) are non-isogenous **geometrically simple** abelian surfaces of \(5\)-rank \(1\) (Newton slopes \(\{0, \tfrac{1}{2}, \tfrac{1}{2}, 1\}\), CM Galois group \(D_4\), discriminants \(3^2 \cdot 5 \cdot 29^2\) and \(3^3 \cdot 5 \cdot 11 \cdot 47^2\)). In particular, \(J(Z_5)\) contains **no nonzero ordinary abelian subvariety**.

   Combining Parts 1–3, **no solvable degree-\(5\) finite étale cover \(Z \to B\) (Galois closure \(C_5\), \(D_{10}\), or \(F_{20}\)) admits any nonconstant morphism (étale or ramified, separable or inseparable) to any ordinary smooth projective curve \(X/k\) of any genus \(g \ge 1\).** In particular:
   - Every degree-\(5\) common finite étale cover of Bolza \(B\) with an ordinary curve \(X/k\) of genus \(g \ge 2\) (where the degree-\(5\) leg is \(Z \to B\)) must have non-solvable Galois closure \(A_5\) or \(S_5\).
   - Combined with [Complete degree-4 Bolza census](complete_degree_four_bolza_cover_census_and_all_group_degree_four_exclusions_for_s26_and_x_lambda.md), neither \(\mathcal S_{26} \bmod 5\) nor \(X_\lambda\) admits a common finite étale cover with Bolza \(B\) of degree \(\le 4\) (any Galois group) or of solvable degree \(5\) (\(C_5, D_{10}, F_{20}\)) on the Bolza leg.

[Proof](../../Proofs/cartier_and_spin/bolza_side_five_rank_collapse_and_solvable_degree_five_ordinary_exclusion.md)
