# Exact Bolza Verschiebung on \(\mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\) and Complete Census of All \(\mathrm{SL}_2(\mathbf F_5)\)-Covers

Let \(k = \overline{\mathbf F}_5\) and let \(B/k\) be the Bolza curve \(y^2 = x^5 - x\) (defined over \(\mathbf F_5\) with \(L(B/\mathbf F_5, T) = (1 - 5 T^2)^2\)).

## Theorem

1. **Exact closed-form generalized Verschiebung map on \(\mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\).**
   In Cassels–Flynn homogeneous coordinates \([X_0 : X_1 : X_2 : X_3]\) on \(\mathcal SU_B(2, \mathcal O_B) \cong |2\Theta| \cong \mathbf P^3\), the Kummer quartic surface \(\mathrm{Kum}(J(B)) \subset \mathbf P^3\) is defined over \(\mathbf F_5\) by
   \[
   K_5(X_0, X_1, X_2, X_3) = X_0^4 - X_0 X_1^2 X_2 - 2 X_0^2 X_2^2 + X_2^4 + 2 X_0^2 X_1 X_3 - 2 X_1 X_2^2 X_3 + X_1^2 X_3^2 + X_0 X_2 X_3^2 = 0,
   \]
   which is invariant under both \(\operatorname{Aut}(B)/\langle\iota_B\rangle \cong \mathrm{PGL}_2(\mathbf F_5)\) and the Heisenberg translation group \(\mathcal H_2\) (acting via \(J(B)[2] \cong \mathbf F_2^4\)), and in the \(\mathbf F_5\)-eigenbasis of translation by \(T_0 = [(0, 0) - \infty]\) takes the Göpel form
   \[
   K_Y = -(Y_0^4 - Y_0^2 Y_1^2 + Y_1^4) - (Y_2^4 + Y_2^2 Y_3^2 + Y_3^4) + 2(Y_0^2 + Y_1^2)(Y_3^2 - Y_2^2).
   \]
   The relative Frobenius pullback (generalized Verschiebung) \(V = F_{\mathrm{rel}}^* : \mathbf P^3 \dashrightarrow \mathbf P^3\) is uniquely given by
   \[
   V\bigl([X_0 : X_1 : X_2 : X_3]\bigr) \;=\; \bigl[\,X_0^5 - X_0 K_5(X) \;:\; X_1^5 - X_1 K_5(X) \;:\; X_2^5 - X_2 K_5(X) \;:\; X_3^5 - X_3 K_5(X)\,\bigr].
   \]
   Its base locus (the Frobenius-destabilized bundles in \(\mathcal SU_B(2, \mathcal O_B)\)) consists of exactly \(80\) reduced simple points, all lying in \(\mathbf P^3(\mathbf F_5)\)—namely \(\{X \in \mathbf P^3(\mathbf F_5) : K_5(X) = 1\}\), decomposing into three \(\operatorname{Aut}(B)\)-orbits of sizes \(20, 30, 30\)—and its topological degree is
   \[
   \deg(V) \;=\; 5^3 - 80 \;=\; 45 \;=\; \frac{5^3 + 2 \cdot 5}{3}.
   \]

