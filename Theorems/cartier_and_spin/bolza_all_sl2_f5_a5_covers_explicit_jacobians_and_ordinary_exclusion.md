# Explicit Equations, Jacobian Decompositions, and Universal Ordinary-Curve Exclusion for All \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-Liftable \(A_5\)-Covers of the Bolza Curve

Let \(k = \overline{\mathbf F}_5\) and let \(B/k\) be the Bolza curve \(y^2 = x^5 - x\). By [Exact Bolza Verschiebung on \(\mathbf P^3\) and complete census of all \(\mathrm{SL}_2(\mathbf F_5)\)-covers](exact_bolza_verschiebung_on_p3_and_complete_census_of_all_sl2_f5_covers.md), \(B\) admits **exactly \(190\)** \(\mathrm{SL}_2(\mathbf F_5)\)-liftable (\(w_2 = 0\)) connected finite étale \(A_5\)-covers \(\widetilde Z_{60} \to B\) up to \(B\)-isomorphism. For each such cover, let \(Z_5 = \widetilde Z_{60}/A_4 \to B\) (genus \(6\), degree \(5\)) and \(Z_6 = \widetilde Z_{60}/D_{10} \to B\) (genus \(7\), degree \(6\)) denote the associated non-Galois finite étale subcovers.

## Theorem

1. **Exact \((\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5))\)-orbit decomposition and explicit étale Lange–Stuhler equations.**
   The \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\) decompose into **exactly three** \((\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5))\)-orbits, each represented by an explicit étale Lange–Stuhler flat-section cover \(M(P) \cdot v^{(5)} = v\):
   - **Orbit A (\(60\) covers, moduli field \(\mathbf F_{5^3}\)):** a single \(\operatorname{Aut}(B)\)-orbit (stabilizer of order \(2\) in \(\mathrm{PGL}_2(\mathbf F_5)\)), represented on \(B : y^2 = x^5 - x\) by the trope-plane point \([0 : 1 : u_A : 1 + u_A] \in \mathbf P^3(\mathbf F_{5^3})\). Its unique (up to scaling) isomorphism \(M_A \in \operatorname{Hom}(F_{\mathrm{abs}}^* E_A, E_A)\) over \(\mathbf F_{5^3}\) has constant non-square determinant \(\det(M_A) \in \mathbf F_{5^3}^* \setminus (\mathbf F_{5^3}^*)^2\) and yields the explicit everywhere-étale degree-\(6\) equation
     \[
     Z_6^A :\qquad y z^6 - P_{11}^A(x) z^5 + P_{22}^A(x) z - y P_{12}^A(x) = 0,
     \]
     with \(\deg P_{11}^A = 4\), \(\deg P_{22}^A = 10\), \(\deg P_{12}^A = 9\), and \(P_{11}^A(x) P_{22}^A(x) - (x^5 - x) P_{12}^A(x) = \det(M_A) \in \mathbf F_{5^3}^*\).
   - **Orbit B (\(40\) covers, moduli field \(\mathbf F_{5^4}\)):** two \(\operatorname{Aut}(B)\)-orbits of size \(20\) swapped by \(\operatorname{Frob}_5\) (stabilizer \(S_3\) in \(\mathrm{PGL}_2(\mathbf F_5)\)), uniquely characterized among all \(190\) covers by invariance under a subgroup \(C_3 \subset \mathrm{PGL}_2(\mathbf F_5)\). On the \(\mathbf F_{25}\)-isomorphic \(C_6\)-symmetric model \(B' : w^2 = 1 + 2 z^6\) (with \(\omega(z, w) = (\zeta_3 z, w)\) and \(P_0, I_0\) the two points above \(z = \infty\)), the four \(C_3\)-invariant Orbit B bundles are given by the four Galois-conjugate extensions \(0 \to \mathcal O(-P_0) \to E_\lambda \to \mathcal O(P_0) \to 0\) with cocycle \(h(u) = u^{-3} + \lambda\) where \(\lambda^4 + 3\lambda^2 + 3 = 0\) over \(\mathbf F_5\). Combining the unique isomorphisms \(M_{\mathrm{rel}} : \iota_{B'}^*(F_{\mathrm{rel}}^* E_\lambda) \xrightarrow{\sim} E_\lambda\) and \(\Psi : \iota_{B'}^*(E_\lambda) \xrightarrow{\sim} E_\lambda\) produces the explicit everywhere-étale Lange–Stuhler matrix \(M_B = M_{\mathrm{rel}} \cdot (\Psi^{[5]})^{-1} : F_{\mathrm{rel}}^* E_\lambda \xrightarrow{\sim} E_\lambda\) over \(\mathbf F_{5^4}\) with constant square determinant \(\det(M_B) = 4 \in (\mathbf F_{5^4}^*)^2\).
   - **Orbit C (\(90\) covers, moduli field \(\mathbf F_{5^6}\)):** three \(\operatorname{Aut}(B)\)-orbits of size \(30\) cycled transitively by \(\operatorname{Frob}_5\) (stabilizer of order \(4\) in \(\mathrm{PGL}_2(\mathbf F_5)\)), represented on \(B : y^2 = x^5 - x\) by the trope-plane point \([0 : u_C : 0 : 1 + u_C] \in \mathbf P^3(\mathbf F_{5^6})\) with \(u_C^6 + u_C^5 + 2u_C^4 + u_C^3 + 3u_C^2 + 3u_C + 2 = 0\). Its isomorphism \(M_C \in \operatorname{Hom}(F_{\mathrm{abs}}^* E_C, E_C)\) over \(\mathbf F_{5^6}\) has constant square determinant \(\det(M_C) \in (\mathbf F_{5^6}^*)^2\) and yields the everywhere-étale equation
     \[
     Z_6^C :\qquad y z^6 - P_{11}^C(x) z^5 + P_{22}^C(x) z - y P_{12}^C(x) = 0,
     \]
     with \(P_{11}^C(x)\) an even quartic polynomial and \(P_{11}^C(x) P_{22}^C(x) - (x^5 - x) P_{12}^C(x) = \det(M_C) \in (\mathbf F_{5^6}^*)^2\).

2. **Hyperelliptic involution lift and universal supersingular complement in \(J(Z_5)\).**
   For every one of the \(190\) covers, the hyperelliptic involution \(\iota_B\) lifts to an involution \(\tilde\iota \in \operatorname{Aut}(Z_6)\) (given by \((x, y, z) \mapsto (x, -y, -z)\) on Orbits A and C, and by \((P, t) \mapsto (\iota_{B'}(P), \Psi(\iota_{B'}(P)) \cdot t)\) on Orbit B) and hence to an involution \(\tilde\iota \in \operatorname{Aut}(Z_5)\), acting at every one of the six Weierstrass points \(W \in B\) with cycle type \((1, 1, 2, 2)\) on \(Z_6|_W\) (\(2\) fixed points) and cycle type \((2, 2, 1)\) on \(Z_5|_W\) (\(1\) fixed point). Hence \(C = Z_6 / \langle \tilde\iota \rangle\) has genus \(1\), \(X_{A_5} = Z_5 / \langle \tilde\iota \rangle\) has genus \(2\), and
   \[
   J(Z_5) \;\sim\; J(B) \times J(X_{A_5}) \times \mathrm{Comp}
   \]
   with \(\dim(\mathrm{Comp}) = 2\). In **all three orbits**, exact untwisted and \(\tilde\iota\)-twisted Frobenius point counts prove unconditionally that \(\mathrm{Comp}\) is **supersingular** (\(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\), \(5\)-rank \(0\)):
   - **Orbit A (\(\mathbf F_{5^3}\) and \(\mathbf F_{5^6}\)):** \(a_{5^3}(C) = -22\), \(a_{5^6}(C) = +234 = (-22)^2 - 2 \cdot 125\) (\(C \cong_k E_{j=1728}\)); \(P_{X_{A_5}/\mathbf F_{5^3}}(T) = (T^2 - 18 T + 125)(T^2 + 14 T + 125)\) (\(J(X_{A_5}) \sim_k E_{j=2} \times E_{j=4}\), ordinary); \(P_{\mathrm{Comp}/\mathbf F_{5^3}}(T) = (T^2 - 125)^2\) (\(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\)).
   - **Orbit B (\(\mathbf F_{5^4}\)):** \(a_{5^4}(C) = -46\); \(s_1(X_{A_5}/\mathbf F_{5^4}) = -92\); \(\operatorname{Tr}(\operatorname{Frob}_{5^4} \mid \mathrm{Comp}) = +100 = +4\sqrt{5^4}\), forcing all four Frobenius eigenvalues on \(\mathrm{Comp}\) to equal \(+25\), hence \(P_{\mathrm{Comp}/\mathbf F_{5^4}}(T) = (T - 25)^4\) and \(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\).
   - **Orbit C (\(\mathbf F_{5^6}\)):** \(a_{5^6}(C) = -246\); \(s_1(X_{A_5}/\mathbf F_{5^6}) = -340\); \(\operatorname{Tr}(\operatorname{Frob}_{5^6} \mid \mathrm{Comp}) = +500 = +4\sqrt{5^6}\), forcing all four Frobenius eigenvalues on \(\mathrm{Comp}\) to equal \(+125\), hence \(P_{\mathrm{Comp}/\mathbf F_{5^6}}(T) = (T - 125)^4\) and \(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\).

   Consequently, for every one of the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\),
   \[
   J(Z_5) \;\sim_k\; E_{\mathrm{ss}}^4 \times J(X_{A_5}), \qquad \gamma(Z_5) = \gamma(X_{A_5}) \le 2.
   \]

