# Proof of the exact line-bundle obstruction, hyperelliptic Cartier ceiling, and prime-to-\(p\) ordinate rigidity

[Statement](../../Theorems/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md).

## 1. Exact line-bundle identification of \(\chi\)

By [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), Part 1, \(e := |\chi(G)|\) is prime to \(p\) and divides \(\deg(f)\), and \(f\) factors through the cyclic tame étale cover \(\pi : Y_1 = Z/\ker(\chi) \to Y\) of degree \(e\) on which \(r^* dy\) descends to a regular differential \(\alpha_1\) with \(\operatorname{div}(\alpha_1) = (q - 3) \pi^* D\). Because \(\pi\) is étale, \(\omega_{Y_1} \cong \pi^* \omega_Y\), so \(\alpha_1\) trivializes \(\pi^* M\) where \(M := \omega_Y(-(q - 3)D) \in \operatorname{Pic}^0(Y)\).

Choose a generator \(\sigma\) of \(\operatorname{Gal}(Y_1/Y) \cong C_e\) acting on \(\alpha_1\) by a primitive \(e\)-th root of unity \(\zeta_e \in k^\times\), and let \(\mathcal L \in J(Y)[e]\) be the order-\(e\) line bundle defining \(\pi : Y_1 \to Y\) with \(\pi_* \mathcal O_{Y_1} = \bigoplus_{j=0}^{e-1} \mathcal L^{\otimes j}\), where \(\sigma\) acts by \(\zeta_e^j\) on \(\mathcal L^{\otimes j}\). By the projection formula,
\[
  H^0(Y_1, \pi^* M) \;=\; \bigoplus_{j=0}^{e-1} H^0(Y, M \otimes \mathcal L^{\otimes j}).
\]
Since \(\alpha_1\) is a nonzero element of the \(\zeta_e\)-eigenspace, \(H^0(Y, M \otimes \mathcal L) \ne 0\). As \(\deg(M \otimes \mathcal L) = 0\), this forces \(M \otimes \mathcal L \cong \mathcal O_Y\), i.e. \(M \cong \mathcal L^{-1}\). Therefore \(\operatorname{ord}_{J(Y)}(M) = \operatorname{ord}_{J(Y)}(\mathcal L) = e = |\chi(G)|\), and \(Y_1 \to Y\) is uniquely determined as the cyclic cover trivializing \(M\). In particular, \(p \nmid \operatorname{ord}_{J(Y)}(M)\) is necessary for existence, and if \(D\) is subcanonical (\(M \cong \mathcal O_Y\)), then \(e = 1\) (\(\chi = 1\)) unconditionally, removing the \(\chi = 1\) hypothesis from [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), Parts 2–3.

## 2. Prime-to-\(p\) ordinate rigidity and the hyperelliptic Cartier ceiling

Assume \(D = \{P\}\) is subcanonical (so \(g(Y) = (q - 1)/2\) and \(r^* dy = f^* \alpha\) descends to \(Y\) with \(\operatorname{div}(\alpha) = (q - 3)P\)), \(d' > 1\), and \(p \nmid d'\). Write \(P(T) = \prod_{i=1}^{d'} (T - y_i) = T^{d'} + \sum_{k=1}^{d'} (-1)^k e_k(y) T^{d' - k} \in k(Y)[T]\). Differentiating \(P(y_i) = 0\) with \(dy_i = \alpha\) gives \(d_Y P + \alpha P_T = 0\), whose \(T^{d'-1}\) and \(T^{d'-2}\) coefficients are
\[
  d_Y\bigl(e_1(y)\bigr) \;=\; d'\,\alpha, \qquad d_Y\bigl(e_2(y)\bigr) \;=\; (d' - 1)\, e_1(y)\,\alpha.
