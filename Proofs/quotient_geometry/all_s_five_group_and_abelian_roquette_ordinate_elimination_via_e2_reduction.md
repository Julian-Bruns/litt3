# Proof of unconditional all-layer \(5\)-group ordinate descent at \(q = 125\) and all-\(s\) abelian top-step Roquette elimination via quadratic symmetric reduction

[Statement](../../Theorems/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md).

## 1. Universal quadratic symmetric reduction on \(p\)-divisible top steps

Let \(t \in \widehat{\mathcal O}_{Y, P}\) be any formal uniformizer at \(P\) on \(Y\). On \(R_q : y^2 = x^q - x\), pick the standard local parameter \(v\) at \(\infty\) with \(x = v^{-2}\) and
\[
  y \;=\; v^{-q}\bigl(1 - v^{2q - 2}\bigr)^{1/2} \;=\; v^{-q} - \frac{1}{2} v^{q - 2} - \frac{1}{8} v^{3q - 4} - \dots \;\in\; k((v)).
\]
Since \(d(v^{-q}) = 0\) in characteristic \(p\), \(dy = d\bigl(-\frac{1}{2} v^{q-2} - \frac{1}{8} v^{3q-4} - \dots\bigr)\) is exact in \(k((v)) dv\) with zero order \(q - 3\) at \(\infty\). Pulling back along the finite étale matched-fibre span \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) with \(r^* dy = f^* \alpha\), the differential \(\alpha \in \widehat{\Omega}^1_{Y, P}\) is formally exact in \(k[[t]] dt\) with \(v_t(\alpha) = q - 3\), so \(\alpha = d(A_0)\) for a formal antiderivative \(A_0 \in t^{q-2} k[[t]]\) with \(v_t(A_0) = q - 2\). Because \(p \nmid (q - 2)\), Hensel's lemma yields a formal uniformizer \(s_P \in t k[[t]]\) on \(Y\) (hence invariant under the full geometric Galois closure \(G\) of \(Y'/Y\)) such that \(A_0 = -\frac{1}{2} s_P^{q-2}\), i.e. \(\alpha = d\bigl(-\frac{1}{2} s_P^{q-2}\bigr)\) identically in \(\widehat{\Omega}^1_{Y, P}\).

At any sheet above \(P\), integrating \(d\bigl(-\frac{1}{2} v^{q-2} - \frac{1}{8} v^{3q-4} - \dots\bigr) = d\bigl(-\frac{1}{2} s_P^{q-2}\bigr)\) in \(k[[s_P]]\) gives
\[
  -\frac{1}{2} v^{q-2} - \frac{1}{8} v^{3q-4} - \dots \;=\; -\frac{1}{2} s_P^{q-2} + C_i(s_P^p)
\]
for some \(C_i(s_P^p) \in k[[s_P^p]]\). Comparing valuations shows \(v_{s_P}(C_i(s_P^p)) \ge q - 2\); since every exponent of \(C_i(s_P^p)\) is divisible by \(p\), we must have \(v_{s_P}(C_i(s_P^p)) \ge q\). Hence
\[
  v^{q-2}\bigl(1 + O(v^{2q-2})\bigr) \;=\; s_P^{q-2}\bigl(1 + O(s_P^2)\bigr)
  \quad\Longrightarrow\quad
  v \;=\; \zeta_i s_P \bigl(1 + O(s_P^2)\bigr) \qquad (\zeta_i \in \mu_{q-2}(k)),
\]
where taking the \((q - 2)\)-nd root is valid since \(p \nmid (q - 2)\). Raising to the \((-q)\)-th power in characteristic \(p\) gives
\[
  v^{-q} \;=\; \zeta_i^{-q} s_P^{-q}\bigl(1 + O(s_P^2)\bigr)^{-q} \;=\; z_i s_P^{-q}\bigl(1 + O(s_P^{2q})\bigr) \;=\; z_i s_P^{-q} + O(s_P^q),
\]
where \(z_i = \zeta_i^{-q} = \zeta_i^{-2} \in \mu_{q-2}(k)\). Putting \(u = s_P^{-1}\) and combining with \(-\frac{1}{2} v^{q-2} - \frac{1}{8} v^{3q-4} - \dots = -\frac{1}{2} s_P^{q-2} + O(s_P^q)\) yields
\[
  r^* y \;=\; z_i u^q - \frac{1}{2} u^{-(q-2)} + O(u^{-q})
\]
at every sheet above \(P\). Notice that the error term \(O(u^{-q}) = O(s_P^q)\) holds uniformly with no intermediate terms.

