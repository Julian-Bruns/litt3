# Cartier-kernel Higgs isotropicity and universal generic adjoint-ordinarity across \(\mathcal M_g\)

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem completely resolves generic adjoint-ordinarity on \(\mathcal M_{g,\overline{\mathbf F}_p}\) for **every** finite subgroup \(\Gamma\le\mathrm{PGL}_2(\overline{\mathbf F}_p)\) (tame or wild, including **all** projective linear groups \(\mathrm{PSL}_2(\mathbf F_{p^a})\) and \(\mathrm{PGL}_2(\mathbf F_{p^a})\) for arbitrary \(a\ge1\)) in **every** characteristic \(p\ge2\) and **every** genus \(g\ge2\), establishes a sharp trace obstruction ruling out non-ordinary adjoint-ordinarity in characteristic \(2\), and upgrades generic single-point full-\(M\) compactness across \(\mathcal M_g\) to cover **all** Dickson subgroup types at arbitrary Frobenius pullback height \(r\ge0\) and arbitrary \(i_0\ge0\).

## Part 1: Cartier-kernel Higgs isotropicity and universal odd-characteristic generic adjoint-ordinarity (all \(p\ge3\), all \(g\ge2\))

Let \(p\ge3\) be an odd prime, let \(g\ge2\), let \(n\ge3\) with \(p\nmid n\), and let \(\Gamma\le\mathrm{PGL}_2(\mathbf F_{p^a})\) (\(a\ge1\)) be **any** finite **non-Borel** subgroup of \(\mathrm{PGL}_2(\overline{\mathbf F}_p)\) (equivalently \(\Gamma\) fixes no point of \(\mathbf P^1(k)\), which forces \((\mathfrak{sl}_2)^\Gamma=0\)—covering **all** \(V_4\), \(D_{2m}\) (\(p\nmid m\)), \(A_4,S_4,A_5\), and **all** wild \(\mathrm{PSL}_2(\mathbf F_{p^a}),\mathrm{PGL}_2(\mathbf F_{p^a})\) for arbitrary \(a\ge1\)). Let \(\mathcal R_{g,\Gamma}[n]_k\to\mathcal M_g[n]_k\) be the étale moduli scheme of level-\(n\)-rigidified Galois \(\Gamma\)-covers, with universal curve \(f:\mathcal X\to\mathcal R_{g,\Gamma}[n]_k\), universal \(\Gamma\)-cover \(\pi:\mathcal Y\to\mathcal X\), flat \(\mathbf P^1\)-bundle \(\mathcal P=(\mathcal Y\times_k\mathbf P^1_k)/\Gamma\), and flat adjoint bundle \(\mathcal V=\operatorname{Ad}(\mathcal P)=(\pi_*(\mathfrak{sl}_2\otimes_k\mathcal O_{\mathcal Y}))^\Gamma\).

