# Phase-injectivity degree bounds, unbounded primitive and \(5\)-power exclusions, and the characteristic-\(p\) symmetric-polynomial PDE for Roquette covers

Let \(k\) be algebraically closed of characteristic \(p \ge 5\), \(q = p^a \ge 5\) (\(a \ge 1\)), and \(R_q : y^2 = x^q - x\). Let \(f : W \to Y\) and \(r : W \to R_q\) be finite étale morphisms of smooth projective connected curves over \(k\) such that \(f^{-1}(D) = r^{-1}(\infty)\) for a nonempty reduced divisor \(D \subset Y(k)\) of degree \(m = |D| \ge 1\). Let \(Z \to Y\) be the connected étale Galois closure of \(f\), with \(G = \operatorname{Gal}(Z/Y)\), \(H = \operatorname{Gal}(Z/W)\), \(d = \deg(f) = [G : H]\), and let \(\chi : G \to k^\times\) be the character of \(G\) acting on the \(G\)-invariant \(1\)-dimensional \(k\)-line spanned by the pullback of \(r^* dy\) on \(Z\).

## Statement

1. **Tame descent of \(r^* dy\) and automatic triviality of \(\chi\).**
   The character \(\chi\) vanishes on \(H\), so its image order \(e = |\chi(G)|\) is prime to \(p\) and divides \(d = [G : H]\). Letting \(Y_1 = Z/\ker(\chi)\), \(f\) factors through a cyclic tame étale cover \(Y_1 \to Y\) of degree \(e\) such that \(r^* dy\) descends to a regular differential \(\alpha_1\) on \(Y_1\) with \(\operatorname{div}(\alpha_1) = (q - 3) D_1\). In particular, **\(\chi = 1\) automatically** (so \(r^* dy = f^* \alpha\) descends directly to \(Y\) with \(\operatorname{div}(\alpha) = (q - 3) D\)) whenever any of the following holds:
   - \(d = p^r\) is any \(p\)-power (with arbitrary non-Galois monodromy \(G\));
   - \(G\) has no nontrivial prime-to-\(p\) abelian quotient of order dividing \(d\) (in particular, \(G^{\mathrm{ab}}\) is a \(p\)-group or \(G\) is perfect, such as \(G = A_d\) for \(d \ge 5\));
   - \(G = S_d\) with \(d \ge 3\) (since \(\operatorname{sgn}|_{S_{d-1}} \ne 1\)).