Now let \(Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{\deg m} Y\) with \(p \mid d_0\), and let \(x \in D_0 = (Y_0 \to Y)^{-1}(P)\) with \(d_0\)-element phase block \(B_x \subset \mu_{q-2}(k)\) and block sum \(T_x = \sum_{z \in B_x} z\). Since \(d_{Y_0}(e_1(Y'/Y_0)) = d_0 \alpha_0 = 0\) (as \(p \mid d_0\)), we have \(e_1(Y'/Y_0) = h_1^p\) for a function \(h_1 \in k(Y_0)\) regular outside \(D_0\). At \(x \in D_0\),
\[
  e_1(Y'/Y_0) \;=\; T_x u^q - \frac{d_0}{2} u^{-(q-2)} + O(u^{-q}) \;=\; T_x u^q + O(u^{-q}),
\]
so taking the \(p\)-th root gives \(h_1 = T_x^{1/p} u^{q/p} + O(u^{-q/p})\), and hence
\[
  h_1^{2p} \;=\; e_1(Y'/Y_0)^2 \;=\; \bigl(T_x u^q + O(u^{-q})\bigr)^2 \;=\; T_x^2 u^{2q} + O(1).
\]
For the second elementary symmetric function \(e_2(Y'/Y_0) \in k(Y_0)\), using \(-\frac{1}{2}(d_0 - 1) \equiv +\frac{1}{2} \pmod p\) (as \(p \mid d_0\)) and \(z^2 = z^q\) for every \(z \in \mu_{q-2}(k)\) (so \(s_2(B_x) = \sum_{z \in B_x} z^q = T_x^q\) and \(e_2(B_x) = \frac{1}{2}(T_x^2 - T_x^q)\)), we obtain
\[
  e_2(Y'/Y_0) \;=\; e_2(B_x) u^{2q} - \frac{d_0 - 1}{2}\, T_x u^2 + O(1) \;=\; \frac{1}{2}\bigl(T_x^2 - T_x^q\bigr) u^{2q} + \frac{1}{2} T_x u^2 + O(1).
\]
Therefore \(F := 2 e_2(Y'/Y_0) - h_1^{2p} \in k(Y_0)\) is regular outside \(D_0\) and satisfies
\[
  F \;=\; -T_x^q u^{2q} + T_x u^2 + O(1) \qquad (x \in D_0).
\]

## 2. Telescoping Artin–Schreier collapse for \(C_p\) bottom steps and \(5\)-group ordinate descent

Assume \(q = p^a \ge p^3\) and \(\operatorname{Gal}(Y_0/Y) = \langle \sigma \rangle \cong C_p\), permuting \(D_0 = \{P_1, \dots, P_p\}\) cyclically with \(\sigma(u) = u\). Since \(p \mid d' = p d_0\), Part 4 of [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) gives \(\sum_{j=1}^p T_j = S_P = 0\).

Suppose for contradiction that not all \(T_1, \dots, T_p\) vanish. Put \(v = (T_1^{1/p}, \dots, T_p^{1/p}) \in k^p \setminus \{0\}\). In characteristic \(p\), \((\sigma - 1)^p = \sigma^p - 1 = 0\) and \((\sigma - 1)^{p-1}(v) = \bigl(\sum_{j=1}^p T_j^{1/p}\bigr)(1, \dots, 1) = S_P^{1/p}(1, \dots, 1) = 0\). Let \(m \in \{0, 1, \dots, p - 2\}\) be the largest integer with \((\sigma - 1)^m(v) \ne 0\). Then \((\sigma - 1)^{m+1}(v) = 0\), so \((\sigma - 1)^m(v) = (c, c, \dots, c)\) for a nonzero constant \(c \in k^\times\).

Apply \((\sigma - 1)^m \in \mathbf F_p[\langle \sigma \rangle]\) to \(h_1 \in k(Y_0)\). At every \(P_j \in D_0\),
\[
  H \;:=\; (\sigma - 1)^m(h_1) \;=\; c u^{q/p} + O(u^{-q/p}).
\]
Then \((\sigma - 1)(H) = O(u^{-q/p})\) is regular everywhere on \(Y_0\) and vanishes on \(D_0\), hence vanishes identically. Thus \(H \in k(Y)\) descends to \(Y\) with exact pole divisor \((q/p) P\), and \(H^2 = c^2 u^{2q/p} + O(1)\), \(H^{2p} = c^{2p} u^{2q} + O(1)\) at \(P\).

Because \((\sigma - 1)^m\) has coefficients in \(\mathbf F_p\), it commutes with Frobenius powers \(x \mapsto x^p\) and \(x \mapsto x^q\). Therefore \((\sigma - 1)^m(T_1, \dots, T_p) = (c^p, \dots, c^p)\) and \((\sigma - 1)^m(T_1^q, \dots, T_p^q) = (c^{pq}, \dots, c^{pq})\), so at every \(P_j \in D_0\),
\[
  (\sigma - 1)^m(F) \;=\; -c^{pq} u^{2q} + c^p u^2 + O(1).
\]
Canceling the \(u^{2q}\) term with \(c^{pq - 2p} H^{2p} \in k(Y)\) produces
\[
  \widetilde F \;:=\; (\sigma - 1)^m(F) + c^{pq - 2p} H^{2p} \;=\; c^p u^2 + O(1) \qquad \text{at every } P_j \in D_0.
\]
Hence \((\sigma - 1)(\widetilde F) = O(1)\) is regular everywhere on \(Y_0\), so \((\sigma - 1)(\widetilde F) = \kappa \in k\) is constant.

- **If \(\kappa = 0\):** then \(\widetilde F \in k(Y)\) descends directly to \(Y\) with exact pole divisor \(2 P\).
- **If \(\kappa \ne 0\):** set \(w := \widetilde F / \kappa \in k(Y_0)\), so \(\sigma(w) = w + 1\) and \(w = \alpha u^2 + O(1)\) at every \(P_j \in D_0\), where \(\alpha = c^p / \kappa \in k^\times\). Then \(G_{2p} := w^p - w \in k(Y)\) descends to \(Y\) with local expansion
  \[
    G_{2p} \;=\; (\alpha u^2 + O(1))^p - (\alpha u^2 + O(1)) \;=\; \alpha^p u^{2p} - \alpha u^2 + O(1),
  \]
  and raising to \(p^i\)-th powers in characteristic \(p\) introduces no cross terms:
  \[
    G_{2p}^{p^i} \;=\; \alpha^{p^{i+1}} u^{2 p^{i+1}} - \alpha^{p^i} u^{2 p^i} + O(1) \qquad (0 \le i \le a - 2).
  \]
  Summing over \(i = 0, 1, \dots, a - 2\) telescopes identically to \(\sum_{i=0}^{a-2} G_{2p}^{p^i} = \alpha^{p^{a-1}} u^{2 q/p} - \alpha u^2 + O(1)\). Since \(H^2 = c^2 u^{2 q/p} + O(1)\), the function
  \[
    \Psi_a \;:=\; \alpha^{p^{a-1}} H^2 - c^2 \sum_{i=0}^{a-2} G_{2p}^{p^i} \;=\; c^2 \alpha\, u^2 + O(1) \;\in\; k(Y)
  \]
  is regular on \(Y \setminus \{P\}\) and has exact pole divisor \(2 P\) (as \(c^2 \alpha \ne 0\)).

In both cases, \(2\) and the odd integer \(q/p\) both lie in the Weierstrass pole semigroup \(\Gamma_P(Y)\), leaving at most \((q/p - 1)/2 < (q - 1)/2 = g(Y)\) gaps, contradicting the Weierstrass gap theorem. Hence \(T_1 = \dots = T_p = 0\).

**Corollaries at \(p = 5\):**
- For \(d_0 = 5\) (\(d' = 25\)) at any \(q = 5^a \ge 125\), each \(T_j\) is a sum of \(5\) distinct elements of \(\mu_{q-2}(k)\), which is nonzero by five-phase cancellation ([five-sheet descent](../../Proofs/quotient_geometry/five_phases_force_roquette_ordinate_descent.md), Paragraph 1), contradicting \(T_j = 0\).
- For any \(5\)-group span \(Y \xleftarrow{f} W \xrightarrow{r} R_{125}\) of arbitrary degree \(5^r\), Part 1 of [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) gives \(\chi = 1\) automatically, and [\(5\)-group block rigidity](../../Theorems/quotient_geometry/unconditional_five_power_roquette_ordinate_descent_at_25_and_five_group_block_structure_at_125.md) reduces to \(d' \in \{1, 25\}\); if \(d' = 25\), subnormality in finite \(5\)-groups supplies \(Y' \xrightarrow{C_5} Y_0 \xrightarrow{C_5} Y\), which is impossible by the \(d_0 = 5\) corollary. Hence \(d' = 1\).
- For \(d_0 = 10\) (\(d' = 50\)) at \(q = 125\), each \(T_j\) is a sum of \(10\) distinct elements of \(\mu_{123}(k)\), which is nonzero by Part 1 of [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), contradicting \(T_j = 0\).

## 3. All-layer abelian eigencomponent pole-drop and exclusions

Let \(p = 5\), \(q = 5^a \ge 125\), and \(Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{A} Y\) with \(5 \mid d_0\) and \(A = \operatorname{Gal}(Y_0/Y)\) finite abelian of order \(m\) (\(5 \nmid m\)). Fix a base point \(P_0 \in D_0\) and identify \(D_0\) with \(A\) via \(g \mapsto g(P_0)\). For each character \(\chi \in \widehat A\) and any \(f \in k(Y_0)\) regular outside \(D_0\), form the eigencomponent \(f_\chi := \sum_{g \in A} \chi(g) g^*(f)\), which satisfies \(g^*(f_\chi) = \chi(g)^{-1} f_\chi\) and defines a section of \(\mathcal L_\chi\) away from \(P\). Put \(v_\chi := \sum_{g \in A} \chi(g) T_g\), so \(v_1 = \sum_{g \in A} T_g = S_P = 0\), and let \(T := \{\chi \in \widehat A \setminus \{1\} : v_\chi \ne 0\}\).

Using \(g^*(u) = u\), the local expansions at \(P_0\) are
\[
  (h_1)_\eta \;=\; \Bigl(\sum_{g \in A} \eta(g) T_g^{1/5}\Bigr) u^{q/5} + O(u^{-q/5}) \;=\; v_{\eta^5}^{1/5} u^{q/5} + O(u^{-q/5}) \;\in\; H^0\bigl(Y, \mathcal L_\eta((q/5) P)\bigr),
\]
\[
  F_\chi \;=\; -\Bigl(\sum_{g \in A} \chi(g) T_g^q\Bigr) u^{2q} + \Bigl(\sum_{g \in A} \chi(g) T_g\Bigr) u^2 + O(1) \;=\; -v_{\chi^{1/q}}^q u^{2q} + v_\chi u^2 + O(1) \;\in\; H^0\bigl(Y, \mathcal L_\chi(2q P)\bigr).
\]
For every \(\psi \in T\), setting \(\eta = \psi^{1/5}\) gives \((h_1)_{\psi^{1/5}} \ne 0\) of exact pole \((q/5) P\) on \(\mathcal L_{\psi^{1/5}}\), and its fifth power satisfies \((h_1)_{\psi^{1/5}}^5 = v_\psi u^q + O(u^{-q}) \in H^0(Y, \mathcal L_\psi(q P))\). Consequently, for any \(\chi \in T\):
- If \(\chi^{1/q} \notin T\) (i.e. \(v_{\chi^{1/q}} = 0\)), then \(\Phi_\chi := F_\chi = v_\chi u^2 + O(1) \in H^0(Y, \mathcal L_\chi(2 P))\) directly.
- If \(\chi = \psi_1 \psi_2\) for some \(\psi_1, \psi_2 \in T\) (not necessarily distinct), then \((h_1)_{\psi_1^{1/5}}^5 (h_1)_{\psi_2^{1/5}}^5 = v_{\psi_1} v_{\psi_2} u^{2q} + O(1)\) lies in \(H^0(Y, \mathcal L_\chi(2q P))\), so
  \[
    \Phi_\chi \;:=\; F_\chi + \frac{v_{\chi^{1/q}}^q}{v_{\psi_1} v_{\psi_2}}\, (h_1)_{\psi_1^{1/5}}^5 (h_1)_{\psi_2^{1/5}}^5 \;=\; v_\chi u^2 + O(1) \;\in\; H^0\bigl(Y, \mathcal L_\chi(2 P)\bigr).
  \]
Let \(\Phi \subseteq T\) denote the set of \(\chi \in T\) for which \(\Phi_\chi\) is constructed above, and \(H := \{\psi^{1/5} : \psi \in T\}\). Any product of \(a\) sections \(\Phi_{\chi_i}\) and \(b\) sections \((h_1)_{\eta_j}\) whose characters multiply to \(1 \in \widehat A\) descends to \(k(Y)\) with exact pole divisor \((2a + (q/5) b) P\) (since leading coefficients are nonzero). Moreover, at \(q = 125\), every \(T_g\) is a sum of elements of \(\mu_{123}(k) \subset \mathbf F_{5^{20}}\), so \(T_g^{5^{20}} = T_g\) gives \((v_\chi)^{5^{20}} = v_{\chi^{5^{20}}}\), forcing \(T\) to be a union of \(\langle \times 5^{20} \rangle\)-orbits in \(\widehat A \setminus \{1\}\).

We now verify each family of exclusions:

1. **\(A = C_3\), \(d_0 = 5\) (any odd \(a \ge 3\), \(q = 5^a \ge 125\)) and \(A = C_3\), \(d_0 = 10\) (\(q = 125\)):**
   Each \(T_j\) (\(j = 1, 2, 3\)) is a \(5\)-sum (nonzero by five-phase cancellation) or a \(10\)-sum in \(\mu_{123}\) (nonzero by [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md)), so \(T \subseteq \{\omega, \omega^2\}\) is nonempty. If \(|T| = 1\), then \((T_1, T_2, T_3) = T_1(1, \omega, \omega^2)\) has constant \(T_j^{q-2}\) (since \(a\) is odd \(\implies 3 \mid (q - 2)\)) across \(|E| = 3\) points of \(Y_0\), contradicting the constant-ratio bound \(|E| \ge (p + 3)/2 = 4\) of [all-prime Cartier–Wronskian rigidity](../../Theorems/quotient_geometry/all_prime_cartier_wronskian_multipoint_support_and_index_five_roquette_rigidity.md), Part 2, applied to \(Y' \xrightarrow{\deg d_0} Y_0\) (which requires only \(5 \mid d_0\)). Hence \(T = \{\omega, \omega^2\}\). Since \(\omega = \omega^2 \cdot \omega^2\) and \(\omega^2 = \omega \cdot \omega\), both \(\Phi_\omega, \Phi_{\omega^2}\) and both \((h_1)_\omega, (h_1)_{\omega^2}\) exist. Forming \(\Phi_\omega \Phi_{\omega^2}\), \(\Phi_\omega^3\), and \(\Phi_\omega (h_1)_{\omega^2}\) places \(\{4, 6, q/5 + 2\} \subset \Gamma_P(Y)\), whose gap set is \(\{2\} \cup \{1, 3, \dots, q/5, q/5 + 4\}\), of cardinality \((q/5 + 5)/2 < (q - 1)/2 = g(Y)\) (for \(q = 125\), \(15 < 62\)), contradiction. When \(A = C_6\) and \(d_0 = 5\), taking the quotient \(Y_0 / C_2 \xrightarrow{C_3} Y\) reduces directly to \(A = C_3, d_0 = 10\).

2. **\(A \in \{C_7, C_{17}, C_{19}, C_{23}\}\), \(d_0 = 5\) (and \(A = C_7\), \(d_0 = 10\)) at \(q = 125\):**
   Here \(A = C_\ell\) (\(\ell\) prime) and every \(T_g \ne 0\), so \(T \subseteq (\mathbf Z/\ell\mathbf Z) \setminus \{0\}\) is a nonempty union of \(\langle \times 5^{20} \rangle\)-orbits:
   - **\(\ell = 7\)** (\(5^{20} \equiv 4\), \(5^{-1} \equiv 3 \pmod 7\)): Each orbit \(\mathcal O = \{x, 2x, 4x\}\) satisfies \(\mathcal O \subset \mathcal O + \mathcal O\) (since \(2 \in \langle 4 \rangle\)) and \(6x = 3(2x) \in H\). Thus \(\Phi_x \Phi_{2x} \Phi_{4x}\), \(\Phi_x^3 \Phi_{4x}\), and \(\Phi_x (h_1)_{6x}\) give \(\{6, 8, 27\} \subset \Gamma_P(Y)\) (\(19 < 62\) gaps). The same holds verbatim for \(d_0 = 10\) (every \(10\)-sum \(T_g \ne 0\)), which eliminates \(A = C_{14}\) at \(d_0 = 5\) via \(Y_0/C_2 \xrightarrow{C_7} Y\).
   - **\(\ell = 19\)** (\(5^{20} \equiv 6\), \(5^{-1} \equiv 4 \pmod{19}\)): Each orbit \(\mathcal O = x \cdot (\mathbf F_{19}^\times)^2\) (size \(9\)) satisfies \(1 + 4 = 5 \in (\mathbf F_{19}^\times)^2\), so \(\mathcal O \subset \mathcal O + \mathcal O\), and \(4 \in (\mathbf F_{19}^\times)^2 \implies \mathcal O \subset H\). Thus \(\Phi_x \Phi_{7x} \Phi_{11x}\), \(\Phi_x^2 \Phi_{6x} \Phi_{11x}\), and \(\Phi_x \Phi_{17x} (h_1)_x\) give \(\{6, 8, 29\} \subset \Gamma_P(Y)\) (\(20 < 62\) gaps).
   - **\(\ell = 23\)** (\(5^{20} \equiv 12\), \(5^{-1} \equiv 14 \pmod{23}\)): Each orbit \(\mathcal O = x \cdot (\mathbf F_{23}^\times)^2\) (size \(11\)) satisfies \(2 \in (\mathbf F_{23}^\times)^2 \implies \mathcal O \subset \mathcal O + \mathcal O\), and \(5(-1) = 18 \in (\mathbf F_{23}^\times)^2 \implies -x \in H\). Thus \(\Phi_{2x} \Phi_{3x} \Phi_{18x}\), \(\Phi_x^2 \Phi_{3x} \Phi_{18x}\), and \(\Phi_x (h_1)_{-x}\) give \(\{6, 8, 27\} \subset \Gamma_P(Y)\) (\(19 < 62\) gaps).
   - **\(\ell = 17\)** (\(5^{20} \equiv 13\), \(5^{-1} \equiv 7\), \(125^{-1} \equiv 3 \pmod{17}\)): The \(4\) orbits \(\mathcal O_i = 3^i \{1, 4, 13, 16\}\) are cycled by \(\times 125^{-1} = \times 3\) and satisfy \(-\mathcal O_i = \mathcal O_i\). If \(T\) is all \(4\) orbits, then \(T + T = \widehat A\) gives \(\{4, 6, 27\} \subset \Gamma_P(Y)\) (\(15 < 62\) gaps). If \(T\) is a proper nonempty union of orbits, choose \(\mathcal O_i \subset T\) with \(3\mathcal O_i = \mathcal O_{i+1} \not\subset T\); then \(\chi^{1/125} \notin T\) puts \(\mathcal O_i \subseteq \Phi\). For any \(x \in \mathcal O_i\), \(\Phi_x \Phi_{-x}\), \(\Phi_x^4 \Phi_{-4x}\), and \(\Phi_{4x}^2 \Phi_x^2 (h_1)_{7x}\) (\(4 + 4 + 1 + 1 + 7 = 17\)) give \(\{4, 10, 33\} \subset \Gamma_P(Y)\) (\(20 < 62\) gaps).

3. **\(A = C_9\), \(d_0 \in \{5, 10\}\) (\(d' \in \{45, 90\}\)) at \(q = 125\) (eliminating also \(A = C_{18}\) at \(d_0 = 5\)):**
   Here \(5^{20} \equiv 7\), \(5^{-1} \equiv 2\), \(125^{-1} \equiv 8 \equiv -1 \pmod 9\), so the \(\langle \times 5^{20} \rangle\)-orbits on \((\mathbf Z/9\mathbf Z) \setminus \{0\}\) are \(\mathcal O_1 = \{1, 4, 7\}\), \(\mathcal O_2 = \{2, 5, 8\}\), \(\{3\}\), and \(\{6\}\), and every \(T_g \ne 0\).
   - If \(T \subseteq \{3, 6\}\), then \(T_{g + 3} = T_g\) for all \(g\), so on \(Y_1 := Y_0/C_3 \xrightarrow{C_3} Y\) (top step \(Y' \xrightarrow{\deg 3 d_0} Y_1\) with \(5 \mid 3 d_0\)) the three block sums are \(3 T_0, 3 T_1, 3 T_2 \ne 0\) (as \(3 \in \mathbf F_5^\times\)); applying Case 1 (\(A = C_3\)) to \(Y' \to Y_1 \to Y\) yields \(\{4, 6, 27\} \subset \Gamma_P(Y)\) (\(15 < 62\) gaps).
   - Otherwise \(T\) contains \(\mathcal O_1\) or \(\mathcal O_2\); by negation symmetry assume \(\mathcal O_1 \subseteq T\).
     - If \(\mathcal O_2 \subseteq T\) as well, then \(T + T = \widehat{C_9}\), giving \(\Phi_1 \Phi_8, \Phi_1^2 \Phi_7, \Phi_1 (h_1)_8 \implies \{4, 6, 27\} \subset \Gamma_P(Y)\) (\(15 < 62\) gaps).
     - If \(\mathcal O_2 \not\subseteq T\) and \(T \cap \{3, 6\} \ne \varnothing\), then \(\mathcal O_1 \subseteq \Phi\) (since \(-\mathcal O_1 = \mathcal O_2 \cap T = \varnothing\)) and \(H = 2 T \supseteq \mathcal O_2\). If both \(3, 6 \in T\), then \(3 = 6 + 6\) and \(6 = 3 + 3\) put \(3, 6 \in \Phi\), giving \(\Phi_3 \Phi_6, \Phi_1^2 \Phi_7, \Phi_1 (h_1)_8 \implies \{4, 6, 27\} \subset \Gamma_P(Y)\) (\(15 < 62\) gaps). If \(3 \in T, 6 \notin T\), then \(-3 = 6 \notin T\) puts \(3 \in \Phi\), giving \(\Phi_1^2 \Phi_7, \Phi_3 \Phi_1^2 \Phi_4, \Phi_1 (h_1)_8 \implies \{6, 8, 27\} \subset \Gamma_P(Y)\) (\(19 < 62\) gaps); symmetrically if \(6 \in T, 3 \notin T\), then \(6 \in \Phi\) and \(\Phi_1^2 \Phi_7, \Phi_6 \Phi_1^2 \Phi_1\) (weight \(9\)) give \(\{6, 8, 27\} \subset \Gamma_P(Y)\) (\(19 < 62\) gaps).
     - Finally, suppose \(T = \mathcal O_1 = \{1, 4, 7\}\). Then \(\Phi = \{1, 4, 7\}\) and \(H = \{2, 5, 8\}\), so \(\Phi_1 (h_1)_8 \in k(Y)\) places \(27 \in \Gamma_P(Y)\), and we obtain three regular functions on \(Y \setminus \{P\}\):
       \[
         f_1 := \Phi_1^2 \Phi_7,\qquad f_2 := \Phi_4^2 \Phi_1,\qquad f_3 := \Phi_7^2 \Phi_4 \;\in\; H^0\bigl(Y, \mathcal O_Y(6 P)\bigr).
       \]
       Because each \(\Phi_i = v_i u^2 + O(1)\) has zero \(u^1\)-term, every \(f_i\) has zero \(u^5\)-term. We claim \(\dim_k \operatorname{span}\{1, f_1, f_2, f_3\} \ge 3\). Otherwise \(f_2 = \alpha f_1 + c_2\) and \(f_3 = \beta f_1 + c_3\) for some \(\alpha, \beta \in k^\times\) and \(c_2, c_3 \in k\). Rewriting \(f_2 - \alpha f_1 = c_2\) as \(\Phi_1(\Phi_4^2 - \alpha \Phi_1 \Phi_7) = c_2\) forces \(c_2 = 0\) (since \(\deg(\mathcal L_1(2 P)) = 2\) and \(\Phi_1\) has pole \(2 P\), \(\Phi_1\) must vanish at some point of \(Y \setminus \{P\}\)); identically \(f_3 - \beta f_1 = \Phi_7(\Phi_7 \Phi_4 - \beta \Phi_1^2) = c_3\) forces \(c_3 = 0\). Then \(\Phi_4^2 = \alpha \Phi_1 \Phi_7\) and \(\Phi_7 \Phi_4 = \beta \Phi_1^2\) imply \(\Phi_4^3 = \alpha \beta \Phi_1^3\), so \(\operatorname{div}_0(\Phi_4) = \operatorname{div}_0(\Phi_1)\) and hence \(\mathcal L_4 \cong \mathcal L_1\), contradicting \(\mathcal L_3 \not\cong \mathcal O_Y\).

       If \(\operatorname{span}\{1, f_1, f_2, f_3\}\) contains any function of exact pole order \(k \in \{1, 2, 4\}\), then \(\langle k, 6, 27 \rangle \subset \Gamma_P(Y)\) has at most \(15 < 62\) gaps, contradiction. Since no \(u^5\)-term is present, the only remaining possibility is \(\dim_k \operatorname{span}\{1, f_1, f_2, f_3\} = 3\) with poles \(\{0, 3, 6\}\), i.e., there exists \(x_3 \in H^0(Y, \mathcal O_Y(3 P))\) of exact pole \(3 P\) such that \(f_1, f_2, f_3 \in \operatorname{span}_k\{1, x_3, x_3^2\}\). Then each \(\operatorname{div}_0(f_i)\) is a sum of two fibres of the degree-\(3\) morphism \(x_3 : Y \to \mathbf P^1\). Putting \(D_i = \operatorname{div}_0(\Phi_i)\) (\(\deg D_i = 2\)) and \(m_i(F) = \deg(D_i|_F) \in \{0, 1, 2\}\) on every fibre \(F\) of \(x_3\), the fibre-sum condition forces
       \[
         2 m_1(F) + m_7(F) \equiv 2 m_4(F) + m_1(F) \equiv 2 m_7(F) + m_4(F) \equiv 0 \pmod 3,
       \]
       which implies \(m_1(F) = m_4(F) = m_7(F)\) for every fibre \(F\) (since \(m_i(F) \in \{0, 1, 2\}\)). Consequently \(\operatorname{div}_0(f_1) = \operatorname{div}_0(f_2) = \operatorname{div}_0(f_3)\), forcing \(f_1, f_2, f_3\) to be scalar multiples of one another and contradicting \(\dim_k \operatorname{span}\{1, f_1, f_2, f_3\} \ge 3\).

   When \(A = C_{18}\) and \(d_0 = 5\), passing to \(Y_0/C_2 \xrightarrow{C_9} Y\) reduces directly to \(A = C_9, d_0 = 10\).

4. **\(A \in \{C_4, C_2^2, C_4 \times C_2, C_2^3\}\), \(d_0 = 5\) at \(q = 125\):**
   Here \(\exp(A) \mid 4\), so \(5 \equiv 125 \equiv 1 \pmod{\exp(A)}\), giving \(H = T\) and \(\Phi = T \cap (T + T)\). By Part 1 of [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), no two disjoint \(5\)-subsets of \(\mu_{123}\) sum to zero and at most two \(5\)-subsets share a sum. Consequently:
   - No \(a \in A\) can satisfy \(\chi(a) = -1\) for all \(\chi \in T\) (otherwise \(T_{g + a} = -T_g\), so \(T_g + T_{g + a} = 0\), a zero-sum \(10\)-subset);
   - The subgroup \(\langle T \rangle \le \widehat A\) has index \([\widehat A : \langle T \rangle] \le 2\) (otherwise \(T_g\) is constant on cosets of \(\langle T \rangle^\perp\) of size \(\ge 3\)).
   Now check each \(2\)-group:
   - **\(A = C_2^r\) (\(r \in \{2, 3\}\)):** Identifying \(\widehat A \cong \mathbf F_2^r\), the condition that no \(a\) has \(\chi(a) = -1\) on all of \(T\) means \(T \subset \mathbf F_2^r \setminus \{0\}\) is not contained in any affine hyperplane \(\{\langle a, x \rangle = 1\}\). Choose a minimal subset \(R \subseteq T\) not in any affine hyperplane; then \(R\) is a minimal odd-size linear dependence \(\sum_{i=1}^{2m+1} u_i = 0\) with \(2m\) linearly independent vectors. Since \(r \le 3\), \(2m = 2\), so \(T\) contains a triangle \(\{u, v, u + v\}\). Then \(u, v, u + v \in \Phi\), and \(\Phi_u^2\), \(\Phi_u \Phi_v \Phi_{u+v}\), \(\Phi_u (h_1)_u\) give \(\{4, 6, 27\} \subset \Gamma_P(Y)\) (\(15 < 62\) gaps).
   - **\(A = C_4\):** If \(2 \notin T\), then \(a = 2\) satisfies \(\chi(2) = -1\) for all \(\chi \in T \subseteq \{1, 3\}\), impossible; if \(T = \{2\}\), then \(a = 1\) satisfies \(\chi(1) = -1\) for all \(\chi \in T\), impossible. Thus \(2 \in T\) and at least one of \(1, 3\) lies in \(T\), so \(2 = 1 + 1 = 3 + 3 \in \Phi\). Then \(\Phi_2^2\) and \(\Phi_2 (h_1)_2\) give \(\{4, 27\} \subset \Gamma_P(Y)\), whose gap count is \(0 + 6 + 13 + 20 = 39 < 62\).
   - **\(A = C_4 \times C_2\):** Exhaustion of all \(88\) subsets \(T \subseteq \widehat{C_4 \times C_2} \setminus \{0\}\) with \([\widehat A : \langle T \rangle] \le 2\) and no \(a\) satisfying \(\chi(a) = -1\) on \(T\) splits into two exhaustive cases:
     - *Case 1 (\(84\) subsets):* \(\Phi = T \cap (T + T)\) contains an element \(w\) of order \(2\). Then \(\Phi_w^2\) and \(\Phi_w (h_1)_w\) give \(\{4, 27\} \subset \Gamma_P(Y)\) (\(39 < 62\) gaps).
     - *Case 2 (\(4\) subsets, one \(\operatorname{Aut}(C_4 \times C_2)\)-orbit):* Up to automorphism, \(T = \{u, v, w\}\) with \(u = (0, 1)\), \(v = (1, 0)\), \(w = (1, 1)\), giving \(\Phi = \{v, w\}\). Then \(\Phi_v^4\), \(\Phi_v^3 (h_1)_v\), \(\Phi_v^3 \Phi_w (h_1)_u\), and \(\Phi_v^2 (h_1)_v^2\) descend to \(k(Y)\) and place \(\{8, 31, 33, 54\} \subset \Gamma_P(Y)\), whose gap count is \(0 + 3 + 4 + 6 + 8 + 10 + 10 + 13 = 54 < 62\).

In every case the Weierstrass gap count at \(P\) is strictly less than \(g(Y) = 62\), contradiction.
