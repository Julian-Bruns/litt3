# Global zero-distance homomorphism, higher-order \(\mathrm{PGL}_2\)-torsor rigidity, and characteristic-two genus-two Frobenius dynamics

Work over an algebraically closed field \(k\) of prime characteristic \(p\ge2\). This theorem develops the next global layer of [nodal morphism rigidity and Lange–Stühler pencils](nodal_morphism_rigidity_lange_stuhler_pencils_and_genus_two_instability_divisors.md) on the zero-distance subgroup \(G_0\) in every characteristic and genus, and completely determines the Frobenius–Verschiebung dynamics, elliptic-quotient Prym foliations, exact second instability divisor \(Z_2\), rigidity of the seven-point twin cover, and equilateral \(100\%\)-unstable family \(X_{t,t,t}\cong K_3(c^2)\) in \(\mathcal M_2^{\mathrm{ord}}(\overline{\mathbf F}_2)\).

## Part 1: Global zero-distance homomorphism, residue-disk invariance, and higher-order \(\mathrm{PGL}_2\)-torsor rigidity (all \(p\ge2\), all \(g\ge2\))

Assume \(k=\overline{\mathbf F}_p\) (\(p\ge2\)), let \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\). Put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\), and let \(G_0=\{g\in G:\|g\|_{\mathrm{BT}}=0\}\ge N_G(N)\) be the open zero-distance subgroup. Fix a Lange–Stühler good-reduction cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) over \(R\) (corresponding to an open normal subgroup \(U_Y\trianglelefteq U\) with \(N\le U_Y\)), an integer \(r\ge0\), and a line bundle \(L_0\) of degree \(p^r(g_Y-1)\) on \(Y_0\) with an isomorphism \(\theta:F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\xrightarrow{\sim}L_0^\vee\oplus L_0^\vee\) (where \(F_{\cdot,\mathrm{abs}}^r\) denotes the \(r\)-th iterate of absolute Frobenius), inducing the canonical nonconstant pencil \(\psi_0=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\) with finite separable \(s_0:Y_0\to\mathbf P^1_k\) of degree \(d_0\).

