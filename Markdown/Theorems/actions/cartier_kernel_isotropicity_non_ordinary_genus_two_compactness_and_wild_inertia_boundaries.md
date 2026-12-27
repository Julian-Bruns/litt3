# Cartier-kernel isotropicity, non-ordinary genus-two compactness, and wild-inertia boundaries

Work over an algebraically closed field \(k\) of prime characteristic \(p\ge2\).

## Part 1: Cartier-kernel isotropicity and boundary holomorphicity of Kodaira–Spencer (all \(p\ge2\), all \(g\ge2\))

Let \(\pi:\overline{\mathcal X}\to\overline S\) be a semistable family of connected curves of genus \(g\ge2\) over a smooth projective connected curve \(\overline S/k\), smooth over \(S=\overline S\setminus D\), with geometric generic fibre \(X_{\bar\eta}\) over \(K_0=\overline{k(\overline S)}\), Hodge bundle \(\mathbb E=\pi_*\omega_{\overline{\mathcal X}/\overline S}\), and logarithmic Kodaira–Spencer pairing
\[
  \theta_{\overline{\mathcal X}}:\operatorname{Sym}^2(\mathbb E)\longrightarrow\Omega^1_{\overline S}(\log D).
\]
Let \(V:\mathbb E\to F_{\overline S}^*\mathbb E\) be the \(\mathcal O_{\overline S}\)-linear Verschiebung–Cartier morphism dual to the relative Frobenius pullback \(F_{\mathrm{rel}}^*:F_{\overline S}^*R^1\pi_*\mathcal O_{\overline{\mathcal X}}\to R^1\pi_*\mathcal O_{\overline{\mathcal X}}\), and let \(L_0:=\ker(V)\subset\mathbb E\) be the saturated Cartier-kernel vector subbundle of rank \(a:=a(X_{\bar\eta})=\dim_{K_0}H^0(X_{\bar\eta},B_{1,X_{\bar\eta}})\in\{0,\dots,g\}\), with locally free quotient \(U:=\mathbb E/L_0\).

1. **Isotropicity of the Cartier kernel.** At every smooth point \(s\in S(k)\) (with local coordinate \(t\)), the fibre Kodaira–Spencer map \(\theta_s(\partial_t):H^0(X_s,\Omega^1_{X_s})\to H^1(X_s,\mathcal O_{X_s})\) sends \(L_0|_s\) into \(\operatorname{im}(F_{\mathrm{rel},s}^*)=\ker(V_s)^\perp\). Consequently \(\theta_{\overline{\mathcal X}}(L_0,L_0)\equiv0\) identically on \(\overline S\), so \(\operatorname{rk}(\theta_{\overline{\mathcal X}})\le2(g-a)\) generically and \(\det(\theta_{\overline{\mathcal X}})\equiv0\) identically whenever \(a>g/2\).
2. **Boundary holomorphicity and sharpened vanishing floors.** At every boundary point \(s\in D\) of toric rank \(r(s)\), one has \(L_0|_s\subseteq\ker(V_s)\subseteq H^0(\widetilde X_s,\Omega^1_{\widetilde X_s})\subseteq\ker\bigl(\theta_{\overline{\mathcal X}}(u\partial_u)|_{u=0}\bigr)\), so the off-diagonal pairing
   \[
     B := \theta_{\overline{\mathcal X}}|_{L_0\otimes U} : L_0\otimes U \longrightarrow \Omega^1_{\overline S}(\log D)
   \]
   vanishes at every point of \(D\) and lands in the **holomorphic** differential sheaf \(\Omega^1_{\overline S}\) (zero logarithmic poles). Consequently, viewing \(\det(\theta_{\overline{\mathcal X}})\) as a section of \((\det\mathbb E)^{\otimes(-2)}\otimes(\Omega^1_{\overline S}(\log D))^{\otimes g}\):
   * at every boundary point \(s\in D\) of toric rank \(r(s)\),
     \[
       \operatorname{ord}_s\bigl(\det\theta_{\overline{\mathcal X}}\bigr) \;\ge\; \max\bigl(g-r(s),\ 2a\bigr);
     \]
   * at every smooth closed point \(s\in S(k)\) of \(a\)-number \(a(X_s)\ge a\),
     \[
       \operatorname{ord}_s\bigl(\det\theta_{\overline{\mathcal X}}\bigr) \;\ge\; 2\max\bigl(0,\ a+a(X_s)-g\bigr),
     \]
     and in particular \(\operatorname{ord}_s(\det\theta_{\overline{\mathcal X}})\ge2a\) at every smooth superspecial fibre (\(a(X_s)=g\));
   * whenever \(g=2m\) is even and \(a=m\), \(\det(\theta_{\overline{\mathcal X}})=(-1)^m(\det B)^{\otimes2}\) for the holomorphic section \(\det B\in H^0\bigl(\overline S,(\det\mathbb E)^\vee\otimes(\Omega^1_{\overline S})^{\otimes m}\bigr)\), forcing \(\deg(\det\mathbb E)\le m(2g(\overline S)-2)\) whenever \(\det(\theta_{\overline{\mathcal X}})\not\equiv0\).
