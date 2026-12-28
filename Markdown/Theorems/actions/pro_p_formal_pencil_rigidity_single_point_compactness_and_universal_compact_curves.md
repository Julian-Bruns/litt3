# Pro-\(p\) formal pencil rigidity, single-point full-tower compactness, and universal compact one-parameter curves

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem develops the **formal pro-\(p\) \(\mathrm{PGL}_2\)-torsor trivialization** and **global Kronecker-square constancy** over the entire automorphism group \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) (removing the zero-distance restriction \(G_0\) of [global zero-distance homomorphism](global_zero_distance_homomorphism_and_char_two_genus_two_frobenius_dynamics.md)), breaks the Case-A single-point compactness wall on all of \(M\) in every characteristic \(p\ge2\) and genus \(g\ge2\), and closes the final remaining case (non-hyperelliptic even genus \(g=2m\ge4\) in characteristic \(2\)) for universal existence of compact one-parameter curves through every curve in \(\mathcal M_g(\overline{\mathbf F}_p)\).

## Part 1: Canonical pro-\(p\) formal trivialization, \(\mathrm{PGL}_2(R)\)-monodromy, and global Kronecker-square constancy on all of \(G\) (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\) with fraction field \(K=k((t))\), algebraic closure \(\bar K\), and \(t\)-adic completion \(\mathbf C_t=\widehat{\bar K}\) (with valuation ring \(\mathcal O_{\mathbf C_t}\)). Let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\), put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\trianglelefteq U\), \(H=N_G(N)\), and let \(G_0=\{g\in G:\|g\|_{\mathrm{BT}}=0\}\ge H\) be the open zero-distance subgroup of [two-legged Frobenius–Berkovich bundle dynamics](two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md).

Assume that there exist an integer \(r\ge0\) and a good-reduction cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) over \(R\) (corresponding to an open normal subgroup \(U_Y\trianglelefteq U\) with \(N\le U_Y\)) such that:
* the special fibre \(Y_0\) is **ordinary**;
* \(F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\) for a line bundle \(L_0\) of degree \(p^r(g_Y-1)\) on \(Y_0\), inducing the canonical nonconstant pencil \(\psi_0=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\) (\(s_0:Y_0\to\mathbf P^1_k\) finite separable of degree \(d_0\), \(i_0\ge0\)).

Write \(\mathcal E:=F_{\mathcal Y_R,\mathrm{abs}}^{r*}\mathcal E_{\mathcal Y}\) on \(\mathcal Y_R\) and \(\mathcal Y_m^{(m)}:=\mathcal Y_R^{(m)}\times_R\operatorname{Spec}(R/(t^m))\).

