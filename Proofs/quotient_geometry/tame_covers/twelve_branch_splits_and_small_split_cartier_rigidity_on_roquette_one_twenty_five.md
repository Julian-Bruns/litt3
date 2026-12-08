# Proof of the twelve-point branch-split exclusion and small-split Cartier rigidity on \(R_{125}\)

Let \(S \subset \mathbf P^1(\mathbf F_{125})\) have size \(|S| = 2g + 2\) (\(g \ge 1\)). Moving one point of \(S\) to \(\infty\) by \(\mathrm{PGL}_2(\mathbf F_{125})\), write \(Y : v^2 = G(x)\) with monic squarefree \(G \mid F(x) := x^{125} - x\) of degree \(2g + 1\), \(Y' : z^2 = H(x) := F(x)/G(x)\) of genus \(g(Y') = 61 - g\), and \(V = R_{125} \times_{\mathbf P^1} Y\) with deck involution \(\sigma_Y : (x, v, y, z) \mapsto (x, v, -y, -z)\).

## 1. Exact Cartier kernel of \(Y'\) for all \(1 \le g \le 12\)

Regular differentials on \(Y'\) have the form \(Q(x) \frac{dx}{z}\) with \(\deg Q \le g(Y') - 1 = 60 - g\), and lie in \(\ker(\mathcal C_5(Y'))\) precisely when \(\mathcal C_5(Q H^2 \, dx) = 0\). Using the polynomial identity
\[
Q(x) H(x)^2 = \frac{Q(x) G(x)^3 F(x)^2}{G(x)^5} = \frac{U(x) \bigl(x^{250} - 2 x^{126} + x^2\bigr)}{G(x)^5}, \qquad U(x) := Q(x) G(x)^3,
\]
and pulling the fifth power \(G(x)^5\) out of \(\mathcal C_5\), we see that \(\mathcal C_5(Q H^2 \, dx) = 0\) if and only if
\[
x^{50} \mathcal C_5(U \, dx) - 2 x^{25} \mathcal C_5(x U \, dx) + \mathcal C_5(x^2 U \, dx) = 0.
\]
Now \(\deg U = \deg Q + 3(2g + 1) \le (60 - g) + (6g + 3) = 63 + 5g\), so for \(k \in \{0, 1, 2\}\)
\[
\deg \mathcal C_5(x^k U \, dx) \le \left\lfloor \frac{k + 63 + 5g - 4}{5} \right\rfloor \le 12 + g.
\]
For every \(g \le 12\), we have \(12 + g \le 24 < 25\), so the three summands live in disjoint degree intervals \([50, \infty)\), \([25, 49]\), and \([0, 24]\). Hence all three vanish separately: \(\mathcal C_5(x^k U \, dx) = 0\) for \(k = 0, 1, 2\). Equivalently, \(U(x)\) has no terms of degree \(\equiv 2, 3, 4 \pmod 5\), so
\[
Q(x) G(x)^3 = A_0(x^5) + x A_1(x^5).
\]
Differentiating with respect to \(x\) gives \((Q' G + 3 Q G') G^2 = A_1(x^5)\), so \(G(x)^2 \mid A_1(x^5)\). Because \(G\) is squarefree and \(A_1(x^5)\) is a fifth power, \(G(x)^5 \mid A_1(x^5)\). Substituting back gives \(G(x)^3 \mid A_0(x^5)\) and hence \(G(x)^5 \mid A_0(x^5)\). Dividing by \(G(x)^3\) yields \(Q(x) = G(x)^2 (B_0(x^5) + x B_1(x^5))\) with \(5 \deg B_0 \le 58 - 5g\) and \(5 \deg B_1 + 1 \le 58 - 5g\), i.e. \(Q(x) \frac{dx}{z} = v^5 (B_0(x^5) + x B_1(x^5)) \frac{dx}{y}\). Conversely, every such differential is exact on \(Y'\). Counting dimensions gives \(a(Y') = 2(12 - g) = 24 - 2g\) for \(1 \le g \le 11\), and \(a(Y') = 0\) for \(g = 12\) (since \(58 - 60 < 0\)), proving that every \(26\)-point complementary curve \(Y'\) is ordinary.

## 2. Collapse of both Cartier-pairing systems to \(M_{34}\) and the Hankel-apolarity rank-\(3\) theorem

Let \(P_Y = \langle \omega_1, \omega_2 \rangle \subset \ker(\mathcal C_5(Y))\) with \(\omega_b = r_b(x) \frac{dx}{v}\), \(\deg r_b \le g - 1\). For \(b \in \{1, 2\}\) and \(k \in \{1, 2, 3, 4\}\), define \(Q_{b,k}(x) := \mathcal C_5(x^k r_b G^2 \, dx)\). Since \(\deg(x^k r_b G^2) \le 5g + k + 1\), we have \(\deg Q_{b,k} \le g - 1\) for \(k = 1, 2\) and \(\deg Q_{b,k} \le g\) for \(k = 3, 4\). Using the primitives \(U_0 = 3y\) and \(U_1 = y(2F + 3x)\) on \(R_{125}\) as in the [ten-point exclusion](../../../Theorems/quotient_geometry/tame_covers/ten_branch_splits_on_roquette_one_twenty_five.md), and expanding \(3 F^3 \equiv x^{251} - x^{127} + 2 x^3\) and \((2F + 3x) F^3 \equiv 3 x^{252} + x^{128} - x^4\) modulo fifth powers (which are annihilated by \(\mathcal C_5(\,\cdot\, r_b G^2 \, dx)\)), the Cartier-pairing polynomials \(P_{a,b} = G^{-1} \mathcal C_5(U_a r_b G^2 F^3 \, dx)\) satisfy
\[
G P_{0,b} = x^{50} Q_{b,1} - x^{25} Q_{b,2} + 2 Q_{b,3}, \qquad G P_{1,b} = 3 x^{50} Q_{b,2} + x^{25} Q_{b,3} - Q_{b,4}.
\]
By Section 1, for every \(g \le 12\), both the \(\chi_{Y'}\)-system \(\langle \xi_1, \omega_2 \rangle - \langle \xi_2, \omega_1 \rangle = 0\) on \(\ker(\mathcal C_5(R_{125}))^{\oplus 2}\) (\(\deg B_{ia} \le 12\)) and the \(\chi_R\)-system \(\langle \zeta_1, \omega_2 \rangle - \langle \zeta_2, \omega_1 \rangle = 0\) on \(\ker(\mathcal C_5(Y'))^{\oplus 2}\) (\(\deg B_{ia} \le 11 - g\)) reduce to
\[
B_{10} (G P_{0,2}) + B_{11} (G P_{1,2}) - B_{20} (G P_{0,1}) - B_{21} (G P_{1,1}) = 0.
\]
For every \(g \le 12\), each of the three blocks multiplying \(x^{50}, x^{25}, 1\) has degree at most \(12 + g \le 24 < 25\), so they do not overlap and the equation is equivalent to \(M_{34} (B_{10}, B_{11}, B_{20}, B_{21})^T = 0\), where
\[
M_{34} := \begin{pmatrix} Q_{2,1} & 3 Q_{2,2} & -Q_{1,1} & -3 Q_{1,2} \\ -Q_{2,2} & Q_{2,3} & Q_{1,2} & -Q_{1,3} \\ 2 Q_{2,3} & -Q_{2,4} & -2 Q_{1,3} & Q_{1,4} \end{pmatrix}.
\]
Because \((x^{50}, x^{25}, 1) M_{34} = G \cdot (P_{0,2}, P_{1,2}, -P_{0,1}, -P_{1,1}) \equiv 0 \pmod{G(x)}\) and \(G\) is squarefree, the three rows of \(M_{34}\) are linearly dependent modulo every linear factor of \(G\), so \(G(x)\) divides all four \(3\times 3\) minors of \(M_{34}\). Each \(3\times 3\) minor has degree at most \((g - 1) + g + g = 3g - 1\); hence when \(\operatorname{rk}(M_{34}) = 3\), dividing the four signed minors by their greatest common divisor (a multiple of \(G\)) produces a primitive generator \((S_{10}, S_{11}, S_{20}, S_{21}) \in k[x]^4\) of \(\ker_{k[x]}(M_{34})\) of degree
\[
d_S \le (3g - 1) - (2g + 1) = g - 2.
\]

**Proof of the Hankel-apolarity rank-\(3\) theorem.** Write \(C_b(x) := r_b(x) G(x)^2 = f_{b,0}(x^5) + x f_{b,1}(x^5) + x^2 f_{b,2}(x^5) + x^3 f_{b,3}(x^5)\) (the \(x^4\)-residue vanishes since \(r_b \in \ker \mathcal C_5(Y)\)). Then \(Q_{b,k}^{(5)}(x^5) = f_{b, 4-k}(x^5)\) for \(1 \le k \le 4\). Setting \(u_{b,3} = f_{b,3}\), \(u_{b,2} = 3 f_{b,2}\), \(u_{b,1} = 2 f_{b,1}\), \(u_{b,0} = -f_{b,0}\), multiplying the second row of \(M_{34}^{(5)}\) by \(2\) and negating the last two columns transforms \(M_{34}^{(5)}\) into the double Hankel matrix
\[
\widetilde M_{34} = \begin{pmatrix} u_{2,3} & u_{2,2} & u_{1,3} & u_{1,2} \\ u_{2,2} & u_{2,1} & u_{1,2} & u_{1,1} \\ u_{2,1} & u_{2,0} & u_{1,1} & u_{1,0} \end{pmatrix}.
\]
Suppose \(\operatorname{rk}(M_{34}) \le 2\) and \(r_1, r_2\) are linearly independent over \(K_5 := k(x^5)\) (automatic when \(g \le 5\) since \(\deg r_b \le 4\)). Choose a nonzero primitive triple \((c_0, c_1, c_2) \in k[x^5]^3\) (\(\gcd(c_0, c_1, c_2) = 1\)) in the left kernel of \(\widetilde M_{34}\), and form \(Q(x) := c_2(x^5) x^2 + c_1(x^5) x + c_0(x^5) \in k[x]\). Direct algebraic expansion modulo \(5\) yields
\[
Q C_b'' - 2 Q' C_b' + 3 Q'' C_b = (c_0 u_{b,3} + c_1 u_{b,2} + c_2 u_{b,1}) x - (c_0 u_{b,2} + c_1 u_{b,1} + c_2 u_{b,0}) = 0 \qquad (b = 1, 2).
\]
Since \(C_1, C_2\) are \(K_5\)-linearly independent, their Wronskian \(W(C_1, C_2) = G^4 W_Y\) (\(W_Y := r_1 r_2' - r_2 r_1' \ne 0\), \(\deg W_Y \le 2g - 3\)) satisfies Abel's identity \(Q W(C_1, C_2)' = 2 Q' W(C_1, C_2)\), whence \((G^4 W_Y / Q^2)' = 0\) and
\[
D(x^5) G(x)^4 W_Y(x) = N(x^5) Q(x)^2
\]
for coprime \(D, N \in k[x^5]\). Any irreducible factor \(p_0(x) \in k[x]\) of \(D^{(1/5)}(x)\) satisfies \(p_0^5 \mid Q^2 \implies p_0^3 \mid Q\), so \(p_0 \mid Q'' = 2 c_2(x^5) \implies p_0^5 \mid c_2(x^5)\), then \(p_0 \mid Q' = 2 c_2 x + c_1 \implies p_0^5 \mid c_1(x^5)\), then \(p_0^5 \mid c_0(x^5)\), contradicting \(\gcd(c_0, c_1, c_2) = 1\). Thus \(D = 1\) and \(G^4 W_Y = N(x^5) Q^2\).

Factor \(G = G_{\mathrm{com}} G_{\mathrm{free}}\) with \(G_{\mathrm{com}} = \gcd(G, r_1, r_2)\) of degree \(d_0\). At every root \(z_0\) of \(G_{\mathrm{com}}\), \(v_{z_0}(W_Y) \ge 2\), so \(v_{z_0}(G^4 W_Y) \ge 6\); since \(v_{z_0}(Q) \le 2\) (by the same primitivity argument), \(v_{z_0}(N(x^5)) \ge 2\) and thus \(v_{z_0}(N(x^5)) \ge 5\), giving \(G_{\mathrm{com}}^5 \mid N(x^5)\). At every root \(z_0\) of \(G_{\mathrm{free}}\), some \(C_b\) has \(v_{z_0}(C_b) = 2\); expanding the ODE to order \(1\) at \(z_0\) gives \(2 \alpha_2 Q(z_0) = 0\) and \(-2 \alpha_2 Q'(z_0) = 0\) (\(\alpha_2 \ne 0\)), so \((x - z_0)^2 \mid Q(x)\) and \(\Delta_q(z_0^5) = (Q'(z_0))^2 - 4 c_2(z_0^5) Q(z_0) = 0\), where \(\Delta_q(x^5) := c_1(x^5)^2 - 4 c_2(x^5) c_0(x^5)\). Since \(\Delta_q(x^5)\) is a fifth power, \(G_{\mathrm{free}}(x)^5 \mid \Delta_q(x^5)\).

Now \(2 \deg Q = \deg(G^4 W_Y) - \deg N(x^5) \le (8g + 4) + (2g - 3) - 5 d_0 = 10g + 1 - 5 d_0\). Because the three terms of \(Q(x) = c_2(x^5) x^2 + c_1(x^5) x + c_0(x^5)\) lie in distinct residue classes modulo \(5\), \(\deg(c_2 x^2), \deg(c_1 x), \deg(c_0) \le \deg Q\), whence
\[
\deg \Delta_q(x^5) \le 2 \deg Q - 2 \le 10g - 1 - 5 d_0 < 10g + 5 - 5 d_0 = \deg\bigl(G_{\mathrm{free}}^5\bigr).
\]
Therefore \(\Delta_q \equiv 0\). Since \(c_2 = 0\) would make \(Q'(z_0) = Q(z_0) = 0\) impossible and force \(G_{\mathrm{free}} = 1\) (impossible as \(\deg G > \deg r_1\)), we obtain \(Q(x) = \gamma P(x)^2\) for a primitive \(P(x) = a(x^5) x + b(x^5)\) with \(a \ne 0\) and \(4 \deg P = 2 \deg Q \le 10g + 1 - 5 d_0\). Substituting \(Q = \gamma P^2\) into the ODE reduces it to \(P^2 C'' + P P' C' + (P')^2 C = 0\), whose solution space in \(K_5[x]\) is \(\operatorname{span}_{K_5}(P^2, P^3)\). By Gauss's lemma, \(P^2 \mid r_b G^2\) in \(k[x]\) with quotient \(L_b(x) = \alpha_b(x^5) x + \beta_b(x^5)\). Writing \(G = G_1 G_2\) with \(G_1 = \gcd(G, P)\), we get \(G_2^2 \mid L_b\), so \(G_2 \mid L_b' = \alpha_b(x^5) \implies G_2^5 \mid \alpha_b(x^5) \implies G_2^5 \mid L_b \implies G_2^3 \mid r_1, r_2\). Since \(r_1, r_2\) are independent of degree \(\le g - 1\), \(3 \deg G_2 \le g - 2\), i.e. \(\deg G_2 \le \lfloor (g - 2)/3 \rfloor\).

