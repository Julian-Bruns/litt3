# Characteristic-two non-ordinary genus-two single-point compactness and universal supersingular rigidity

Work over \(k=\overline{\mathbf F}_2\) (except in Part 2.3, which combines \(p=2\) with all odd primes \(p\ge3\)). This theorem proves a completely symmetric homogeneous formula for the ordinary coordinates \((v_1,v_2,v_3)\) of any smooth genus-two curve in characteristic \(2\), lifts local Artin–Schreier derangements over \(k((t))\) to unconditional full-\(M\) compactness over both \(\bar K=\overline{k((t))}\) and \(K_0=\overline{k(S)}\), establishes unconditional single-point full-\(M\) compactness across all transverse deformations at **every** smooth supersingular (\(\gamma=0\)) and **every** smooth \(2\)-rank-one (\(\gamma=1\)) genus-two curve over \(\overline{\mathbf F}_2\) (breaking the non-adjoint-ordinary single-point wall across all of \(\mathcal M_2^{(\gamma\le1)}(\overline{\mathbf F}_2)\), even at the unique \(e=1\) Frobenius-unstable direction of every \(2\)-rank-one curve), and **completes universal \(100\%\) supersingular single-point full-\(M\) compactness across all primes \(p\ge2\)**.

## Part 1: Homogeneous ordinary-coordinate formula and local Artin–Schreier derangement lift (characteristic \(2\))

1. **Universal homogeneous formula for \(X_{v_1,v_2,v_3}\).** Let \(F\) be an algebraically closed field of characteristic \(2\), and let \(X/F\) be any smooth ordinary genus-two curve presented in weighted projective coordinates \((x:z)\) of weight \(1\) and \(Y\) of weight \(3\) by
   \[
     Y^2 + H(x,z)\,Y \;=\; F_{\mathrm{hom}}(x,z),
     \qquad
     H(x,z) = \prod_{i=1}^3 (\alpha_i z + \beta_i x),
     \qquad
     F_{\mathrm{hom}}(x,z) = \sum_{j=0}^6 f_j x^j z^{6-j},
   \]
   with pairwise distinct linear factors \(L_i(x,z)=\alpha_i z+\beta_i x\) (\(i=1,2,3\)). Put \(\Delta_{ij}:=\alpha_i\beta_j+\alpha_j\beta_i\ne0\), \(D:=\Delta_{12}\Delta_{23}\Delta_{31}\ne0\), and \(P_{\mathrm{odd}}(x,z):=f_1 z^4+f_3 x^2 z^2+f_5 x^4\). Then \(X\) is isomorphic over \(F\) to the ordinary normal form \(X_{v_1,v_2,v_3}:Z'^2+Z'=\sqrt{v_1}X+\sqrt{v_2}/X+\sqrt{v_3}/(X+1)\) of Part 2.1 of [global zero-distance homomorphism and char-two genus-two dynamics](global_zero_distance_homomorphism_and_char_two_genus_two_frobenius_dynamics.md) with exact \(S_3\)-symmetric coordinates
   \[
     v_i \;=\; \frac{\Delta_{jk}^6}{D^4}\,F_{\mathrm{hom}}(\alpha_i,\beta_i) \;+\; \frac{\Delta_{jk}^8}{D^6}\,P_{\mathrm{odd}}(\alpha_i,\beta_i)^2
     \qquad \bigl(\{i,j,k\}=\{1,2,3\}\bigr).
   \]
   In particular, putting \(F(\rho):=\sum_{k=0}^6 f_{6-k}\rho^k\) and \(F_p(\rho):=f_5+f_3\rho^2+f_1\rho^4\):
   * whenever \(H(x,1)=1+ax+bx^2+dx^3=\prod_{i=1}^3(1+\rho_i x)\) (taking \(\rho_3=0\) if \(d=0\)), one has \(D=ab+d\) and \(\Delta_{jk}=a+\rho_i\), giving
     \[
       v_i \;=\; \frac{(a+\rho_i)^6}{(ab+d)^4}\,F(\rho_i) \;+\; \frac{(a+\rho_i)^8}{(ab+d)^6}\,F_p(\rho_i)^2
       \qquad (i=1,2,3);
     \]
   * whenever \(H(x,1)=x(1+bx+dx^2)=x(1+\rho_1 x)(1+\rho_2 x)\) (taking \(\rho_1=0,\rho_2=b\) if \(d=0\)), one has \(D=b\), giving
     \[
       v_3 \;=\; b^2(f_0+f_1^2),
       \qquad
       v_i \;=\; \frac{F(\rho_i)}{b^4} \;+\; \frac{F_p(\rho_i)^2}{b^6}
       \qquad (i=1,2).
     \]