1. **Cartier-kernel Higgs isotropicity.** On any smooth open \(U\subseteq\mathcal R_{g,\Gamma}[n]_k\) where the one-step Cartier kernel \(\mathcal I:=\ker\bigl(C:f_*(\mathcal V\otimes\Omega^1_{\mathcal X/U})\to f_*^{(p/U)}(\mathcal V^{(p/U)}\otimes\Omega^1_{\mathcal X^{(p/U)}/U})\bigr)\) is locally free, every pair \(\omega_1,\omega_2\in\mathcal I_s\) at every \(s\in U(k)\) satisfies
   \[
     \mathrm{tr}(\omega_1\omega_2) \;=\; 0 \qquad\text{in }H^0\bigl(X_s,\,(\Omega^1_{X_s})^{\otimes2}\bigr).
   \]
   Consequently, whenever \(\mathcal I\ne0\), every nonzero \(\omega\in\mathcal I_s\) is nilpotent (\(\omega^2=0\)) with a unique common kernel section \(\sigma_{U'}:\mathcal X_{U'}\to\mathcal P_{U'}\) over a nonempty smooth open \(U'\subseteq U\), whose vertical tangent bundle \(\mathcal N_{\sigma_s}=\sigma_s^*T_{\mathcal P_s/X_s}\) obeys \(1\le d_0:=\deg(\mathcal N_{\sigma_s})\le 2g-2\) and \(H^0(X_s,\mathcal N_{\sigma_s}^\vee\otimes\Omega^1_{X_s})\ne0\).
2. **Rank–nullity Frobenius-descent obstruction and complete odd-\(p\) generic adjoint-ordinarity.** Inductively on \(e\ge0\), the second fundamental form \(\mathrm{II}_{\sigma_z}:T_{X_s}\to\mathcal N_{\sigma_z}\) on any dominant \((3g-3)\)-dimensional irreducible subvariety \(Z_e\subseteq\operatorname{Sect}^{d_e}(\mathcal P_{U'}^{(-e)}/\mathcal X_{U'}/U')\) obeys \(H^1(\mathrm{II}_{\sigma_z})\circ\mathrm{KS}_{X_s}\circ d\pi_{e,z}=0\), forcing \(\mathrm{II}_{\sigma_z}\equiv0\) (by \(h^1\le r\le h^0\) and \(\chi(\mathcal N_{\sigma_z})=d_0/p^e-(g-1)\le-(g-1)(1-2/p^e)<0\) for \(e\ge1\), and \(r=0<1\le h^1\) at \(e=0\)) and hence \(p^e\mid d_0\) for all \(e\ge1\), a contradiction. Therefore **every** connected component of \(\mathcal R_{g,\Gamma}[n]_k\) contains an adjoint-ordinary point, and there exists a nonempty Zariski-open subset
   \[
     U_{g,\Gamma}^{\mathrm{ad}} \;\subset\; \mathcal M_{g,\overline{\mathbf F}_p}
   \]
   such that for **every** curve \(X_0\in U_{g,\Gamma}^{\mathrm{ad}}(\overline{\mathbf F}_p)\) and **every** Galois \(\Gamma\)-cover \(Y_0\to X_0\) with embedding \(\Gamma\hookrightarrow\mathrm{PGL}_2(\mathbf F_{p^a})\), the associated \(\mathrm{PGL}_2\)-bundle \(\mathcal P_0\) is **adjoint-ordinary**: \((\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}})^\Gamma=H^1(X_0,\operatorname{Ad}(\mathcal P_0))^{\mathrm{nilp}}=0\).

## Part 2: Characteristic-\(2\) trace obstruction and complete \(\mathrm{SL}_2(\mathbf F_{2^a})\) generic adjoint-ordinarity (all \(g\ge2\), all \(a\ge2\))

Work over \(k=\overline{\mathbf F}_2\).

1. **Trace obstruction to non-ordinary adjoint-ordinarity in characteristic \(2\).** For **every** smooth projective connected curve \(X_0/\overline{\mathbf F}_2\) of genus \(g\ge2\) and **every** Galois cover \(\pi_0:Y_0\to X_0\) with group \(\Gamma\le\mathrm{PGL}_2(\mathbf F_{2^a})\) trivializing a \(\mathrm{PGL}_2\)-bundle \(\mathcal P_0\), the \(\mathrm{PGL}_2(k)\)-invariant trace surjection \(\mathrm{tr}:\mathfrak{pgl}_2\twoheadrightarrow k\) induces an \((F^a)^*\)-equivariant surjection \(H^1(X_0,\operatorname{Ad}(\mathcal P_0))\twoheadrightarrow H^1(X_0,\mathcal O_{X_0})\) and hence a surjection
   \[
     \Bigl(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\Bigr)^\Gamma
     \;\cong\; H^1\bigl(X_0,\operatorname{Ad}(\mathcal P_0)\bigr)^{\mathrm{nilp}}
     \;\twoheadrightarrow\; H^1(X_0,\mathcal O_{X_0})^{\mathrm{nilp}}.
   \]
   Consequently, in characteristic \(2\), \((\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}})^\Gamma=0\) holds **only** when \(X_0\) is ordinary (so non-ordinary single-point compactness in characteristic \(2\) with trivial family automorphism group lies strictly outside adjoint-ordinarity).