**Corollary for \(g \in \{3, 4, 5\}\) on \(R_{125}\).** If \(G \mid (x^{125} - x)\):
- \(g = 3\): \(\deg P \le \lfloor 31/4 \rfloor = 7 \implies \deg P \le 6\) (residues \(0, 1 \bmod 5\)), while \(\deg G_2 = 0 \implies \deg G_1 = 7 > 6\), impossible.
- \(g = 4\): \(\deg P \le 10\), \(\deg G_2 = 0 \implies \deg G_1 = 9\). Since \(9 \not\equiv 0, 1 \bmod 5\), \(\deg P = 10\), so \(\psi := -b^{(1/5)}/a^{(1/5)}\) has degree \(2\) and fixes \(\infty\); its \(3\)-fold Frobenius-twisted iterate \(\psi^{(25^2)} \circ \psi^{(25)} \circ \psi\) has degree \(8\), fixes \(\infty\), and hence has at most \(8\) finite fixed points in \(\mathbf F_{125}\), contradicting \(9\) roots of \(G\).
- \(g = 5\): \(\deg P \le \lfloor 51/4 \rfloor = 12 \implies \deg P \le 11\), and \(\deg G_2 \le 1 \implies \deg G_1 \ge 10\). Thus \(\psi = -b^{(1/5)}/a^{(1/5)}\) has degree \(\le 2\); if \(\deg \psi \le 1\) then \(\deg P \le 6 < 10\), while if \(\deg \psi = 2\) its \(3\)-fold Frobenius-twisted iterate has degree \(8\) and at most \(9\) fixed points in \(\mathbf F_{125}\), contradicting \(\deg G_1 \ge 10\).