2. **Local-to-global Artin–Schreier derangement compactness over \(R=\overline{\mathbf F}_2[[t]]\).** Let \(R=k[[t]]\) (\(k=\overline{\mathbf F}_2\)), \(K=k((t))\), \(\bar K=\overline{k((t))}\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be **any** smooth projective connected genus-two curve with nonzero Kodaira–Spencer class \(v_X(0)\in H^1(X_0,T_{X_0})\setminus\{0\}\) (requiring neither strong semistability nor ordinarity of \(X_0\)) and **ordinary** generic fibre \(X_K\in\mathcal M_2^{\mathrm{ord}}(K)\). Let \(L/K\) be the finite separable splitting field of \(H(x,z)\) over \(K\), so \((v_1,v_2,v_3)\in(L^\times)^3\). Suppose that for some \(N\ge1\), the iterated Artin–Schreier preimage scheme \(\mathcal T_N(X_L)\) of Part 1.1 of [dormant-oper derangement compactness](dormant_oper_derangement_compactness_and_d_elliptic_sheaf_shimura_curves.md) (dropping any intermediate component identically in \(\{Z_0=0\}\) over \(L\)) admits a **derangement** in \(G_L=\operatorname{Gal}(L^{\mathrm{sep}}/L)\)—in particular, at level \(N=1\), whenever at least one of \(v_1(v_2+v_3)\), \(v_2(v_1+v_3)\), \(v_3(v_1+v_2)\) does not belong to \(\wp(L)=\{z^2+z:z\in L\}\). Then **\(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact on all of \(M\)**; and for any smooth one-parameter family \(\mathcal X\to S\) over \(k\) realizing \(\mathcal X_R\) at a closed point \(s_0\in S(k)\), **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact on all of \(M\)** over \(K_0=\overline{k(S)}\).

## Part 2: Complete supersingular single-point compactness in characteristic \(2\) and universal supersingular rigidity (all \(p\ge2\))

1. **Normal form, Kodaira–Spencer pairing, and exact \(e=1\) instability on supersingular curves over \(\overline{\mathbf F}_2\).** Every smooth supersingular (\(\gamma=0\), automatically \(a=1\)) genus-two curve over \(k=\overline{\mathbf F}_2\) is isomorphic to \(X_0:y^2+y=x^5+c_3 x^3\) (\(c_3\in k\)), and every smooth deformation \(\mathcal X_R/R\) (\(R=k[[t]]\)) of \(X_0\) is \(R\)-isomorphic (reducing to \(\mathrm{id}_{X_0}\bmod t\)) to
   \[
     y^2 + \bigl(1 + a(t)x + b(t)x^2 + d(t)x^3\bigr)y \;=\; x^5 + c_3 x^3 + \sum_{\substack{0\le j\le 6\\ j\ne5}} f_j(t)x^j
     \qquad \bigl(a,b,d,f_j\in t k[[t]]\bigr).
   \]
   In the dual basis to \(\{dx^2,x\,dx^2,x^2\,dx^2\}\) of \(H^0(X_0,(\Omega^1_{X_0})^{\otimes2})\), the Kodaira–Spencer class of \(\mathcal X_R\) is
   \[
     v(0) \;=\; (v_0,v_1,v_2) \;=\; \bigl(d_1,\ b_1,\ a_1 + c_3 d_1 + f_{6,1}\bigr),
   \]
   with Schiffer conic \(C_{\mathrm{Sch}}(X_0)=\{\det\theta(v)=v_0 v_2+v_1^2=0\}\) and tangent hyperplane \(\mathbf PT_{X_0}\mathcal M_2^{(\gamma\le1)}=\{v_0=0\}\) to the non-ordinary divisor \(\{ab+d=0\}\). The **unique** \(e=1\) Frobenius-unstable direction on \(X_0\) is \((0:1:\sqrt{c_3})\in\{v_0=0\}\) (attained at \(c_3=0\) by the noncompact Shimura curve \(\widetilde X_2(T)\) of [dormant-oper derangement compactness](dormant_oper_derangement_compactness_and_d_elliptic_sheaf_shimura_curves.md)), while every other direction in \(\{v_0=0\}\) has strictly (hence strongly) semistable \(F^*E_v\).

2. **Unconditional single-point compactness across all transverse supersingular deformations (\(v_0=d_1\ne0\)).** Let \(\mathcal X_R/R\) be any smooth deformation of \(X_0:y^2+y=x^5+c_3 x^3\) transverse to \(\mathcal M_2^{(\gamma\le1)}\) (\(v_0=d_1\ne0\); rescale \(t\mapsto d_1^{-1}t\) so \(d_1=1\)). Then \(X_K\) is automatically ordinary, \(H(x,1)\) splits over the tame cubic extension \(L=k((s))\) (\(t=s^3\)), and with \(\omega\in\mathbf F_4\setminus\mathbf F_2\) and \(\delta_{\mathrm{Sch}}:=a_1+c_3+f_{6,1}+b_1^2=\det\theta(v(0))\), the ordinary coordinates expand as
   \[
     v_i(s) \;=\; \omega^{2(i-1)}s^{-10} + c_3^2 s^{-6} + \omega^{i-1}s^{-5} + \omega^{2(i-1)}(d_2^2+a_1^2b_1^2+b_1)s^{-4} + \delta_{\mathrm{Sch}} s^{-3} + O(s^{-2})
     \qquad (i=1,2,3).
   \]
   Consequently:
   * **All strictly stable transverse directions (\(\det\theta(v(0))\ne0\), arbitrary \(c_3\in k\)):** \(\operatorname{coeff}_{s^{-13}}\bigl(\operatorname{as\_red}(v_1(v_2+v_3))\bigr)=\delta_{\mathrm{Sch}}\ne0\) (or \(\det\theta(v(0))/D_0^{19}\) before rescaling with \(d_1=D_0^3\)), giving a **level-\(1\) derangement** and unconditional compactness of \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\) across the entire dense open \(\mathbf A^2\setminus C_{\mathrm{Sch}}(X_0)=\{v_0(v_0 v_2+v_1^2)\ne0\}\subset\mathbf PH^1(X_0,T_{X_0})\).
   * **Entire transverse affine plane for \(c_3\ne0\) (\(\det\theta(v(0))=0,c_3\ne0\)):** \(\operatorname{coeff}_{s^{-11}}\bigl(\operatorname{as\_red}(v_1(v_2+v_3))\bigr)=c_3^2\ne0\) (or \(c_3^2/D_0^{11}\) before rescaling), extending unconditional **level-\(1\) full-\(M\) compactness** to the **entire** transverse affine plane \(\mathbf A^2=\{v_0\ne0\}\) for every smooth supersingular genus-two curve \(X_0\not\cong\{y^2+y=x^5\}\).
   * **Transverse Schiffer deformations of \(y^2+y=x^5\) (\(\det\theta(v(0))=0,c_3=0\)):** Writing \(T:=v_1+v_2+v_3=a_0+\sum_{m\ge1}c_{3m}s^{3m}\in k[[s^3]]\) and \(U:=v_1+T\), one has \(v_1(v_2+v_3)\equiv(1+T)U\pmod{\wp(L)}\), yielding unconditional full-\(M\) compactness via:
     - a **level-\(1\) derangement** whenever \(a_0\notin\{0,1\}\) (exact \(s^{-5}\) residue \(\sqrt{a_0}+a_0\ne0\)) or \((a_0=1,\ v_s(T-1)\in\{3,9\})\) (exact \(s^{-7}\) or \(s^{-1}\) residue);
     - a **level-\(2\) derangement** in \(G_L\) whenever \(a_0=0\) (all four branches of \(\mathcal T_1\) have \(W_0=s^{-15}+O(s^{-12})\) and leading level-\(2\) odd pole \(s^{-35}\)), \(T\equiv1\) (curve inside \(Z_2=\{u+v+w=1\}\): the three branches of \(\mathcal T_1^\circ\) all have \(W_0=U_k+O(1)\) and leading level-\(2\) odd pole \(s^{-35}\)), or \((a_0=1,\ T=1+c_{3m}s^{3m}+O(s^{3m+3}))\) with \(m\in\{2,4\}\), \(m\ge6\) (branch \((1,1)\) has leading level-\(2\) odd pole \(c_{3m}^{-2}s^{-(6m+5)}\) of conductor \(6m+5\ge41>35\)), or \((m=5,\ c_{15}\ne1)\) (branch \((1,1)\) has leading level-\(2\) odd pole \((1+c_{15}^{-2})s^{-35}\ne0\)).

3. **Completion of universal \(100\%\) supersingular single-point full-\(M\) compactness across all primes \(p\ge2\).** Combining Part 2.2 (for \(p=2\), covering **every** smooth supersingular genus-two curve over \(\overline{\mathbf F}_2\)) with Part 2.2 of [pluricanonical clump compactness and universal supersingular rigidity](pluricanonical_clump_compactness_universal_supersingular_rigidity_and_wild_monodromy_ordinarity.md) (for every odd prime \(p\ge3\)), in **every** characteristic \(p\ge2\) there exist infinitely many pairwise non-isomorphic smooth **\(100\%\) supersingular** genus-two curves \(X_0/\overline{\mathbf F}_p\) carrying a strictly stable Kodaira–Spencer direction \(v\in H^1(X_0,T_{X_0})\setminus\{0\}\) such that **every** smooth one-parameter family \(\mathcal X\to S\) passing through \(X_0\) tangent to \(v\) has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\).