2. **Exact line-localization and complete census of all \(5{,}500\) irreducible \(\mathrm{SL}_2(\mathbf F_5)\)-representations of \(\pi_1^{\text{ét}}(B)\).**
   By the Lange–Stuhler correspondence, isomorphism classes of irreducible representations \(\rho : \pi_1^{\text{ét}}(B) \to \mathrm{SL}_2(\mathbf F_5)\) correspond bijectively to stable fixed points \(E \in \mathbf P^3(k) \setminus \mathrm{Kum}(J(B))\) of the absolute Frobenius pullback
   \[
   F_{\mathrm{abs}}^*(X) \;=\; V(X^{(5)}) \;=\; \bigl[\,X_0^{25} - X_0^5 K_5(X)^5 \;:\; X_1^{25} - X_1^5 K_5(X)^5 \;:\; X_2^{25} - X_2^5 K_5(X)^5 \;:\; X_3^{25} - X_3^5 K_5(X)^5\,\bigr].
   \]
   On the affine chart \(X_0 = 1\), the fixed-point system factors identically as
   \[
   (x_i^5 - x_i)\Bigl((x_i^5 - x_i)^4 + 1 - K_5(1, x_1, x_2, x_3)^5\Bigr) = 0 \qquad (i = 1, 2, 3),
   \]
   forcing **every** fixed point of \(F_{\mathrm{abs}}^*\) in \(\mathbf P^3(k)\) to lie on one of the \(806\) \(\mathbf F_5\)-rational lines of \(\mathbf P^3(\mathbf F_5)\). Exhaustive exact resolution across all \(19\) \(\operatorname{Aut}(B)\)-orbits of \(\mathbf F_5\)-lines yields exactly **\(5{,}500\)** stable fixed points (all simple), accounting completely for every irreducible subgroup of \(\mathrm{SL}_2(\mathbf F_5)\):
   - **\(60\) points in \(\mathbf P^3(\mathbf F_5)\)** (all with \(K_5 \in \{2, 4\}\), each stabilized by \(3\) nontrivial \(2\)-torsion translations): all \(Q_8\)-bundles (\(15\) isotropic \(V_4\)-covers of \(B\) with \(4\) lifts each);
   - **\(480\) points outside \(\mathbf P^3(\mathbf F_5)\) on the \(30\) Prym lines** (all defined over \(\mathbf F_{5^4}\)): all \(\mathrm{Dic}_3\)-bundles (projective image \(S_3\); \(15\) double covers \(Z_3 \times 4\) cyclic \(3\)-isogenies of \(E_{j=1728} \times 8\) \(2\)-torsion twists);
   - **\(1{,}920 = 120 \times 16\) points off the \(30\) Prym lines**: all \(2 A_4 = \mathrm{SL}_2(\mathbf F_3)\)-bundles (\(40 = 20 + 20\) cyclic \(C_3\)-covers of \(B\), each carrying exactly \(3\) isotropic \(w_2 = 0\) and \(2\) non-isotropic \(w_2 = 1\) \(A_4\)-covers), forming two \(\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5)\)-orbits of projective classes: \(60\) over \(\mathbf F_{5^4}\) (\(W_1\)-family) and \(60\) over \(\mathbf F_{5^6}\) (\(W_2\)-family);
   - **\(3{,}040 = 190 \times 16\) points off the \(30\) Prym lines**: all surjective \(\mathrm{SL}_2(\mathbf F_5)\)-bundles.

3. **Exact count, moduli-field stratification, and CM-discriminant bound for all \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of Bolza \(B\).**
   Over \(k = \overline{\mathbf F}_5\), Bolza \(B\) admits **exactly \(190\)** \(\mathrm{SL}_2(\mathbf F_5)\)-liftable (\(w_2 = 0\)) connected finite étale \(A_5 = \mathrm{PSL}_2(\mathbf F_5)\)-covers \(\widetilde Z_{60} \to B\) (up to \(B\)-isomorphism), decomposing into exactly three \(\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5)\)-orbits according to the residue field \(\mathbf F_{5^d}\) of their moduli point in \(\mathbf P^3/\mathcal H_2\):
   - **\(60\) covers with moduli field \(\mathbf F_{5^3}\)** (a single \(\operatorname{Aut}(B)\)-orbit),
   - **\(40\) covers with moduli field \(\mathbf F_{5^4}\)** (two \(\operatorname{Aut}(B)\)-orbits of size \(20\)),
   - **\(90\) covers with moduli field \(\mathbf F_{5^6}\)** (three \(\operatorname{Aut}(B)\)-orbits of size \(30\)).

   Consequently, every \(\mathrm{SL}_2(\mathbf F_5)\)-liftable finite étale \(A_5\)-cover \(\widetilde Z_{60} \to B\) and its degree-\(5\) non-Galois quotient \(Z_5 = \widetilde Z_{60}/A_4 \to B\) are defined over \(\mathbf F_{5^{2d}}\) with \(2d \in \{6, 8, 12\}\). In particular:
   - Every geometrically simple abelian surface \(A\) occurring as an isogeny factor of \(J(Z_5)\) for any of the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable degree-\(5\) \(A_5\)-covers \(Z_5 \to B\) has every prime factor \(P \ne 5\) of its CM-field discriminant bounded by
     \[
     P \;<\; 16 \cdot 5^{2 \cdot 12} \;=\; 16 \cdot 5^{24} \;=\; 953{,}674{,}316{,}406{,}250{,}000.
     \]
   - For the explicit curve \(X_\lambda/\mathbf F_{5^{11}}\) of [Complete degree-4 Bolza census](complete_degree_four_bolza_cover_census_and_all_group_degree_four_exclusions_for_s26_and_x_lambda.md) (whose CM-field discriminant has prime factor \(742{,}108{,}038{,}869 > 16 \cdot 5^{12}\)), all \(60\) \(\mathbf F_{5^3}\)-defined \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\) are unconditionally excluded from mapping to \(X_\lambda\).

[Proof](../../Proofs/cartier_and_spin/exact_bolza_verschiebung_on_p3_and_complete_census_of_all_sl2_f5_covers.md)
