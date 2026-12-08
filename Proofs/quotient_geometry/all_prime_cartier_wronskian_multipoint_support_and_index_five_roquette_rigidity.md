# Proof of the all-prime Cartier–Wronskian obstruction, multi-point phase-sum exclusions, and index-five ordinate rigidity

[Statement](../../Theorems/quotient_geometry/all_prime_cartier_wronskian_multipoint_support_and_index_five_roquette_rigidity.md).

## 1. Exact Cartier kernel, linear-jet rigidity, and universal étale exclusion

Let \(p \ge 5\) be prime, \(M = (p - 3)/2 \ge 1\), \(m \ge 3\) odd, \(f(z) = P(z)^p - z\) with \(\deg P = m\), and \(Y : w^2 = f(z)\) smooth of genus \(g(Y) = (pm - 1)/2\).

**Step 1 (Exact Cartier kernel and \(a\)-number).**
Every holomorphic differential on \(Y\) has the form \(\omega = Q(z)\,\frac{dz}{w}\) with \(\deg Q \le g(Y) - 1 = (pm - 3)/2\). Decompose \(Q(z) = \sum_{r=0}^{p-1} z^r Q_r(z^p)\). Using the hyperelliptic Cartier formula and the binomial expansion of \(f(z)^{(p-1)/2} = (P(z)^p - z)^{(p-1)/2}\),
\[
  \mathcal C_p\!\left(Q(z)\,\frac{dz}{w}\right)
  \;=\; \frac{1}{w}\,\mathcal C_p\!\left(Q(z)(P(z)^p - z)^{(p-1)/2}\,dz\right)
  \;=\; \frac{1}{w}\sum_{j=0}^{(p-1)/2} \binom{(p-1)/2}{j}(-1)^j P(z)^{(p-1)/2 - j}\,\mathcal C_p\!\left(z^j Q(z)\,dz\right).
\]
Since \(\mathcal C_p(z^{j + r} Q_r(z^p)\,dz)\) vanishes unless \(j + r \equiv p - 1 \pmod p\), setting \(k = (p - 1)/2 - j \in \{0, 1, \dots, (p - 1)/2\}\) picks out the unique residue \(r = (p - 1)/2 + k \in \{(p - 1)/2, \dots, p - 1\}\) and gives
\[
  w\,\mathcal C_p\!\left(Q(z)\,\frac{dz}{w}\right)
  \;=\; \sum_{k=0}^{(p-1)/2} \binom{(p-1)/2}{k}(-1)^{(p-1)/2 - k}\, P(z)^k\, Q_{(p-1)/2 + k}(z).
\]
For each \(r = (p - 1)/2 + k\), the degree bound \(r + p\deg Q_r \le (pm - 3)/2\) yields
\[
  \deg Q_r \;\le\; \left\lfloor \frac{pm - 3 - 2r}{2p} \right\rfloor \;=\; \left\lfloor \frac{p(m - 1) - 2(k + 1)}{2p} \right\rfloor \;=\; \frac{m - 3}{2},
\]
because \(m\) is odd and \(2 \le 2(k + 1) \le p + 1 < 2p\). Hence the \(k\)-th nonzero summand \(P(z)^k Q_{(p-1)/2 + k}(z)\) has degree in the interval
\[
  I_k \;=\; \left[k m,\; k m + \frac{m - 3}{2}\right], \qquad 0 \le k \le \frac{p - 1}{2}.
\]
Because \(k m + (m - 3)/2 < (k + 1)m\), the intervals \(I_0, \dots, I_{(p-1)/2}\) are pairwise disjoint. Thus \(\mathcal C_p(Q(z)\frac{dz}{w}) = 0\) if and only if \(Q_{(p-1)/2} = \dots = Q_{p-1} = 0\), i.e. \(Q(z) \in V = \bigoplus_{r=0}^{(p-3)/2} z^r k[z^p]\). For each \(0 \le r \le (p - 3)/2\),
\[
  \left\lfloor \frac{pm - 3 - 2r}{2p} \right\rfloor \;=\; \frac{m - 1}{2}
\]
(since \(0 \le 2r + 3 \le p\)), contributing \((m + 1)/2\) linearly independent differentials per residue \(r\), so \(a(Y) = \frac{p - 1}{2}\cdot\frac{m + 1}{2} = \frac{(p - 1)(m + 1)}{4}\).