## Part 3: Complete \(2\)-rank-one single-point compactness and non-ordinary wall breaking across \(\mathcal M_2(\overline{\mathbf F}_2)\)

1. **Normal form, Kodaira–Spencer pairing, and exact \(e=1\) instability on \(2\)-rank-one curves over \(\overline{\mathbf F}_2\).** Every smooth \(2\)-rank-one (\(\gamma=1\)) genus-two curve over \(k=\overline{\mathbf F}_2\) is isomorphic to \(X_0:y^2+xy=x^5+c_3 x^3+c_1 x\) (\(c_1\in k^\times,c_3\in k\)), and every smooth deformation \(\mathcal X_R/R\) (\(R=k[[t]]\)) of \(X_0\) is \(R\)-isomorphic (reducing to \(\mathrm{id}_{X_0}\bmod t\)) to
   \[
     y^2 + x\bigl(1 + b(t)x + d(t)x^2\bigr)y \;=\; x^5 + c_3 x^3 + c_1 x + \sum_{\substack{0\le j\le 6\\ j\ne5}} f_j(t)x^j
     \qquad \bigl(b,d,f_j\in t k[[t]]\bigr).
   \]
   In the dual basis to \(\{dx^2/x^2,dx^2/x,dx^2\}\) of \(H^0(X_0,(\Omega^1_{X_0})^{\otimes2})\), the Kodaira–Spencer class of \(\mathcal X_R\) is
   \[
     v(0) \;=\; (v_0,v_1,v_2) \;=\; \bigl(c_1^{-2}f_{0,1},\ d_1,\ b_1\bigr),
   \]
   with Schiffer conic \(C_{\mathrm{Sch}}(X_0)=\{v_0 v_2+v_1^2=0\}\) and tangent hyperplane \(\mathbf PT_{X_0}\mathcal M_2^{(\gamma=1)}=\{v_2=0\}\) to the \(2\)-rank-one divisor \(\{b=0\}\). The **unique** \(e=1\) Frobenius-unstable direction on \(X_0\) is \((1:0:\sqrt{c_1})\in\{v_1=0,v_2\ne0\}\), while every other direction in \(\{v_1=0\}\) has strictly (hence strongly) semistable \(F^*E_v\).