1. **Global continuous homomorphism \(\rho:G_0\to\mathrm{PGL}_2(\overline{\mathbf F}_p)\) and reduction of \(G_0\) to \(K_0=\ker(\rho)\).**
   * For **every** \(g\in G_0\) (with twin cover \(Y_{K'}\xleftarrow{f_1}W_{g,Y}\xrightarrow{f_2}Y_{K'}\) corresponding to \(U_Y\cap gU_Yg^{-1}\) and semistable model \(\mathcal W_{g,Y}^{\mathrm{st}}\)), the projectivized global absolute Frobenius pullback \(\mathbf P\bigl(f_{2,0}^*(\theta)\circ F_{W_{g,Y,0},\mathrm{abs}}^{r*}(\Phi_0)\circ f_{1,0}^*(\theta)^{-1}\bigr)\) is a **single constant matrix** \(B_g\in\mathrm{PGL}_2(\overline{\mathbf F}_p)\) across the **entire** nodal special fibre \(W_{g,Y,0}\) (all horizontal and all vertical components simultaneously). Setting \(A_g:=(B_g^T)^{-1}\) and \(A_g':=A_g^{(p^{-i_0})}\in\mathrm{PGL}_2(\overline{\mathbf F}_p)\), we have the scheme-theoretic identity
     \[
       s_0\circ f_{2,0} \;=\; A_g'\circ s_0\circ f_{1,0} \qquad \text{on all of } W_{g,Y,0}.
     \]
   * The map
     \[
       \rho : G_0 \longrightarrow \mathrm{PGL}_2(\overline{\mathbf F}_p), \qquad \rho(g) := (A_g')^{-1},
     \]
     is a **continuous group homomorphism** (for the discrete topology on \(\mathrm{PGL}_2(\overline{\mathbf F}_p)\)) whose kernel \(K_0:=\ker(\rho)\) is an **open normal subgroup** of \(G_0\) containing \(U_Y\).
   * **Compactness equivalence:** \(G_0\) is compact **if and only if** \(K_0=\ker(\rho)\) is compact (in which case \(\rho(G_0)\le\mathrm{PGL}_2(\overline{\mathbf F}_p)\) is automatically finite).
2. **Global fixed degeneration and residue-disk cluster invariance on \(K_0\).**
   * For every \(g\in G_0\), the flat degeneration \(\overline{\Gamma}_{g,0}\subset Y_0\times Y_0\) of the normalized joint image \(\Gamma_g=(f_1,f_2)(W_{g,Y})\) is supported inside the single bidegree-\((d_0,d_0)\) curve \((s_0\times s_0)^{-1}(\Gamma_{A_g'})\).
   * For **every** \(x\in K_0=\ker(\rho)\), we have \(s_0\circ f_{1,0}=s_0\circ f_{2,0}\) on all of \(W_{x,Y,0}\). Consequently:
     - \(\operatorname{Supp}(\overline{\Gamma}_{x,0})\subseteq (s_0\times s_0)^{-1}(\Delta_{\mathbf P^1})\) (a **single fixed curve** in \(Y_0\times Y_0\), independent of \(x\in K_0\));
     - the induced Jacobian correspondence \(T_{W_{x,Y}}\in\operatorname{End}(J(Y_{\bar K}))\hookrightarrow\operatorname{End}(J(Y_0))\) lies in the fixed finitely generated cone \(\sum_{C\in\Sigma_1}\mathbf Z_{\ge0}\,T_C\), where \(\Sigma_1\) is the finite set of irreducible components of \((s_0\times s_0)^{-1}(\Delta_{\mathbf P^1})\);
     - for every \(z_0\in\mathbf P^1(\overline{\mathbf F}_p)\), the \(d_0\)-tuple of open residue disks \(\mathcal U(z_0):=\bigsqcup_{P\in s_0^{-1}(z_0)}\mathcal D(P)=\{y\in Y(\bar K):s_0(\mathrm{red}_Y(y))=z_0\}\subset Y(\bar K)\) is **\(K_0\)-invariant**:
       \[
         f_1^{-1}\bigl(\mathcal U(z_0)\bigr) \;=\; f_2^{-1}\bigl(\mathcal U(z_0)\bigr) \qquad \forall\,x\in K_0,\ \forall\,z_0\in\mathbf P^1(\overline{\mathbf F}_p).
       \]
3. **Higher-order \(\mathrm{PGL}_2\)-torsor rigidity.** Let \(\mathcal E_{\mathcal Y}\) be the universal Kodaira–Spencer extension \(0\to T_{\mathcal Y_R/R}\to\mathcal E_{\mathcal Y}\to\mathcal O_{\mathcal Y_R}\to0\) on \(\mathcal Y_R\), and consider the \(\mathrm{PGL}_2\)-torsor (\(\mathbf P^1\)-bundle) \(\mathcal P_R:=\mathbf P\bigl(F_{\mathcal Y_R,\mathrm{abs}}^{r*}\mathcal E_{\mathcal Y}\bigr)\to\mathcal Y_R\).
   * **Trivial case (unconditional compactness of full \(G\)):** If \(\mathcal P_R\bmod t^n\) is trivial on \(\mathcal Y_n:=\mathcal Y_R\times_R\operatorname{Spec}(R/(t^n))\) for every \(n\ge1\), then \(\mathcal P_R\cong\mathcal Y_R\times_R\mathbf P^1_R\) globally over \(\mathcal Y_R\), the generic-fibre bundle \(F_{Y_{\bar K},\mathrm{abs}}^{r*}\mathcal E_{Y_{\bar K}}\) defines a nonconstant pencil \(\psi_{\bar K}:Y_{\bar K}\to\mathbf P^1_{\bar K}\) whose subfield \(\bar K(\psi_{\bar K})\subset\bar K(Y)\subset M\) is preserved setwise by **every** \(g\in G\), and therefore **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\)** is compact.
   * **Nontrivial case (cohomological obstruction rigidity on \(G_0\) and \(K_0\)):** Otherwise, there exists a unique largest integer \(n\ge p^r\ge1\) such that \(\mathcal P_R\bmod t^n\) is trivial on \(\mathcal Y_n\). Fixing a trivialization \(\sigma_n:\mathcal P_R|_{\mathcal Y_n}\xrightarrow{\sim}\mathcal Y_n\times\mathbf P^1\) lifting \(\mathbf P(\theta)\) on \(Y_0\), the obstruction to lifting \(\sigma_n\) to \(\mathcal Y_{n+1}\) is a **nonzero** cohomology class
     \[
       \eta_n \;\in\; \mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})\setminus\{0\}
     \]
     which satisfies, for **every** \(x\in G_0\) (with constant matrix \(B_x\in\mathrm{PGL}_2(k)\) from Part 1.1),
     \[
       \operatorname{Ad}(B_x)\bigl(f_{1,0}^*(\eta_n)\bigr) \;=\; f_{2,0}^*(\eta_n)
       \qquad \text{in } \mathfrak{pgl}_2\otimes_k H^1(W_{x,Y,0},\mathcal O_{W_{x,Y,0}}),
     \]
     and in particular for **every** \(x\in K_0=\ker(\rho)\) satisfies the untwisted identity
     \[
       f_{1,0}^*(\eta_n) \;=\; f_{2,0}^*(\eta_n)
       \qquad \text{in } \mathfrak{pgl}_2\otimes_k H^1(W_{x,Y,0},\mathcal O_{W_{x,Y,0}}).
     \]

## Part 2: Characteristic-two genus-two Frobenius–Verschiebung dynamics, elliptic-quotient Prym foliations, exact \(Z_2\), and the equilateral family \(X_{t,t,t}\)

Work over an algebraically closed field \(k\) of characteristic \(p=2\) (taking \(k=\overline{\mathbf F}_2\) in compactness and rigidity statements).

1. **Exact separable moduli parametrization of \(\mathcal M_2^{\mathrm{ord}}\) and Kodaira–Spencer pairing.** Over \((\mathbf G_m)^3_{u,v,w}\), the smooth projective family of ordinary genus-two curves
   \[
     X_{u,v,w} :\quad y^2 + x(x+1)y = u x^6 + u x^4 + (v+w)x^2 + v
     \quad\Longleftrightarrow\quad
     Z^2 + Z = \sqrt u\,x + \frac{\sqrt v}{x} + \frac{\sqrt w}{x+1}
   \]
   (via \(Z=\frac{y}{x(x+1)}+\sqrt u\,x+\frac{\sqrt v}{x}+\frac{\sqrt w}{x+1}\)) has Weierstrass points \(W_0=(0,\sqrt v)\), \(W_1=(1,\sqrt w)\), \(W_\infty=(\infty,\sqrt u)\), regular \(1\)-form \(\eta=\frac{dx}{x(x+1)}=\frac{dy}{y}\) with \(\operatorname{div}(\eta)=2W_\infty\), and defines an **étale** classifying morphism \((\mathbf G_m)^3_{u,v,w}\to\mathcal M_2^{\mathrm{ord}}\) surjecting onto \(\mathcal M_2^{\mathrm{ord}}(k)\) with \(S_3\)-orbits permuting \((u,v,w)\) as fibres. On the basis \(\{1,x,x^2\}\eta^2\) of \(H^0(X_{u,v,w},(\Omega^1)^{\otimes2})\), the Kodaira–Spencer pairing is given identically by
   \[
     \bigl\langle\mathrm{KS}(\dot u\partial_u+\dot v\partial_v+\dot w\partial_w),\,(c_0+c_1x+c_2x^2)\eta^2\bigr\rangle
     \;=\; c_0\frac{\dot v}{v} + (c_0+c_1+c_2)\frac{\dot w}{w} + c_2\frac{\dot u}{u},
   \]
   identifying \([\mathrm{KS}(\partial_u)]=[v_{W_\infty}]\), \([\mathrm{KS}(\partial_v)]=[v_{W_0}]\), \([\mathrm{KS}(\partial_w)]=[v_{W_1}]\), and cutting out the Schiffer conic as
   \[
     C_{\mathrm{Sch}}(X_{u,v,w}) \;=\; \bigl\{\det\theta(v)=0\bigr\} \;=\; \bigl\{u\dot v\dot w + v\dot w\dot u + w\dot u\dot v = 0\bigr\}.
   \]
2. **Elliptic-quotient strong semistability and three Prym foliations of unconditionally compact non-Schiffer families.**
   * **Elliptic-quotient criterion (all \(p\ge2\)):** On any smooth genus-one curve \(E/k\), every semistable vector bundle is strongly semistable, and pulling back a semistable vector bundle along any finite separable morphism \(\psi:Y\to E\) of smooth projective curves (wild or tame) preserves semistability.
   * **Three Prym foliations in \(\mathcal M_2^{\mathrm{ord}}\):** On \(X_{u,v,w}\), let \(L_\infty=\{\dot u=0\}\), \(L_0=\{\dot v=0\}\), \(L_1=\{\dot w=0\}\subset\mathbf PH^1(X_{u,v,w},T_{X_{u,v,w}})\). Pulling back along the three Artin–Schreier degree 2 covers \(\pi_i:Y_i\to X_{u,v,w}\) (\(W^2+W=\sqrt u\,x\), \(\sqrt v/x\), \(\sqrt w/(x+1)\)), each \(Y_i\) admits a degree 2 approximate cover (not unramified) \(\psi_i:Y_i\to E_i\) onto a smooth elliptic curve (e.g. \(E_\infty:\widetilde Y^2+x(x+1)\widetilde Y=(v+w)x^2+v\), independent of \(u\)), and for every nonzero tangent class \(v\) with \(\dot u=0\) (respectively \(\dot v=0\), \(\dot w=0\)), \(\pi_i^*(E_v)\cong\psi_i^*(V_{E_i})\) for a non-split (hence semistable and strongly semistable) rank-two extension \(0\to T_{E_i}(-D_i)\to V_{E_i}\to\mathcal O_{E_i}\to0\) of degree \(-2\) on \(E_i\). Consequently, **every** nonzero \(v\in L_\infty\cup L_0\cup L_1\) has **strongly semistable** \(E_v\) (strictly stable away from \(\{v_{W_0},v_{W_1},v_{W_\infty}\}\)).
   * **Unconditional full-\(M\) compactness over \(\overline{\mathbf F}_2\):** Let \(S\to(\mathbf G_m)^3_{u,v,w}\) be **any** smooth non-isotrivial one-parameter family over \(\overline{\mathbf F}_2\) whose coordinate functions \(u,v,w\in k(S)^\times\) do not all have the same maximal \(2\)-divisibility in \(k(S)\) (in particular, **every** non-isotrivial curve contained in any hyperplane \(\{u=c\}\), \(\{v=c\}\), or \(\{w=c\}\)). Then over \(K_0=\overline{k(S)}\), **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is compact on all of \(M\)** (with no boundary, base-genus, or Schiffer hypothesis).
3. **Universal Weierstrass-in-clump theorem, exact \(Z_2\), and Laszlo–Pauly Verschiebung dynamics.**
   * **Weierstrass-in-clump theorem (all \(e\ge1\)):** For every \(e\ge1\) (\(q=2^e\)), on \(F^e:X_{u,v,w}\to X^{(q)}=X_{U,V,W}\) (\((U,V,W)=(u^q,v^q,w^q)\)) and any nonzero Kodaira–Spencer class \(v_q=(\dot U,\dot V,\dot W)\) with \((A,B,C)=(\dot U/U,\dot V/V,\dot W/W)\), the Serre-dual functional \(L_{v_q}^{(e)}=\langle F^{e*}(v_q),-\rangle\) on \(H^0(X,\Omega_X^{\otimes(q+1)})\) restricts on \(k[x]_{\le q+1}\cdot\eta^{q+1}\) to \(B\,P(0)+C\,P(1)+A\,\operatorname{coeff}_{x^{q+1}}(P)\). Consequently, if \(e\ge1\) is the first unstable Frobenius pullback of \(E_{v_q}\) with maximal destabilizing subbundle \(\mathcal O_X(-D)\subset F^{e*}E_{v_q}\), then \(\deg(D)=q-1\), \(\iota^*(D)=D\), \(ABC\ne0\), and **all three Weierstrass points \(W_0,W_1,W_\infty\) lie in \(\operatorname{Supp}(D)\)**. Whenever \(D\) is reduced, \(D=W_0+W_1+W_\infty+\pi_x^*(E)\) for a reduced divisor \(E\) on \(\mathbf P^1\setminus\{0,1,\infty\}\) of degree \(2^{e-1}-2\), and the discrepancy functional
     \[
       \Delta_{v_q}^{(e)}\bigl(P(x)\bigr)
       := L_{v_q}^{(e)}\bigl(P(x)\,y\,\eta^{q+1}\bigr) - \Bigl(B\sqrt v\,P(0)+C\sqrt w\,P(1)+A\sqrt u\,\operatorname{coeff}_{x^{q-2}}(P)\Bigr)
     \]
     on \(k[x]_{\le q-2}\) has \((2^{e-1}-1)\times(2^{e-1}+1)\) Hankel matrix of rank at most \(2^{e-1}-2\).
   * **Exact \(Z_2\) in characteristic \(2\):** On \((\mathbf G_m)^3_{u,v,w}\), the second Frobenius-instability divisor \(Z_2\) is cut out **identically** by the single smooth hyperplane
     \[
       Z_2\cap\mathcal M_2^{\mathrm{ord}} \;=\; \{u+v+w=1\}/S_3,
     \]
     with unique unstable Kodaira–Spencer direction \(\dot u:\dot v:\dot w=u^{7/8}:v^{7/8}:w^{7/8}\) (transverse to \(Z_2\) outside \(u^7+v^7+w^7=0\)) and exact destabilizing divisor \(D=W_0+W_1+W_\infty\).
   * **Exact Laszlo–Pauly Verschiebung in \((u,v,w)\) coordinates:** Under the twist \(\mathcal M_{X_{u,v,w}}(2,T_X)\xrightarrow{\sim}\mathcal M_{X_{u,v,w}}(2,\mathcal O_X)\cong\mathbf P^3\) by \(B_{1,X}\) with \((a,b,c):=(u^{1/8},v^{1/8},w^{1/8})\), the Kodaira–Spencer plane \(\mathbf PH^1(X_{u,v,w},T_X)\) is the hyperplane \(\{Z_0=0\}\) with embedding
     \[
       Z^{(0)} \;=\; \Bigl(0 : a^2\frac{\dot u}{u} : b^2\frac{\dot v}{v} : c^2\frac{\dot w}{w}\Bigr),
     \]
     relative Frobenius \(F^*:\mathcal M_{X^{(2)}}(2,\mathcal O)\dashrightarrow\mathcal M_X(2,\mathcal O)\) acts on \(\mathbf P^3\setminus\{B_1\}\) (\(B_1=(1:1:1:1)\)) by
     \[
       V_{a,b,c}(Z_0:Z_1:Z_2:Z_3)
       \;=\; \Bigl(abc(Z_0+Z_1+Z_2+Z_3)^2 : a(Z_0Z_1+Z_2Z_3) : b(Z_0Z_2+Z_1Z_3) : c(Z_0Z_3+Z_1Z_2)\Bigr)
     \]
     (shifting \((a,b,c)\mapsto(a^{1/2},b^{1/2},c^{1/2})\) at each subsequent step), and satisfies the exact image exclusion
     \[
       V_{a,b,c}\bigl(\mathbf P^3\setminus\{B_1\}\bigr)\cap\{Y_0=0\} \;=\; C_{\mathrm{Sch}}\bigl(X^{(1/2)}\bigr)
     \]
     (so no strictly stable Kodaira–Spencer extension lies in the image of \(V\)).
4. **Infinitesimal rigidity of seven-point twin covers of \(X_{1,1,1}\).** On \(C=X_{1,1,1}:y^2+y=t+1/t+1/(t+1)\) over \(\overline{\mathbf F}_2\), one has \(\Sigma_1^{\mathbf P^2}(C)=\varnothing\), \(\Sigma_2^{\mathbf P^2}(C)=\{(0:1:1:1)\}\), and **\(\Sigma_3^{\mathbf P^2}(C)=\varnothing\)** over all of \(\overline{\mathbf F}_2\). Consequently, **every** coreless twin cover \(Z\rightrightarrows C\) preserving a matched seven-point clump (in particular, the degree-\(192\) coreless twin cover preserving \(\pi_t^{-1}(\mathbf P^1(\mathbf F_4))\) of [the seven-point twin cover](../involutions/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md)) satisfies \(W_1(Z)=0\) (infinitesimally rigid and isolated in \(\mathcal H_{2,2,d,d}[n]\)).
5. **The equilateral \(100\%\)-unstable family \(X_{t,t,t}\cong K_3(c^2)\).** Along the \(S_3\)-invariant equilateral family
   \[
     X_{t,t,t} :\quad y^2 + x(x+1)y = t(x^6+x^4+1) \qquad (t\in\mathbf G_m),
   \]
   setting \(t=c^4+c^2\) (\(\mu=c^2\)) gives an isomorphism \(X_{t,t,t}\cong K_3(c^2):w^3=\frac{u(u+1)}{u+c^2}\) over \(\overline{\mathbf F_2(t)}\), with the following exact invariants:
   * **\(100\%\) Frobenius instability over \(\overline{\mathbf F}_2^\times\):** On the \(S_3\)-invariant line \(L_{S_3}=\{(s:1:1:1)\}\subset\mathbf P^3\), the \(V\)-orbit \(Z^{(k)}=(s_k:1:1:1)\) of \(Z^{(0)}=(0:1:1:1)\) linearizes via \(u_0:=r=t^{1/4}\), \(u_k:=r(s_k^{2^{k-1}}+1)\) (\(k\ge1\)) to \(u_{k+1}=u_k^2+r\), giving \(u_k=\sum_{j=0}^k r^{2^j}\). Hence \(E_{v(t)}\) is **Frobenius-unstable at every single closed point \(t\in\overline{\mathbf F}_2^\times\)**, with exact first instability step
     \[
       e(t) \;=\; \begin{cases} m & \text{if }\operatorname{Tr}_{\mathbf F_{2^m}/\mathbf F_2}(t)=0, \\ 2m & \text{if }\operatorname{Tr}_{\mathbf F_{2^m}/\mathbf F_2}(t)=1, \end{cases}
       \qquad m := \bigl[\mathbf F_2(t):\mathbf F_2\bigr].
     \]
   * **Elliptic splitting and \(3\)-isogeny:** \(J(X_{t,t,t})\) is \((2,2)\)-isogenous to \(E_1\times E_2\), where \(E_1:v_1^2+v_1=(c^2+c)u_x+c^2/u_x\) and \(E_2:v_2^2+v_2=(c^2+c)u_x+(c+1)^2/u_x\) have \(j(E_1)=c^{-6}(c+1)^{-2}\) and \(j(E_2)=c^{-2}(c+1)^{-6}\), satisfying identically the characteristic-\(2\) modular relation \(j(E_1)^4+j(E_2)^4+j(E_1)^3j(E_2)^3=0\) of a cyclic \(3\)-isogeny.
   * **Exact semistable reduction attaining boundary equality:** Over the separable degree-\(6\) rational base change \(t=(1+\tau^3)/\tau^6\) (\(\mu=\tau^{-3}\)), \(X_{t,t,t}\) extends to a semistable family over \(\mathbf P^1_\tau\) with \(S_{\mathrm{Sch}}=\varnothing\), one \(D^{(0)}\)-fibre at \(\tau=0\) (\(E_{\mathrm{ss}}\vee E_{\mathrm{ss}}\), \(\delta_1=1\)), four \(D^{(2)}\)-fibres (\(\delta_0=9\) at \(\tau=\infty\) and \(\delta_0=3\) at each cube root \(\tau^3=1\)), and \(\deg(\det\mathbb E)=2\), attaining **exact equality** in both the genus-two boundary-thickness inequality (\(-20=-20\)) and the genus-two coreless Arakelov bound (\(4=4\)).

[Proof](../../Proofs/actions/global_zero_distance_homomorphism_and_char_two_genus_two_frobenius_dynamics.md).