**Step 2 (Linear-jet rigidity lemma).**
Suppose \(A, C \in k[z]\) have \(W = A' C - A C' \ne 0\) and \(A^j C^{M - j} \in V\) for all \(0 \le j \le M = (p - 3)/2\). Note that \(V = \ker\bigl((d/dz)^{(p-1)/2}\bigr)\) is invariant under every affine translation \(z \mapsto z - z_0\). Choose any \(z_0 \in k\) where \(C(z_0) \ne 0\) and \(W(z_0) \ne 0\), and put \(u = z - z_0\),
\[
  \tilde A \;=\; A - \frac{A(z_0)}{C(z_0)}\,C, \qquad \tilde C \;=\; \frac{1}{C(z_0)}\,C.
\]
Then \(\tilde A^j \tilde C^{M - j} \in V\) for all \(0 \le j \le M\), and in the Taylor expansion at \(u = 0\),
\[
  \tilde A \;\equiv\; a_1 u + a_2 u^2 + \dots + a_{p-1} u^{p-1} \pmod{u^p},
  \qquad
  \tilde C \;\equiv\; 1 + c_1 u + c_2 u^2 + \dots + c_{p-1} u^{p-1} \pmod{u^p},
\]
with \(a_1 = W(z_0)/C(z_0)^2 \ne 0\). Because \(\tilde A^j \tilde C^{M - j} \in V\), the coefficients of \(u^{M + 1}, u^{M + 2}, \dots, u^{p - 1}\) in \(\tilde A^j \tilde C^{M - j}\) all vanish for every \(0 \le j \le M\).

Suppose for contradiction that not all \(a_2, \dots, a_{p-1}, c_2, \dots, c_{p-1}\) vanish, and let \(r \in \{2, \dots, p - 1\}\) be the least index with \((a_r, c_r) \ne (0, 0)\).
- If \(r \ge M + 1\): since \((1 + c_1 u)^M\) has degree \(M < r\), the coefficient of \(u^r\) in \(\tilde C^M = (1 + c_1 u + c_r u^r + O(u^{r+1}))^M\) is \(M c_r = 0\), giving \(c_r = 0\) (as \(1 \le M < p\)). Then \(\tilde C = 1 + c_1 u + O(u^{r+1})\), and the coefficient of \(u^r\) in \(\tilde A \tilde C^{M - 1}\) is \(a_r = 0\), contradicting \((a_r, c_r) \ne (0, 0)\).
- If \(2 \le r \le M\) (which occurs only for \(p \ge 7\)): then \(M + 1 \le M + r - 1 \le 2M = p - 3 < p\), and the coefficient of \(u^{M + r - 1}\) in \(\tilde A^M = (a_1 u + a_r u^r + O(u^{r+1}))^M\) is \(M a_1^{M - 1} a_r = 0\), giving \(a_r = 0\). Now take \(j = M + 1 - r \in \{1, \dots, M - 1\}\). Since \(\tilde A = a_1 u + O(u^{r+1})\) and \(a_1^j u^j (1 + c_1 u)^{M - j}\) has degree \(M < M + 1\), the coefficient of \(u^{M + 1}\) in \(\tilde A^j \tilde C^{M - j}\) is \((M - j) a_1^j c_r = (r - 1) a_1^j c_r = 0\). Because \(1 \le r - 1 < p\) and \(a_1 \ne 0\), this forces \(c_r = 0\), contradiction.

Hence \(a_2 = \dots = a_{p-1} = c_2 = \dots = c_{p-1} = 0\), so \(A''(z_0) = C''(z_0) = 0\) at every generic \(z_0 \in k\). Consequently \(A'', C'' \equiv 0\), i.e. \(A, C \in k[z^p] + z k[z^p]\). Writing \(A = A_0(z^p) + z A_1(z^p)\) and \(C = C_0(z^p) + z C_1(z^p)\) gives \(A' C - A C' = A_1(z^p) C_0(z^p) - A_0(z^p) C_1(z^p) = H(z)^p\).

