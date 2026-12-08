# Unconditional all-layer \(5\)-group ordinate descent at \(q = 125\) and all-\(s\) abelian top-step Roquette elimination via quadratic symmetric reduction

Let \(p \ge 5\) be prime, \(q = p^a \ge p^2\), \(k = \overline{\mathbf F}_p\), and \(R_q : y^2 = x^q - x\) (genus \((q - 1)/2\)).

## Statement

1. **Universal quadratic symmetric reduction for \(p\)-divisible top steps (arbitrary translation layer \(s\)).**
   Let \(Y\) be any smooth projective connected curve of genus \(g(Y) = (q - 1)/2\) over \(k\), let \(P \in Y(k)\), and let \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) be any single-point matched-fibre span (\(f^{-1}(P) = r^{-1}(\infty)\)) such that \(r^* dy = f^* \alpha\) descends to \(Y\) (automatic whenever \(P\) is subcanonical or \(\deg(f)\) is a \(p\)-power). Let \(Y' = Y(r^* y) \to Y\) be the ordinate cover of degree \(d'\), with arbitrary translation layer degree \(p^s = [k(Y)(r^* x, r^* y) : k(Y')] \mid q\) (\(0 \le s \le a\)). Suppose \(Y' \to Y\) factors through an intermediate curve \(Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{\deg m} Y\) with \(p \mid d_0\) (arbitrary monodromy on \(Y'/Y_0\) and \(Y_0/Y\)). Then:
   - There exists a formal uniformizer \(s_P \in \widehat{\mathcal O}_{Y, P}\) on \(Y\) with \(\alpha = d(-\frac{1}{2} s_P^{q-2})\); putting \(u = s_P^{-1}\) (invariant under the geometric Galois closure \(G\) of \(Y'/Y\)), every sheet of \(r^* y\) above \(P\) has the exact expansion \(r^* y = z_i u^q - \frac{1}{2} u^{-(q-2)} + O(u^{-q})\) with \(z_i \in \mu_{q-2}(k)\).
   - On \(Y_0\), \(e_1(Y'/Y_0) = \operatorname{Tr}_{Y'/Y_0}(r^* y) = h_1^p\) for a function \(h_1 \in k(Y_0)\) regular outside \(D_0 = (Y_0 \to Y)^{-1}(P)\) with local expansion \(h_1 = T_x^{1/p} u^{q/p} + O(u^{-q/p})\) at each \(x \in D_0\), where \(T_x = \sum_{z \in B_x} z\) is the sum of the \(d_0\) phases above \(x\).
   - The function
     \[
       F \;:=\; 2\, e_2(Y'/Y_0) - h_1^{2p} \;\in\; k(Y_0)
     \]
     depends only on \(r^* y\) (not on \(r^* x\)), is regular on \(Y_0 \setminus D_0\), and has exact local expansion
     \[
       F \;=\; -T_x^q u^{2q} + T_x u^2 + O(1) \qquad (x \in D_0).
     \]

2. **Telescoping Artin–Schreier collapse for cyclic \(C_p\) bottom steps and unconditional all-layer \(5\)-group ordinate descent at \(q = 125\).**
   Under the hypotheses of Part 1 with \(q = p^a \ge p^3\), suppose \(Y_0 \to Y\) is cyclic Galois of degree \(p\) (\(\operatorname{Gal}(Y_0/Y) \cong C_p\)). Then **every block sum \(T_x\) (\(x \in D_0\)) vanishes identically**: \(T_1 = \dots = T_p = 0\). Otherwise, applying \((\sigma - 1)^m\) (for the largest \(m \in \{0, \dots, p-2\}\) with \((\sigma - 1)^m(T^{1/p}) \ne 0\)) to \(h_1\) and \(F\) produces \(H \in k(Y)\) of exact pole \((q/p) P\) and an Artin–Schreier generator whose telescoping \(p\)-power sum cancels \(H^2\) down to exact pole \(2 P\) on \(Y\), forcing \(\langle 2, q/p \rangle \subset \Gamma_P(Y)\) with at most \((q/p - 1)/2 < (q - 1)/2 = g(Y)\) gaps, contradiction.

   Consequently (for **every** translation layer \(s \in \{0, 1, \dots, a\}\), arbitrary monodromy on \(Y'/Y_0\), and zero Bolza hypothesis on \(Y\)):
   - **Complete \(5\)-group ordinate descent at \(q = 125\) (computation-free):** For any smooth projective connected curve \(Y\) of genus \(62\) over \(\overline{\mathbf F}_5\) and any single-point matched-fibre span \(Y \xleftarrow{f} W \xrightarrow{r} R_{125}\) whose geometric Galois closure \(Z/Y\) is a finite \(5\)-group of arbitrary degree \(5^r\) (no subcanonical assumption needed), **\(d' = 1\)** (\(r^* y \in k(Y)\)), so \(W_0 = Y(r^* x, r^* y) \to Y\) is an actual pure \(\mathbf F_{125}\)-translation cover of degree \(5^s \in \{1, 5, 25, 125\}\).
   - **All-\(q\) exclusion of \(d' = 25\) with \(C_5\) bottom step (computation-free):** For every \(q = 5^a \ge 125\), no single-point matched-fibre span has \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{C_5} Y\) (\(d' = 25\), arbitrary monodromy on \(Y'/Y_0\), all \(s \in \{0, \dots, a\}\)).
   - **Exclusion of \(d' = 50\) with \(C_5\) bottom step at \(q = 125\):** No single-point matched-fibre span at \(q = 125\) has \(Y' \xrightarrow{\deg 10} Y_0 \xrightarrow{C_5} Y\) (\(d' = 50\), arbitrary monodromy on \(Y'/Y_0\), all \(s \in \{0, 1, 2, 3\}\); in particular eliminating \(A = C_{10}\)).

3. **All-layer abelian eigencomponent pole-drop and elimination of low-degree, Frobenius-locked, and \(C_9 / C_{18}\) abelian bottom steps.**
   Under the hypotheses of Part 1 with \(p = 5\) and \(Y_0/Y\) finite étale abelian with Galois group \(A = \operatorname{Gal}(Y_0/Y)\) of order \(m\) (\(5 \nmid m\)), let \(v_\chi = \sum_{g \in A} \chi(g) T_g\) for \(\chi \in \widehat A\) and \(T = \{\chi \in \widehat A \setminus \{1\} : v_\chi \ne 0\}\). For every \(\chi \in T\) such that either \(\chi^{1/q} \notin T\) or \(\chi \in T \cdot T\), canceling the \(u^{2q}\) pole between \(F_\chi\) and \((h_1)_{\psi_1^{1/5}}^5 (h_1)_{\psi_2^{1/5}}^5\) yields a nonzero section \(\Phi_\chi = v_\chi u^2 + O(1) \in H^0(Y, \mathcal L_\chi(2 P))\), alongside \((h_1)_{\psi^{1/5}} = v_\psi^{1/5} u^{q/5} + O(u^{-q/5}) \in H^0(Y, \mathcal L_{\psi^{1/5}}((q/5) P))\) for every \(\psi \in T\). Moreover, at \(q = 125\), \(T_g \in \mathbf F_{5^{20}}\) forces \(T\) to be closed under \(\chi \mapsto \chi^{5^{20}}\). Consequently (for **all** translation layers \(s\) and **arbitrary** monodromy on \(Y'/Y_0\)):
   - **\(A = C_3\), \(d_0 = 5\) (\(d' = 15\)) for all odd \(a \ge 3\) (\(q = 5^a \ge 125\), computation-free):** Impossible (\(\langle 4, 6, q/5 + 2 \rangle \subset \Gamma_P(Y)\) has \((q/5 + 5)/2 < (q - 1)/2\) gaps).
   - **\(A = C_3\), \(d_0 = 10\) (\(d' = 30\)) at \(q = 125\):** Impossible (eliminating in particular \(A = C_6\) for \(d_0 = 5\)).
   - **\(A \in \{C_7, C_9, C_{17}, C_{19}, C_{23}\}\), \(d_0 = 5\) (\(d' \in \{35, 45, 85, 95, 115\}\)) at \(q = 125\) (computation-free):** Impossible via \(\operatorname{Frob}_{5^{20}}\)-orbit symmetry (and for \(C_9\) on the lone residual orbit \(T = \{1, 4, 7\}\), a trigonal fibre-multiplicity obstruction on \(\Phi_1^2 \Phi_7, \Phi_4^2 \Phi_1, \Phi_7^2 \Phi_4 \in H^0(Y, \mathcal O_Y(6 P))\)). The same arguments hold verbatim for \(d_0 = 10\) at \(A \in \{C_7, C_9\}\) (\(d' \in \{70, 90\}\)), eliminating \(A \in \{C_{14}, C_{18}\}\) for \(d_0 = 5\).
   - **\(A \in \{C_4, C_2^2, C_4 \times C_2, C_2^3\}\), \(d_0 = 5\) (\(d' \in \{20, 40\}\)) at \(q = 125\):** Impossible.

   Combining Parts 2 and 3 with [zero-sum \(\mu_{123}\) obstructions](mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), at \(q = 125\) **no** single-point matched-fibre span (arbitrary \(s \in \{0, 1, 2, 3\}\), arbitrary monodromy on \(Y'/Y_0\)) admits a factorization \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{A} Y\) with \(A\) abelian for any \(|A| \le 7\) (\(d' \in \{5, 10, 15, 20, 25, 30, 35\}\)), nor for \(A \in \{C_4 \times C_2, C_2^3, C_9, C_{10}, C_{14}, C_{17}, C_{18}, C_{19}, C_{23}\}\) (\(d' \in \{40, 45, 50, 70, 85, 90, 95, 115\}\)).

## Scope

Parts 1, 2(a)–(b), 3(\(C_3\) at \(d_0 = 5\)), and 3(\(C_7, C_9, C_{17}, C_{19}, C_{23}\) at \(d_0 = 5\)) are purely conceptual and require zero computer computation. The remaining \(d_0 = 10\) and \(2\)-group exclusions at \(q = 125\) depend only on Part 1 of [zero-sum \(\mu_{123}\) obstructions](mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md) (empty zero-sum \(10\)-subsets and max multiplicity \(\le 2\) of equal \(5\)-subset sums in \(\mu_{123}\)). Every formal Laurent-series cancellation and finite-group case check was independently verified in Sage/Python. No hypothesis is placed on \(Y\) beyond \(g(Y) = (q - 1)/2\) and the stated matched-fibre and descent hypotheses, and no hypothesis is placed on \(s\) or on the Galois structure of \(Y'/Y_0\).

[Proof](../../Proofs/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md)