2. **Unconditional level-\(1\) compactness across the entire transverse affine plane \(\mathbf A^2=\{v_2\ne0\}\).** Let \(\mathcal X_R/R\) be **any** smooth deformation of \(X_0:y^2+xy=x^5+c_3 x^3+c_1 x\) transverse to \(\mathcal M_2^{(\gamma=1)}\) (\(v_2=b_1\ne0\)—including all transverse Schiffer directions and the unique \(e=1\) Frobenius-unstable direction \((1:0:\sqrt{c_1})\)). Then \(X_K\) is automatically ordinary (discriminant \(b(t)\ne0\)), and:
   * if \(v_1=d_1\ne0\), rescaling \(t\mapsto(d_1/b_1^2)t\) and passing to the Artin–Schreier quadratic extension \(L=k((\pi))\) defined by \(z^2+z=d/b^2\) with uniformizer \(\pi:=1/z\) yields
     \[
       v_1(v_2+v_3) \;\equiv\; b^{-9} + O(\pi^{-16})
       \;=\; \Bigl(\frac{b_1}{d_1}\Bigr)^9\bigl(\pi^{-18}+\pi^{-17}\bigr) + O(\pi^{-16}) \pmod{\wp(L)},
     \]
     giving exact uncancellable odd pole \(\operatorname{coeff}_{\pi^{-17}}\bigl(\operatorname{as\_red}(v_1(v_2+v_3))\bigr)=(b_1/d_1)^9\ne0\);
   * if \(v_1=d_1=0\) (whether \(d(t)\equiv0\) or \(v_t(d)\ge2\)), \(H(x,1)\) splits over \(L=k((t))\) by Hensel's lemma and both
     \[
       v_3(v_1+v_2) \;=\; \frac{c_1^2}{b_1}t^{-1} + O(1),
       \qquad
       v_1(v_2+v_3) \;\equiv\; b_1^{-9}t^{-9} + O(t^{-8}) \pmod{\wp(L)}
     \]
     fail to lie in \(\wp(L)\).
   Consequently, **every** transverse smooth deformation \(\mathcal X_R/R\) of **every** smooth \(2\)-rank-one genus-two curve \(X_0\in\mathcal M_2^{(\gamma=1)}(\overline{\mathbf F}_2)\) has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\). In particular, **no** noncompact one-parameter family in \(\mathcal M_2^{\mathrm{ord}}(\overline{\mathbf F}_2)\) can cross \(\mathcal M_2^{(\gamma=1)}\) transversely.