3. **Universal exclusion of all ordinary curves of genus \(g \ge 2\).**
   For every one of the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\), the degree-\(5\) cover \(Z_5\) admits **no finite étale morphism \(f : Z_5 \to Y\) to any ordinary smooth projective connected curve \(Y/k\) of any genus \(g(Y) \ge 2\)** (moreover, every separable morphism \(f : Z_5 \to Y\) to an ordinary genus-\(2\) curve \(Y/k\) necessarily has degree \(2\) and shares the same degree-\(4\) hyperelliptic pencil \(Z_5 \to \mathbf P^1\) as \(\pi : Z_5 \to X_{A_5}\)).

4. **Combined degree-\(5\) Bolza ordinary exclusion.**
   Together with [Bolza \(P \rtimes C_2\) collapse and solvable degree-\(5\) ordinary exclusion](bolza_side_five_rank_collapse_and_solvable_degree_five_ordinary_exclusion.md), **every** degree-\(5\) finite étale cover \(Z_5 \to B\) whose Galois closure has group \(C_5\), \(D_{10}\), \(F_{20}\), or \(\mathrm{SL}_2(\mathbf F_5)\)-liftable (\(w_2 = 0\)) \(A_5\) admits no finite étale morphism to any ordinary curve of genus \(g \ge 2\) (including \(O_{63}\), \(\mathcal S_{26} \bmod 5\), and \(X_\lambda\)). The only remaining degree-\(5\) finite étale covers of \(B\) are even-degree (\(w_2 = 0\)) \(S_5\)-covers and odd-degree (\(w_2 = 1\)) \(A_5\)- and \(S_5\)-covers.

[Proof](../../Proofs/cartier_and_spin/bolza_all_sl2_f5_a5_covers_explicit_jacobians_and_ordinary_exclusion.md)
