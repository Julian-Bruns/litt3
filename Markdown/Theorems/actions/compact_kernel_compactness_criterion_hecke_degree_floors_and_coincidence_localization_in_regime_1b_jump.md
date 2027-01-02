# Compact-kernel compactness criterion, Hecke degree floors, and coincidence localization in Regime 1B-jump

This theorem proves a **universal compact-kernel compactness criterion** across all characteristics \(p\ge2\) and genera \(g\ge2\): whenever a closed subgroup \(K\le\operatorname{Aut}_L(M_X)\) containing \(\pi_1(X)\) admits a continuous homomorphism \(\mathcal A:K\to\mathcal P\) into a pro-\(p\)-torsion-filtered group (such as \(\ker(\mathrm{PGL}_n(\mathcal O_\Omega)\to\mathrm{PGL}_n(k))\) over any complete valued field \(\Omega\) of characteristic \(p\)), \(K\) is compact if and only if \(\ker(\mathcal A)\) is compact. Applying this criterion in the Göpel \(V_4\) **Regime 1B-jump** setting (\(m=2\), \(d_1,d_2,d_3\ne0\)), together with ordinary-supersingular Prym orthogonality on \(J(Q_{\bar K}^{(1)})\), establishes exact integrality \(r_x\mid(N_+(0)-N_0)\), unconditional Hecke degree floors \(d_x^{[1]}\ge2p^3-1\) (\(p\ge7\)) and \(d_x^{[1]}\ge229\) (\(p=5\)) for every \(x\in K_0(2)\setminus U_Q^{[1]}\), index floors \([K_1:U_Q^{[1]}]\ge2p^3\) for proper compact overgroups \(K_1\le K_0(2)\) across all \(p\ge5\), and the **complete reduction of all of Wall A to \(\ker(\mathcal A|_{K_0})\)** (giving \(G\) compact \(\iff K_0\) compact \(\iff K_0=U_Q\iff\ker(\mathcal A|_{K_0})\) compact \(\iff\ker(\mathcal A|_{K_0})\le U_Q\) for every \(p\ge7\), and \(\ker(\mathcal A|_{K_0})\le U_Q\iff K_0=U_Q\implies G=G_0\) compact for \(p=5\)). Finally, for all \(p\ge7\), it proves exact coincidence localization on \(Q_{\bar K}^{(1)}\): all \(4pN_0\) coincidences with \(\widetilde G=bh_1(t)^{\frac{1}{p-1}}\) (\(b\in\mathbf F_p^\times\)) localize exclusively into \(\mathcal U_b\subset\mathcal U_{+,0}^{(1/2+\varepsilon)}(\bar R_{j,\sigma})\) (\(\frac{N_0}{p}\) per disk, all at \(v_t(v_1)\ge\frac{p-3}{p-1}\)), all \(b=0\) coincidences outside \(\{\bar R_{j,\sigma}\}\) lie strictly in the Type-(a) disks (disjoint from the Weierstrass bridge \(\mathcal B_\varepsilon\) across all \(8p^2\) points of \(W_8^{(1)}\)), and when \(N_+(0)^{(a)}=0\) all \(8pN_0\) coincidences \(f_1^{[1]}(w)=f_2^{[1]}(w)\) localize strictly to the \(8p^2\) points \(\tilde v\equiv\pm a_j^{-1/2}\) (\(\frac{N_0}{p}\) at each).

## Part 1: Universal compact-kernel compactness criterion (all \(p\ge2\), all \(g\ge2\))

Let \(L\) be any algebraically closed field of characteristic \(p\ge2\), let \(X/L\) be any smooth projective connected curve of genus \(g\ge2\) with maximal étale field \(M=M_X\), \(U:=\pi_1(X)\), and \(G:=\operatorname{Aut}_L(M)\). Let \(K\le G\) be any closed subgroup containing \(U\), and let \(\mathcal A:K\to\mathcal P\) be a continuous group homomorphism into a topological group \(\mathcal P\) admitting a family \(\{N_i\}_{i\in I}\) of open normal subgroups such that:
* \(\bigcap_{i\in I}N_i=\{1\}\);
* for every \(i\in I\), every element of \(\mathcal P/N_i\) has \(p\)-power order.

(In particular, both properties hold for \(\mathcal P=\Gamma(0^+):=\ker(\mathrm{PGL}_n(\mathcal O_\Omega)\to\mathrm{PGL}_n(k))\) for every integer \(n\ge2\) and every complete non-archimedean valued field \(\Omega\) of characteristic \(p\ge2\) with residue field \(k\), taking the congruence subgroups \(N_M:=\Gamma(M)=\{[A]\in\mathrm{PGL}_n(\mathcal O_\Omega):\exists\,\lambda\in\mathcal O_\Omega^\times,\;\lambda A\equiv I_n\pmod{\mathfrak m_\Omega^{\ge M}}\}\) for \(M\in\mathbf Z_{\ge1}\).)