3. **Breaking the non-adjoint-ordinary single-point wall across all of \(\mathcal M_2^{(\gamma\le1)}(\overline{\mathbf F}_2)\).** By Part 2.1 of [Cartier-kernel Higgs isotropicity and universal generic adjoint-ordinarity](cartier_kernel_higgs_isotropicity_and_universal_generic_adjoint_ordinarity.md), **no** smooth non-ordinary curve \(X_0\in\mathcal M_2^{(\gamma\le1)}(\overline{\mathbf F}_2)\) satisfies level-\(1\) adjoint-ordinarity (with trivial family automorphism group). Nevertheless, Parts 2 and 3 provide an explicit Zariski-dense open subset of \(\mathbf PH^1(X_0,T_{X_0})\) at **every** smooth non-ordinary genus-two curve \(X_0\in\mathcal M_2^{(\gamma\le1)}(\overline{\mathbf F}_2)\) along which every smooth deformation has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\). Combined with Part 3.3 of [pluricanonical clump compactness](pluricanonical_clump_compactness_universal_supersingular_rigidity_and_wild_monodromy_ordinarity.md), **every** smooth genus-two curve \(X_0\in\mathcal M_2(\overline{\mathbf F}_2)\) (ordinary, \(2\)-rank \(1\), or supersingular) carries strictly stable Kodaira–Spencer directions with unconditional single-point full-\(M\) compactness.

[Proof](../../Proofs/actions/characteristic_two_non_ordinary_genus_two_single_point_compactness_and_universal_supersingular_rigidity.md).