**Step 3 (Nonexistence of direct étale maps \(\pi : Y \to X\)).**
Let \(X\) be any superspecial hyperelliptic curve of genus \((p - 1)/2\) over \(k\). Moving two distinct Weierstrass points of \(X\) to \(\infty\) and \(0\) via \(\mathrm{PGL}_2(k)\), write \(X : y^2 = h(x)\) with \(\deg h = p\) and \(h(0) = 0\). Suppose \(\pi : Y \to X\) is a connected finite étale morphism. By Riemann–Hurwitz, \(d_\pi = \deg(\pi) = (pm - 3)/(p - 3)\).

Write \(\pi^*(x^j \frac{dx}{y}) = Q_j(z) \frac{dz}{w}\) for \(0 \le j \le M = (p - 3)/2\). Since \(g(X) \ge 2\), both \(dx/y\) and \(x\,dx/y\) are holomorphic, so \(\pi^*(x) = Q_1(z)/Q_0(z) = A(z)/C(z) \in k(z)\) with \(\gcd(A, C) = 1\). Thus \(Q_j(z) = U(z) A(z)^j C(z)^{M - j}\) for a polynomial \(U \in k[z]\). Because \(\pi\) is finite étale, \(\operatorname{div}_Y(\pi^*(dx/y)) = \pi^*(2M\cdot\infty_X)\) is supported only above \(x = \infty\), so \(Q_0 = U C^M\) has no affine roots outside those of \(C\); similarly \(\operatorname{div}_Y(\pi^*(x^M dx/y)) = \pi^*(2M\cdot(0,0))\) shows \(Q_M = U A^M\) has no affine roots outside those of \(A\). Since \(\gcd(A, C) = 1\), \(U(z) = \lambda \in k^\times\) is constant.

Because \(X\) is superspecial, \(\mathcal C_p(x^j dx/y) = 0\), so \(\pi^*(x^j dx/y) \in \ker(\mathcal C_p)\) on \(Y\). By Steps 1 and 2, \(A, C \in k[z^p] + z k[z^p]\) and \(A' C - A C' = H(z)^p\). Comparing \(\pi^*(dx) = \frac{H(z)^p}{C(z)^2} dz\) with \(\pi^*(dx/y) = \lambda C(z)^M \frac{dz}{w}\) gives \(\pi^*(y) = \frac{H(z)^p}{\lambda C(z)^{(p+1)/2}} w\). Substituting into \(\pi^*(y)^2 = h(A/C)\) yields
\[
  C(z)\,\tilde h\bigl(A(z), C(z)\bigr) \;=\; \lambda^{-2} H(z)^{2p}\bigl(P(z)^p - z\bigr),
\]
where \(\tilde h(X, Z) = Z^p h(X/Z)\). The induced morphism \(\bar\pi : \mathbf P^1_z \to \mathbf P^1_x\), \(z \mapsto A(z)/C(z)\), has degree \(d_\pi\) because \(\pi\) commutes with the hyperelliptic involutions. Since \(\infty_Y\) is a Weierstrass point of \(Y\) and \(\pi\) is étale, \(\pi(\infty_Y)\) is a Weierstrass point of \(X\) and \(2 e_{\bar\pi}(\infty_Y) = e_\pi(\infty_Y)\cdot 2 = 2\), so \(e_{\bar\pi}(\infty_Y) = 1\). Hence among the \(p + 1\) distinct linear factors of \(Z \tilde h(X, Z)\), the factor vanishing at \(\bar\pi(\infty_Y)\) has degree \(d_\pi - 1\) in \(z\) and the other \(p\) have degree \(d_\pi\), giving \(\deg(C\tilde h(A, C)) = (p + 1)d_\pi - 1\). Comparing degrees gives
\[
  2p\deg(H) \;=\; (p + 1)\frac{pm - 3}{p - 3} - 1 - pm \;=\; \frac{4p(m - 1)}{p - 3}
  \quad\Longrightarrow\quad
  \deg(H) \;=\; \frac{2(m - 1)}{p - 3} \;>\; 0.
\]
Choose any root \(z_0 \in k\) of \(H(z)\). If \(C(z_0) \ne 0\), set \(F(z) = A(z) C(z_0) - A(z_0) C(z)\); if \(C(z_0) = 0\), set \(F(z) = C(z)\) (noting \(A(z_0) \ne 0\) forces \(C'(z_0) = 0\)). In either case \(F \in k[z^p] + z k[z^p]\) satisfies \(F(z_0) = F'(z_0) = 0\), so \(F(z) = O((z - z_0)^p)\). Hence \(e_{\bar\pi}(z_0) \ge p\), forcing \(e_\pi(Q) \ge \lceil e_{\bar\pi}(z_0)/2 \rceil \ge (p + 1)/2 \ge 3\) at any \(Q \in Y\) above \(z_0\), contradicting étaleness of \(\pi\).

**Step 4 (All-prime prime-to-\(p\) ordinate elimination).**
For any degree-\((q - 3)/(p - 3)\) finite étale cover \(\pi : Y \to X\) and any subcanonical point \(P \in Y(k)\), any matched-fibre span \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) with \(p \nmid d'\) satisfies either Case A or Case B of [prime-to-\(p\) ordinate rigidity](subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md). Case A forces \(Y : w^2 = P(z)^p - z\) with \(\deg P = q/p \ge p \ge 3\) odd, which is excluded by Step 3. Case B replaces \((W, r)\) by an actual pure \(\mathbf F_q\)-translation cover \(\widetilde W^\circ \to Y\) of degree dividing \(q\) with \(d' = 1\) by [additive replacement](additive_replacement_of_prime_to_p_roquette_ordinates_and_unbounded_bolza_weierstrass_exclusion.md).

