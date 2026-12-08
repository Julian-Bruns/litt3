# Unconditional cubic Bolza descent through twenty-point splits of \(R_{125}\) via \(\mathrm{GL}_2\)-equivariant Cartier kernels and the Frobenius-composition root bound

Let \(k = \overline{\mathbf F}_5\), \(R_{125} : y^2 = x^{125} - x\), and \(B : y^2 = x^5 - x\).

## Statement

1. **Universal \(\mathrm{GL}_2\)-equivariant kernel basis and \(P\)-divisibility when \(\operatorname{rk}(M_{34}) \le 2\).**
   Let \(Y : v^2 = G(x)\) be any smooth hyperelliptic curve of genus \(g \ge 2\) over \(k\), and let \(\omega_b = r_b(x)\frac{dx}{v} \in \ker(\mathcal C_5(Y))\) (\(b = 1, 2\)) be \(k(x^5)\)-linearly independent with \(\operatorname{rk}(M_{34}(G; r_1, r_2)) \le 2\). By [small-split Cartier rigidity](twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md), there is a primitive polynomial \(P(x) = b(x^5) + x a(x^5) \in k[x]\) (\(a \ne 0\), \(\gcd(a, b) = 1\), automatically squarefree since \(P'(x) = a(x^5)\)) with \(P^2 \mid r_b G^2\). Writing \(G_1 = \gcd(G, P)\), \(G_2 = G/G_1\) (\(g_2 = \deg G_2\)), and solving the Euler–Cauchy ODE \(P^2 u_b'' + P P' u_b' + P'^2 u_b = 0\) modulo \(5\) yields
   \[
   r_b(x) G(x)^2 = P(x)^2 C_b(x), \qquad C_b(x) = c_{b,0}(x^5) + x c_{b,1}(x^5) = G_2(x)^5 \widetilde C_b(x) \qquad (b = 1, 2),
   \]
   with \(\widetilde C_b(x) = \tilde c_{b,0}(x^5) + x \tilde c_{b,1}(x^5)\) of degree \(\le 5g + 1 - 2\deg P - 5 g_2 \le g - 1 - 3 g_2\) and \(\tilde c_{1,0} \tilde c_{2,1} - \tilde c_{1,1} \tilde c_{2,0} \ne 0\). Over \(k(x^5)\), \(\ker(M_{34})\) is spanned by the two explicit \(\mathrm{GL}_2\)-equivariant vectors
   \[
   w_1 = (a_0 c_{1,0}' + b_0 c_{1,1}', \, 2 a_0 c_{1,1}', \, a_0 c_{2,0}' + b_0 c_{2,1}', \, 2 a_0 c_{2,1}'), \qquad
   w_2 = (2 b_0 c_{1,0}', \, a_0 c_{1,0}' + b_0 c_{1,1}', \, 2 b_0 c_{2,0}', \, a_0 c_{2,0}' + b_0 c_{2,1}')
   \]
   (where \((\cdot)'\) denotes the \(5\)-th root in \(k[x]\)), whose polynomial lifts \(S_{i, w_1} = a C_i + P c_{i,1}\) and \(S_{i, w_2} = b C_i + P c_{i,0}\) satisfy
   \[
   \widetilde C_2(x)\,\Sigma_1(x) - \widetilde C_1(x)\,\Sigma_2(x) \equiv 0 \pmod{P(x)}
   \]
   in \(k[x]\) for **every** pair \((\Sigma_1, \Sigma_2)\) lifting a vector in \(\ker(M_{34})\). Consequently, if \(G \mid (x^{125} - x)\) with \(g \le 12\) and \(h : V \to B\) is a finite étale morphism from the étale double \(V \to R_{125}\) defined by \(S = Z(G) \cup \{\infty\}\) with \(Y\)-trace \(P_Y = \langle \omega_1, \omega_2 \rangle\), then \(\Psi := \widetilde C_2(x)\eta_1 - \widetilde C_1(x)\eta_2\) is divisible by \(P(x)\) in \(H^0(V, \Omega^1_V)\); at every root \(\alpha\) of \(G_1\) outside \(Z(\widetilde C_1, \widetilde C_2)\), \(W(\eta_1, \eta_2)\) vanishes at \(P_\alpha \in V\), forcing \([\widetilde C_1(\alpha) : \widetilde C_2(\alpha)] \in \mathbf P^1(\mathbf F_5)\) for every root \(\alpha\) of \(G_1\).

2. **Frobenius-composition root bound over \(\mathbf F_{125}\).**
   Let \(P(x) = b(x^5) + x a(x^5) \in k[x]\) be primitive (\(a \ne 0\), \(\gcd(a, b) = 1\), \(M = \max(\deg a, \deg b) \ge 1\)), and let \(G_1 \mid \gcd(P, x^{125} - x)\). If \(\deg G_1 > \deg a + \deg b\), then \(P\) descends up to a scalar to \(\mathbf F_{125}[x]\), every root \(\alpha \in Z(G_1)\) satisfies \(\alpha^5 = f^{(5)}(f^{(25)}(\alpha))\) for the degree-\(M\) rational function \(f = -b/a \in \mathbf F_{125}(t)\) (whose composition \(f^{(5)} \circ f^{(25)}\) has degree \(M^2 \ne 5\) and cannot equal \(x^5\)), and hence
   \[
   \deg G_1 \;\le\; \begin{cases}
   \max\bigl(M^2,\; M^2 + 5 - (\deg b - \deg a)^2\bigr) \le M^2 + 4 & \text{if } \deg b > \deg a \;(\deg P = 5M), \\[4pt]
   M^2 + 5 & \text{if } \deg a \ge \deg b \;(\deg P = 5M + 1).
   \end{cases}
   \]

3. **Unconditional elimination of \(\operatorname{rk}(M_{34}) \le 2\) and complete all-split cubic Bolza descent for all \(4 \le |S| \le 20\) (\(1 \le g \le 9\)).**
   For **every** branch subset \(S \subset \mathbf P^1(\mathbf F_{125})\) of size \(4 \le |S| \le 20\) (\(1 \le g \le 9\)) and **every** finite étale morphism \(h : V \to B\) from the corresponding étale double \(V \to R_{125}\) (of arbitrary degree and monodromy):
   - \(\operatorname{rk}(M_{34}(G; r_1, r_2)) = 3\) holds unconditionally (eliminating all remaining cases at \(g = 7, 8, 9\): \(g = 7\) purely by Part 2; \(g = 8\) by Parts 1–2; and at \(g = 9\), the sole residual configuration \(g_2 = 0, \deg P = 20, \deg b = 4, \deg a = 3\) forces \(P = G Q_2 \mid (x^{125} - x)\) and \(H_{20} = -q_3^{30} P\), which has exactly \(3\) \(\mathrm{AGL}_1(125)\)-orbits in \(\mathbf F_{125}[x]\), on each of which the \(20\) points \(\{[1 : \alpha : \alpha^5 : \alpha^6] : P(\alpha) = 0\} \subset \mathbf P^3(\mathbf F_{125})\) have at most \(3\) coplanar points over \(\overline{\mathbf F}_5\), so the six Weierstrass hyperplanes of Part 1 cover at most \(6 \times 3 = 18 < 19 = \deg G\) roots).
   - Consequently, \(h : V \to B\) unconditionally forces an actual separating morphism \(f_Y : Y \to B\) from the genus-\(g\) factor \(Y\), descending to an **\(\mathbf F_{125}\)-rational** separable map \(\phi : \mathbf P^1 \to \mathbf P^1\) of degree \(\lceil (g + 1)/3 \rceil \le d \le g - 1\) whose odd-ramification locus over \(B_6 = \mathbf P^1(\mathbf F_5)\) equals \(S\), together with the parameter-free mod-\(H\) Wronskian congruence of [small-split Cartier rigidity](twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md).

[Proof](../../../Proofs/quotient_geometry/tame_covers/unconditional_cubic_bolza_descent_through_twenty_point_roquette_splits.md)
