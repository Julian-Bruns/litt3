# Proof of phase-injectivity degree bounds, unbounded primitive and \(5\)-power exclusions, and the characteristic-\(p\) symmetric-polynomial PDE

[Statement](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md).

## 1. Tame descent of \(r^* dy\) and automatic triviality of \(\chi\)

Since \(r : W \to R_q\) is finite étale and \(\operatorname{div}(dy) = (q - 3)\infty\) on \(R_q\), the pullback differential \(\omega_W = r^* dy\) on \(W\) satisfies \(\operatorname{div}(\omega_W) = (q - 3) r^*(\infty) = (q - 3) f^* D\). Pulling back further to the connected étale Galois closure \(Z \to Y\), the divisor of \(\omega_Z\) is \(G\)-invariant. Because \(Z\) is smooth, projective, and connected, the \(1\)-dimensional \(k\)-subspace \(k \cdot \omega_Z \subset H^0(Z, \Omega^1_Z)\) is \(G\)-stable, defining a group homomorphism \(\chi : G \to k^\times\).

Since \(\omega_Z\) descends to \(W = Z/H\), we have \(H \le \ker(\chi) \triangleleft G\). Consequently, \(e = |\chi(G)| = [G : \ker(\chi)]\) divides \([G : H] = d\), and \(p \nmid e\) because \(k^\times\) contains no elements of order \(p\). Thus \(Y_1 = Z/\ker(\chi) \to Y\) is a cyclic tame étale cover of degree \(e\) through which \(f\) factors, and \(\omega_Z\) descends to a regular differential \(\alpha_1\) on \(Y_1\) with \(\operatorname{div}(\alpha_1) = (q - 3) D_1\). In particular:
- if \(d = p^r\), then \(e \mid p^r\) and \(p \nmid e\) force \(e = 1\);
- if \(G\) has no nontrivial prime-to-\(p\) abelian quotient of order dividing \(d\), then \(e = 1\);
- if \(G = S_d\) (\(d \ge 3\)) acting transitively of degree \(d\), then \(H \cong S_{d-1}\) contains a transposition so \(\operatorname{sgn}|_H \ne 1\), whereas \(\operatorname{sgn}\) is the only nontrivial abelian quotient of \(S_d\); hence \(e = 1\).

## 2. Universal phase-injectivity bound and intermediate common source

Assume \(\chi = 1\), so \(r^* dy = f^* \alpha\) on \(W\) with \(\operatorname{div}(\alpha) = (q - 3) D\). At each \(P \in D\), fix a local uniformizer \(t_P\) on \(Y\) and let \(u_P = b_P / t_P + c_P\) be the canonical simple polar jet attached to \(\alpha\) by the [finite-phase residue criterion](../../Theorems/quotient_geometry/finite_phase_residue_criterion_for_roquette_covers.md). On each sheet of \(Z\) above \(P\), every \(G\)-conjugate \(y_i = \sigma(r^* y)\) (\(\sigma \in G\)) satisfies \(dy_i = \alpha\) and \(y_i^2 = x_i^q - x_i\) (for \(x_i = \sigma(r^* x)\)), hence admits the exact local expansion
\[
  y_i \;=\; z_{i, P} u_P^q - \frac{1}{2} u_P^{2 - q} + O(t_P^q), \qquad z_{i, P} \in \mu_{q-2}(k).
\]

Suppose two conjugates \(y_i, y_j\) have the same local phase tuple \((z_{i, P})_{P \in D} = (z_{j, P})_{P \in D} \in (\mu_{q-2}(k))^m\). Then at every point of \(Z\) above \(D\), the difference \(y_i - y_j = O(t_P^q)\) vanishes (to order at least \(q\)). Away from \(D\), both \(y_i\) and \(y_j\) are regular because \(r^{-1}(\infty) = f^{-1}(D)\) is \(G\)-invariant. Hence \(y_i - y_j\) is a regular function on the smooth projective connected curve \(Z\) vanishing on the nonempty fibre above \(D\), so \(y_i = y_j\).