## 2. Four-phase non-cancellation, multi-point support bounds, and multi-point replacement

**Small-phase non-cancellation.**
Since \(q - 2\) is odd, \(-1 \notin \mu_{q-2}(k)\), so no two elements of \(\mu_{q-2}(k)\) sum to zero. If \(z_1, z_2, z_3 \in \mu_{q-2}(k)\) satisfy \(z_1 + z_2 + z_3 = 0\), scaling by \(z_3^{-1}\) gives \(a + b = -1\) with \(a^q = a^2, b^q = b^2\); raising to the \(q\)-th power gives \(a^2 + b^2 = -1\), hence \(2ab = (a + b)^2 - (a^2 + b^2) = 2\), so \(a, b\) are primitive cube roots of unity (requiring \(3 \mid (q - 2)\)). If four elements \(z_1, z_2, z_3, z_4 \in \mu_{q-2}(k)\) satisfy \(s_1 = \sum z_i = 0\), then \(s_2 = s_1^q = 0\) gives \(e_2 = \frac{1}{2}(s_1^2 - s_2) = 0\), and \(s_4 = s_2^q = 0\) gives \(4 e_4 = e_3 s_1 - e_2 s_2 + e_1 s_3 - s_4 = 0\). Since \(p \ge 5\), this forces \(e_4 = z_1 z_2 z_3 z_4 = 0\), impossible.

**Multi-point support exclusions for \(p \mid d'\).**
Let \(f^{-1}(D) = r^{-1}(\infty)\), \(r^* dy = f^* \alpha\) with \(\operatorname{div}_Y(\alpha) = (q - 3)D\), and \(p \mid d'\). By the symmetric-polynomial PDE in [phase-injectivity bounds](phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), \(d_Y(e_1(y)) = 0\) and \(d_Y(e_2(y)) = -e_1(y)\alpha\), so \(e_1(y) = h_1^p\) for some \(h_1 \in k(Y)\). At every \(Q \in D\), the local phases \(z_{1, Q}, \dots, z_{d', Q} \in \mu_{q-2}(k)\) satisfy \(s_2(Q) = \sum z_{i, Q}^2 = \sum z_{i, Q}^q = S_Q^q\), so \(E_2(Q) = \frac{1}{2}(S_Q^2 - S_Q^q)\), and the local expansions read
\[
  e_1(y) \;=\; S_Q u_Q^q + O(t_Q^q),
  \qquad
  e_2(y) \;=\; \frac{1}{2}(S_Q^2 - S_Q^q) u_Q^{2q} + \frac{1}{2} S_Q u_Q^2 + O(1).
\]
At every \(Q \in D \setminus E\) (\(S_Q = 0\)), both \(e_1(y)\) and \(e_2(y)\) are regular (with \(e_1(y) = O(t_Q^q)\)). Thus \(h_1\) has exact pole divisor \((q/p) E\).