2. **Universal phase-injectivity bound and intermediate common source.**
   Assume \(r^* dy = f^* \alpha\) descends to \(Y\). Let \(L = k(Y)(r^* y) \subseteq k(W)\) be the ordinate subfield, with \(d' = [L : k(Y)]\), and let \(W_0\) be the smooth projective connected curve with function field \(k(W_0) = k(Y)(r^* x, r^* y) \subseteq k(W)\). Then:
   - Mapping each \(G\)-conjugate \(y_i\) of \(r^* y\) to its tuple of local leading phases \((z_{i, P})_{P \in D} \in (\mu_{q-2}(k))^m\) is **injective**; hence
     \[
       d' \;\le\; (q - 2)^m, \qquad d' \mid \deg(f).
     \]
   - The extension \(k(W_0)/L\) is elementary abelian of degree \(p^s \mid q\) (\(0 \le s \le a\)) acting by \(\mathbf F_q\)-translations on \(r^* x\), and \(Y \xleftarrow{f_0} W_0 \xrightarrow{r_0} R_q\) is an actual smooth projective connected intermediate common finite étale source with \(f_0^{-1}(D) = r_0^{-1}(\infty)\) and
     \[
       \deg(f_0) \;=\; d' \cdot p^s \;\le\; q (q - 2)^m.
     \]

3. **Unbounded-degree primitive, alternating, and symmetric exclusions.**
   Suppose \(f : W \to Y\) is **primitive** (admitting no proper nontrivial intermediate cover) and \(\chi = 1\). If \(d = \deg(f) > \max\bigl(p, (q - 2)^m\bigr)\), then \(r\) must already descend directly to a finite étale morphism \(Y \to R_q\) with \(r_Y^{-1}(\infty) = D\). In particular, for \(m = 1\) and any \(Y \not\cong R_q\) (such as any finite étale Bolza level), **no** primitive finite étale cover \(f : W \to Y\) with \(\chi = 1\) and \(\deg(f) > q - 2\) — including **every** cover with monodromy \(G = A_d\) or \(G = S_d\) for all \(d > q - 2\) (every \(d \ge 124\) at \(q = 125\)) — admits a finite étale morphism \(r : W \to R_q\) with \(f^{-1}(P) = r^{-1}(\infty)\).

4. **Characteristic-\(p\) symmetric-polynomial PDE, ordinate-only \(2P\)-pole construction, and arbitrary \(5\)-power refinements at \(q = 125\).**
   Assume \(r^* dy = f^* \alpha\) descends to \(Y\) and \(p \mid d'\). Write the minimal polynomial of \(r^* y\) over \(k(Y)\) as \(P(T) = \prod_{i=1}^{d'} (T - y_i) = T^{d'} + \sum_{k=1}^{d'} (-1)^k e_k(y) T^{d' - k} \in k(Y)[T]\). Then:
   - **Symmetric-polynomial PDE:** \(d_Y P(T) + \alpha \cdot \frac{\partial P}{\partial T}(T) = 0\), equivalently
     \[
       d_Y\bigl(e_k(y)\bigr) \;=\; (1 - k)\, e_{k-1}(y)\, \alpha \qquad (1 \le k \le d',\ e_0 = 1).
     \]
   - **Universal \(p\)-divisible trace vanishing at one marked point (\(m = 1\)):** If \(D = \{P\}\) and \(S_P = \sum_{i=1}^{d'} z_i \ne 0\), then \(e_1(y) = h_1^p\) yields \(h_1 \in k(Y)\) with exact pole divisor \((q/p) P\), and
     \[
       \tilde z \;:=\; e_2(y) - \frac{e_2(z)}{S_P^2} e_1(y)^2 \;\in\; k(Y)
     \]
     has **exact pole divisor \(2P\)** (without requiring \(r^* x \in L\)), contradicting the Weierstrass gap bound \(g(Y) = (q - 1)/2 > (q/p - 1)/2\). Hence **\(S_P = 0\) unconditionally for every \(p\)-divisible ordinate degree \(d'\) at \(m = 1\)**, which forces \(e_1(y) \equiv 0\), \(e_2(z) = e_4(z) = 0\), and \(e_2(y) \in k\) constant.
   - **Arbitrary \(5\)-power refinements at \(q = 125, m = 1\):** For \(p = 5\), \(q = 125\), \(D = \{P\}\), and **every** \(5\)-power degree \(\deg(f) = 5^r\) (\(r \ge 1\) arbitrary, arbitrary non-Galois monodromy), we have \(d' \in \{1, 25\}\) (\(d' = 5\) is excluded by \(S_P = 0\) and five-phase cancellation in \(\mu_{123}\)). Consequently, either \(r^* y \in k(Y)\) descends (making \(W_0 \to Y\) a pure \(\mathbf F_{125}\)-translation cover of degree \(5^s \in \{1, 5, 25, 125\}\) decided completely by the [polar-class residue test](../jacobians/two_polar_classes_measure_additive_roquette_descent.md)) or \(d' = 25\) with \(e_1(y) \equiv 0\), \(e_2(z) = e_4(z) = 0\), \(e_2(y) \in k\), and \(\deg(f_0) \in \{25, 125, 625, 3125\}\).

## Scope

All four parts are purely conceptual and hold over every algebraically closed field \(k\) of characteristic \(p \ge 5\) and every \(q = p^a \ge 5\) (with Part 4's last bullet specialized to \(p = 5, q = 125\)). The divisor matching hypothesis \(f^{-1}(D) = r^{-1}(\infty)\) is essential; unrestricted common covers need not preserve a full fibre.

[Proof](../../Proofs/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md)
