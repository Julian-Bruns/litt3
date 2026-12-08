# Proof of nonexistence of \(w^2 = P(z)^5 - z\) Bolza levels and unconditional elimination of prime-to-\(5\) Roquette ordinates

[Statement](../../Theorems/quotient_geometry/bolza_levels_never_equal_artin_schreier_hyperelliptic_and_unconditional_prime_to_five_ordinate_elimination.md).

## 1. Exact Cartier kernel on \(Y : w^2 = P(z)^5 - z\) and Wronskian fifth-power obstruction

Let \(Y : w^2 = P(z)^5 - z\) (\(\deg P = q/5\), \(q = 5^a \ge 25\), \(g(Y) = (q - 1)/2\)) over \(k = \overline{\mathbf F}_5\). Every holomorphic differential on \(Y\) has the form \(\omega = Q(z)\,\frac{dz}{w}\) with \(\deg Q \le (q - 3)/2\). Decompose \(Q(z) = \sum_{r=0}^4 Q_r(z^5)\, z^r\). Since \((q - 3)/2 = 5 \cdot \frac{q/5 - 1}{2} + 1\), we have
\[
  \deg Q_r \;\le\; \frac{q/5 - 1}{2} \quad (r \in \{0, 1\}),
  \qquad
  \deg Q_r \;\le\; \frac{q/5 - 3}{2} \quad (r \in \{2, 3, 4\}).
\]
Computing the Cartier operator \(\mathcal C_5\) on \(Q(z)\,\frac{dz}{w} = Q(z)(P(z)^5 - z)^2\,\frac{dz}{w^5}\) yields
\[
  \mathcal C_5\!\left(Q(z)\,\frac{dz}{w}\right)
  \;=\; \Bigl(P(z)^2\, Q_4(z) - 2 P(z)\, Q_3(z) + Q_2(z)\Bigr)\,\frac{dz}{w}.
\]
Because \(\deg P = q/5\), whenever \(Q_4, Q_3, Q_2\) are nonzero their contributions lie in the three degree intervals
\[
  \deg(Q_2) \in \left[0,\,\frac{q}{10} - \frac{3}{2}\right],
  \qquad
  \deg(P Q_3) \in \left[\frac{q}{5},\,\frac{3q}{10} - \frac{3}{2}\right],
  \qquad
  \deg(P^2 Q_4) \in \left[\frac{2q}{5},\,\frac{q}{2} - \frac{3}{2}\right].
\]
For every \(q = 5^a \ge 25\), \(\frac{q}{10} - \frac{3}{2} < \frac{q}{5}\) and \(\frac{3q}{10} - \frac{3}{2} < \frac{2q}{5}\), so the three intervals are pairwise disjoint. Hence \(P^2 Q_4 - 2 P Q_3 + Q_2 \equiv 0\) if and only if \(Q_4 \equiv Q_3 \equiv Q_2 \equiv 0\). Therefore
\[
  \ker\bigl(\mathcal C_5 : H^0(Y, \Omega^1_Y) \to H^0(Y, \Omega^1_Y)\bigr)
  \;=\; \left\{\bigl(Q_0(z^5) + z\, Q_1(z^5)\bigr)\,\frac{dz}{w} \;:\; \deg Q_0, \deg Q_1 \le \frac{q/5 - 1}{2}\right\},
\]
which in particular gives exact \(a\)-number \(a(Y) = 2 \cdot \frac{q/5 + 1}{2} = q/5 + 1\) (e.g. \(a(Y) = 26\) at \(q = 125\)).

Now suppose for contradiction that \(Y : w^2 = P(z)^5 - z\) admits a connected finite étale morphism \(\pi : Y \to B : y^2 = x^5 - x\) of degree \(n := (q - 3)/2\). Because \(\iota_Y\) acts as \(-1\) on \(J(Y)\), for every \(Q \in Y\) the divisor \(\pi(Q) + \pi(\iota_Y(Q))\) lies in a fixed class \(D_0 \in \operatorname{Pic}^2(B)\) independent of \(Q\). Since \(\pi\) is nonconstant, \(h^0(B, \mathcal O_B(D_0)) \ge 2\), forcing \(D_0 = K_B\) (the unique \(g^1_2\) on \(B\)) and hence \(\pi \circ \iota_Y = \iota_B \circ \pi\). Thus \(\pi\) descends to a degree-\(n\) rational map \(\bar\pi = A(z)/C(z) : \mathbf P^1_z \to \mathbf P^1_x\) with \(\gcd(A, C) = 1\) and \(\max(\deg A, \deg C) = n\).

Since \(z = \infty\) is a Weierstrass point of \(Y\), \(\bar\pi(\infty)\) is a Weierstrass point of \(B\) (in \(\mathbf P^1(\mathbf F_5)\)). Composing \(\pi\) with an automorphism of \(B\) in \(\mathrm{PGL}_2(\mathbf F_5)\) (which acts transitively on \(\mathbf P^1(\mathbf F_5)\)), we may assume \(\bar\pi(\infty) = \infty\), so \(\deg A = n > \deg C\). Because both \(Y \to \mathbf P^1_z\) and \(B \to \mathbf P^1_x\) have ramification index \(2\) at \(\infty\) and \(\pi\) is étale at \(z = \infty\), we have \(e_\infty(\bar\pi) = \deg A - \deg C = 1\), so \(\deg A = n = (q - 3)/2\) and \(\deg C = n - 1 = (q - 5)/2\).