2. **Complete characteristic-\(2\) generic adjoint-ordinarity for all \(\mathrm{SL}_2(\mathbf F_{2^a})\) (\(a\ge2\), all \(g\ge2\)).** For **every** genus \(g\ge2\) and **every** \(a\ge2\), **every** connected component of \(\mathcal R_{g,\mathrm{SL}_2(\mathbf F_{2^a})}[n]_{\overline{\mathbf F}_2}\) contains an adjoint-ordinary point; hence there exists a nonempty Zariski-open subset
   \[
     U_{g,\mathrm{SL}_2(\mathbf F_{2^a})}^{\mathrm{ad}} \;\subset\; \mathcal M_{g,\overline{\mathbf F}_2}^{\mathrm{ord}}
   \]
   on which **every** Galois \(\mathrm{SL}_2(\mathbf F_{2^a})\)-cover is **adjoint-ordinary** (with \(U_{2,\mathrm{SL}_2(\mathbf F_{2^a})}^{\mathrm{ad}}=\mathcal M_{2,\overline{\mathbf F}_2}^{\mathrm{ord}}\) for all \(a\ge2\) by Part 3.3 of [pluricanonical clump compactness](pluricanonical_clump_compactness_universal_supersingular_rigidity_and_wild_monodromy_ordinarity.md)).

## Part 3: Universal generic single-point full-\(M\) compactness across \(\mathcal M_g\) for all Dickson subgroups (all \(p\ge2\), all \(g\ge2\), arbitrary \(r\ge0,i_0\ge0\))

For **every** prime \(p\ge2\), **every** genus \(g\ge2\), and **every** integer bound \(M\ge1\), define the nonempty Zariski-open subset
\[
  U_{g,M}^{\mathrm{ad}}
  \;:=\;
  \mathcal M_{g,\overline{\mathbf F}_p}^{\mathrm{ord}}
  \;\cap\; \bigcap_{\substack{1\le m\le M\\ p\nmid m}} U_{g,C_m}
  \;\cap\; \bigcap_{\substack{\Gamma\le\mathrm{PGL}_2(\overline{\mathbf F}_p)\text{ non-Borel}\\ |\Gamma|\le M}} U_{g,\Gamma}^{\mathrm{ad}}
  \;\subset\; \mathcal M_{g,\overline{\mathbf F}_p}^{\mathrm{ord}}
\]
(where for \(p=2\) the non-Borel groups are \(D_{2m}\) (\(m\ge3\) odd, via \(U_{g,D_{2m}}\)) and \(\mathrm{SL}_2(\mathbf F_{2^a})\) (\(a\ge2\)), and for \(p\ge3\) they are \(V_4,D_{2m}\) (\(p\nmid m\)), \(A_4,S_4,A_5\), and all \(\mathrm{PSL}_2(\mathbf F_{p^a}),\mathrm{PGL}_2(\mathbf F_{p^a})\)). Then for **every** curve \(X_0\in U_{g,M}^{\mathrm{ad}}(\overline{\mathbf F}_p)\) and **every** strongly semistable Kodaira–Spencer direction \(v\in H^1(X_0,T_{X_0})\setminus\{0\}\) at **arbitrary** minimal Frobenius pullback height \(r\ge0\) and **arbitrary** \(i_0\ge0\) whose minimal projective monodromy \(\Gamma\le\mathrm{PGL}_2(\overline{\mathbf F}_p)\) is either a Borel subgroup \(P\rtimes C_m\) (\(p\nmid m\), \(m\le M\), arbitrary finite \(p\)-group \(P\)) or **any** non-Borel subgroup (tame or wild) of order \(\le M\):
* the minimal Galois Lange–Stühler cover \(Y_0\to X_0\) is **adjoint-ordinary** (\((\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}})^\Gamma=0\));
* **every** smooth one-parameter family \(\mathcal X\to S\) passing through \(X_0\) tangent to \(v\) has **unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\)** (with no \(i_0=0\) hypothesis and no restriction on the Dickson type of \(\Gamma\)).

[Proof](../../Proofs/actions/cartier_kernel_higgs_isotropicity_and_universal_generic_adjoint_ordinarity.md).