Suppose \(S_Q^{q-2} = \lambda \in k^\times\) is constant across \(E \ne \varnothing\) (which is automatic when \(|E| = 1\)). Set
\[
  \tilde z \;:=\; e_2(y) - \frac{1 - \lambda}{2}\, e_1(y)^2 \;\in\; k(Y).
\]
At every \(Q \in E\), the \(u_Q^{2q}\) terms cancel identically, leaving \(\tilde z = \frac{1}{2} S_Q u_Q^2 + O(1)\), while away from \(E\) the function \(\tilde z\) is regular. Thus \(\operatorname{div}_\infty(\tilde z) = 2 E\) and \(d_Y(\tilde z) = -h_1^p \alpha\).
- If \(|E| = 1\), the Weierstrass pole semigroup at the unique point of \(E\) contains \(2\) and the odd integer \(s = q/p\), giving \(g(Y) \le (s - 1)/2\), whereas \(\operatorname{div}_Y(\alpha) = (q - 3)D\) forces \(2g(Y) - 2 = (q - 3)|D| \ge q - 3\), i.e. \(g(Y) \ge (q - 1)/2 > (s - 1)/2\), contradiction.
- More generally suppose \(|E| \le (p + 1)/2 < p\), and let \(Y_0\) be the smooth projective curve with function field \(k(\tilde z, h_1) \subseteq k(Y)\), of index \(e = [k(Y) : k(Y_0)]\). Since \(\gcd(2, s) = 1\), \(Y \to Y_0\) is unramified over \(E\), so \(E\) is a union of \(m' = |E|/e\) full fibres above a reduced divisor \(E_0\) of degree \(m'\) on \(Y_0\), with \(\operatorname{div}_\infty(\tilde z) = 2E_0\) and \(\operatorname{div}_\infty(h_1) = s E_0\). Because \(e \le |E| < p\), the cover \(Y \to Y_0\) is tame, so \(\beta = -d\tilde z / h_1^p\) on \(Y_0\) (pulling back to \(\alpha\)) is regular with zero order \(q - 3 = ps - 3\) at each point of \(E_0\), giving \(2 g_0 - 2 \ge (ps - 3) m'\). On the other hand, \([k(Y_0) : k(\tilde z)] = 2 m'\) and for large even \(N\) the monomials \(\tilde z^i h_1^j\) (\(0 \le j < 2m'\), \(0 \le 2i \le N - js\)) are linearly independent in \(H^0(Y_0, \mathcal O(N E_0))\), yielding by Riemann–Roch
  \[
    2 g_0 - 2 \;\le\; 2 s (m')^2 - (s + 3) m'.
  \]
  Combining the two bounds gives \(0 \le 2 s m'(m' - (p + 1)/2)\), forcing \(m' = |E| = (p + 1)/2\), \(e = 1\) (\(Y_0 = Y\)), \(E = D\), and \(\mathcal O(Y \setminus E) = k[\tilde z, h_1]\). Let \(P(\tilde z, T)\) be the monic minimal polynomial of \(h_1\) over \(k(\tilde z)\), of degree \(p + 1\). By the exact same smooth-affine differential argument as in [five-sheet descent](five_phases_force_roquette_ordinate_descent.md), \(P_T(\tilde z, T) = T^p\), so \(P(\tilde z, T) = T^{p+1} + A(\tilde z) T^p + B(\tilde z)\) with \(2\deg A < s\) and \(\deg B = \frac{p+1}{2} s\). Expanding at \(\tilde z = \infty\) with \(v^2 = 1/\tilde z\) shows that the \((p + 1)/2\) values \(L_Q = (h_1^2/\tilde z^s)(Q)\) (\(Q \in E\)) are the \((p + 1)/2\) **distinct** roots of \(L^{(p+1)/2} = -b_0\) (\(b_0 \ne 0\)). Yet the local jets give
  \[
    L_Q^p \;=\; \left(\frac{e_1(y)^2}{\tilde z^q}\right)(Q) \;=\; \left(\frac{S_Q^2 u_Q^{2q}}{(\frac{1}{2} S_Q u_Q^2)^q}\right)(Q) \;=\; 2 S_Q^{2 - q} \;=\; 2 \lambda^{-1},
  \]
  independent of \(Q \in E\). Since Frobenius \(L \mapsto L^p\) is injective in characteristic \(p\), all \((p + 1)/2 \ge 3\) values \(L_Q\) must coincide, contradiction. Thus \(|E| \ge (p + 3)/2\).

**Multi-point prime-to-\(p\) additive replacement.**
Assume \(p \nmid d'\) and \(d' > 1\). Let \(V \subset \mathbf F_q\) be the translation subspace of \(W_0 \to Y'\) with additive polynomials \(L_V, M_V\) (\(M_V(L_V(T)) = T^q - T\), \(c_0 = L_V'(0) \ne 0\)), \(\xi = L_V(r^* x) \in k(Y')\), \(T_y = \operatorname{Tr}_{Y'/Y}(r^* y)\), and \(T_\xi = \operatorname{Tr}_{Y'/Y}(\xi)\). By \(\mathbf F_p\)-linearity of \(M_V\),
\[
  M_V(T_\xi) \;=\; \sum_{i=1}^{d'} y_i^2 \;=\; \frac{1}{d'} T_y^2 + \Phi,
  \qquad
  \Phi \;=\; \frac{1}{d'} \sum_{1 \le i < j \le d'} (y_i - y_j)^2 \in k(Y).
\]
At each \(Q \in D\), \(\Phi = c_\Phi(Q) u_Q^{2q} + O(1)\). If \(c_\Phi(Q) = 0\) and \(S_Q \ne 0\) for all \(Q \in D\), then \(\Phi = -2c \in k\) is constant and \((S_Q/d')^{q-2} = S_Q^{q-2} (d')^{-(q-2)} = (d')^{-1} \cdot d' = 1\) for every \(Q \in D\). Setting \(\tilde y = T_y / d'\), choosing \(a \in k\) with \(M_V(a) = 2c/d'\), and setting \(\tilde \xi = T_\xi / d' + a \in k(Y)\) gives \(M_V(\tilde \xi) = \tilde y^2\) and \(d_Y(\tilde y) = \alpha\). Adjoining a root \(\tilde x\) of \(L_V(\tilde x) = \tilde \xi\) yields an actual smooth projective connected finite étale pure \(\mathbf F_q\)-translation cover \(\tilde f : \widetilde W^\circ \to Y\) (étale away from \(D\) since \(L_V' = c_0 \ne 0\), and étale at each \(Q \in D\) since \(S_Q/d' \in \mu_{q-2}(k)\)) with \(\tilde r : \widetilde W^\circ \to R_q\) finite étale, \(\tilde f^{-1}(D) = \tilde r^{-1}(\infty)\), and \(\tilde r^* y = \tilde y \in k(Y)\).

Conversely, if \(m \ge 2\), \(c_\Phi(Q) \ne 0\) for some \(Q \in D\), and \(S_Q^{q-2} = \lambda \ne 1/d'\) is constant on \(E\), then \(Z = \lambda T_y^2 - M_V(T_\xi) \in k(Y)\) has exact pole divisor \(2E\) while \(T_y\) has exact pole divisor \(q E\). If \(|E| = 1\), the pole semigroup at the unique point of \(E\) contains \(2\) and \(q\), forcing \(g(Y) \le (q - 1)/2\), contradicting \(2g(Y) - 2 = (q - 3) m \ge 2(q - 3)\), i.e. \(g(Y) \ge q - 2 > (q - 1)/2\).

## 3. Index-five top-step obstructions at \(p = 5\)

Let \(p = 5\), \(q = 5^a \ge 25\), \(D = \{P\}\) subcanonical on \(Y\), and suppose \(5 \mid d'\).
- **Case \(s = 0\) with degree-\(5\) top step:** If \(r^* x \in k(Y')\) and \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg k} Y\) with \(k \in \{1, 2\}\) (any \(q = 5^a\)) or \(k = 3\) (\(q = 125\)), then \(Y' \to Y_0\) is a degree-\(5\) finite étale refinement of \(Y_0\) with matched fibre \(D_0 = (Y_0 \to Y)^{-1}(P)\) of size \(k\). By [five-sheet descent](five_phases_force_roquette_ordinate_descent.md), \(r^* y \in k(Y_0)\), contradicting \([k(Y') : k(Y_0)] = 5\).
- **Case \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg 2} Y\) (\(d' = 10\), arbitrary \(s \ge 0\)):** Let \(\tau \in \operatorname{Gal}(Y_0/Y)\) swap \(D_0 = \{Q_1, Q_2\}\). By Theorem 214 ([phase-injectivity bounds](phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md)), \(\operatorname{Tr}_{Y'/Y}(r^* y) = 0\), so \(e_1(Y'/Y_0) = h_0^5 \in k(Y_0)\) satisfies \(\tau(h_0) = -h_0\). Since \(h_0 \not\equiv 0\) (otherwise \(S_{Q_1} = S_{Q_2} = 0\), so five-phase cancellation and phase injectivity force \(r^* y \in k(Y_0)\)), \(h_0\) has exact pole divisor \((q/5)(Q_1 + Q_2)\). Because \(Y_0 \to Y\) is étale, the anti-invariant section \(h_0\) defines a nonzero global section of \(\mathcal L_\tau((q/5)P)\) on \(Y\), and \(h_0^2 = -N_{Y_0/Y}(h_0) \in k(Y)\) has exact pole divisor \((2q/5)P\) and even zero divisor. If \(s = 1\), the trace \(T_\xi = \operatorname{Tr}_{Y'/Y}(\xi)\) is constant (since \(M_V(T_\xi) = -2 e_2(Y'/Y) \in k\)), so \(z_1 = \operatorname{Tr}_{Y'/Y_0}(\xi) - \frac{1}{2} T_\xi \in k(Y_0)\) satisfies \(\tau(z_1) = -z_1\) with exact pole divisor \(10(Q_1 + Q_2)\), giving \(h^0(Y, \mathcal L_\tau(10P)) \ge 1\) and \(z_1^2 \in k(Y)\) of exact pole divisor \(20P\).
- **Case \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{C_3} Y\) (\(d' = 15\), arbitrary \(s \ge 0\), odd \(a \ge 3\)):** Decomposing \(e_1(Y'/Y_0) = h_\omega + h_{\omega^2}\) into nontrivial \(C_3\)-eigenvectors (the trivial component vanishes since \(\operatorname{Tr}_{Y'/Y}(r^* y) = 0\)), both \(h_\omega = u_\omega^5\) and \(h_{\omega^2} = u_{\omega^2}^5\) are fifth powers since \(d_{Y_0}(e_1) = 0\) and \(C_3\) commutes with \(d_{Y_0}\). If either vanishes (say \(h_{\omega^2} = 0\)), then \(h_\omega \not\equiv 0\) (otherwise \(S_{Q_i} = 0\) for all \(i\), forcing \(r^* y \in k(Y_0)\) by five-phase cancellation), so at \(D_0 = \{Q_1, Q_2, Q_3\}\) the phase sums satisfy \((S_{Q_1}, S_{Q_2}, S_{Q_3}) = S_{Q_1}(1, \omega, \omega^2)\) with \(S_{Q_1} \ne 0\). Because \(a\) is odd, \(3 \mid (5^a - 2) = q - 2\), so \(\omega^{q-2} = 1\) and hence \(S_{Q_1}^{q-2} = S_{Q_2}^{q-2} = S_{Q_3}^{q-2}\) is constant across \(|E| = 3\), contradicting the constant-ratio bound \(|E| \ge 4\) of Part 2 applied to \(Y' \to Y_0\). Thus both \(u_\omega\) and \(u_{\omega^2}\) are nonzero, yielding \(h^0(Y, \mathcal L_\psi((q/5)P)) \ge 1\) for both nontrivial characters \(\psi\) of \(C_3\).