Pulling back \(y^2 = x^5 - x\) along \(x = A(z)/C(z)\) gives the polynomial identity
\[
  A(z)^5 C(z) - A(z) C(z)^5 \;=\; \mu\, G(z)^2 \cdot \bigl(P(z)^5 - z\bigr)
\]
for some \(\mu \in k^\times\) and \(G(z) \in k[z]\). Since \(\deg A = n\) and \(\deg C = n - 1\), the left-hand side has exact degree \(6n - 1 = 3q - 10\), while \(\deg(P^5 - z) = q\), giving \(\deg G = (3q - 10 - q)/2 = q - 5 \ge 20 > 0\).

Pulling back the basis \(\frac{dx}{y}, x\frac{dx}{y}\) of \(H^0(B, \Omega^1_B)\) using \(y = \sqrt{\mu}\, G(z) w / C(z)^3\) yields
\[
  \pi^*\!\left(\frac{dx}{y}\right) \;=\; \frac{C(z)(A' C - A C')}{\sqrt{\mu}\, G(z)}\,\frac{dz}{w},
  \qquad
  \pi^*\!\left(x\,\frac{dx}{y}\right) \;=\; \frac{A(z)(A' C - A C')}{\sqrt{\mu}\, G(z)}\,\frac{dz}{w}.
\]
Since \(\pi\) is étale, both pullbacks are holomorphic on \(Y\), so \(G(z)\) divides both \(C(A' C - A C')\) and \(A(A' C - A C')\); as \(\gcd(A, C) = 1\), \(G(z)\) divides \(A' C - A C'\). Because \(\pi\) is separable, \(A' C - A C' \not\equiv 0\). Moreover \(\deg(A') = n - 1 = (q - 5)/2\) (as \(n \equiv 1 \pmod 5\)) and \(\deg(C') \le n - 2 = (q - 7)/2\) (as \(n - 1 \equiv 0 \pmod 5\)), so \(\deg(A' C - A C') \le 2n - 2 = q - 5 = \deg G\). Therefore
\[
  A'(z) C(z) - A(z) C'(z) \;=\; \lambda\, G(z) \qquad (\lambda \in k^\times),
\]
whence \(\pi^*(dx/y) = (\lambda/\sqrt{\mu})\, C(z)\,\frac{dz}{w}\) and \(\pi^*(x\,dx/y) = (\lambda/\sqrt{\mu})\, A(z)\,\frac{dz}{w}\).

Because \(B\) is superspecial, \(\mathcal C_5(dx/y) = \mathcal C_5(x\,dx/y) = 0\). By functoriality of the Cartier operator under separable pullback, both \(C(z)\,\frac{dz}{w}\) and \(A(z)\,\frac{dz}{w}\) lie in \(\ker(\mathcal C_5)\) on \(Y\). By the exact kernel characterization above,
\[
  A(z) = A_0(z^5) + z\, A_1(z^5), \qquad C(z) = C_0(z^5) + z\, C_1(z^5).
\]
Differentiating gives \(A'(z) = A_1(z^5)\) and \(C'(z) = C_1(z^5)\), so
\[
  \lambda\, G(z) \;=\; A_1(z^5) C_0(z^5) - A_0(z^5) C_1(z^5) \;\in\; k[z^5].
\]
Hence \(G(z) = H(z)^5\) for a polynomial \(H(z) \in k[z]\) of degree \((q - 5)/5 \ge 4\). Let \(\alpha \in k\) be any root of \(H(z)\). Then \((z - \alpha)^{10}\) divides \(G(z)^2\), hence divides \(A^5 C - A C^5 = C \prod_{c \in \mathbf F_5} (A - c C)\). Since \(\gcd(A, C) = 1\), the six factors are pairwise coprime, so \((z - \alpha)^{10}\) divides exactly one of them, forcing \(e_\alpha(\bar\pi) \ge 10\). For any point \(Q \in Y\) lying over \(z = \alpha\), the ramification index of \(\pi : Y \to B\) satisfies \(e_Q(\pi) = e_\alpha(\bar\pi) \cdot e_Q(Y/\mathbf P^1_z) / 2 \ge 10/2 = 5 > 1\), contradicting étaleness of \(\pi\).

## 2. Proof of Part 2

Combine Part 1 with [additive replacement of prime-to-\(p\) ordinates](../../Theorems/quotient_geometry/additive_replacement_of_prime_to_p_roquette_ordinates_and_unbounded_bolza_weierstrass_exclusion.md), Part 1 (which splits every \(5 \nmid d'\) matched-fibre span at a subcanonical point into Case A — now unconditionally impossible by Part 1 — and Case B, which produces the actual pure \(\mathbf F_q\)-translation cover \(\widetilde W^\circ \to Y\) at \(d' = 1\)), and with [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), Parts 2 and 4 (which give \(d' \le 123\) and exclude \(d' = 5\) at \(q = 125\)).