Hence \(\operatorname{rk}(M_{34}) = 3\) holds unconditionally for all \(g \in \{3, 4, 5\}\) on \(R_{125}\).

## 3. Cubic descent for \(g \le 9\), the mod-\(H\) Wronskian congruence, and complete \(12\)-point exclusion

Suppose \(g \le 9\) (\(|S| \le 20\)) and \(\operatorname{rk}(M_{34}) = 3\). Then \(d_S \le g - 2\), so every exact pair \((\eta_1, \eta_2)\) on \(V\) with \(Y\)-projection \((\omega_1, \omega_2)\) and \(\langle \eta_1, \eta_2 \rangle_V = 0\) has the form \(\eta_i = \omega_i + \Lambda^5 \Sigma_i\) with \(\Lambda = A(x) + v B(x)\), \(\deg A \le 12 - d_S\), \(\deg B \le 11 - g - d_S\), where \(\Sigma_i = \mathrm{Sig}_i(x) \frac{dx}{y}\) comes from the primitive syzygy. Since \(10(12 - d_S) \ge 10(14 - g) > 5(g - 1)\) for every \(g \le 9\), the involution-even cubic descent lemma from the [ten-point exclusion](../../../Theorems/quotient_geometry/tame_covers/ten_branch_splits_on_roquette_one_twenty_five.md) forces \(E_{i,2} \equiv 0\) and hence \(T(\omega_1, \omega_2; \omega_i) \in \operatorname{span}_{\overline{\mathbf F}_5}(\omega_1^5, \omega_2^5)\), producing a separating morphism \(f_Y : Y \to B\) with \(f_Y^* H^0(B, \Omega^1_B) = P_Y\).