3. **Logarithmic conjugate isomorphism and exact Cartier-kernel degree identity.** Passing to the minimal regular semistable model \(\widetilde{\mathcal X}\to\overline S\), the logarithmic Cartier isomorphism induces an exact sequence \(0\to F_{\overline S}^*\mathbb E^\vee\xrightarrow{F_{\mathrm{dR}}^*}\mathcal H_{\log}\xrightarrow{V_{\mathrm{dR}}^*}F_{\overline S}^*\mathbb E\to0\) on all of \(\overline S\) such that \(F_{\mathrm{dR}}^*\) restricts to a global vector-bundle isomorphism
   \[
     K_0 := \ker\bigl(F_{\mathrm{rel}}^*:F_{\overline S}^*\mathbb E^\vee\to\mathbb E^\vee\bigr)
     \;\xrightarrow[\ \sim\ ]{\ F_{\mathrm{dR}}^*\ }\;
     \ker\bigl(V:\mathbb E\to F_{\overline S}^*\mathbb E\bigr) = L_0.
   \]
   Consequently, putting \(W:=\operatorname{im}(V)^{\mathrm{sat}}\subset F_{\overline S}^*\mathbb E\) and \(d_{\mathrm{drop}}:=h^0(\overline S,W/\operatorname{im}(V))\ge0\) (supported strictly on \(\{s\in\overline S:\operatorname{rk}(V_s)<g-a\}\)), one has the exact degree identity
   \[
     (p+1)\deg(L_0) + (p-1)\deg(U) \;=\; d_{\mathrm{drop}} \;\ge\; 0.
   \]

## Part 2: Unconditional compactness for non-ordinary genus-two families (all \(p\ge2\))

Now assume \(k=\overline{\mathbf F}_p\) (\(p\ge2\)) and let \(\overline{\mathcal X}\to\overline S\) be a **non-isotrivial** semistable family of genus-two curves over a smooth projective connected curve \(\overline S/k\), smooth over \(S=\overline S\setminus D\), with Schiffer locus \(S_{\mathrm{Sch}}=\{s\in S(k):[v(s)]\in C_{\mathrm{Sch}}(X_s)\}\) and superspecial locus \(S_{\mathrm{ssp}}=\{s\in S(k):a(X_s)=2\}\).