1. **Canonical pro-\(p\) formal trivialization and \(\mathrm{PGL}_2(R)\)-monodromy.** Let \(\dots\to\mathcal Y_R^{(m+1)}\xrightarrow{\pi_{m+1,m}}\mathcal Y_R^{(m)}\to\dots\to\mathcal Y_R^{(1)}=\mathcal Y_R\) be the canonical tower of good-reduction Galois \(p\)-covers over \(R\) where \(\pi_{m+1,m,0}:Y_0^{(m+1)}\to Y_0^{(m)}\) is the maximal elementary abelian \(p\)-cover of \(Y_0^{(m)}\), with composite \(\pi_m:\mathcal Y_R^{(m)}\to\mathcal Y_R\). Then:
   * every \(Y_0^{(m)}\) is **ordinary** (by Deuring–Shafarevich), and there exist compatible line bundles \(\mathcal L_m\) on \(\mathcal Y_m^{(m)}\) (with \(\mathcal L_1=L_0\), \(\mathcal L_{m+1}|_{\mathcal Y_m^{(m+1)}}\cong\pi_{m+1,m}^*\mathcal L_m\)) and compatible vector bundle isomorphisms \(\sigma_m:\pi_m^*\mathcal E|_{\mathcal Y_m^{(m)}}\xrightarrow{\sim}\mathcal L_m^\vee\oplus\mathcal L_m^\vee\) (\(\sigma_{m+1}|_{\mathcal Y_m^{(m+1)}}=\pi_{m+1,m}^*\sigma_m\)), inducing compatible morphisms \(\psi_m:\mathcal Y_m^{(m)}\to\mathbf P^1_{R/(t^m)}\) lifting \(\psi_0\circ\pi_{m,0}\);
   * there is a continuous group homomorphism
     \[
       \rho_{\mathrm{pro}\text{-}p} : \operatorname{Gal}\bigl(\mathcal Y_R^{(\infty)}/\mathcal Y_R\bigr) \longrightarrow \ker\bigl(\mathrm{PGL}_2(R)\twoheadrightarrow\mathrm{PGL}_2(k)\bigr)
     \]
     satisfying \(\psi_m\circ\gamma=(\rho_{\mathrm{pro}\text{-}p}(\gamma)\bmod t^m)\circ\psi_m\) on \(\mathcal Y_m^{(m)}\) for every \(m\ge1\) and every deck transformation \(\gamma\);
   * along any compatible chain of lifts \(P_m\in Y_0^{(m)}(k)\) over \(P\in Y_0(k)\), the completions of \(\psi_m\) at \(P_m\) glue to a convergent formal morphism
     \[
       \widehat\psi_P : \mathcal D_Y(P)(\mathbf C_t) \longrightarrow \mathbf P^1(\mathbf C_t)
     \]
     on the open residue disk \(\mathcal D_Y(P)\) reducing modulo \(\mathfrak m_{\mathbf C_t}\) to \(\psi_0|_{\mathcal D_Y(P)}\) and having exact Weierstrass degree \(p^{i_0}e_P(s_0)\) (so every fibre \(\widehat\psi_P^{-1}(c)\) for \(c\in\mathbf P^1(\mathbf C_t)\) has at most \(p^{i_0}e_P(s_0)\) points in \(\mathcal D_Y(P)(\mathbf C_t)\)).