Normalize \((\omega_1, \omega_2)\) so that \(W(\omega_1, \omega_2)^2 = \omega_1 \omega_2^5 - \omega_1^5 \omega_2\); by [Wronskian automorphism rigidity](../../../Theorems/cartier_and_spin/wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md) (comparing the \(\sigma_Y\)-even constant terms), the Bolza Wronskian equation on \(V\) holds in this exact basis: \(W(\eta_1, \eta_2)^2 = \eta_1 \eta_2^5 - \eta_1^5 \eta_2\). Because \(\pi : V \to Y\) is branched at all roots of \(H\), any finite étale \(h : V \to B\) cannot factor through \(Y\), so \(\Lambda \ne 0\). Expanding \(W(\eta_1, \eta_2) = w_0 + \Lambda^5 w_1 + \Lambda^{10} w_2\) and taking the highest-order poles at roots of \(H = F/G\) (where \(W_{\mathrm{cross}} \equiv -2 G (r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1) \pmod F\)):
- Pole order \(5/2\) in the \(\sigma_Y\)-odd part gives \(\Lambda^{10}(r_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 r_2) \equiv (r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1) W_R \pmod H\).
- Pole order \(3\) in the \(\sigma_Y\)-even part gives \(\Lambda^{20} G (\mathrm{Sig}_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 \mathrm{Sig}_2) \equiv 4 (r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1)^2 \pmod H\).