Thus the map \(y_i \mapsto (z_{i, P})_{P \in D} \in (\mu_{q-2}(k))^m\) is injective on the \(G\)-orbit of \(r^* y\). The size of this orbit is \(d' = [k(Y)(r^* y) : k(Y)]\), proving
\[
  d' \;\le\; (q - 2)^m, \qquad d' \mid d = \deg(f).
\]
Let \(L = k(Y)(r^* y)\) and let \(W_0\) be the smooth projective connected curve with function field \(k(W_0) = L(r^* x) \subseteq k(W)\). Since \((r^* x)^q - (r^* x) = (r^* y)^2 \in L\), any two conjugates of \(r^* x\) over \(L\) differ by a constant in \(\mathbf F_q\), so \(k(W_0)/L\) is a Galois elementary abelian \(p\)-extension of degree \(p^s \mid q\) (\(0 \le s \le a\)) acting by translations on \(r^* x\). Because \(f : W \to Y\) and \(r : W \to R_q\) are finite étale and factor through the surjective morphisms \(W \to W_0 \xrightarrow{f_0} Y\) and \(W \to W_0 \xrightarrow{r_0} R_q\), both \(f_0\) and \(r_0\) are finite étale, \(f_0^{-1}(D) = r_0^{-1}(\infty)\) (checked after pullback along the surjection \(W \to W_0\)), and \(\deg(f_0) = d' \cdot p^s \le q (q - 2)^m\).

## 3. Unbounded-degree primitive, alternating, and symmetric exclusions

Suppose \(f : W \to Y\) is primitive (so \(k(W)/k(Y)\) has no proper nontrivial intermediate field) and \(\chi = 1\). Consider the tower \(k(Y) \subseteq L \subseteq k(W_0) \subseteq k(W)\).
- If \(k(W_0) = k(Y)\), then \(r^* x, r^* y \in k(Y)\), so \(r\) descends directly to a finite étale morphism \(r_Y : Y \to R_q\) with \(r_Y^{-1}(\infty) = D\). When \(m = 1\), \(\deg(r_Y) = |r_Y^{-1}(\infty)| = 1\), forcing \(Y \cong R_q\).
- Otherwise \(k(W_0) = k(W)\) by primitivity. If \(L = k(Y)\), then \(k(W)/k(Y)\) is an elementary abelian \(p\)-extension of degree \(p^s \mid q\), which by primitivity forces \(d = p\) (and \(G \cong C_p\)). If \(L \supsetneq k(Y)\), then \(L = k(W)\) by primitivity, so \(d = d' \le (q - 2)^m\).

Thus if \(d > \max(p, (q - 2)^m)\), the only possibility is descent of \(r\) to \(Y\). By Part 1, \(\chi = 1\) holds automatically for \(G = A_d\) (\(d \ge 5\)) and \(G = S_d\) (\(d \ge 3\)), both of which are primitive; for \(m = 1\) and \(Y \not\cong R_q\) this excludes every \(d > q - 2\).

## 4. Characteristic-\(p\) symmetric-polynomial PDE and arbitrary \(5\)-power refinements

Assume \(r^* dy = f^* \alpha\) descends to \(Y\) and \(p \mid d'\). Write the monic minimal polynomial of \(r^* y\) over \(k(Y)\) as
\[
  P(T) \;=\; \prod_{i=1}^{d'} (T - y_i) \;=\; T^{d'} + \sum_{k=1}^{d'} (-1)^k e_k(y) T^{d' - k} \;\in\; k(Y)[T],
\]
where \(y_1, \dots, y_{d'}\) are the \(d'\) distinct conjugates of \(r^* y\) over \(k(Y)\). Differentiating \(P(y_i) = 0\) and substituting \(dy_i = \alpha\) shows that the polynomial \(d_Y P(T) + \alpha \cdot P_T(T) \in \Omega^1_{k(Y)/k}[T]\) of degree \(< d'\) vanishes at all \(d'\) distinct roots \(y_1, \dots, y_{d'}\), hence vanishes identically. Reading off the coefficient of \(T^{d' - k}\) (\(1 \le k \le d'\)) and using \(d' \equiv 0 \pmod p\) yields
\[
  (-1)^k d_Y\bigl(e_k(y)\bigr) + (1 - k)(-1)^{k-1} e_{k-1}(y)\,\alpha \;=\; 0
  \quad\Longleftrightarrow\quad
  d_Y\bigl(e_k(y)\bigr) \;=\; (1 - k)\, e_{k-1}(y)\,\alpha.
\]

Now specialize to one marked point \(D = \{P\}\) (\(m = 1\)). Matching fibres gives \(\deg(r) = |r^{-1}(\infty)| = |f^{-1}(P)| = \deg(f)\), so Riemann–Hurwitz gives \(2g(Y) - 2 = q - 3\), i.e. \(g(Y) = (q - 1)/2\). At \(P\), the \(d'\) conjugates \(y_1, \dots, y_{d'}\) have local phases \(z_1, \dots, z_{d'} \in \mu_{q-2}(k)\) with sum \(S_P = \sum_{i=1}^{d'} z_i\). Using \(y_i = z_i u^q - \frac{1}{2} u^{2-q} + O(t^q)\) and \(p \mid d'\), we expand \(e_1(y)\) and \(e_2(y)\) at \(P\):
\[
  e_1(y) \;=\; S_P u^q - \frac{d'}{2} u^{2-q} + O(t^q) \;=\; S_P u^q + O(t^q),
\]
\[
  e_2(y) \;=\; e_2(z) u^{2q} - \frac{d' - 1}{2} S_P u^2 + O(1) \;=\; e_2(z) u^{2q} + \frac{1}{2} S_P u^2 + O(1).
\]
Away from \(P\), every \(e_k(y)\) is regular on \(Y \setminus \{P\}\).

Suppose for contradiction that \(S_P \ne 0\).
1. By the \(k = 1\) PDE, \(d_Y(e_1(y)) = 0\), so \(e_1(y) = h_1^p\) for a function \(h_1 \in k(Y)\) (since \(k\) is perfect) with exact pole divisor \((q/p) P\).
2. Since \(e_1(y)^2 = (S_P u^q + O(t^q))^2 = S_P^2 u^{2q} + O(1)\) (as \(u^q \cdot O(t^q) = O(1)\)), the function
   \[
     \tilde z \;:=\; e_2(y) - \frac{e_2(z)}{S_P^2} e_1(y)^2 \;\in\; k(Y)
   \]
   is regular on \(Y \setminus \{P\}\) and satisfies \(\tilde z = \frac{1}{2} S_P u^2 + O(1)\) at \(P\), hence has **exact pole divisor \(2P\)**.
3. If \(q = p\), then \(h_1\) has a simple pole at \(P\), forcing \(g(Y) = 0 < (p - 1)/2\). If \(q > p\), then the Weierstrass pole semigroup of \(Y\) at \(P\) contains both \(2\) and the odd integer \(q/p\), so it has at most \((q/p - 1)/2 < (q - 1)/2 = g(Y)\) gaps, contradicting the Weierstrass gap theorem.

Therefore **\(S_P = 0\)** unconditionally. Consequently \(e_1(y) = O(t^q)\) is regular on \(Y\) and vanishes at \(P\), so \(e_1(y) \equiv 0\). Since \(z_i \in \mu_{q-2}(k)\) satisfies \(z_i^q = z_i^2\), the power sums obey \(s_2 = s_1^q = 0\) and \(s_4 = s_2^q = 0\); Newton's identities then give \(e_2(z) = \frac{1}{2}(s_1^2 - s_2) = 0\) and \(4 e_4(z) = e_3 s_1 - e_2 s_2 + e_1 s_3 - s_4 = 0\), so \(e_2(z) = e_4(z) = 0\) (as \(p \ge 5\)). Hence \(e_2(y) = O(1)\) is regular everywhere on \(Y\), so \(e_2(y) \in k\) is constant.

Finally, set \(p = 5\), \(q = 125\), \(D = \{P\}\), and \(\deg(f) = 5^r\) (\(r \ge 1\)). By Part 1, \(\chi = 1\); by Part 2, \(d' \mid 5^r\) and \(d' \le 123\), so \(d' \in \{1, 5, 25\}\). If \(d' = 5\), then \(S_P = \sum_{i=1}^5 z_i = 0\) forces all five phases \(z_1, \dots, z_5 \in \mu_{123}(k)\) to be equal by the five-phase cancellation lemma in [five-sheet descent](../../Proofs/quotient_geometry/five_phases_force_roquette_ordinate_descent.md), contradicting phase injectivity (Part 2). Thus \(d' \in \{1, 25\}\). If \(d' = 1\), then \(r^* y \in k(Y)\) and \(W_0 \to Y\) is a pure \(\mathbf F_{125}\)-translation cover of degree \(5^s \in \{1, 5, 25, 125\}\) decided by the [polar-class residue criterion](../../Theorems/jacobians/two_polar_classes_measure_additive_roquette_descent.md). If \(d' = 25\), then \(e_1(y) \equiv 0\), \(e_2(z) = e_4(z) = 0\), \(e_2(y) \in k\), and \(\deg(f_0) = 25 \cdot 5^s \in \{25, 125, 625, 3125\}\).
