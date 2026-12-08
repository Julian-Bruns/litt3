# Proof of additive replacement of prime-to-\(p\) Roquette ordinates and unbounded-degree Weierstrass-fibre exclusion for \(R_p\)

[Statement](../../Theorems/quotient_geometry/additive_replacement_of_prime_to_p_roquette_ordinates_and_unbounded_bolza_weierstrass_exclusion.md).

## 1. Unconditional additive replacement in Case B

Since \(P\) is subcanonical, [exact line-bundle obstruction](../../Theorems/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md), Part 1 gives \(\chi = 1\) unconditionally, so \(r^* dy = f^* \alpha\) descends to \(Y\) with \(\operatorname{div}(\alpha) = (q - 3) P\). Let \(Y'\) be the curve with field \(L = k(Y)(r^* y)\) (\(\deg(Y'/Y) = d'\)) and \(W_0\) the intermediate common source with field \(L(r^* x)\) (\(\deg(W_0/Y') = p^s \mid q\), acting by translations \(r^* x \mapsto r^* x + v\) for an \(\mathbf F_p\)-subspace \(V \subset \mathbf F_q\) of order \(p^s\)).

Assume \(p \nmid d'\). If \(d' = 1\), then \(W_0 \to Y\) is already the desired pure \(\mathbf F_q\)-translation cover. Assume \(d' > 1\). By [prime-to-\(p\) ordinate rigidity](../../Theorems/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md), Part 2, \(S_P \ne 0\) and either Case A holds (giving the hyperelliptic rigid form \(w^2 = P(z)^p - z\)) or Case B holds: \(d' S_P^{q-2} = 1\), \(T_y := e_1(y) = \operatorname{Tr}_{Y'/Y}(r^* y) \in k(Y)\) has exact pole divisor \(q P\) with \(d_Y(T_y) = d' \alpha\), and \(e_2(y) = \frac{d' - 1}{2 d'} T_y^2 + c_0\) for a constant \(c_0 \in k\).

In Case B, compute the sum of squares of the \(d'\) conjugates \(y_1, \dots, y_{d'}\) of \(r^* y\) over \(k(Y)\):
\[
  \sum_{i=1}^{d'} y_i^2 \;=\; T_y^2 - 2 e_2(y) \;=\; \frac{1}{d'}\, T_y^2 - 2 c_0.
\]
Let \(L_V(T) := \prod_{v \in V} (T - v) \in \mathbf F_q[T]\) be the monic \(\mathbf F_p\)-linearized polynomial with kernel \(V\), and factor \(T^q - T = M_V(L_V(T))\), where \(M_V(U) := \prod_{w \in L_V(\mathbf F_q)} (U - w) \in k[U]\) is also \(\mathbf F_p\)-linear (additive). Because \(L_V(r^* x)\) is \(V\)-invariant, \(\xi := L_V(r^* x)\) lies in \(k(Y')\). Set \(T_\xi := \operatorname{Tr}_{Y'/Y}(\xi) \in k(Y)\), which is regular on \(Y \setminus \{P\}\). Choosing one representative \(x_i\) of \(r^* x\) in each \(V\)-coset (corresponding to \(y_i\), so \(y_i^2 = x_i^q - x_i = M_V(\xi_i)\)) and summing over \(i = 1, \dots, d'\) using \(\mathbf F_p\)-linearity of \(M_V\) yields
\[
  M_V(T_\xi) \;=\; \sum_{i=1}^{d'} M_V(\xi_i) \;=\; \sum_{i=1}^{d'} y_i^2 \;=\; \frac{1}{d'}\, T_y^2 - 2 c_0.
\]

Pick \(\lambda_0 \in k\) solving \(\lambda_0^q - \lambda_0 = 2 c_0\), put \(\lambda := L_V(\lambda_0)\) (so \(M_V(\lambda) = 2 c_0\)), and set \(X_0 := T_\xi + \lambda \in k(Y)\) and \(Y_0 := T_y / \sqrt{d'} \in k(Y)\). Then \(Y_0^2 = M_V(X_0)\). Define \(\widetilde W \to Y\) as the normalization of \(Y\) in the finite separable \(k(Y)\)-algebra \(k(Y)[X] / (L_V(X) - X_0)\).
- **Étaleness away from \(P\):** \(X_0\) is regular on \(Y \setminus \{P\}\) and \(L_V'(X) = \prod_{v \in V \setminus \{0\}} (-v) \in \mathbf F_q^\times\) is a nonzero constant, so \(\widetilde W \to Y\) is finite étale over \(Y \setminus \{P\}\).
- **Étaleness and complete splitting at \(P\):** In the connected étale Galois closure \(Z \to Y\) of \(f_0 : W_0 \to Y\), choose a point \(\widehat P \in Z(k)\) over \(P\). Since \(Z \to Y\) is étale at \(P\), \(\widehat{\mathcal O}_{Y, P} \xrightarrow{\sim} \widehat{\mathcal O}_{Z, \widehat P} \cong k[[t]]\) identifies \(k(Z)\) with a subfield of \(k((t))\), so every \(x_i\) lies in \(k((t))\). By \(\mathbf F_p\)-linearity of \(L_V\),
  \[
    X_0 \;=\; \sum_{i=1}^{d'} L_V(x_i) + L_V(\lambda_0) \;=\; L_V(u_0), \qquad u_0 := \sum_{i=1}^{d'} x_i + \lambda_0 \in k((t)).
  \]
  Hence \(L_V(X) - X_0 = L_V(X - u_0) = \prod_{v \in V} (X - u_0 - v)\) splits into \(p^s\) distinct linear factors over \(k((t))\), proving that \(\widetilde W \to Y\) is finite étale and completely split over \(P\).

Let \(\widetilde W^\circ \subseteq \widetilde W\) be a connected component, with induced connected finite étale map \(\tilde f : \widetilde W^\circ \to Y\) of degree \(p^{s'} \mid p^s\) (Galois with group \(V^\circ \le V\) acting by \(X \mapsto X + v\)). On \(\widetilde W^\circ\), \(X^q - X = M_V(L_V(X)) = M_V(X_0) = Y_0^2\), defining a morphism \(\tilde r = (X, Y_0) : \widetilde W^\circ \to R_q\). Since \(Y_0 \in k(Y)\) has exact pole divisor \(q P\) and \(\tilde f\) is étale, \(\tilde r^{-1}(\infty) = \tilde f^{-1}(P)\) and \(v_Q(Y_0) = -q = v_\infty(y)\) at every \(Q \in \tilde f^{-1}(P)\). Thus \(\tilde r\) is unramified over \(\infty\) with \(\deg(\tilde r) = |\tilde f^{-1}(P)| = p^{s'} = \deg(\tilde f)\). By Riemann–Hurwitz,
\[
  2 g(\widetilde W^\circ) - 2 \;=\; p^{s'}(2 g(Y) - 2) \;=\; p^{s'}(q - 3) \;=\; \deg(\tilde r)\bigl(2 g(R_q) - 2\bigr),
\]
so the ramification divisor of \(\tilde r\) has degree \(0\). Therefore \(\tilde r : \widetilde W^\circ \to R_q\) is finite étale with \(\tilde f^{-1}(P) = \tilde r^{-1}(\infty)\) and \(\tilde r^* y = Y_0 \in k(Y)\).

## 2. Proof of Parts 2 and 3

Part 2 follows directly from Part 1 and [prime-to-\(p\) ordinate rigidity](../../Theorems/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md): the hypothesis on \(Y\) excludes Case A, leaving only the pure additive replacement \(\widetilde W^\circ \to Y\); when \(p \nmid \deg(f)\) we have \(s = 0\), forcing \(s' = 0\) and \(\tilde r : Y \xrightarrow{\sim} R_q\).

For Part 3, let \(q = p \ge 5\) be prime and let \(Y\) be a smooth hyperelliptic curve of genus \((p - 1)/2\) with Weierstrass point \(P \in Y(k)\) (so \((p - 3) P \sim K_Y\), i.e. \(P\) is subcanonical). By Part 1 of [exact line-bundle obstruction](../../Theorems/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md) and [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), \(\chi = 1\) and \(d' \le p - 2 < p\), so \(p \nmid d'\) automatically for every degree \(d\) and every monodromy group \(G\). Applying Part 1:
- In Case A, \(Y : w^2 = P(z)^p - z\) with \(\deg P(z) = p/p = 1\), i.e. \(w^2 = (a z + b)^p - z\) (\(a \ne 0\)), which is isomorphic over \(k\) to \(R_p : y^2 = x^p - x\) by an affine change of \(z\).
- In Case B, we obtain an actual pure \(\mathbf F_p\)-translation cover \(\widetilde W^\circ \to Y\) of degree \(p^{s'} \in \{1, p\}\) with \(\tilde r^* y = Y_0 \in k(Y)\), \(v_P(Y_0) = -p\), and \(d_Y(Y_0) = \sqrt{d'}\,\alpha\). If \(s' = 0\), then \(Y \cong R_p\). If \(s' = 1\), write the hyperelliptic equation of \(Y\) (with Weierstrass point \(P = \infty\)) as \(y^2 = f_p(x)\) (\(\deg f_p = p\)). Since \(H^0(Y, \mathcal O_Y(p P)) = \operatorname{span}_k\{1, x, \dots, x^{(p-1)/2}, y\}\), we have \(Y_0 = a y + Q(x)\) with \(a \in k^\times\) and \(\deg Q \le (p - 1)/2\). Meanwhile \(\alpha = \lambda \frac{dx}{y}\) (\(\lambda \in k^\times\)) is the unique holomorphic differential vanishing to order \(p - 3\) at \(P\). Differentiating \(Y_0\) gives
  \[
    d_Y(Y_0) \;=\; \left(\frac{a}{2} f_p'(x) + y Q'(x)\right) \frac{dx}{y} \;=\; \sqrt{d'}\,\lambda\,\frac{dx}{y}.
  \]
  Linear independence of \(1\) and \(y\) over \(k(x)\) forces \(Q'(x) = 0\) and \(f_p'(x) \equiv \mu \in k^\times\) constant. Because \(\deg f_p = p\) in characteristic \(p\), \(f_p(x) = a_p x^p + \mu x + a_0\) (\(a_p, \mu \ne 0\)), which is again isomorphic over \(k\) to \(R_p : y^2 = x^p - x\).

For \(p = 5\), every smooth genus-\(2\) curve \(Y\) is hyperelliptic, proving the final assertion for all \(Y \not\cong B\).