Eliminating \(\Lambda^{10}\) yields the parameter-free necessary congruence
\[
(r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1)^2 \cdot \Bigl[ G (\mathrm{Sig}_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 \mathrm{Sig}_2) W_R^2 - 4 (r_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 r_2)^2 \Bigr] \equiv 0 \pmod{H(x)}.
\]

**Complete elimination at \(g = 5\) (\(|S| = 12\)).** Let \(|S| = 12\) and suppose \(h : V \to B\) is finite étale. By the [Newton filter](../../../Theorems/quotient_geometry/tame_covers/newton_filter_for_small_roquette_branch_splits.md), \(\dim P_Y = 2\). By Sections 1–3, \(\operatorname{rk}(M_{34}) = 3\), so \(Y\) admits a separating morphism \(f_Y : Y \to B\). By Riemann–Hurwitz, \(8 = 2 \deg(f_Y) + \deg(R_{f_Y})\), so \(d := \deg(f_Y) \in \{2, 3, 4\}\). Since \(Y\) is hyperelliptic, \(\iota_Y^*\) acts as \(-1\) on all of \(H^0(Y, \Omega^1_Y)\), so \(x_B \circ f_Y = f_Y^*(x\,dx/y)/f_Y^*(dx/y)\) is \(\iota_Y\)-invariant and descends \(f_Y\) to a separable rational map \(\phi : \mathbf P^1 \to \mathbf P^1\) of degree \(d \in \{2, 3, 4\}\) whose odd-ramification locus over \(B_6 := \mathbf P^1(\mathbf F_5)\) is precisely \(S \subset \mathbf P^1(\mathbf F_{125})\). Because \(2d \le 8 < 12 = |S|\), \(\mathrm{Frob}_{125}(\phi)\) agrees with \(\phi\) at all \(12\) points of \(S\), forcing \(\phi \in \mathbf F_{125}(x)\).