1. **Supersingular families (\(\gamma(X_{\bar\eta})=0\), arbitrary base genus).** If \(X_{\bar\eta}\) is supersingular, then \(J(X_{\bar\eta})\) is isogenous over \(K_0=\overline{k(\overline S)}\) to \(E_{\mathrm{ss}}^2\) for a supersingular elliptic curve \(E_{\mathrm{ss}}/k\), so \(\operatorname{Tr}_{K_0/k}(J(X_{\bar\eta}))\ne0\), \(\det(\theta_{\overline{\mathcal X}})\equiv0\) identically, and **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact** over every base \(\overline S\) of any genus \(g(\overline S)\ge0\).
2. **Generic \(p\)-rank-one families (\(\gamma(X_{\bar\eta})=1\), all \(p\ge2\)).** If \(\gamma(X_{\bar\eta})=1\), then \(D^{(2)}=\varnothing\), \(a(X_{\bar\eta})=1\), and Part 1 produces a holomorphic global section \(b\in H^0\bigl(\overline S,(\det\mathbb E)^\vee\otimes\Omega^1_{\overline S}\bigr)\) with \(\det(\theta_{\overline{\mathcal X}})=-b^{\otimes2}\). In particular \(\operatorname{ord}_s(\det\theta_{\overline{\mathcal X}})\) is **even** at every smooth point \(s\in S(k)\), \(S_{\mathrm{ssp}}\subseteq S_{\mathrm{Sch}}\), and whenever \(\det(\theta_{\overline{\mathcal X}})\not\equiv0\)—in particular whenever \(X_{\bar\eta}\) admits a coreless common cover over \(K_0\)—one has the boundary-independent bound
   \[
     \deg(\det\mathbb E) + \frac12\sum_{s\in S_{\mathrm{Sch}}}\operatorname{ord}_s\bigl(\det\theta_{\overline{\mathcal X}}\bigr)
     \;\le\; 2g(\overline S) - 2,
   \]
   and hence \(\deg(\det\mathbb E)+|S_{\mathrm{Sch}}\cup S_{\mathrm{ssp}}|\le 2g(\overline S)-2\). Consequently:
   * **Every** non-isotrivial semistable non-ordinary (\(\gamma(X_{\bar\eta})\le1\)) genus-two family over \(\mathbf P^1\) or an elliptic curve \(E\) (with arbitrarily many singular fibres \(D\)) satisfies \(\det(\theta_{\overline{\mathcal X}})\equiv0\) identically (everywhere tangent to the Schiffer conic \(C_{\mathrm{Sch}}\)) and has **compact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\)**;
   * **Every** non-isotrivial semistable \(p\)-rank-one genus-two family over a genus-two curve \(\overline S\) with \(\deg(\det\mathbb E)\ge3\), or with \(\deg(\det\mathbb E)=2\) and \(S_{\mathrm{Sch}}\cup S_{\mathrm{ssp}}\ne\varnothing\), or with \(|S_{\mathrm{Sch}}\cup S_{\mathrm{ssp}}|\ge2\), satisfies \(\det(\theta_{\overline{\mathcal X}})\equiv0\) identically and has **compact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\)**;
   * **Mandatory supersingular locus and degree constraints (arbitrary base genus \(g(\overline S)\ge0\) and arbitrary \(D^{(1)}\)):** letting \(\overline S_{\mathrm{ss}}=\{s\in S\cup D^{(0)}:\gamma(\mathcal J_s)=0\}\) and \(\overline S_{\mathrm{ssp}}=\{s\in S\cup D^{(0)}:a(\mathcal J_s)=2\}\) denote the supersingular and superspecial loci (including compact-type boundary fibres \(D^{(0)}\)), the induced section \(h_1:U\xrightarrow{\bar V}F_{\overline S}^*\mathbb E\twoheadrightarrow U^{\otimes p}\) is nonzero everywhere on \(D^{(1)}\), vanishes strictly on \(\overline S_{\mathrm{ss}}\), and satisfies
     \[
       (p-1)\deg(U)=\sum_{s\in\overline S_{\mathrm{ss}}}\operatorname{ord}_s(h_1)\ge d_{\mathrm{drop}}=\sum_{s\in\overline S_{\mathrm{ssp}}}\operatorname{ord}_s(\bar V),
       \qquad
       (p+1)\deg(L_0)=d_{\mathrm{drop}}-\sum_{s\in\overline S_{\mathrm{ss}}}\operatorname{ord}_s(h_1)\le0.
     \]
     In particular, \(\deg(L_0)\le0\), \(\sum_{s\in\overline S_{\mathrm{ss}}}\operatorname{ord}_s(h_1)\ge(p-1)\deg(\det\mathbb E)\ge p-1\), and **no non-isotrivial semistable \(p\)-rank-one genus-two family over any smooth projective connected curve \(\overline S/k\) (even with arbitrarily many \(D^{(1)}\) boundary fibres) can avoid the supersingular locus** (\(\overline S_{\mathrm{ss}}\ne\varnothing\)). Moreover, whenever \(\overline S_{\mathrm{ssp}}=\varnothing\) (no smooth or compact-type superspecial fibres), \(\sum_{s\in\overline S_{\mathrm{ss}}}\operatorname{ord}_s(h_1)=\frac{p^2-1}{2}\deg(\det\mathbb E)\); in characteristic \(2\) this forces \(\deg(\det\mathbb E)\) to be even (equivalently, every non-isotrivial \(2\)-rank-one genus-two family with odd \(\deg(\det\mathbb E)\) satisfies \(\overline S_{\mathrm{ssp}}\ne\varnothing\)).
   The vanishing of \(\theta(L_0,L_0)\), holomorphicity of \(b\) at \(D^{(1)}\), vanishing of \(b\) at \(S_{\mathrm{ssp}}\), the exact degree identity \((p+1)\deg(L_0)+(p-1)\deg(U)=d_{\mathrm{drop}}\) with \(D^{(1)}\ne\varnothing\), and existence of both \(b\not\equiv0\) and non-isotrivial \(b\equiv0\) families are sharp across characteristics \(2\), \(3\), and \(5\).

## Part 3: Smooth inseparable specializations, bad-reduction kernel structure, and ordinary-curve wild-inertia sharpness (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g\ge2\) with nonzero Kodaira–Spencer class \(v_X(0)\in H^1(X_0,T_{X_0})\).

