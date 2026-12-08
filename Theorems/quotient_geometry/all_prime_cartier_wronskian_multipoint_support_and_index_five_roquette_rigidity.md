# All-prime Cartier–Wronskian obstruction for \(w^2 = P(z)^p - z\), multi-point Roquette phase-sum exclusions, and index-five ordinate rigidity

Let \(p \ge 5\) be a prime, \(k = \overline{\mathbf F}_p\), \(q = p^a \ge p^2\) (\(a \ge 2\)), and \(R_q : y^2 = x^q - x\).

## Statement

1. **Exact Cartier kernel, linear-jet rigidity, and universal nonexistence of direct étale maps from \(w^2 = P(z)^p - z\) to superspecial hyperelliptic curves of genus \((p - 1)/2\).**
   - Let \(m \ge 3\) be any odd integer and let \(Y : w^2 = P(z)^p - z\) be any smooth hyperelliptic curve over \(k\) with \(\deg P(z) = m\) (so \(g(Y) = (pm - 1)/2\)). Then the Cartier kernel on \(H^0(Y, \Omega^1_Y)\) is independent of \(P(z)\) and equals
     \[
       \ker(\mathcal C_p) \;=\; \left\{ Q(z)\,\frac{dz}{w} \;:\; Q(z) \in \bigoplus_{r=0}^{(p-3)/2} z^r k[z^p], \;\; \deg Q \le \frac{pm - 3}{2} \right\},
       \qquad
       a(Y) \;=\; \frac{(p - 1)(m + 1)}{4}.
     \]
   - **Linear-jet rigidity lemma:** Let \(V = \bigoplus_{r=0}^{(p-3)/2} z^r k[z^p] \subset k[z]\). If polynomials \(A, C \in k[z]\) with \(A' C - A C' \ne 0\) satisfy \(A(z)^j C(z)^{(p-3)/2 - j} \in V\) for all \(0 \le j \le (p - 3)/2\), then \(A(z), C(z) \in k[z^p] + z k[z^p]\), and hence the Wronskian \(A' C - A C' = H(z)^p\) is a \(p\)-th power in \(k[z]\).
   - **Universal étale exclusion:** For every prime \(p \ge 5\), every odd integer \(m \ge 3\), and every superspecial hyperelliptic curve \(X\) of genus \((p - 1)/2\) over \(k\) (in particular \(X = R_p : y^2 = x^p - x\)), there is **no** connected finite étale morphism \(\pi : Y \to X\): any such map forces \(\deg(H) = \frac{2(m - 1)}{p - 3} > 0\), producing a root \(z_0\) of order at least \(p\) for the induced map \(\mathbf P^1_z \to \mathbf P^1_x\) and hence ramification index at least \((p + 1)/2 \ge 3\) on \(\pi\).
   - **All-prime elimination of prime-to-\(p\) Roquette ordinates:** Whenever \((p - 3) \mid (q - 3)\), let \(\pi : Y \to X\) be **any** connected finite étale cover of degree \((q - 3)/(p - 3)\) of a superspecial hyperelliptic curve \(X\) of genus \((p - 1)/2\) (in particular \(X = R_p\)), and let \(P \in Y(k)\) be any subcanonical point (\(\omega_Y \cong \mathcal O_Y((q - 3)P)\)). Then every matched-fibre span \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) (\(f^{-1}(P) = r^{-1}(\infty)\)) of arbitrary degree and monodromy whose ordinate degree \(d' = [k(Y)(r^* y) : k(Y)]\) satisfies \(p \nmid d'\) is unconditionally replaced by an actual smooth projective connected pure \(\mathbf F_q\)-translation cover \(\widetilde W^\circ \to Y\) of degree \(p^{s'} \mid q\) with \(d' = 1\).

2. **Four-phase non-cancellation, multi-point phase-sum support bounds for \(p \mid d'\), and multi-point prime-to-\(p\) additive replacement.**
   - **Small-phase non-cancellation:** For every prime \(p \ge 5\) and \(q = p^a \ge p\), no two and no four elements of \(\mu_{q-2}(k)\) sum to zero in \(k\). Three elements of \(\mu_{q-2}(k)\) sum to zero if and only if \(3 \mid (q - 2)\) and they form a scalar multiple \(\lambda\{1, \omega, \omega^2\}\) of the cube roots of unity.
   - **Multi-point non-singleton and constant-ratio exclusions for \(p \mid d'\):** Let \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) be any matched-fibre span with \(f^{-1}(D) = r^{-1}(\infty)\) (\(|D| = m \ge 1\)), \(r^* dy = f^* \alpha\) descending to \(Y\) (automatic when \(\omega_Y \cong \mathcal O_Y((q - 3)D)\)), and \(p \mid d'\) (with arbitrary translation layer \(p^s \mid q\), \(0 \le s \le a\)). Let \(E = \{Q \in D : S_Q \ne 0\}\) be the support of nonzero local phase sums \(S_Q = \sum_{i=1}^{d'} z_{i, Q}\). Then:
     - \(|E| \ne 1\) unconditionally;
     - if \(S_Q^{q-2}\) is constant across \(E\), then \(|E| \ge (p + 3)/2\) (at \(p = 5\), \(|E| \ge 4\), ruling out \(|E| \in \{1, 2, 3\}\) for all \(s \ge 0\) and all \(q = p^a \ge p^2\)).
   - **Multi-point prime-to-\(p\) additive replacement:** Under the same matched-fibre hypotheses with \(p \nmid d'\) and \(d' > 1\), put \(c_\Phi(Q) = S_Q^q - \frac{1}{d'} S_Q^2\) for \(Q \in D\). If \(c_\Phi(Q) = 0\) and \(S_Q \ne 0\) for every \(Q \in D\) (where \(S_Q \ne 0\) is automatic for \(d' \in \{2, 4\}\), and for \(d' = 3\) when \(3 \nmid (q - 2)\)), then \((W, r)\) is replaced by an actual smooth projective connected finite étale pure \(\mathbf F_q\)-translation cover \(\tilde f : \widetilde W^\circ \to Y\) of degree \(p^{s'} \mid q\) with \(\tilde f^{-1}(D) = \tilde r^{-1}(\infty)\) and \(\tilde r^* y \in k(Y)\) (\(d' = 1\)). Conversely, if \(m \ge 2\), \(c_\Phi(Q) \ne 0\) for some \(Q \in D\), and \(S_Q^{q-2}\) is constant on \(E\), then \(|E| \ne 1\).

3. **Unconditional obstructions for the remaining \(5 \mid d'\) single-point spans at \(p = 5\).**
   Let \(p = 5\), \(q = 5^a \ge 25\), \(D = \{P\}\) subcanonical on \(Y\), and suppose a matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) has \(5 \mid d'\) with ordinate field \(k(Y') = k(Y)(r^* y)\) and translation layer \(W_0 \to Y'\) of degree \(5^s \mid q\).
   - If \(s = 0\) (\(r^* x \in k(Y')\)) and \(Y' \to Y\) factors through a degree-\(5\) top step \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg k} Y\) with \(k \in \{1, 2\}\) (for any \(q = 5^a \ge 25\)) or \(k = 3\) (for \(q = 125\)), **no such span exists** (in particular ruling out all \(s = 0\) covers with \(d' \in \{10, 15\}\) admitting an index-\(5\) subcover).
   - For arbitrary \(s \in \{0, 1, \dots, a\}\), if \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg 2} Y\) (\(d' = 10\)) and \(\mathcal L_\tau \in J_Y[2] \setminus \{0\}\) defines \(Y_0/Y\), then \(h^0(Y, \mathcal L_\tau((q/5)P)) \ge 1\) (yielding \(h_0^2 \in k(Y)\) with exact pole divisor \((2q/5)P\) and even zero divisor, hence \(\operatorname{gon}(Y) \le 2q/5\)); and if \(s = 1\), also \(h^0(Y, \mathcal L_\tau(10P)) \ge 1\) with \(\operatorname{gon}(Y) \le 20\).
   - For arbitrary \(s \in \{0, 1, \dots, a\}\) and odd \(a \ge 3\) (so \(3 \mid (q - 2)\), in particular \(q = 125\)), if \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{C_3} Y\) (\(d' = 15\)) with \(Y_0/Y\) cyclic cubic, then both nontrivial \(C_3\)-eigencomponents of \(\operatorname{Tr}_{Y'/Y_0}(r^* y)\) are nonzero (so \(h^0(Y, \mathcal L_\psi((q/5)P)) \ge 1\) for **both** nontrivial characters \(\psi\) of \(C_3\)).

## Scope

Purely conceptual over \(k = \overline{\mathbf F}_p\) for every prime \(p \ge 5\) and every \(q = p^a \ge p^2\) (with Part 3 specialized to \(p = 5\)), with zero assumptions on \(Y\), \(\deg(f)\), or monodromy \(G\) beyond the stated matched-fibre and subcanonical hypotheses. Exact Cartier kernel and small-phase identities were additionally spot-checked in Sage across \(p \in \{5, 7, 11\}\) and odd \(m \in \{3, 5, 7\}\).

[Proof](../../Proofs/quotient_geometry/all_prime_cartier_wronskian_multipoint_support_and_index_five_roquette_rigidity.md)