2. **Global Kronecker-square constancy on all of \(G\).** Let \(x\in G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) be **any** element (of arbitrary Bruhat–Tits distance \(\|x\|_{\mathrm{BT}}\ge0\)), with normalized twin cover \(Y_{K'}\xleftarrow{f_1}W_{x,Y}\xrightarrow{f_2}Y_{K'}\) (corresponding to \(U_Y\cap xU_Yx^{-1}\)) and Deligne–Mumford semistable model \(\mathcal W^{\mathrm{st}}_{R'}\) over a finite separable extension \(R'/R\). Choose a compatible inverse system of geometrically connected components \(Z_m\) of \((W_{x,Y}\times_{f_1}Y^{(m)})\times_{W_{x,Y}}(W_{x,Y}\times_{f_2}Y^{(m)})\). Then there exists a **single constant matrix** \(A_x\in\mathrm{PGL}_2(\mathbf C_t)\) such that for **every** component \(C\subset W_{x,Y,0}\), every smooth non-nodal point \(Q\in C^\circ(k)\) (with \(P_i=f_{i,0}(Q)\)), and any compatible chain of lifts \(Q_m\in Z_{m,0}(k)\) over \(Q\) (inducing chains \(P_{i,m}=\tilde f_{i,m}(Q_m)\) over \(P_i\)), the exact rigid-analytic identity
   \[
     \widehat\psi_{P_2}\bigl(f_2(w)\bigr) \;=\; A_x\cdot\widehat\psi_{P_1}\bigl(f_1(w)\bigr)
     \qquad \forall\,w\in\mathcal D_{W_{x,Y}}(Q)(\mathbf C_t)
   \]
   holds on the entire open residue disk \(\mathcal D_{W_{x,Y}}(Q)\).
3. **Sharp contraction dichotomy and uniform inseparability bounds across all of \(G\) (all \(i_0\ge0\)).** For **every** \(x\in G\), the following are equivalent:
   \[
     x\in G_0 \quad\Longleftrightarrow\quad A_x\in\mathrm{PGL}_2(\mathcal O_{\mathbf C_t}) \quad\Longleftrightarrow\quad \mathcal H_1(W_x)\cap\mathcal H_2(W_x)\ne\varnothing.
   \]
   Moreover:
   * for every \(x\in G_0\), every horizontal component \(C\in\mathcal H_1(W_{x,Y})=\mathcal H_2(W_{x,Y})\) has inseparability degrees \(a_1(C)=a_2(C)\le i_0\);
   * for every \(x\in G\setminus G_0\), \(W_x\) is **completely contracted** (\(\mathcal H_1(W_x)\cap\mathcal H_2(W_x)=\varnothing\) and \(T_{W_x}=0\) identically on \(J(X_{\bar K})\)), and every horizontal component \(C\in\mathcal H_1(W_{x,Y})\) (contracted by \(f_{2,0}\) to a point \(P_2\in Y_0(k)\)) satisfies \(p^{a_1(C)}\le p^{i_0}e_{P_2}(s_0)\) (and symmetrically \(p^{a_2(C)}\le p^{i_0}e_{P_1}(s_0)\) for every \(C\in\mathcal H_2(W_{x,Y})\)).

## Part 2: Single-point compactness on all of \(M\) (all \(p\ge2\), all \(g\ge2\))

Keep the setup of Part 1, letting \(Y_H=X_0/\mathrm{sp}_*(H)\) and \(Y_{H,\bar K}\) be the terminal orbifold curves of the compact open subgroup \(H=N_G(N)\) over \(k\) and \(\bar K\) respectively (noting \(g(Y_{H,\bar K})\ge g(Y_H)\)).

1. **General single-point full-\(G\) compactness criterion.**
   * Whenever \(G_0\) is compact and its terminal orbifold curve \(Y_{G_0,\bar K}\) satisfies \(g(Y_{G_0,\bar K})\ge1\), we have \(G=G_0\) (unconditional compactness of all of \(G\)).
   * Whenever **\(i_0=0\)** (i.e. \(\psi_0=s_0:Y_0\to\mathbf P^1_k\) is separable):
     - **\(G_0=H=N_G(N)\) is unconditionally compact**, and every \(x\in G\setminus H\) satisfies \(\mathcal H_1(W_x)\cap\mathcal H_2(W_x)=\varnothing\) and \(T_{W_x}=0\);
     - **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact (\(G=H=N_G(N)\))** whenever **either** \(e_{\max}(s_0)<p\) (all \(g\ge2\), with no hypothesis on \(Y_H\)) **or** \(g(Y_{H,\bar K})\ge1\) (in particular whenever \(g(Y_H)\ge1\), valid in every characteristic \(p\ge2\) including \(p=2\) and \(p=3\), and automatic for every \(X_0\in U_g(\overline{\mathbf F}_p)\) with \(g\ge3\) and \(p>12(g-1)\)).
2. **Strictly semistable Schiffer-sum single-point compactness (all \(p\ge2\), all \(g\ge2\)).** Let \(\mathcal X\to S\) be a smooth projective non-isotrivial one-parameter family of genus-\(g\) curves over \(k=\overline{\mathbf F}_p\) (\(g\ge2\)). Suppose that at **even one** smooth closed point \(s_0\in S(k)\), the Kodaira–Spencer class \(v(s_0)\in\mathcal S_{X_0}^{\mathrm{tot}}\) is strictly semistable with subbundle \(\mathcal O_{X_0}(-D)\) (\(\deg D=g-1\)) such that:
   * \(\eta:=\mathcal O_{X_0}(2D)\otimes T_{X_0}\in J(X_0)(k)\) has prime-to-\(p\) order \(m\) and the cyclic cover \(X_m\to X_0\) classified by \(\eta\) is **ordinary** (in particular, \(m=1\) holds automatically whenever \(X_0\) is ordinary and \(2D\sim K_{X_0}\) is an effective theta characteristic, including every odd theta characteristic in odd characteristic and every nontrivial \(2\)-torsion divisor \(D_\eta=\frac12\operatorname{div}(du/u)\) on every ordinary curve in characteristic \(2\)); and
   * \(D\) contains at least one point of multiplicity prime to \(p\) (automatic whenever \(p\nmid(g-1)\), in particular for every even genus \(g=2m\) in characteristic \(2\), and whenever \(p\ge g\)).

   Then at \(s_0\) we have \(r=0\), \(Y_0\) ordinary, and \(i_0=0\), so \(G_0=H=N_G(N)\) is compact, and **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact on all of \(M\)** (with \(G=H=N_G(N)\) over \(K=\widehat{k(S)}_{s_0}\)) whenever **either**
   \[
     p \;\ge\; 4g - 3
   \]
   (in particular **every prime \(p\ge5\) in genus two** at any single ordinary Weierstrass Schiffer point \([v(s_0)]=[v_{W_i}]\), or any ordinary Schiffer point \([v_P]\) with \(p\nmid\operatorname{ord}(P-\iota P)\) and ordinary \(X_m\)) **or** \(g(Y_{H,\bar K})\ge1\).
3. **Strictly stable non-Schiffer single-point compactness in genus two (\(p\ge5\)).** Let \(\mathcal X\to S\) be a smooth projective non-isotrivial one-parameter family of genus-two curves over \(k=\overline{\mathbf F}_p\) with \(p\ge5\). Suppose that at **even one** smooth closed point \(s_0\in S(k)\), the Kodaira–Spencer class \([v(s_0)]=[v_{ij}^\pm]\in\mathbf PH^1(X_0,T_{X_0})\setminus C_{\mathrm{Sch}}(X_0)\) is one of the thirty canonical strictly stable strongly semistable directions of Part 5.2 of [two-legged Frobenius–Berkovich bundle dynamics](two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md) such that the Prym class \(\delta_{ij}^\pm=\mathcal O_{X_{ij}}(P_2+Q_2-P_1-Q_1)\in E_{ij}(k)\) (resp. \(P_2+Q_1-P_1-Q_2\)) has prime-to-\(p\) order \(m\) and the cyclic cover \(Y_0\to X_{ij}\) classified by \(\delta_{ij}^\pm\) is **ordinary**. Then \(r=0\), \(i_0=0\), \(e_{\max}(s_0)\le4<p\), and **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact on all of \(M\)** (with \(G=H=N_G(N)\) over \(K=\widehat{k(S)}_{s_0}\)).

## Part 3: Explicit characteristic-two rigid witnesses and universal existence of compact one-parameter curves across all of \(\mathcal M_g(\overline{\mathbf F}_p)\) (all \(p\ge2\), all \(g\ge2\))

1. **Explicit exact-rigidity witness of genus four over \(\mathbf F_2\).** Over \(k=\overline{\mathbf F}_2\), the smooth projective \((3,3)\)-curve
   \[
     X_1 :\quad x^2y^3 + y^2 + (x+1)y + x^3 + x + 1 \;=\; 0 \qquad \subset \mathbf P^1_x\times\mathbf P^1_y
   \]
   is non-hyperelliptic, ordinary, of genus \(g=4\), with canonical effective theta characteristic \(D_\eta=2P_1+P_2\) (\(P_1=(\infty,\infty)\), \(P_2=(0,\infty)\)), and the degree 2 Artin–Schreier cover \(Y_0:z^2+z=f:=y(x+1)\) is connected and étale over \(X_1\), defining a strictly semistable Kodaira–Spencer class \(v_1\in\mathcal S_{X_1}^{\mathrm{tot}}\) with \(r=0\), \(i_0=0\), and finite branch-value polynomial \(Q(z)=z^{10}+z^9+z^3+z+1\) (profile \((3,1,1,1)\) over all \(10\) roots of \(Q\) and \((2,2,1,1)\) over \(z=\infty\)). Consequently, for **every** smooth one-parameter curve \(S\to\mathcal M_4[n]\) (\(n\ge3\) odd) passing smoothly through \(X_1\) with tangent direction \([v_1]\), we have \(H=U\) at \(X_1\) and **exact rigidity**
   \[
     \operatorname{Aut}_{\bar K}(M_{X_{\bar K}}) \;=\; \pi_1(X_{\bar K})
     \qquad\text{and}\qquad
     \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}) \;=\; \pi_1(X_{\bar\eta}).
   \]