1. **Compact-kernel equivalence.** \(K\) is compact if and only if \(\ker(\mathcal A)\) is compact.
2. **Subnormal \(p\)-power stabilization.** Whenever \(Z:=\ker(\mathcal A)\) is compact, setting \(K_1:=Z\cdot U\) and inductively \(K_{n+1}:=N_K(K_n)\) (\(n\ge1\)), each \(K_n\) is a compact open subgroup of \(K\), the ascending chain stabilizes at a finite stage \(K_N=K_{N+1}\), and \(K=K_N\) with \([K:K_1]\) a power of \(p\).
3. **Order-\(p\)-free exact rigidity.** In particular, if \(\ker(\mathcal A)\le U\) and \(N_K(U)/U\) contains no nontrivial element of order \(p\), then \(K=U\) directly.

## Part 2: Prym orthogonality, Hecke degree floors, and complete reduction of Regime 1B-jump compactness to \(\ker(\mathcal A|_{K_0})\)

Work over \(k=\overline{\mathbf F}_p\) (\(p\ge5\)) in the Göpel \(V_4\) **Regime 1B-jump** setting of [Weierstrass bridge rigidity and Prym trace bounds](weierstrass_bridge_rigidity_hensel_factorization_and_prym_trace_bounds_in_regime_1b_jump.md) with \(m:=v_t(h_1(t))=2\) and \(d_1,d_2,d_3\ne0\). Keep the notation \(Q_{\bar K}^{(1)}=Q_{\bar K}^{(E_1,E_2,E_3)}\xrightarrow{\pi_1}Q_{\bar K}^{(E_2,E_3)}\), \(U_Q^{[1]}=\pi_1(Q_{\bar K}^{(1)})=U_Q\cap K_0(2)\), and \(W_x^{[1]}:=M/(U_Q^{[1]}\cap x^{-1}U_Q^{[1]}x)\rightrightarrows Q_{\bar K}^{(1)}\) of degree \(d_x^{[1]}=d^{(1)}(x)/r_x\) (\(r_x\in\{1,p\}\)).

1. **Ordinary–supersingular Prym orthogonality and exact scalar restriction.** Because each Roquette tail \(V_{j,\sigma}\cong R_p\) is a quotient of the maximal Hermitian curve \(H_p/\mathbf F_{p^2}\), the Prym special fibre \(P_{\mathrm{Prym},0}=\prod_{j,\sigma}J(V_{j,\sigma})\) is \(100\%\) supersingular (all Newton slopes equal to \(1/2\)), whereas \(E_{2,0}\) and \(E_{3,0}\) are ordinary (Newton slopes \(\{0,1\}\)). Consequently \(\operatorname{Hom}_{\bar K}(\pi_1^*E_{i,\bar K},P_{\mathrm{Prym}})=0\) (\(i\in\{2,3\}\)), and **every** endomorphism of \(J(Q_{\bar K}^{(1)})\) maps \(\pi_1^*E_{i,\bar K}\) into \(\pi_1^*J(Q_{\bar K}^{(E_2,E_3)})\). In particular, for **every** \(x\in K_0(2)\setminus U_Q^{[1]}\) (regardless of \(r_x\in\{1,p\}\)), \(T_{W_x^{[1]}}\) acts on \(\pi_1^*E_{2,\bar K}\) as exact integer scalar multiplication:
   \[
     T_{W_x^{[1]}}\Big|_{\pi_1^*E_{2,\bar K}} \;=\; \lambda_x\cdot\mathrm{id}_{\pi_1^*E_{2,\bar K}},
     \qquad
     \lambda_x \;=\; \frac{N_+(0)-N_0}{r_x} \;\in\; \mathbf Z,
   \]
   forcing \(r_x\mid(N_+(0)-N_0)\) (so \(N_+(0)^{(a)}\equiv\frac{N_0}{p}\pmod p\) whenever \(r_x=p\)) and obeying the universal bounds
   \[
     -\frac{d_x^{[1]}}{2p^3-1} \;\le\; \lambda_x \;\le\; \frac{d_x^{[1]}}{2p^2+1} \quad (\forall\,p\ge5),
     \qquad
     |\lambda_x| \;\le\; \frac{d_x^{[1]}}{2p^3-1} \quad (\forall\,p\ge7).
   \]