1. **Strong-semistability invariance under smooth inseparable specializations (including wild inertia \(p\mid e\)).** Let \(R\hookrightarrow R'=k[[v]]\) be a finite **separable** extension with \(t=u(v)\), \(u'(v)\ne0\), ramification index \(e=\operatorname{ord}_v(u)\ge1\), and different exponent \(\delta=\operatorname{ord}_v(u')\ge e-1\). Let \(f:\mathcal Z_{R'}\to\mathcal X_{R'}\) be a finite flat morphism of smooth projective connected \(R'\)-curves of genera \(g_Z,g_X\ge2\) such that \(f_{K'}\) is a cover and \(f_0:Z_0\to X_0\) is inseparable. Let \(m=\operatorname{ord}_{Z_0}(df)\ge1\) with isomorphism \(\psi_0=(v^{-m}df)|_{Z_0}:f_0^*\Omega^1_{X_0}\xrightarrow{\sim}\Omega^1_{Z_0}\), and let \(s\ge1\) be the least integer such that \(\mathcal Z_{R'}\times_{R'}R'/(v^{s+1})\) is a nontrivial deformation of \(Z_0\), with leading Kodaira–Spencer class \(v_Z^{(s)}\in H^1(Z_0,T_{Z_0})\setminus\{0\}\). Then \(m+s\le\delta+1\), with equality if and only if \(p\nmid s\); whenever \(p\nmid s\) (in particular whenever \(v_Z(0)\ne0\), so \(s=1\) and \(m=\delta\)), one has
   \[
     s\,v_Z^{(s)} = \bigl(v^{-\delta}u'(v)\bigr)\big|_{v=0}\cdot(\psi_0^\vee)^{-1}\bigl(f_0^*v_X(0)\bigr)\in H^1(Z_0,T_{Z_0}),
     \qquad
     E_{v_Z^{(s)}}\cong f_0^*E_{v_X(0)},
   \]
   so \(E_{v_Z^{(s)}}\) is strongly semistable **if and only if** \(E_{v_X(0)}\) is strongly semistable.
2. **Bad-reduction kernel structure, normalizer compactness, and branch purity.** Put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), and \(N=\ker\bigl(\mathrm{sp}:\pi_1(X_{\bar K})\twoheadrightarrow\pi_1(X_0)\bigr)\trianglelefteq U\).
   * The bad-reduction kernel satisfies \(N=O^{p'}(N)\) (equivalently \(N^{(p')}=\{1\}\)): \(N\) admits **no** nontrivial finite prime-to-\(p\) quotient, normal in \(U\) or not.
   * For every \(g\in G\), \(N\subseteq gUg^{-1}\iff gNg^{-1}\subseteq U\iff g\in N_G(N)\). When \(k=\overline{\mathbf F}_p\) and \(E_{v_X(0)}\) is strongly semistable, the normalizer \(N_G(N)\) is a **compact** open subgroup of \(G\).
   * For any semistable morphism \(f:\mathcal W^{\mathrm{st}}_{R'}\to\mathcal X_{R'}\) whose generic fibre \(f_{K'}\) is a cover and any separable horizontal component \(C\in\mathcal S_f\) of \(W_0\), the restriction of \(f\) to \(\mathcal U_C=\mathcal W^{\mathrm{st}}_{R'}\setminus\bigl(\operatorname{Sing}(W_0)\cup\bigcup_{C'\ne C}C'\bigr)\) is **étale** everywhere (every ramification point of \(f_0|_{\widetilde C}\) is a node of \(W_0\)).
3. **Sharpness of the wild-inertia single-leg wall for ordinary curves and solvable covers.** In characteristic \(3\), the smooth **ordinary** genus-two curve \(X_0:y^2=x(x-1)(x^3-x+1)\) (\(\det H=2\ne0\)) with Schiffer deformation \(X_t:y^2=x(x-1)(x-\alpha-t)(x^2+\alpha x+\alpha^2-1)\) (\(\alpha^3-\alpha+1=0\), \(v_X(0)=\frac12 v_{W_\alpha}\in C_{\mathrm{Sch}}(X_0)\) strictly and strongly semistable) admits a connected degree-\(6\) cover \(Z_K\to X_K\) (geometric Galois group \(S_3\), type \(3\)-by-\(3'\), obtained by pulling back the Verschiebung \(V_K:E_{1,K}^{(3)}\to E_{1,K}\) of the supersingular-to-ordinary Prym elliptic curve \(E_{1,t}:v^2=(x-\alpha-t)(x^2+\alpha x+\alpha^2-1)\) to the good-reduction degree 2 cover \(Y_t\to X_t\)) with bad reduction over \(R\) and wild inertia \(3\mid e_{\mathrm{st}}\). Thus no single-leg obstruction over \(R\) can exclude wild bad reduction at a strongly semistable point, even when \(X_0\) is ordinary and the Galois group is solvable of type \(p\)-by-\(p'\).

[Proof](../../Proofs/actions/cartier_kernel_isotropicity_non_ordinary_genus_two_compactness_and_wild_inertia_boundaries.md).
