# Proof: Unconditional cubic Bolza descent through twenty-point splits of \(R_{125}\)

## 1. Universal \(\mathrm{GL}_2\)-equivariant kernel basis and \(P\)-divisibility

Let \(Y : v^2 = G(x)\) (\(g \ge 2\)) and \(\omega_b = r_b(x)\frac{dx}{v} \in \ker(\mathcal C_5(Y))\) (\(b = 1, 2\)) be \(k(x^5)\)-linearly independent with \(\operatorname{rk}(M_{34}(G; r_1, r_2)) \le 2\). Write \(u_b(x) := r_b(x) G(x)^2 = \sum_{j=0}^3 u_{b,j}(x^5) x^j\) (the \(x^4\)-coefficient vanishes since \(\mathcal C_5(r_b G^2\,dx) = 0\)). By the proof of the Hankel-apolarity theorem in [small-split Cartier rigidity](../../../Proofs/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), there exists a primitive \(P(x) = b(x^5) + x a(x^5) \in k[x]\) (\(a \ne 0\), \(\gcd(a, b) = 1\)) such that \(Q = \gamma P^2\) satisfies the second-order ODE
\[
Q u_b'' - 2 Q' u_b' + 3 Q'' u_b = 0 \qquad (b = 1, 2).
\]
Notice first that \(P'(x) = a(x^5)\) in characteristic \(5\), so \(\gcd(P, P') = \gcd(b(x^5), a(x^5)) = 1\); thus \(P\) is automatically squarefree over \(k\). Moreover \(P'' = 0\), so \(Q' = 2 \gamma P a\) and \(Q'' = 2 \gamma a^2\), reducing the ODE modulo \(5\) to the Euler–Cauchy equation
\[
P^2 u_b'' + P a u_b' + a^2 u_b = 0.
\]
Expanding \(u_b(x) = \sum_{r=0}^3 \lambda_{b,r}(x^5) P(x)^r\) (possible because \(a(x^5) \ne 0\) and \(\deg_x u_b \le 3\) over \(k(x^5)\)), we have \(P^2 (P^r)'' + P a (P^r)' + a^2 P^r = (r^2 + 1) a^2 P^r\). Modulo \(5\), \(r^2 + 1 \equiv (r - 2)(r - 3) \pmod 5\), so \(\lambda_{b,0} = \lambda_{b,1} = 0\). Thus \(u_b = P^2(\lambda_{b,2}(x^5) + \lambda_{b,3}(x^5) P(x)) = P^2 C_b(x)\), where \(C_b(x) = c_{b,0}(x^5) + x c_{b,1}(x^5) \in k[x]\) (integrality in \(k[x]\) follows from \(P^2 \mid u_b\) in \(k[x]\) and \(\gcd(P, k[x^5]) = 1\)). Since \(r_1, r_2\) are \(k(x^5)\)-independent, \(C_1, C_2\) are \(k(x^5)\)-independent, so \(c_{1,0} c_{2,1} - c_{1,1} c_{2,0} \ne 0\).

Writing \(G = G_1 G_2\) with \(G_1 = \gcd(G, P)\) and \(P = G_1 Q_2\) (\(\gcd(G_2, Q_2) = 1\)), we have \(r_b G_2^2 = Q_2^2 C_b\). By [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), \(G_2^3 \mid r_b\), so \(G_2^5 \mid Q_2^2 C_b\); as \(\gcd(G_2, Q_2) = 1\), \(G_2^5 \mid C_b\). Since \(G_2(x)^5 \in k[x^5]\), the quotient \(\widetilde C_b(x) := C_b(x)/G_2(x)^5 = \tilde c_{b,0}(x^5) + x \tilde c_{b,1}(x^5)\) remains linear in \(x\) over \(k[x^5]\), with
\[
\deg \widetilde C_b = \deg r_b + 2\deg G - 2\deg P - 5 g_2 \le (g - 1) + 2(2g + 1) - 2\deg P - 5 g_2 = 5g + 1 - 2\deg P - 5 g_2.
\]
Using \(\deg P \ge \deg G_1 = 2g + 1 - g_2\) gives \(\deg \widetilde C_b \le g - 1 - 3 g_2\).

Let \(a_0 = a^{(1/5)}\), \(b_0 = b^{(1/5)}\), \(c_{b,j}' = c_{b,j}^{(1/5)}\) in \(k[x]\). Computing the blocks \(Q_{b,k} = \mathcal C_5(x^k C_b P^2\,dx)\) (\(1 \le k \le 4\)) yields the \(3 \times 4\) matrix
\[
M_{34} = \begin{pmatrix}
a_0^2 c_{2,1}' & -2 a_0^2 c_{2,0}' + a_0 b_0 c_{2,1}' & -a_0^2 c_{1,1}' & 2 a_0^2 c_{1,0}' - a_0 b_0 c_{1,1}' \\
-a_0^2 c_{2,0}' - 2 a_0 b_0 c_{2,1}' & 2 a_0 b_0 c_{2,0}' + b_0^2 c_{2,1}' & a_0^2 c_{1,0}' + 2 a_0 b_0 c_{1,1}' & -2 a_0 b_0 c_{1,0}' - b_0^2 c_{1,1}' \\
-a_0 b_0 c_{2,0}' + 2 b_0^2 c_{2,1}' & -b_0^2 c_{2,0}' & a_0 b_0 c_{1,0}' - 2 b_0^2 c_{1,1}' & b_0^2 c_{1,0}'
\end{pmatrix}.
\]
Direct multiplication (verified symbolically in `/tmp/litt3_exp/exp191_g7_rk2.sage`) confirms \(M_{34} w_1 = M_{34} w_2 = 0\) for
\[
w_1 = (a_0 c_{1,0}' + b_0 c_{1,1}', \, 2 a_0 c_{1,1}', \, a_0 c_{2,0}' + b_0 c_{2,1}', \, 2 a_0 c_{2,1}'), \qquad
w_2 = (2 b_0 c_{1,0}', \, a_0 c_{1,0}' + b_0 c_{1,1}', \, 2 b_0 c_{2,0}', \, a_0 c_{2,0}' + b_0 c_{2,1}').
\]
Their \(2 \times 2\) minors include \(2 a_0^2 (c_{1,1}' c_{2,0}' - c_{1,0}' c_{2,1}') \ne 0\), so \(w_1, w_2\) span the \(2\)-dimensional kernel of \(M_{34}\) over \(k(x^5)\). Lifting \(w_1, w_2\) via \((s_{10}, s_{11}, s_{20}, s_{21}) \mapsto (s_{10}^5 + x s_{11}^5, s_{20}^5 + x s_{21}^5)\) gives
\[
S_{i, w_1}(x) = (a c_{i,0} + b c_{i,1}) + 2 x a c_{i,1} = a C_i(x) + P(x) c_{i,1}, \qquad
S_{i, w_2}(x) = 2 b c_{i,0} + x(a c_{i,0} + b c_{i,1}) = b C_i(x) + P(x) c_{i,0}.
\]
Hence every vector in \(\ker(M_{34}) \cap k[x]^4\) lifts to \((\Sigma_1, \Sigma_2) = (\Lambda_1^5 S_{1, w_1} + \Lambda_2^5 S_{1, w_2}, \Lambda_1^5 S_{2, w_1} + \Lambda_2^5 S_{2, w_2})\) with \(\Lambda_1, \Lambda_2 \in k(x)\), giving
\[
C_2(x)\Sigma_1(x) - C_1(x)\Sigma_2(x) = P(x) (c_{1,1} c_{2,0} - c_{1,0} c_{2,1}) (\Lambda_1^5 - x \Lambda_2^5).
\]
Clearing the \(k[x^5]\)-denominators of \(\Lambda_1^5, \Lambda_2^5\) multiplies the polynomial \(\widetilde C_2 \Sigma_1 - \widetilde C_1 \Sigma_2 \in k[x]\) by a nonzero element of \(k[x^5]\); because \(P\) is primitive (\(\gcd(P, k[x^5]) = 1\)), it follows that \(P(x) \mid (\widetilde C_2 \Sigma_1 - \widetilde C_1 \Sigma_2)\) in \(k[x]\).

Now suppose \(G \mid (x^{125} - x)\) with \(g \le 12\) and \(h : V \to B\) is finite étale with \(Y\)-trace \(P_Y = \langle \omega_1, \omega_2 \rangle\). By [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), both the \(R_{125}\)-components \(\xi_i = \Sigma_i^{(R)}\frac{dx}{y}\) and the \(Y'\)-components \(\zeta_i = v^5 \Sigma_i^{(Y')}\frac{dx}{y}\) of \(\eta_i = h^*(x_B^{i-1} dx_B / y_B) = \omega_i + \xi_i + \zeta_i\) come from \(\ker(M_{34})\). Since \(\widetilde C_2 \omega_1 - \widetilde C_1 \omega_2 = 0\), we obtain
\[
\Psi := \widetilde C_2(x)\eta_1 - \widetilde C_1(x)\eta_2 = P(x) \bigl(U_R(x) + v^5 U_{Y'}(x)\bigr)\frac{dx}{y}
\]
for polynomials \(U_R, U_{Y'} \in k[x]\). At any root \(\alpha\) of \(G_1\) and a point \(P_\alpha \in V\) above \(x = \alpha\), \(t = v\) is a local uniformizer with \(x = \alpha + c t^2 + O(t^4)\) (\(c \ne 0\)), \(\frac{dx}{y}\) is regular, and \(t^2 = G(x) \mid P(x) G_2(x)\) with \(G_2(\alpha) \ne 0\), so \(v_{P_\alpha}(\Psi) \ge 2\). If \((\widetilde C_1(\alpha), \widetilde C_2(\alpha)) \ne (0, 0)\) (say \(\widetilde C_1(\alpha) \ne 0\)), then \(\eta_1, \eta_2\) cannot both vanish at \(P_\alpha\) (as \(h\) is étale), so \(\eta_1(P_\alpha) \ne 0\) and
\[
\frac{\eta_2}{\eta_1} = \frac{\widetilde C_2(x)}{\widetilde C_1(x)} - \frac{\Psi}{\widetilde C_1(x)\eta_1} = \frac{\widetilde C_2(\alpha)}{\widetilde C_1(\alpha)} + O(t^2).
\]
Differentiating with respect to \(t\) shows \(W(\eta_1, \eta_2)(P_\alpha) = 0\), so \(h(P_\alpha)\) is a Weierstrass point of \(B\) and \([\widetilde C_1(\alpha) : \widetilde C_2(\alpha)] = [\eta_1(P_\alpha) : \eta_2(P_\alpha)] \in \mathbf P^1(\mathbf F_5)\).

## 2. Frobenius-composition root bound over \(\mathbf F_{125}\)

Let \(P(x) = b(x^5) + x a(x^5) \in k[x]\) be primitive (\(a \ne 0\), \(\gcd(a, b) = 1\), \(M = \max(\deg a, \deg b) \ge 1\)), and let \(G_1 \mid \gcd(P, x^{125} - x)\) satisfy \(\deg G_1 > \deg a + \deg b\). For every root \(\alpha \in \mathbf F_{125}\) of \(G_1\), we have \(\alpha^{125} = \alpha\), so \(P^{(125)}(\alpha) = P(\alpha)^{125} = 0\). Eliminating \(x\) between \(P(\alpha) = 0\) and \(P^{(125)}(\alpha) = 0\) shows that \(R(t) := b(t) a^{(125)}(t) - b^{(125)}(t) a(t) \in k[t]\) vanishes at all \(\deg G_1\) distinct values \(t = \alpha^5\) (Frobenius is bijective on \(\mathbf F_{125}\)). Since \(\deg R \le \deg a + \deg b < \deg G_1\), we must have \(R \equiv 0\). As \(\gcd(a, b) = 1\), \(a^{(125)} = \lambda a\) and \(b^{(125)} = \lambda b\) for some \(\lambda \in k^\times\); scaling \(P\) by \(\mu \in k^\times\) with \(\mu^{124} = \lambda^{-1}\) places \(P \in \mathbf F_{125}[x]\).

Now set \(p(t) := -b(t), q(t) := a(t) \in \mathbf F_{125}[t]\), so \(f(t) := p(t)/q(t) \in \mathbf F_{125}(t)\) has exact degree \(M = \max(\deg p, \deg q) \ge 1\). For every root \(\alpha \in Z(G_1) \subset \mathbf F_{125}\), we have \(q(\alpha^5) \ne 0\) (since \(\gcd(p, q) = 1\)), hence \(\alpha = f(\alpha^5)\), and applying \(\mathrm{Frob}_5\) gives
\[
\alpha^{25} = f^{(25)}(\alpha^{125}) = f^{(25)}(\alpha), \qquad \alpha^5 = f^{(5)}(\alpha^{25}) = f^{(5)}\bigl(f^{(25)}(\alpha)\bigr),
\]
with all denominators \(q^{(25)}(\alpha) = q(\alpha^5)^{25}\) and \(q^{(5)}(\alpha^{25}) = q(\alpha^5)^5\) nonzero. Writing the homogenized composition \(f^{(5)}(f^{(25)}(x)) = N(x)/D(x)\) via
\[
N(x) = \sum_{j=0}^{\deg p} p_j^5 (p^{(25)})^j (q^{(25)})^{M - j}, \qquad D(x) = \sum_{j=0}^{\deg q} q_j^5 (p^{(25)})^j (q^{(25)})^{M - j},
\]
every root \(\alpha \in Z(G_1)\) is a root of \(H(x) := x^5 D(x) - N(x)\). Since \(\deg(f^{(5)} \circ f^{(25)}) = \deg(f^{(5)})\deg(f^{(25)}) = M^2 \ne 5\) (as \(5\) is not a square), \(f^{(5)} \circ f^{(25)} \ne x^5\), so \(H(x) \not\equiv 0\). Because \(\max(\deg N, \deg D) \le M^2\), we always have \(\deg H \le M^2 + 5\), giving \(\deg G_1 \le M^2 + 5\). When \(d_b := \deg p > \deg q =: d_a\) (so \(M = d_b\) and \(\deg P = 5M\)), the unique top terms yield \(\deg N = M^2\) and \(\deg D = M^2 - (M - d_a)^2 \le M^2 - 1\), whence \(\deg G_1 \le \deg H \le \max(M^2, M^2 + 5 - (M - d_a)^2) \le M^2 + 4\).

## 3. Elimination of \(\operatorname{rk}(M_{34}) \le 2\) for \(g = 7, 8, 9\)

Let \(S \subset \mathbf P^1(\mathbf F_{125})\) have size \(|S| = 2g + 2 \le 20\) (\(1 \le g \le 9\)). By [universal trace rank two](../../../Theorems/quotient_geometry/tame_covers/universal_trace_rank_two_and_cubic_descent_through_twenty_point_roquette_splits.md) and [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), trace rank \(2\) and \(k(x^5)\)-independence hold unconditionally for all \(1 \le g \le 9\), and \(\operatorname{rk}(M_{34}) = 3\) is already proved for \(1 \le g \le 6\). Suppose \(\operatorname{rk}(M_{34}) \le 2\) for \(g \in \{7, 8, 9\}\). Recall from [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md) that \(g_2 \le \lfloor(g - 2)/3\rfloor\), \(\deg G_1 = 2g + 1 - g_2\), \(\deg P \le \lfloor(10g + 1 - 5 d_0)/4\rfloor\) (with \(d_0 \ge g_2\)), \(G_2^3 Q_2^2 \mid r_1, r_2\) (so \(3 g_2 + 2\deg Q_2 \le g - 2\)), and \(\deg P \equiv 0, 1 \pmod 5\).

- **Case \(g = 7\) (\(\deg G = 15\)).** Here \(g_2 \in \{0, 1\}\), \(\deg G_1 = 15 - g_2 \ge 14\), and \(\deg P \le 17\), so \(\deg P \in \{15, 16\}\) (\(M = 3\), \(\deg a + \deg b \le 6 < 14\)):
  - If \(g_2 = 0\), then \(\deg G_1 = 15\), contradicting Part 2 (\(\deg G_1 \le 3^2 + 5 = 14\)).
  - If \(g_2 = 1\), then \(3 + 2\deg Q_2 \le 5 \implies \deg Q_2 \le 1\), forcing \(\deg P = 15\) (\(M = 3, \deg b > \deg a\)), contradicting Part 2 (\(\deg G_1 = 14 \le 3^2 + 4 = 13\)).

- **Case \(g = 8\) (\(\deg G = 17\)).** Here \(g_2 \in \{0, 1, 2\}\), \(\deg G_1 = 17 - g_2 \ge 15\), and \(\deg P \le \lfloor(81 - 5 g_2)/4\rfloor\):
  - If \(g_2 = 1\), then \(\deg G_1 = 16\) and \(\deg P \le 19\), forcing \(\deg P = 16\) (\(M = 3\)), contradicting Part 2 (\(16 \le 14\)).
  - If \(g_2 = 2\), then \(\deg G_1 = 15\) and \(\deg P \le 17\), forcing \(\deg P \in \{15, 16\}\) (\(M = 3\)), contradicting Part 2 (\(15 \le 14\)).
  - If \(g_2 = 0\), then \(\deg G_1 = 17\) and \(\deg P \le 20\), forcing \(\deg P = 20\). By Part 1, \(\deg \widetilde C_b \le 41 - 40 = 1\), so \(\widetilde C_2 / \widetilde C_1\) is a Möbius transformation (degree \(1\)) mapping all \(17\) roots of \(G_1\) into the \(6\)-element set \(\mathbf P^1(\mathbf F_5)\), contradicting \(17 > 6\).

- **Case \(g = 9\) (\(\deg G = 19\)).** Here \(g_2 \in \{0, 1, 2\}\), \(\deg G_1 = 19 - g_2 \ge 17\), and \(\deg P \le \lfloor(91 - 5 g_2)/4\rfloor\):
  - If \(g_2 = 2\), then \(6 + 2\deg Q_2 \le 7 \implies \deg Q_2 = 0\), forcing \(\deg P = \deg G_1 = 17 \not\equiv 0, 1 \pmod 5\), impossible.
  - If \(g_2 = 1\), then \(\deg G_1 = 18\) and \(3 + 2\deg Q_2 \le 7 \implies \deg P \le 20\), forcing \(\deg P = 20\). By Part 1, \(\deg \widetilde C_b \le 46 - 40 - 5 = 1\), giving \(18 \le 6\), contradiction.
  - If \(g_2 = 0\) and \(\deg P = 21\), then Part 1 gives \(\deg \widetilde C_b \le 46 - 42 = 4\); since \(\deg \widetilde C_b \equiv 0, 1 \pmod 5\), \(\deg \widetilde C_b \le 1\), giving \(19 \le 6\), contradiction.
  - The sole remaining configuration is \(g_2 = 0, \deg P = 20\) (\(M = 4, d_b = 4, d_a \le 3\)). By Part 2, \(\deg G_1 = 19 > 7 \ge d_a + d_b\), so \(P \in \mathbf F_{125}[x]\). If \(d_a \le 2\), Part 2 gives \(19 \le \max(16, 16 + 5 - 4) = 17\), contradiction. Thus \(d_a = 3\), \(P = G Q_2\) with \(Q_2 = P/G \in \mathbf F_{125}[x]\) linear; since \(P\) is automatically squarefree, its \(20\)th root (the root of \(Q_2\)) is distinct from \(Z(G)\) and lies in \(\mathbf F_{125}\). Hence \(P\) divides both \(x^{125} - x\) and \(H_{20}(x) = x^5 D(x) - N(x)\) (of degree \(20\) with leading term \(q_3^{30} x^{20}\)), forcing the exact identity
    \[
    H_{20}(x) = -q_3^{30} P(x)
    \]
    for monic \(p(t) = t^4 + p_3 t^3 + p_2 t^2 + p_1 t + p_0\) and \(q(t) = q_3 t^3 + q_2 t^2 + q_1 t + q_0 \in \mathbf F_{125}[t]\).

    Applying \(\mathrm{AGL}_1(125)\) (which preserves the form \(x q(x^5) - p(x^5)\), primitivity, splitting in \(\mathbf F_{125}\), and the \(\mathbf P^3\)-configuration \(\{[1 : \alpha : \alpha^5 : \alpha^6] : P(\alpha) = 0\}\) up to \(\mathrm{PGL}_4(\mathbf F_{125})\)), translate \(x \mapsto x + d\) to set \(p_3 = 0\) and scale \(x \mapsto \lambda x\) to put \(q_3\) in the four \(4\)-th power coset representatives \(\{1, w, w^2, w^3\}\) (where \(w\) generates \(\mathbf F_{125}^\times\) modulo \(W^3 + 3W + 3\)). The coefficient of \(x^{19}\) in \(H_{20}\) is \(q_3^5 q_2^{25} + q_3^{50} q_2^5 = 0\), which reduces by \(\mathrm{Frob}_5^{-1}\) to \(q_2 q_3 (q_2^4 + q_3^9) = 0\):
    - **Case 1 (\(q_2 = 0\)):** For each \(q_3 \in \{1, w, w^2, w^3\}\), the equations \(H_{20}[18] = H_{20}[17] = 0\) and \(H_{20}[16] = -q_3^{31}\) solve uniquely and linearly for \((p_2, p_1, p_0)\) in terms of \((q_1, q_0)\), while \(H_{20}[15] = 0\) depends solely on \((q_1, q_0)\). Exhausting all \(4 \times 125^2 = 62{,}500\) pairs (`/tmp/litt3_exp/exp194c_g9_case1_fix.sage`) yields exactly \(2\) primitive split polynomials (one \(\mathrm{AGL}_1(125)\)-orbit at \(q_3 = w^2\)).
    - **Case 2 (\(q_2 \ne 0\)):** Since \(-1\) is not a \(4\)-th power in \(\mathbf F_{125}^\times\) (\((-1)^{31} = -1\)), \(q_2^4 = -q_3^9\) has solutions solely for \(q_3 = w^2\) (\(4\) roots \(q_2\), one \(\mathbf F_5^\times\)-scaling orbit). Here \(H_{20}[18] = H_{20}[17] = H_{20}[15] = 0\) solve uniquely and linearly for \((p_2, p_1, p_0)\) in terms of \((q_1, q_0)\), while \(H_{20}[16] = -q_3^{31}\) depends solely on \((q_1, q_0)\). Exhausting all \(4 \times 125^2 = 62{,}500\) pairs (`/tmp/litt3_exp/exp194b_g9_exhaust.sage`) yields exactly \(8\) primitive split polynomials (\(2\) \(\mathrm{AGL}_1(125)\)-orbits).

    On all \(3\) \(\mathrm{AGL}_1(125)\)-orbits (verified to satisfy \(H_{20} = -q_3^{30} P\) and \(P \mid (x^{125} - x)\)), checking all \(\binom{20}{3} = 1{,}140\) triples of the \(20\) points \(\{[1 : \alpha : \alpha^5 : \alpha^6] : P(\alpha) = 0\} \subset \mathbf P^3(\mathbf F_{125})\) (`/tmp/litt3_exp/exp195_g9_kill.sage`) proves that no \(3\) points are collinear and no \(4\) points are coplanar over \(\mathbf F_{125}\) — and hence over all of \(\overline{\mathbf F}_5\) (since any hyperplane containing \(\ge 4\) points is uniquely spanned by \(3\) of them and thus defined over \(\mathbf F_{125}\)). By Part 1, \(\widetilde C_1, \widetilde C_2 \in \operatorname{span}_k(1, x, x^5, x^6)\) must satisfy \([\widetilde C_1(\alpha) : \widetilde C_2(\alpha)] \in \mathbf P^1(\mathbf F_5)\) for all \(19\) roots \(\alpha \in Z(G)\); each of the six Weierstrass hyperplanes \(\{u \widetilde C_1 - \widetilde C_2 = 0\} \subset \mathbf P^3(\overline{\mathbf F}_5)\) (\(u \in \mathbf P^1(\mathbf F_5)\)) contains at most \(3\) points of \(Z(P)\), so their union covers at most \(6 \times 3 = 18 < 19 = \deg G\) roots, contradiction!

Thus \(\operatorname{rk}(M_{34}) = 3\) holds unconditionally for all \(4 \le |S| \le 20\) (\(1 \le g \le 9\)). By [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), this forces a separating morphism \(f_Y : Y \to B\), descending to \(\phi : \mathbf P^1 \to \mathbf P^1\) of degree \(d = \deg(f_Y)\) satisfying \(2g - 2 \ge 2d\) (so \(d \le g - 1\)) and \(6d \ge 2g + 2\) (so \(d \ge \lceil (g + 1)/3 \rceil\)), together with the mod-\(H\) Wronskian congruence. Finally, since \(2d \le 2g - 2 < 2g + 2 = |S|\) and \(\mathrm{Frob}_{125}(\phi)\) agrees with \(\phi\) at all \(|S|\) points of \(S \subset \mathbf P^1(\mathbf F_{125})\), \(\phi \in \mathbf F_{125}(x)\) automatically. \(\square\)