2. **Unconditional Hecke degree floors and compact-overgroup index floor (all \(p\ge5\)).**
   * For **every** \(x\in K_0(2)\setminus U_Q^{[1]}\), decomposing \(W_{x^{-1}}^{[1]}\circ W_x^{[1]}\) on \(Q_{\bar K}^{(1)}\times Q_{\bar K}^{(1)}\) and restricting to \(\pi_1^*E_{2,\bar K}\) forces
     \[
       d_x^{[1]} \;\ge\; 2p^3-1 \quad (\forall\,p\ge7),
       \qquad
       d_x^{[1]} \;\ge\; 229 \quad (p=5).
     \]
   * For **every** compact subgroup \(K_1\le K_0(2)\) properly containing \(U_Q^{[1]}\) (all \(p\ge5\)), restricting \(p^*p_*=\sum_{x\in U_Q^{[1]}\backslash K_1/U_Q^{[1]}}T_{W_x^{[1]}}\) to \(\pi_1^*E_{2,\bar K}\) forces
     \[
       \bigl[K_1:U_Q^{[1]}\bigr] \;\ge\; 2p^3.
     \]
3. **Complete reduction of Regime 1B-jump compactness to \(\ker(\mathcal A|_{K_0})\).**
   * For **every prime \(p\ge7\)** (\(m=2\), \(d_1,d_2,d_3\ne0\)), comparing \([G_0:U]\ge\frac{1}{2}[K_0(2):U_Q^{[1]}]\ge p^3\) against the sharp genus-\(2\) orbifold bounds of [tameness and Hurwitz bounds](../towers/tame_orbifold_hurwitz_bound_in_large_characteristic.md) (\(336<343\) at \(p=7\), \(660<1331\) at \(p=11\), \(84<p^3\) for \(p\ge13\)) rules out every proper compact overgroup \(K_1\le K_0\) of \(U_Q\) and yields the complete equivalence
     \[
       G \text{ is compact} \;\Longleftrightarrow\; G=G_0 \text{ is compact} \;\Longleftrightarrow\; K_0 \text{ is compact} \;\Longleftrightarrow\; K_0=U_Q \;\Longleftrightarrow\; \ker\bigl(\mathcal A|_{K_0}\bigr) \text{ is compact} \;\Longleftrightarrow\; \ker\bigl(\mathcal A|_{K_0}\bigr)\le U_Q.
     \]
   * For **\(p=5\)** (arbitrary \(m\ge2\)), Part 1.3 and Part 1.3 of [bad-reduction Roquette tails](bad_reduction_roquette_tails_and_deep_subgroup_splitting_in_regime_1b_jump.md) yield
     \[
       \ker\bigl(\mathcal A|_{K_0}\bigr)\le U_Q \;\Longleftrightarrow\; K_0=U_Q \;\Longrightarrow\; G=G_0 \text{ is unconditionally compact.}
     \]

## Part 3: Exact coincidence localization on \(Q_{\bar K}^{(1)}\) and \(\ker(\mathcal A|_{K_0})\) fixed-point monodromy

Keep the Regime 1B-jump hypotheses with \(p\ge7\), \(m=2\), \(d_1,d_2,d_3\ne0\), and fix any \(x\in K_0(2)\setminus U_Q\).

1. **Exact coincidence decomposition by \(E_1\)-sheet shift.** Counting with intersection multiplicity on \(Q_{\bar K}^{(E_2,E_3)}\times Q_{\bar K}^{(E_2,E_3)}\), the total coincidence number \(\Gamma_{W_{x,Q}^{(1)}}\cdot\Delta_{Q_{\bar K}^{(E_2,E_3)}}=4p^2(2N_0-N_+(0))=4p^2(\frac{p+1}{p}N_0-N_+(0)^{(a)})\) partitions according to the exact value \(\widetilde G(w)=b\,h_1(t)^{\frac{1}{p-1}}\) (\(b\in\mathbf F_p\)) into
   \[
     C_b \;:=\; \frac{1}{p}\bigl(\Gamma_{\widetilde W_x}\cdot\Gamma_{\zeta_1^b}\bigr) \;=\; 4pN_0 \quad (\forall\,b\in\mathbf F_p^\times),
     \qquad
     C_0 \;:=\; \frac{1}{p}\bigl(\Gamma_{\widetilde W_x}\cdot\Delta_{Q_{\bar K}^{(1)}}\bigr) \;=\; 8pN_0 - 4p^2N_+(0)^{(a)}.
   \]