We exhaust all possible ramification profiles of \(\phi\) over \(B_6\) producing \(12\) odd-ramification points:

- **Degree \(d = 2\).** Every point of \(B_6\) splits unramified into \(2\) points of \(S \subset \mathbf P^1(\mathbf F_{125})\). Moving \(\phi^{-1}(\infty)\) to \(\{0, \infty\}\) and scaling in \(\mathrm{PGL}_2(\mathbf F_{125})\) normalizes \(\phi(x) = x + b + d/x\) (\(d \in \mathbf F_{125}^\times\)), and shifting \(u \mapsto u + k\) (\(k \in \mathbf F_5\)) on \(B\) fixes \(b\) modulo \(\mathbf F_5\). Splitting over \(B_6\) holds iff \((b - t)^2 - 4d\) is a nonzero square in \(\mathbf F_{125}\) for all \(t \in \mathbf F_5\), yielding exactly \(84\) pairs \((b, d)\). Exact evaluation on all \(84\) pairs certifies that **zero** satisfy the mod-\(H\) Wronskian congruence.
- **Degree \(d = 3\).** Total ramification is \(4\) and \(N_{\mathrm{odd}}\) must drop from \(18\) to \(12\), forcing exactly three ramified fibres over \(B_6\), moved to \(\{0, 1, \infty\}\) by \(\mathrm{PGL}_2(\mathbf F_5)\):
  - *Profile 3A (\((3), (2,1), (2,1)\)):* Unique map \(\phi(x) = 3x^3 + 3x^2\). Its degree-\(11\) odd-ramification polynomial has the irreducible quadratic factor \(x^2 + 4x + 2\) alongside \(\mathbf F_5\)-rational roots, so its cross-ratios lie in \(\mathbf F_{25} \setminus \mathbf F_5 \not\subset \mathbf F_{125}\).
  - *Profile 3B (\((2,1)^3\) over \(B_6\) plus one \((2,1)\) outside):* Since \(\phi \in \mathbf F_{125}(x)\), the unique double pole, simple pole, and double root over \(0\) lie in \(\mathbf P^1(\mathbf F_{125})\), normalizing \(\phi(x) = c(x-1)^2(x-r)/x\) with double root \(s \in \mathbf F_{125} \setminus \{0, 1, 4\}\) over \(1\), \(r = 2s^2/(s+1)\), and \(c = s/((s-1)^2(s-r))\). Exhausting all \(122\) values of \(s\) yields **zero** \(\mathbf F_{125}\)-split degree-\(12\) odd-ramification loci.