\]
At \(P\), the \(d'\) conjugates expand as \(y_i = z_i u^q - \frac{1}{2} u^{2-q} + O(t^q)\) with distinct \(z_i \in \mu_{q-2}(k)\), giving
\[
  e_1(y) \;=\; S_P u^q - \frac{d'}{2} u^{2-q} + O(t^q), \qquad
  e_2(y) \;=\; e_2(z) u^{2q} - \frac{d' - 1}{2} S_P u^2 + O(1),
\]
while both \(e_1(y)\) and \(e_2(y)\) are regular on \(Y \setminus \{P\}\). If \(S_P = 0\), then \(e_1(y) = O(t^{q-2})\) is regular everywhere on \(Y\) and vanishes at \(P\), forcing \(e_1(y) \equiv 0\) and hence \(0 = d_Y(e_1) = d'\alpha \ne 0\) (since \(p \nmid d'\)), a contradiction. Thus \(S_P \ne 0\).

Since \(z_i^q = z_i^2\), we have \(s_2 = \sum z_i^2 = \sum z_i^q = S_P^q\) and \(2 e_2(z) = S_P^2 - S_P^q\). Putting \(\tilde z := e_2(y) - \frac{e_2(z)}{S_P^2} e_1(y)^2 \in k(Y)\) and using \(e_1(y)^2 = S_P^2 u^{2q} - d' S_P u^2 + O(1)\) yields
\[
  \tilde z \;=\; \left(\frac{d' e_2(z)}{S_P} - \frac{d' - 1}{2} S_P\right) u^2 + O(1)
  \;=\; \frac{S_P}{2}\bigl(1 - d' S_P^{q-2}\bigr) u^2 + O(1),
\]
and differentiating gives
\[
  d_Y(\tilde z) \;=\; \left(d' - 1 - \frac{2 d' e_2(z)}{S_P^2}\right) e_1(y)\,\alpha
  \;=\; \bigl(d' S_P^{q-2} - 1\bigr) e_1(y)\,\alpha.
\]
Note also that \(d' S_P^{q-2} = 1 \iff d' S_P^q = S_P^2 \iff d' \sum z_i^2 = (\sum z_i)^2 \iff \sum_{1 \le i < j \le d'} (z_i - z_j)^2 = 0\).

### Case A: \(\kappa := d' S_P^{q-2} - 1 \ne 0\)
Then \(\tilde z \in k(Y)\) is regular on \(Y \setminus \{P\}\) and has exact pole divisor \(2 P\), so \(Y\) is hyperelliptic with Weierstrass point \(P\) and degree-\(2\) coordinate \(\tilde z\). Using \(d'\alpha = d_Y(e_1)\),
\[
  d_Y\!\left(e_1(y)^2 - \frac{2 d'}{\kappa} \tilde z\right)
  \;=\; 2 e_1(y)\,d_Y(e_1(y)) - 2 d' e_1(y)\,\alpha \;=\; 0,
\]
so \(e_1(y)^2 - \frac{2 d'}{\kappa} \tilde z = \psi^p\) for a unique \(\psi \in k(Y)\) regular away from \(P\). Because \(v_P(e_1^2) = -2q\), we have \(v_P(\psi) = -2q/p\). Since \(p \ge 5\), \(2q/p < q = 2g(Y) + 1\). On the hyperelliptic curve \(Y\) with Weierstrass point \(P\), every regular function on \(Y \setminus \{P\}\) of pole order strictly below \(2g(Y) + 1 = q\) lies in \(k[\tilde z]\). Thus \(\psi \in k[\tilde z]\) is a polynomial of degree \(q/p\), and since \(v_P(e_1) = -q\) is odd, \(k(Y) = k(\tilde z, e_1)\). Rescaling \(z = -\frac{2 d'}{\kappa} \tilde z\) and \(w = e_1(y)\) yields the smooth hyperelliptic equation \(Y : w^2 = P(z)^p - z\) with \(\deg P(z) = q/p\).

On \(Y : w^2 = P(z)^p - z\), in the basis \(\omega_j = z^j \frac{dz}{w}\) (\(0 \le j \le (q - 3)/2\)) of \(H^0(Y, \Omega^1_Y)\),
\[
  \mathcal C_p(\omega_j) \;=\; \sum_{m=0}^{(p-1)/2} \binom{(p-1)/2}{m}(-1)^m P(z)^{(p-1)/2 - m}\,\frac{\mathcal C_p(z^{j + m} dz)}{w}.
\]
Whenever \(j \bmod p \in \{0, 1, \dots, (p - 3)/2\}\), \(j + m \bmod p\) lies in \(\{0, \dots, p - 2\}\) for every \(0 \le m \le (p - 1)/2\), so \(\mathcal C_p(\omega_j) = 0\). Writing \((q - 3)/2 = p \cdot \frac{q/p - 1}{2} + \frac{p - 3}{2}\), each of these \((p - 1)/2\) residue classes occurs \((q/p + 1)/2\) times in \(\{0, \dots, (q - 3)/2\}\), giving a subspace \(K_1 \subseteq \ker(\mathcal C_p)\) of dimension \(\frac{(p - 1)(q/p + 1)}{4}\). Hence \(a(Y) \ge \frac{(p - 1)(q/p + 1)}{4}\) and \(\gamma(Y) \le g(Y) - a(Y)\).

Moreover, for \(j = pk + (p - 1)/2\) (\(0 \le k \le (q/p - 3)/2\)), only \(m = (p - 1)/2\) contributes, giving \(\mathcal C_p(\omega_{pk + (p-1)/2}) = (-1)^{(p-1)/2} \omega_k\). At \(p = 5, q = 125\):
- \(\dim K_1 = 26\) (so \(\operatorname{rk}(\mathcal C_5) \le 36\) and \(a(Y) \ge 26\));
- the \(6\) values \(k \in \{0, 1, 5, 6, 10, 11\}\) satisfy \(\omega_k \in K_1\), placing \(\omega_{5k+2} \in \ker(\mathcal C_5^2) \setminus K_1\) (so \(\operatorname{rk}(\mathcal C_5^2) \le 30\));
- the \(2\) values \(k \in \{2, 7\}\) satisfy \(\mathcal C_5(\omega_{5k+2}) = \omega_k \mapsto \omega_0, \omega_1 \in K_1\), placing \(\omega_{12}, \omega_{37} \in \ker(\mathcal C_5^3) \setminus \ker(\mathcal C_5^2)\) (so \(\operatorname{rk}(\mathcal C_5^3) \le 28\) and \(\gamma(Y) \le 28\)).

### Case B: \(d' S_P^{q-2} = 1\)
Now \(\tilde z\) is regular everywhere on \(Y\), hence constant: \(\tilde z = c_0 \in k\). Setting \(\tilde y_i := y_i - \frac{1}{d'} e_1(y)\) gives \(d_Z(\tilde y_i) = \alpha - \frac{1}{d'}(d'\alpha) = 0\), so \(\tilde y_i = \eta_i^p \in k(Z)^p\). Moreover \(e_1(\tilde y) = 0\) and \(e_2(\tilde y) = e_2(y) - \frac{d' - 1}{2 d'} e_1(y)^2 = \tilde z = c_0\) (using \(\frac{e_2(z)}{S_P^2} = \frac{1 - 1/d'}{2}\)), so \(e_1(\eta) = 0\) and \(e_2(\eta) = c_0^{1/p} \in k\).
- For \(d' = 2\), \(\prod_{i=1}^2 (T - \tilde y_i) = T^2 + c_0\) has constant roots, forcing \(y_1 \in k(Y)\) (contradicting \(d' = 2\)); equivalently \((z_1 - z_2)^2 = 0\) contradicts distinctness.
- For \(d' = 3\) at \(q = 125\), \((z_1 - z_2)^2 + (z_2 - z_3)^2 + (z_3 - z_1)^2 = 0\) factors over \(\mathbf F_{25}\) as \((z_1 + \omega z_2 + \omega^2 z_3)(z_1 + \omega^2 z_2 + \omega z_3) = 0\) where \(\omega \in \mu_3 \subset \mu_{123}\) is a primitive cube root of unity. Thus (up to swapping \(\omega, \omega^2\)) three elements \(z_1, \omega z_2, \omega^2 z_3 \in \mu_{123}\) sum to zero. Direct check in \(\mu_{123} \subset \mathbf F_{5^{20}}^\times\) shows that the unique vanishing triples in \(\mu_{123}\) are \(\mu_3\)-cosets \(\{u, \omega u, \omega^2 u\}\), which forces either \(z_1 = z_2 = z_3\) (contradicting distinctness) or \(\{z_1, z_2, z_3\} = \{u, \omega u, \omega^2 u\}\) (giving \(S_P = 0\), a contradiction).
- For \(d' = 4\) at \(q = 125\), normalizing \(z_1 = 1\) and testing all \(\binom{122}{3} = 295{,}240\) triples \((a, b, c)\) with \(1 \le a < b < c \le 122\) in \(\mu_{123} \subset \mathbf F_{5^{20}}^\times\) verifies zero solutions to \(S_P^{125} = 4 S_P^2\) with \(S_P \ne 0\).

Part 3 follows immediately from Parts 1 and 2 (together with \(d' \ne 5\) from [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), Part 4).