2. **Exact localization of all \(b\in\mathbf F_p^\times\) coincidences.** For every \(b\in\mathbf F_p^\times\), **no** coincidence \(f_1^{(1)}(w)=f_2^{(1)}(w)\) with \(\widetilde G(w)=bh_1(t)^{\frac{1}{p-1}}\) can specialize to any point \(P_\sigma\in Q_0^{(E_2,E_3)}(k)\setminus\{\bar R_{j,\sigma}\}\). All \(4pN_0\) such coincidences localize exclusively into the \(4p^2\) branch-point disks \(\mathcal U_{+,0}(\bar R_{j,\sigma})\)—specifically, **exactly \(\frac{N_0}{p}\) points** (counted with multiplicity) lie in each \(\mathcal U_b\subset\mathcal U_{+,0}^{(1/2+\varepsilon)}(\bar R_{j,\sigma})\), and every such point satisfies \(v_t(v_1(w))\ge\frac{p-3}{p-1}>\frac{1}{2}\).
3. **Weierstrass-bridge exclusion and \(b=0\) coincidence localization.**
   * Over every \(P_\sigma\in W_8^{(1)}\) (all \(8p^2\) points at \(x=0\) and \(x=\infty\)), the Type-(b) Weierstrass bridge \(\mathcal B_\varepsilon\) has exact degree \((2p-1)\frac{N_0}{p}=N_0+N_+(0)^{(b)}\) over \(\{|t^\varepsilon\tilde x_1|\le1\}\), decomposing \(\mathcal U_0^{(\frac{p}{2p-1}-\varepsilon)}(P_\sigma)=\mathcal B_\varepsilon\sqcup\mathcal U_{\mathrm{small}}\) with \(\deg(\mathcal U_{\mathrm{small}})=N_+(0)^{(a)}\), and \(x_2-x_1\) is **nowhere vanishing on \(\mathcal B_\varepsilon\)**. Likewise, over every \(P_\sigma\notin W_8^{(1)}\cup\{\bar R_{j,\sigma}\}\), every connected component of \(\mathcal U_{+,0}(P_\sigma)\) bounded exclusively by Type-(b) components contains zero coincidences. Thus every \(b=0\) coincidence specializing outside \(\{\bar R_{j,\sigma}\}\) lies strictly in the Type-(a) affinoids, with total count \(\sum_{P_\sigma\notin\{\bar R_{j,\sigma}\}}Z_{P_\sigma}^{(a)}\le C_0\).
   * Whenever \(N_+(0)^{(a)}=0\), **zero** coincidences occur outside \(\{\bar R_{j,\sigma}\}\), and all \(C_0=8pN_0\) coincidences \(f_1^{[1]}(w)=f_2^{[1]}(w)\) localize strictly to the \(8p^2\) boundary points \(\tilde v(w)\equiv\pm a_j^{-1/2}\pmod{\mathfrak m_{\mathbf C_t}}\) (\(v_t(v_1(w))=\frac{1}{2}\)) inside \(\mathcal U_{+,0}^{(1/2-\varepsilon)}(\bar R_{j,\sigma})\), with **exactly \(\frac{N_0}{p}\) coincidences** reducing to each of \(+a_j^{-1/2}\) and \(-a_j^{-1/2}\) in each of the \(4p^2\) disks.
4. **Fixed-point monodromy for \(\ker(\mathcal A|_{K_0})\).** For every \(x\in\ker(\mathcal A|_{K_0})\setminus U_Q\) (arbitrary \(p\ge5\)) and congruence stabilization level \(M_0>0\) of [congruence-stabilization rigidity](congruence_stabilization_rigidity_constant_p_rank_gopel_compactness_and_perfectoid_cantor_fibres.md) Part 1.1, every coincidence \(w\in W_{M_0}(\bar K)\) (\(g_1(w)=g_2(w)\)) with compatible lift \(\tilde w\in\varprojlim_{M\ge M_0}W_M(\mathbf C_t)\) determines a canonical monodromy matrix \(A(\tilde w)\in\mathcal A(U_{M_0})\le\Gamma(M_0)\) (varying by \(\mathcal A(U_{M_0})\)-conjugacy across lifts of \(w\)) fixing \(\widehat\Psi(\tilde g_1(\tilde w))\in\mathbf P^1(\mathbf C_t)\), and for all sufficiently large \(M\ge M_1\) one has \(\Gamma_{W_M}\cdot\Delta_{Z_M}=\deg(Z_M/Z_{M_0})\sum_{w\in S_{\mathrm{fix}}}m_w\) where \(S_{\mathrm{fix}}=\{w:g_1(w)=g_2(w),\,A(\tilde w)=I_2\}\).

[Proof](../../Proofs/actions/compact_kernel_compactness_criterion_hecke_degree_floors_and_coincidence_localization_in_regime_1b_jump.md).