- **Degree \(d = 4\).** Total ramification is \(6\) and dropping \(N_{\mathrm{odd}}\) from \(24\) to \(12\) forces all ramification to lie over \(B_6\) with every ramification index equal to \(2\), giving four rigid Hurwitz profiles:
  - *Profile 4(a) (\((2,2)^3\), \(V_4\)):* Unique up to \(\mathrm{PGL}_2(\mathbf F_5)\), \(\phi(t) = (t^2 + 1)^2/(4 t^2)\); the \(12\) odd-ramification points over \(\{2, 3, 4\}\) have cross-ratios of degree \(2\) over \(\mathbf F_5\) (\(\notin \mathbf F_{125}\)).
  - *Profile 4(b) (\((2,2)^2, (2,1,1)^2\), \(D_4\)):* Factoring through \(s^2\) (branched at \(\{0, \infty\}\)) and branching the second quadratic at one root each of \(a, b \in \mathbf F_5^\times\) (up to scaling, \(\{1, 4\}\) or \(\{1, 2\}\) with two relative signs), all \(4\) cases have cross-ratios of degree \(4\) over \(\mathbf F_5\) (\(\notin \mathbf F_{125}\)).
  - *Profile 4(c) (\((2,2), (2,1,1)^4\), \(S_4\)):* Normalizing \((2,2)\) at \(\infty\), \((1,1,1,1)\) at \(0\), and the two double poles at \(0, \infty\) with equal leading/trailing coefficients over \(\overline{\mathbf F}_5\) gives \(\phi(x) = (a x^4 + b x^3 + c x^2 + d x + a)/x^2\) with \(\operatorname{Disc}_x(a x^4 + b x^3 + (c - u) x^2 + d x + a) = \lambda (u^4 - 1)\). Exact Gröbner basis computation over \(\mathbf F_5\) finds all \(96\) geometric solutions in \(12\) degree-\(8\) minimal primes: \(8\) primes have \(j(\phi^{-1}(0))\) of degree \(2\) over \(\mathbf F_5\), and the remaining \(4\) primes have all six pairwise \(\mathrm{PGL}_2\)-invariants \((2 A_1 C_2 + 2 A_2 C_1 - B_1 B_2)^2/(\operatorname{Disc}(Q_1)\operatorname{Disc}(Q_2))\) of the four simple quadratic factors \(Q_1, \dots, Q_4\) of degree \(4\) over \(\mathbf F_5\) — none in \(\mathbf F_{125}\).
  - *Profile 4(d) (\((2,1,1)^6\), \(S_4\)):* Since \(\phi \in \mathbf F_{125}(x)\), the unique double pole and two simple poles over \(\infty\) lie in \(\mathbf P^1(\mathbf F_{125})\) and move by \(\mathrm{PGL}_2(\mathbf F_{125})\) to \((\infty, 0, 1)\), giving \(\phi(x) = (a x^4 + b x^3 + c x^2 + d x + e)/(x(x-1))\) with \((a,b,c,d,e) \in \mathbf F_{125}^5\) and \(\operatorname{Disc}_x(a x^4 + b x^3 + (c-u)x^2 + (d+u)x + e) = \lambda (u^5 - u)\). Exact Gröbner basis computation over \(\mathbf F_5\) finds all \(240\) geometric solutions in \(60\) minimal primes of residue-field degrees \(\{2, 4, 6\}\) over \(\mathbf F_5\) — all even, hence zero over \(\mathbf F_{125}\).

Every case yields a contradiction, completing the exclusion of all twelve-point branch splits of \(R_{125}\).