2. **Explicit ordinary bi-elliptic witnesses for every genus \(g\ge6\) in characteristic two.** Fix any integer \(g\ge6\), let \(E:y^2+xy=x^3+1\) over \(k=\overline{\mathbf F}_2\), choose \(\alpha\in\mathbf F_8\setminus\mathbf F_2\), \(c=\alpha^2+\alpha\), \(\gamma_1\in k\) with \(\gamma_1^2+\gamma_1=c^2\), and \(\gamma_2=\gamma_1+1\). For a general choice of \(x_0\in k^\times\), \(g-3\) distinct points \(Q_3,\dots,Q_{g-1}\in E(k)\setminus\{O,(0,1),x^{-1}(x_0)\}\), a function \(h_2\in H^0(E,\mathcal O(Q_3+\dots+Q_{g-1}))\) with simple poles at all \(Q_3,\dots,Q_{g-1}\), and \(\varepsilon\in k^\times\), the smooth curve \(X_1:W^2+W=h_1+\varepsilon h_2\) (\(h_1=(x-x_0)^{-1}\)) of genus \(g\) is ordinary, non-hyperelliptic, and equipped with the connected degree 2 cover \(Y_0:z^2+z=f:=\gamma_1 h_1+\gamma_2\varepsilon h_2+cW\) coming from a strictly semistable class \(v_1\in\mathcal S_{X_1}^{\mathrm{tot}}\) with \(r=0\), \(i_0=0\), \(\operatorname{Aut}_{\mathbf P^1}(B(z))=\{z\mapsto z+\beta:\beta\in\mathbf F_2+\mathbf F_2\alpha\}\), and \(g(Y_H)\ge1\) with \([H:U]\le2\). Consequently, for **every** smooth one-parameter curve \(S\to\mathcal M_g[n]\) (\(n\ge3\) odd) passing smoothly through \((X_1,v_1)\), **\(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})=H\) is compact** (of index at most \(2\) over \(\pi_1(X_{\bar K})\)), and whenever \(S\) is not contained in the proper closed automorphism locus \(\{X\in\mathcal M_g[n]:\operatorname{Aut}(X)\ne\{1\}\}\) we have **exact rigidity** \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})=\pi_1(X_{\bar\eta})\).
3. **Universal existence of compact one-parameter curves through every curve in \(\mathcal M_g(\overline{\mathbf F}_p)\) (all \(p\ge2\), all \(g\ge2\), zero exceptions).** For **every** prime \(p\ge2\), **every** genus \(g\ge2\), and **every** smooth projective connected curve \(X_0\in\mathcal M_g(\overline{\mathbf F}_p)\) (ordinary or non-ordinary, hyperelliptic or non-hyperelliptic), there exists a smooth irreducible one-parameter curve \(S\to\mathcal M_g\) over \(\overline{\mathbf F}_p\) passing through \(X_0\) such that over \(K_0=\overline{\overline{\mathbf F}_p(S)}\), **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is compact on all of \(M\)** (with no coreless common cover to any hyperbolic curve over \(K_0\)). Moreover, in characteristic \(p=2\), for every \(g=4\) and every \(g\ge6\), every curve \(X_0\in\mathcal M_g(\overline{\mathbf F}_2)\) lies on a smooth irreducible one-parameter curve \(S\to\mathcal M_g\) with **exact rigidity** \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})=\pi_1(X_{\bar\eta})\).

[Proof](../../Proofs/actions/pro_p_formal_pencil_rigidity_single_point_compactness_and_universal_compact_curves.md).
