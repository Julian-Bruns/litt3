# Proof by cancellation in a fixed character

Use the [hypotheses of the statement](../../Theorems/quotient_geometry/recursive_pole_cancellation_and_the_distinct_phase_group_tests.md). Every application of the disjoint-subset or finite support tests here assumes pairwise distinct phases for the ordinate conjugates. The finite computations cited by experiment number describe the original enumerations. Their temporary file paths are not part of this library.

## 1. Zero-\(u^1\)-term lemma, recursive \(\Phi\)-closure, and global \(p\)-th root factorization

By Part 1 of [quadratic trace formula](../../Theorems/quotient_geometry/quadratic_traces_and_character_orders_over_a_marked_roquette_point.md), on \(Y_0\) with formal parameter \(u = s_P^{-1}\) pulled back from \(Y\), we have at every \(x \in D_0 = (Y_0 \to Y)^{-1}(P)\):
\[
  h_1 \;=\; T_x^{1/p} u^{q/p} + O(u^{-q/p}),
  \qquad
  F \;:=\; 2 e_2(Y'/Y_0) - h_1^{2p} \;=\; -T_x^q u^{2q} + T_x u^2 + O(1).
\]
In particular, taking \(A\)-eigencomponents yields for every \(\psi \in T\) and \(\chi \in \widehat A \setminus \{1\}\):
\[
  H_{\psi^{1/p}} \;=\; (h_1)_{\psi^{1/p}} \;=\; v_\psi^{1/p} u^{q/p} + O(u^{-q/p}) \;\in\; H^0\bigl(Y, \mathcal L_{\psi^{1/p}}((q/p) P)\bigr),
\]
\[
  F_\chi \;=\; -v_{\chi^{1/q}}^q u^{2q} + v_\chi u^2 + O(1) \;\in\; H^0\bigl(Y, \mathcal L_\chi(2q P)\bigr).
\]
Notice that \(F_\chi\) has **no \(u^1\)-term** (its error term after \(v_\chi u^2\) is \(O(1)\)), and for any \(\psi_1, \psi_2 \in T\),
\[
  H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p \;=\; \bigl(v_{\psi_1} u^q + O(u^{-q})\bigr)\bigl(v_{\psi_2} u^q + O(u^{-q})\bigr) \;=\; v_{\psi_1} v_{\psi_2} u^{2q} + O(1)
\]
likewise has **no intermediate terms between \(u^{2q}\) and \(O(1)\)**, hence no \(u^1\)-term.

We prove by induction on the stage of construction of \(\Phi_\chi \in H^0(Y, \mathcal L_\chi(2 P))\) that every \(\Phi_\chi\) satisfies \(\Phi_\chi = v_\chi u^2 + 0 \cdot u + O(1)\):
- **Base stage:** If \(\chi^{1/q} \notin T\), then \(\Phi_\chi = F_\chi = v_\chi u^2 + O(1)\) has zero \(u^1\)-coefficient. If \(\chi = \psi_1 \psi_2 \in T \cdot T\), then \(\Phi_\chi = F_\chi + \frac{v_{\chi^{1/q}}^q}{v_{\psi_1} v_{\psi_2}} H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p = v_\chi u^2 + O(1)\) again has zero \(u^1\)-coefficient.
- **Inductive step (recursive \(\Phi\)-closure):** Suppose \(\eta \in \Phi\) already satisfies \(\Phi_\eta = v_\eta u^2 + O(1)\) (with zero \(u^1\)-term). Raising to the \(q\)-th power in characteristic \(p\) gives
  \[
    \Phi_\eta^q \;=\; \bigl(v_\eta u^2 + O(1)\bigr)^q \;=\; v_\eta^q u^{2q} + O(1) \;\in\; H^0\bigl(Y, \mathcal L_{\eta^q}(2q P)\bigr),
  \]
  which has **zero \(u^q\)-term and zero \(u^1\)-term**. Therefore, for \(\chi := \eta^q \in \widehat A \setminus \{1\}\),
  \[
    F_\chi + \Phi_\eta^q \;=\; \bigl(-v_\eta^q u^{2q} + v_\chi u^2 + O(1)\bigr) + \bigl(v_\eta^q u^{2q} + O(1)\bigr) \;=\; v_\chi u^2 + O(1) \;\in\; H^0\bigl(Y, \mathcal L_\chi(2 P)\bigr)
  \]
  also has zero \(u^1\)-coefficient.
  - If \(\chi \in T\) (\(v_\chi \ne 0\)), this produces \(\Phi_\chi := F_\chi + \Phi_{\chi^{1/q}}^q \in H^0(Y, \mathcal L_\chi(2 P))\) with exact pole \(2 P\) and zero \(u^1\)-term, proving recursive \(\Phi\)-closure.
  - If \(\chi \notin T\) (\(v_\chi = 0\)) and \(\chi \ne 1\), then \(F_\chi + \Phi_{\chi^{1/q}}^q = O(1)\) lies in \(H^0(Y, \mathcal L_\chi) = 0\) (as \(\mathcal L_\chi \not\cong \mathcal O_Y\) is a nontrivial torsion line bundle of degree \(0\)), proving the global identity \(F_\chi = -\Phi_{\chi^{1/q}}^q\) on \(Y\).
  - If moreover \(\chi = \psi_1 \psi_2\) for some \(\psi_1, \psi_2 \in T\), then \(F_\chi + \frac{v_{\chi^{1/q}}^q}{v_{\psi_1} v_{\psi_2}} H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p = O(1) \in H^0(Y, \mathcal L_\chi) = 0\), so \(F_\chi = -\frac{v_{\chi^{1/q}}^q}{v_{\psi_1} v_{\psi_2}} H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p\). Equating with \(F_\chi = -\Phi_{\chi^{1/q}}^q\) yields \(\Phi_{\chi^{1/q}}^q = \frac{v_{\chi^{1/q}}^q}{v_{\psi_1} v_{\psi_2}} H_{\psi_1^{1/p}}^p H_{\psi_2^{1/p}}^p\) as global sections of \(\mathcal L_\chi(2q P)\). Taking \(p\)-th roots in \(k(Y_0)\) gives
    \[
      \Phi_{\chi^{1/q}}^{q/p} \;=\; c \, H_{\psi_1^{1/p}} \, H_{\psi_2^{1/p}} \qquad \Bigl(c := \bigl(v_{\chi^{1/q}}^q / (v_{\psi_1} v_{\psi_2})\bigr)^{1/p} \in k^\times\Bigr),
    \]
    and comparing zero divisors yields \(\operatorname{div}_0(H_{\psi_1^{1/p}}) + \operatorname{div}_0(H_{\psi_2^{1/p}}) = \frac{q}{p} \operatorname{div}_0(\Phi_{\chi^{1/q}})\).

## 2. Abelian bottom steps with distinct phases

Distinctness gives \(5|A|\le123\). The residue of a function times \(\alpha\) excludes a sole pole of order 123 at \(P\). Parts 3 and 4 of the [character-order theorem](quadratic_traces_and_character_orders_over_a_marked_roquette_point.md) apply to the prime-to-five part of \(A\). They exclude all groups of orders
\[
 1,2,3,4,5,6,7,9,10,14,15,17,18,19,20,21,23
\]
and the two noncyclic groups of order eight. There are 23 such groups, counting two each at \(4,9,18,20\). This leaves fourteen groups.

For any prime-to-\(5\) abelian group \(A\) of order \(n \le 24\) with \(d_0 = 5\), the Fourier support \(T \subseteq \widehat A \setminus \{1\}\) is a nonempty union of \(\langle \times 5^{20} \rangle\)-orbits satisfying two exact \(d_0 = 5\) filters from [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md):
- **(F1)** \(|\{h \in A : \chi(h) = 1 \ \forall \chi \in T\}| \le 2\) (otherwise at least \(3\) distinct \(g \in A\) share the same \(5\)-element phase sum \(T_g\), contradicting that no \(3\) disjoint \(5\)-subsets of \(\mu_{123}\) share a sum);
- **(F2)** no \(h \in A \setminus \{0\}\) satisfies \(\chi(h) = -1\) for all \(\chi \in T\) (otherwise \(T_{g+h} = -T_g\), so \(B_g \cup B_{g+h}\) is a \(10\)-element zero-sum subset of \(\mu_{123}\)).

Start with characters \(\chi\in T\) for which \(\chi/q\notin T\) or \(\chi\in T+T\), then close under multiplication by \(q\) inside \(T\). For each resulting \(\Phi\), take the additive semigroup generated by \((2,\chi)_{\chi\in\Phi}\) and \((25,\psi/5)_{\psi\in T}\) in \(\mathbf N\times\widehat A\). Discard \(T\) if its trivial-character slice contains 123 or has fewer than 62 gaps. This is a finite test. For instance, for each residue modulo the pole order of one invariant generator product, keep the shortest path to each character using these steps. The remaining finite enumerations here use the reported support counts for the three cyclic groups.

**Sharp rigidity on \(C_8\) (\(d' = 40\)):**
The exhaustive check leaves only the \(4\) supports \(T = \{u, 4\}\) (\(u \in (\mathbf Z/8\mathbf Z)^\times\)), forming one \(\operatorname{Aut}(C_8)\)-orbit represented by \(T = \{1, 4\}\). Here \(1/125 \equiv 5 \notin T \implies \Phi = \{1\}\), and \(H = \{4, 5\}\). Applying Part 1 to \(\chi = 5 \notin T\) (which satisfies \(\chi^{1/125} = 1 \in \Phi\) and \(\chi = 1 + 4 \in T + T\)) gives the exact global factorization
\[
  \Phi_1^{25} \;=\; c \, H_4 H_5 \qquad (c \in k^\times),
\]
hence \(\operatorname{div}_0(H_4) + \operatorname{div}_0(H_5) = 25 \operatorname{div}_0(\Phi_1)\). Write \(\operatorname{div}_0(\Phi_1) = Q_1 + Q_2\) (allowing \(Q_1 = Q_2\)).
- If \(Q_1 = Q_2\), then \(\operatorname{div}_0(\Phi_1) = 2 Q_1\) and \(\operatorname{div}_0(H_4) = 25 Q_1\). The rational function \(f := \Phi_1^{124} H_4^{-5}\) has character \(124 \cdot 1 - 5 \cdot 4 = 104 \equiv 0 \pmod 8\) (so \(f \in k(Y)\)), exact pole order \(2 \cdot 124 - 25 \cdot 5 = 123\) at \(P\), and zero order \(248 - 125 = 123 \ge 0\) at \(Q_1\), placing \(123 \in \Gamma_P(Y)\), contradiction.
- Hence \(Q_1 \ne Q_2\), and \(\operatorname{div}_0(H_4) = a Q_1 + (25 - a) Q_2\), \(\operatorname{div}_0(H_5) = (25 - a) Q_1 + a Q_2\) for some \(0 \le a \le 25\). If \(1 \le a \le 24\), the same rational function \(f = \Phi_1^{124} H_4^{-5} \in k(Y)\) has \(\operatorname{ord}_{Q_1}(f) = 124 - 5a \ge 4 > 0\) and \(\operatorname{ord}_{Q_2}(f) = 124 - 5(25 - a) = 5a - 1 \ge 4 > 0\), so \(f\) is regular on \(Y \setminus \{P\}\) with exact pole divisor \(123 P\), contradicting \(123 \notin \Gamma_P(Y)\).
- Therefore \(a \in \{0, 25\}\); relabeling \(Q_1 \leftrightarrow Q_2\) gives \(\operatorname{div}(H_4) = 25 Q_2 - 25 P\) and \(\operatorname{div}(H_5) = 25 Q_1 - 25 P\). Since \(H_4^2 \in k(Y)\) has divisor \(50 Q_2 - 50 P\), its logarithmic differential \(\omega := \frac{d H_4}{H_4} = \frac{1}{2} \frac{d(H_4^2)}{H_4^2}\) descends to \(Y\), has zero poles everywhere (as every valuation of \(H_4^2\) is divisible by \(5\)), and satisfies \(\mathcal C_5(\omega) = \omega\). Moreover \(\omega \ne 0\): if \(d H_4 = 0\), then \(H_4 = g^5\) for some \(g \in H^0(Y, \mathcal L_4(5 P))\), whence \(\Phi_1^4 g^{23} \in k(Y)\) (character \(4 + 23 \cdot 4 = 96 \equiv 0 \pmod 8\)) has exact pole \((8 + 115) P = 123 P\), contradiction. Finally, since \(H_4 = v_4^{1/5} s_P^{-25}(1 + O(s_P^{50}))\) and \(d(s_P^{-25}) = d(s_P^{50}) = 0\) in characteristic \(5\), we have \(\operatorname{ord}_P(d(1 + O(s_P^{50}))) \ge 50\) and hence \(\operatorname{ord}_P(\omega) \ge 50\).

**Sharp rigidity on \(C_{11}\) (\(d' = 55\)) and \(C_{22}\) (\(d' = 110\)):**
Exhaustive enumeration leaves exactly \(10\) supports on \(C_{11}\) (the \(10\) singletons \(T = \{a\}\), \(a \in (\mathbf Z/11\mathbf Z)^\times\)) and \(20\) supports on \(C_{22} \cong C_{11} \times C_2\): the \(10\) supports \(T = \{(a, 0), (a, 1)\}\) (one \(\operatorname{Aut}(C_{22})\)-orbit) and the \(10\) kernel-\(2\) singletons \(T = \{(a, 0)\}\). On \(T = \{(a, 0)\}\), every \(T_{(g, 0)} = T_{(g, 1)} = c \zeta_{11}^{-ag}\) (\(g \in C_{11}\)) occurs twice among the \(22\) disjoint \(5\)-subset sums, so all \(11\) distinct values \(c \zeta_{11}^{-ag}\) must lie in the unique \((\mathbf Z/123\mathbf Z \rtimes \langle \times 5 \rangle)\)-orbit of the equal-sum \(5\)-subset value \(S_0 = \sum_{b \in \{0,1,10,93,108\}} \zeta^b \in \mathbf F_{5^{20}}^\times\) from [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). Direct computation in \(\mathbf F_{5^{20}}\) gives \(\operatorname{ord}(S_0) = 2706 = 2 \cdot 3 \cdot 11 \cdot 41\), so \(S_0^{123}\) has exact order \(22\); because \(\operatorname{ord}_{22}(5) = 5\), the \(123\)-rd powers \((\zeta^k S_0^{5^r})^{123} = (S_0^{123})^{5^r}\) take only \(5\) distinct values, whereas \((c \zeta_{11}^{-ag})^{123} = c^{123} \zeta_{11}^{-2ag}\) takes \(11 > 5\) distinct values, contradiction!

## 3. Nonabelian steps with distinct phases

1. **Elimination of \(G_0 = D_4\) (\(m = 4, d' = 20\)) at \(q = 125\):**
   Realize \(D_4 = \langle r, s \rangle \le S_4\) with \(r = (1, 2, 3, 4)\), \(s = (2, 4)\) stabilizing \(1\), so \(Y_0 = \langle s \rangle \backslash \widetilde Y_0\) and \(Y_1 = \langle r^2, s \rangle \backslash \widetilde Y_0 \xrightarrow{C_2} Y\) is the unique quadratic intermediate curve (with character \(\chi_1\)). Identify \(\widetilde D_0\) with \(D_4\) via left action; then \(\tilde h_1(g) = t_{g(1)}^{1/5} u^{25} + O(u^{-25})\) where \(t_1, t_2, t_3, t_4\) are the four \(5\)-element phase block sums (\(t_1 + t_2 + t_3 + t_4 = 0\)). On \(Y_1 / Y\), \(T_1 := t_1 + t_3 = -(t_2 + t_4)\) is a \(10\)-element phase sum, hence nonzero by [zero-sum \(\mu_{123}\) obstructions](../../Theorems/quotient_geometry/zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). Applying Part 1 of [quadratic trace formula](../../Theorems/quotient_geometry/quadratic_traces_and_character_orders_over_a_marked_roquette_point.md) to \(Y' \xrightarrow{10} Y_1 \xrightarrow{C_2} Y\) gives
   \[
     H_{\chi_1} \;=\; (2 T_1)^{1/5} u^{25} + O(u^{-25}) \;\in\; H^0(Y, \mathcal L_{\chi_1}(25 P)),
     \qquad
     F_{\chi_1} \;=\; -2 T_1^{125} u^{250} + 2 T_1 u^2 + O(1) \;\in\; H^0(Y, \mathcal L_{\chi_1}(250 P)).
   \]
   Since \(r^2\) is central in \(D_4\), \(u_1 := \tilde h_1 - (r^2)^* \tilde h_1\) is \(s\)-invariant (hence descends to \(Y_0\)) and satisfies \((r^2)^* u_1 = -u_1\); its leading coefficient at \(g \in D_4\) is \((t_{g(1)} - t_{g(3)})^{1/5} u^{25}\). Thus \(u_1^{10} \in k(Y_1)\) is \(\langle r^2, s \rangle\)-invariant, with leading term \((t_1 - t_3)^2 u^{250} + O(1)\) at \(P_1 \in Y_1\) and \((t_2 - t_4)^2 u^{250} + O(1)\) at \(P_2 \in Y_1\). Its \(\chi_1\)-eigencomponent \((u_1^{10})_{\chi_1} \in H^0(Y, \mathcal L_{\chi_1}(250 P))\) has leading coefficient
   \[
     (t_1 - t_3)^2 - (t_2 - t_4)^2 \;=\; (t_1 - t_3 - t_2 + t_4)(t_1 - t_3 + t_2 - t_4) \;=\; 4 (t_1 + t_4)(t_1 + t_2) \;=\; -(t_2 + t_3)(t_1 + t_2)
   \]
   using \(t_1 + t_2 + t_3 + t_4 = 0\). Because no \(10\)-element subset of \(\mu_{123}\) sums to \(0\), both \(t_1 + t_2 \ne 0\) and \(t_2 + t_3 \ne 0\), so \((u_1^{10})_{\chi_1}\) has nonzero \(u^{250}\)-coefficient! Canceling the \(u^{250}\)-pole of \(F_{\chi_1}\) against \((u_1^{10})_{\chi_1}\) produces \(\Phi_{\chi_1} = 2 T_1 u^2 + O(1) \in H^0(Y, \mathcal L_{\chi_1}(2 P))\). Then \(\Phi_{\chi_1}^2 \in k(Y)\) (exact pole \(4 P\)) and \(\Phi_{\chi_1} H_{\chi_1} \in k(Y)\) (exact pole \(27 P\)) place \(\langle 4, 27 \rangle \subset \Gamma_P(Y)\), leaving at most \(\frac{3 \cdot 26}{2} = 39 < 62\) gaps, contradiction.

2. **Elimination of \(G_0 \in \{A_4, C_2 \times A_4\}\) of degree \(m = 6\) (\(d' = 30\)) at \(q = 125\):**
   Both actions have a normal subgroup of index three, respectively \(V_4\) and \(C_2\times V_4\), containing a point stabilizer since that stabilizer is a 2-group. This gives a cyclic quotient of degree three with top degree ten. Apply Part 4 of the [character-order theorem](quadratic_traces_and_character_orders_over_a_marked_roquette_point.md).

3. **Elimination of \(G_0 = S_3\) (\(m = 3, d' = 15\)) on the \(\mu_3\)-coset and aligned loci (all odd \(a \ge 3\)):**
   Let \(\widetilde Y_0 \xrightarrow{C_3} Y_2 \xrightarrow{C_2} Y\) be the Galois closure of \(Y_0 \to Y\), with \(\operatorname{Gal}(\widetilde Y_0/Y) = \langle r, s \mid r^3 = s^2 = 1, srs = r^{-1} \rangle\), \(D_2 = \{P_1, P_2\} = (Y_2 \to Y)^{-1}(P)\), and nonzero \(5\)-sums \(T_0, T_1, T_2\) (\(T_0 + T_1 + T_2 = 0\)). Put \(v_\omega = T_0 + \omega T_1 + \omega^2 T_2\) and \(v_{\omega^2} = T_0 + \omega^2 T_1 + \omega T_2\). Since \(a\) is odd, \(q \equiv 2 \pmod 3\), so \(H_\omega := (h_1)_\omega \in H^0(Y_2, \mathcal L_\omega((q/5) D_2))\) and \(F_\omega \in H^0(Y_2, \mathcal L_\omega(2q D_2))\) satisfy:
   - at \(P_1\): \(H_\omega = v_{\omega^2}^{1/5} u^{q/5} + O(u^{-q/5})\), \(F_\omega = -v_{\omega^2}^q u^{2q} + v_\omega u^2 + O(1)\);
   - at \(P_2\) (where \(s\) swaps \(v_\omega \leftrightarrow v_{\omega^2}\)): \(H_\omega = v_\omega^{1/5} u^{q/5} + O(u^{-q/5})\), \(F_\omega = -v_\omega^q u^{2q} + v_{\omega^2} u^2 + O(1)\);
   and \(H_{\omega^2} = s^*(H_\omega)\), \(F_{\omega^2} = s^*(F_\omega)\). Also \(H_\omega^{10}\) has character \(\omega^{10} = \omega\) and expansion \(v_{\omega^2}^2 u^{2q} + O(1)\) at \(P_1\) and \(v_\omega^2 u^{2q} + O(1)\) at \(P_2\).
   - **\(\mu_3\)-coset locus (\(v_\omega = 0\), symmetrically \(v_{\omega^2} = 0\)):** Then \(v_{\omega^2} = 3 T_0 \ne 0\), and \(H_\omega = O(u^{-q/5})\) at \(P_2\), so \(\operatorname{div}_{Y_2}(H_\omega) \ge (q/5) P_2 - (q/5) P_1\); since \(\deg \mathcal L_\omega = 0\), equality \(\operatorname{div}_{Y_2}(H_\omega) = (q/5) P_2 - (q/5) P_1\) holds. Setting \(\Phi_\omega := F_\omega + v_{\omega^2}^{q-2} H_\omega^{10} \in H^0(Y_2, \mathcal L_\omega(2 P_2))\) cancels the \(u^{2q}\)-pole at \(P_1\) while keeping exact pole \(2 P_2\) (as \(v_\omega = 0\) and \(\operatorname{ord}_{P_2}(H_\omega^{10}) = 2q\)), and \(\Phi_{\omega^2} := s^*(\Phi_\omega) \in H^0(Y_2, \mathcal L_{\omega^2}(2 P_1))\).
     - If \(\operatorname{ord}_{P_1}(\Phi_\omega) = 0\): \(\Phi_\omega \Phi_{\omega^2} \in k(Y)\) has exact pole \(2 P\), and \(H_\omega \Phi_{\omega^2} + H_{\omega^2} \Phi_\omega \in k(Y)\) has exact pole \((q/5 + 2) P\), placing \(\langle 2, q/5 + 2 \rangle \subset \Gamma_P(Y)\) with \((q/5 + 1)/2 < (q - 1)/2\) gaps, contradiction.
     - If \(\operatorname{ord}_{P_1}(\Phi_\omega) = 1\): \(\Phi_\omega \Phi_{\omega^2} \in k(Y)\) has exact pole \(1 \cdot P\), forcing \(Y \cong \mathbf P^1\), contradiction.
     - If \(\operatorname{ord}_{P_1}(\Phi_\omega) = 2\): since \(\deg \mathcal L_\omega = 0\), \(\operatorname{div}_{Y_2}(\Phi_\omega) = 2 P_1 - 2 P_2\). Putting \(k_0 := (q/5 - 1)/2 \in 3 \mathbf Z\) (as \(q/5 = 5^{a-1} \equiv 1 \pmod 6\)), the section \(g := H_\omega \Phi_\omega^{k_0}\) has character \(\omega^{1 + 2 k_0} = \omega\) and exact divisor \(\operatorname{div}_{Y_2}(g) = P_2 - P_1\). Thus \(h := g^3 \in k(Y_2)\) has \(\operatorname{div}_{Y_2}(h) = 3 P_2 - 3 P_1\) (degree \(3\)) and satisfies \(s^*(h) = c h^{-1}\) (\(c \in k^\times\)), so \(\psi := h + c h^{-1} \in k(Y)\) is a degree-\(3\) map \(Y \to \mathbf P^1_\psi\) realizing \(Y_2 = Y(h)\) as the pullback of the quadratic cover \(\mathbf P^1_h \xrightarrow{\psi = h + c h^{-1}} \mathbf P^1_\psi\). Because this quadratic cover branches of index \(2\) at \(\psi = \pm 2 \sqrt c\) while \(\deg(\psi) = 3\) is odd, at least one point of \(\psi^{-1}(2 \sqrt c) \subset Y\) has odd ramification index, forcing \(Y_2 \to Y\) to ramify, contradiction!
   - **Aligned locus (\(v_\omega, v_{\omega^2} \ne 0\) and \(v_{\omega^2}^{q-2} = v_\omega^{q-2} =: \lambda\)):** Then \(\Phi_\omega := F_\omega + \lambda H_\omega^{10} \in H^0(Y_2, \mathcal L_\omega(2 P_1 + 2 P_2))\) cancels the \(u^{2q}\)-pole at both \(P_1\) and \(P_2\) simultaneously, with leading terms \(v_\omega u^2\) at \(P_1\) and \(v_{\omega^2} u^2\) at \(P_2\), and \(\Phi_{\omega^2} = s^*(\Phi_\omega)\). Thus \(\Phi_\omega \Phi_{\omega^2} \in k(Y)\) has exact pole \(4 P\). Moreover, \(A_1 := \Phi_\omega H_{\omega^2} + \Phi_{\omega^2} H_\omega \in k(Y)\) has \(u^{q/5 + 2}\)-coefficient \(v_\omega^{6/5} + v_{\omega^2}^{6/5}\) and \(A_2 := \Phi_\omega^2 H_\omega + \Phi_{\omega^2}^2 H_{\omega^2} \in k(Y)\) has \(u^{q/5 + 4}\)-coefficient \((v_\omega v_{\omega^2})^{1/5}(v_\omega^{9/5} + v_{\omega^2}^{9/5})\). Both cannot vanish: \(v_{\omega^2}^6 = -v_\omega^6\) and \(v_{\omega^2}^9 = -v_\omega^9\) imply \(v_{\omega^2}^3 = v_\omega^3\) and hence \(v_{\omega^2}^6 = +v_\omega^6\), impossible in characteristic \(5 \ne 2\). Therefore \(\Gamma_P(Y)\) contains either \(\langle 4, q/5 + 2 \rangle\) or \(\langle 4, q/5 + 4 \rangle\), with at most \(3(q/5 + 3)/2 < (q - 1)/2 = g(Y)\) gaps (at \(q = 125\): \(39\) or \(42 < 62\)), contradiction.

4. **Elimination of \(G_0 = C_5 \rtimes H \in \{D_5, F_{20}\}\) (\(m = 5, d' = 25\)) whenever \(|H| \mid r\):**
   At each lift the sum of the five block sums is zero by the [one-mark theorem](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md). Thus their interpolation polynomial has zero quartic coefficient. The permutations of these five entries act by \(j\mapsto c j+b\) with \(c\in H\), so the degree \(r\) is the same at every lift. The leading coefficient is a nonzero linear combination of the entries, transforming by \(c^r\) or its inverse. Each entry belongs to the augmentation space because the block has size five. If \(|H|\mid r\), this gives a nonzero invariant in that space, which the same theorem excludes.
