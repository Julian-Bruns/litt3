# Dormant-oper derangement compactness in \(\mathcal M_2\) and noncompact \(\mathcal D\)-elliptic sheaf Shimura curves

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem establishes a universal finite-field derangement criterion for full-\(M\) compactness of one-parameter families in \(\mathcal M_2(\overline{\mathbf F}_p)\) in **every** characteristic \(p\ge2\) (proving unconditional compactness of **every general complete-intersection curve** in \(\mathcal M_2[n]_{\overline{\mathbf F}_p}\), with completely explicit self-contained equations in characteristics \(2\) and \(5\)), and proves unconditional noncompactness of **all** four-point families \(K_{q+1}(\lambda)\) (\(q=p^a\ge2\), including \(X_{t,t,t}\cong K_3(c^2)\)) as well as the explicit genus-two \(\mathcal D\)-elliptic sheaf Shimura curve \(X^{R_1}\cong X_2(T)\) in \(\mathcal M_2^{\mathrm{ord}}(\overline{\mathbf F}_2)\).

## Part 1: Universal dormant-oper and Verschiebung-preimage derangement compactness in \(\mathcal M_2\) (all \(p\ge2\))

1. **Pointwise finite-field strong-semistability criteria (all \(p\ge2\)).**
   * **Odd characteristic (\(p\ge3\), arbitrary level \(N\ge1\)):** Let \(X/\mathbf F_q\) (\(q=p^m\)) be a smooth projective connected curve of genus \(2\), and let \(\mathcal Op_{N,X}^{\mathrm{Zzz...}}\) denote the finite \(\mathbf F_q\)-scheme of dormant \(\mathrm{PGL}_2^{(N)}\)-opers on \(X\) (equivalently, strictly stable bundles \([\mathbf P(E)]\in\mathcal M_X(\mathrm{PGL}_2)\) with \(E,F^*E,\dots,F^{(N-1)*}E\) semistable and \(F^{N*}E\) unstable). If
     \[
       \mathcal Op_{N,X}^{\mathrm{Zzz...}}(\mathbf F_q) \;=\; \varnothing,
     \]
     then **no** nonzero \(\mathbf F_q\)-rational Kodaira–Spencer class \(v\in H^1(X,T_X)(\mathbf F_q)\setminus\{0\}\) can have first Frobenius instability at any step \(e\ge N\). In particular, at level \(N=1\) (relevant for every \(p\ge5\)), \(\mathcal Op_{1,X}^{\mathrm{Zzz...}}(\mathbf F_q)=\varnothing\) forces **every** nonzero \(\mathbf F_q\)-rational Kodaira–Spencer class on \(X\) to have **strongly semistable** \(E_v\) (\(\Sigma^{\mathbf P^2}(X)\cap\mathbf P^2(\mathbf F_q)=\varnothing\)).
   * **Characteristic \(2\) (exact closed-form inversion of \(V_{a,b,c}\) and iterated Artin–Schreier tree):** Let \(X_{u,v,w}\) (\((u,v,w)\in(\mathbf F_q^\times)^3\), \(q=2^m\), \((a,b,c)=(u^{1/8},v^{1/8},w^{1/8})\)) be an ordinary genus-two curve in the parametrization of Part 2.1 of [global zero-distance homomorphism and char-two genus-two dynamics](global_zero_distance_homomorphism_and_char_two_genus_two_frobenius_dynamics.md). For **every** \(Y=(Y_0:Y_1:Y_2:Y_3)\in\mathbf P^3\setminus\{Y_0=0\}\), the fibre \(V_{a,b,c}^{-1}(Y)\) is a finite étale \((\mathbf Z/2\mathbf Z)^2\)-torsor solved explicitly (normalized to \(Z_0+Z_1+Z_2+Z_3=1\)) by
     \[
       s_1^2+s_1 = \frac{a(cY_2+bY_3)}{Y_0},\qquad
       s_2^2+s_2 = \frac{b(cY_1+aY_3)}{Y_0},\qquad
       s_3 = 1+s_1+s_2,
     \]
     \[
       Z_0 = \frac{bcY_1}{Y_0}+s_2s_3,\qquad
       Z_1 = Z_0+s_1,\qquad
       Z_2 = Z_0+s_2,\qquad
       Z_3 = Z_0+s_3.
     \]
     In particular, at level \(N=1\) (\(Y=B_1=(1:1:1:1)\)), for **every** \(k\ge0\) (\((a_k,b_k,c_k)=(a^{2^{-k}},b^{2^{-k}},c^{2^{-k}})\)) one has
     \[
       V_{a_k,b_k,c_k}^{-1}(B_1)\cap\mathbf P^3(\mathbf F_q) \;\ne\; \varnothing
       \quad\Longleftrightarrow\quad
       \operatorname{Tr}_{\mathbf F_q/\mathbf F_2}\bigl(u(v+w)\bigr) = \operatorname{Tr}_{\mathbf F_q/\mathbf F_2}\bigl(v(u+w)\bigr) = 0
     \]
     (independent of \(k\)). Whenever \(\bigl(\operatorname{Tr}_{\mathbf F_q/\mathbf F_2}(u(v+w)),\operatorname{Tr}_{\mathbf F_q/\mathbf F_2}(v(u+w))\bigr)\ne(0,0)\), **every** nonzero \(\mathbf F_q\)-rational Kodaira–Spencer class on \(X_{u,v,w}\) has **strongly semistable** \(E_v\). More generally, defining inductively \(\mathcal T_0^\circ=\{B_1\}\), \(\mathcal T_j:=V_{a^{2^{j-1}},b^{2^{j-1}},c^{2^{j-1}}}^{-1}(\mathcal T_{j-1}^\circ)\), and \(\mathcal T_j^\circ:=\mathcal T_j\setminus\{Z_0=0\}\), if \(\mathcal T_m(X_{u,v,w})(\mathbf F_q)=\varnothing\) for some \(m\ge1\), then no nonzero \(\mathbf F_q\)-rational Kodaira–Spencer class on \(X_{u,v,w}\) can have first Frobenius instability at any step \(e>m\).

2. **Global derangement, arithmetic single-point, and general-curve compactness in \(\mathcal M_2\) (all \(p\ge2\)).** Let \(S\to\mathcal M_2\) be a smooth non-isotrivial one-parameter family over \(k=\overline{\mathbf F}_p\) (replacing \(X_{\bar\eta}\) by a Frobenius twist so the classifying morphism is separable), defined over a finite field \(\mathbf F_{q_0}\) as \(S_0/\mathbf F_{q_0}\). For an integer \(N\ge1\), let \(\mathcal C_{N,S_0}\to S_0\) be \(\mathcal Op_{N,S_0}^{\mathrm{Zzz...}}\) when \(p\ge3\), or the iterated Artin–Schreier preimage scheme \(\mathcal T_N(S_0)\) (dropping components identically in \(\{Z_0=0\}\) at intermediate steps) when \(p=2\) and \(S\) meets \(\mathcal M_2^{\mathrm{ord}}\).
   * **Derangement and arithmetic single-point criterion:** Suppose that for some \(N\ge1\), \(\mathcal C_{N,S_0}\to S_0\) is finite and generically étale (say étale over a nonempty open \(S_0^\circ\subseteq S_0\)), and that the arithmetic Galois group \(\operatorname{Gal}(L_N/\mathbf F_{q_0}(S_0))\) of its splitting field acts on the geometric generic fibre with at least one **derangement** (fixed-point-free element)—which holds in particular **either** whenever the geometric Galois group \(\operatorname{Gal}(\overline{\mathbf F}_p(S)(\mathcal C_{N,S})/\overline{\mathbf F}_p(S))\) contains a derangement (automatic by Jordan's theorem whenever \(\mathcal C_{N,S}\) is geometrically irreducible of degree \(>1\)), **or** whenever there exists even **one** closed point \(s_0\in S_0^\circ(\mathbf F_{q'})\) with \(\mathcal C_{N,X_{s_0}}(\mathbf F_{q'})=\varnothing\). Then \(E_{v(s)}\) is **strongly semistable** at a positive density (hence infinitely many) smooth closed points \(s\in S(\overline{\mathbf F}_p)\), and therefore **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact on all of \(M\)** over \(K_0=\overline{\mathbf F_p(S)}\) (and exact, \([\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}):\pi_1(X_{\bar\eta})]=2\), whenever \(p\ge13\) and \(S\) meets \(U_2\)).
   * **General complete-intersection curves in every characteristic \(p\ge2\):** For every prime \(p\ge2\) and every \(n\ge3\) with \(p\nmid n\), the universal finite generically étale morphism \(\mathcal C_p\to\mathcal M_2[n]_{\overline{\mathbf F}_p}\) given by \(\mathcal T_1\) of degree \(4\) (\(p=2\)), \(\mathcal Op_{2,2,0}^{\mathrm{Zzz...}}\) of degree \(11\) (\(p=3\)), or \(\mathcal Op_{1,2,0}^{\mathrm{Zzz...}}\) of degree \((p^3-p)/24\ge5\) (\(p\ge5\)) is **irreducible of degree \(>1\)**. Consequently, **every general complete-intersection one-parameter curve** \(S=\mathcal M_2[n]\cap H_1\cap H_2\) over \(\overline{\mathbf F}_p\) has **unconditionally compact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\)** (exact for every \(p\ge13\)).

## Part 2: Explicit Artin–Schreier compactness in characteristic \(2\) and the exact dormant-oper quintic in characteristic \(5\)

1. **Characteristic \(2\) (explicit level-\(1\) and level-\(2\) criteria):** Let \(S\to(\mathbf G_m)^3_{u,v,w}\to\mathcal M_2^{\mathrm{ord}}\) be **any** smooth non-isotrivial one-parameter family over \(\overline{\mathbf F}_2\).
   * If at least one of \(u(v+w)\), \(v(u+w)\), \(w(u+v)\) does **not** belong to \(\wp(\overline{\mathbf F}_2(S))=\{f^2+f:f\in\overline{\mathbf F}_2(S)\}\), then at least \(1/2\) (generically \(3/4\)) of all \(\mathbf F_{q_0^d}\)-points of a model \(S_0/\mathbf F_{q_0}\) have every \(\kappa(s)\)-rational Kodaira–Spencer class strongly semistable, and **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is unconditionally compact on all of \(M\)**.
   * Inside the isosceles plane \(\{v=w\}\) (\(b=c\)) on the level-\(1\) split locus \(b(a+b)=s_2^2+s_2\), the four points of \(\mathcal T_1=V_{a,b,b}^{-1}(B_1)\) split into two Branch-A points (\(s_1=0\)) with level-\(2\) Artin–Schreier invariants \(h_1(Q_A)=ab\), \(h_2(Q_A)\equiv ab(s_2+1)\pmod{\wp}\) and two Branch-B points (\(s_1=1\), \(Z_2=Z_3\)) with \(h_1(Q_B)=0\) and
     \[
       h_2(Q_B) \;\equiv\; \frac{b^2(b^2+a^2s_2)}{ab+s_2} \pmod{\wp}.
     \]
     The numerator \(b^2+a^2s_2\) vanishes identically **if and only if** \((a+b)\bigl(a^4+b(a+b)\bigr)=0\), cutting out precisely the equilateral family \(X_{t,t,t}\) (\(a=b\)) and the isosceles Shimura curve \(X_1(d)=X_2(d+1)\) (\(a^4=b(a+b)\)).

2. **Characteristic \(5\) (exact dormant-oper quintic and full \(S_5\) monodromy):** On every smooth genus-two curve \(X:y^2=f(x)=x^5+a_4x^4+a_3x^3+a_2x^2+a_1x+a_0\) over \(\overline{\mathbf F}_5\), every \(\mathrm{PGL}_2\)-oper is given uniquely by \(u''+Q(x)u=0\) with \(Q(x)=3\frac{(f')^2-ff''}{f^2}+\frac{3x^3+c_2x^2+c_1x+c_0}{f}\), and its \(5\)-curvature vanishes **if and only if** \(Q^2+2Q''=0\) identically. Clearing denominators and dividing by \(f^2\) eliminates \(c_1,c_0\) uniquely as polynomials in \(c_2\) and cuts out \(\mathcal Op_{1,X}^{\mathrm{Zzz...}}\) identically by the single explicit monic quintic
   \[
     P_f(t) \;=\; t^5 + a_4t^4 + a_3t^3 + (a_2-a_4^3)t^2 + \bigl(a_1+a_2a_4-a_3^2+2a_3a_4^2-2a_4^4\bigr)t + \bigl(a_0+2a_1a_4-2a_2a_3-2a_2a_4^2+a_3^2a_4+2a_3a_4^3+a_4^5\bigr) \;=\; 0,
   \]
   which simplifies identically to \(P_f(t)=f(t)\) whenever \(a_4=a_3=0\).
   * **Full \(S_5\) geometric monodromy:** Already along the one-parameter pencil \(y^2=x^5+x^2+x+s\) over \(\overline{\mathbf F}_5(s)\), the geometric Galois group of \(P_f\) is all of \(S_5\); in particular, \(\operatorname{Gal}\bigl(\overline{\mathbf F}_5(\mathcal M_2)(\mathcal Op_{1,2,0}^{\mathrm{Zzz...}})/\overline{\mathbf F}_5(\mathcal M_2)\bigr)=S_5\).
   * **Compactness and contrast with \(C_{5,4,\lambda}/H\):** Every smooth non-isotrivial family \(S\to\mathcal M_{2,\overline{\mathbf F}_5}\) whose quintic \(P_f(t)\) has a derangement over \(\overline{\mathbf F}_5(S)\)—or over \(\mathbf F_5\) passes through any curve with separable rootless \(P_f(t)\) over \(\mathbf F_5\) (such as \(y^2=x^5+x^2+1\) with splitting type \((2,3)\), or \(y^2=x^5+2x^3+x+1\) with irreducible quintic \(P_f(t)=t^5+2t^3+2t+1\), which remains rootless over \(\mathbf F_{5^r}\) for every \(5\nmid r\))—has **unconditionally compact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\)**. By contrast, identically for every quintic one has \(P_f(a_4)=a_0+3a_1a_4+3a_2a_3\), which vanishes identically along the noncompact genus-two Shimura family \(C_{5,4,\lambda}/H\) of [Mumford graph rigidity](mumford_graph_rigidity_and_berkovich_topological_compactness_of_common_covers.md), supplying the explicit rational dormant-oper section \(t(\lambda)=-\lambda/(\lambda^2-1)\).

## Part 3: Unconditional noncompactness of \(K_{q+1}(\lambda)\) for every prime power \(q=p^a\ge2\) via \(\mathcal D\)-elliptic sheaf Shimura stacks

Let \(q=p^a\ge2\) be **any** prime power (in any characteristic \(p\ge2\)), and let \(K_{q+1}(\lambda):w^{q+1}=\frac{u(u-1)}{u-\lambda}\) be the smooth projective genus-\(q\) curve over \(K_0=\overline{\mathbf F_p(\lambda)}\) (giving \(X_{t,t,t}\cong K_3(c^2)\) when \(q=2\)). Over \(F=\mathbf F_q(T)\) (\(A=\mathbf F_q[T]\)), let \(\mathcal D_0\) be the quaternion division algebra ramified precisely at \(R_0=\{(T),(T+1)\}\) (split at \(\infty\)), let \(\mathcal X^{R_0}\) be the moduli stack of \(\mathcal D_0\)-elliptic sheaves, and let \(I=(\mathfrak q)\subset A\) be any degree-\(2\) prime ideal.

1. The coarse moduli curve \(X^{R_0}_{\bar F}\) has genus \(0\) with exactly \(4\) elliptic points, each having tame cyclic stabilizer \(\mathbf F_{q^2}^\times/\mathbf F_q^\times\cong\mathbf Z/(q+1)\mathbf Z\). Any geometric connected component \(Y_I\) of \((X^{R_0}_I)_{\bar F}\) is a smooth projective Mumford curve over \(F_\infty\) of genus \(g(Y_I)=1+q^2(q^2+1)(q-1)^2\ge21\), finite étale over the stack \(\mathcal X^{R_0}_{\bar F}\).
2. The cross-ratio \(\lambda_0\in\bar F\) of the \(4\) elliptic points is transcendental over \(\overline{\mathbf F}_p\), so \(Y_I\) and \(K_{q+1}(\lambda_0)\) share a **common cover** over \(K_0=\overline{\mathbf F_p(\lambda_0)}\cong\overline{\mathbf F_p(\lambda)}\).
3. For every good prime \(\mathfrak p\subset A\) (\(\mathfrak p\notin R_0\cup\{I,\infty\}\)), composing the Hecke correspondence \(T_{\mathfrak p}\) on \(X^{R_0}_I\) with a component-identifying element of \(\mathrm{GL}_2(A/I)\) yields a connected **Hecke twin cover** \(W_{\mathfrak p}\rightrightarrows Y_I\) birational onto its image in \(Y_I\times Y_I\) of exact bidegree \((q^{\deg\mathfrak p}+1,q^{\deg\mathfrak p}+1)\to\infty\). Consequently, **\(\operatorname{Aut}_{K_0}(M_{K_{q+1}(\lambda)})\) is unconditionally noncompact over \(K_0=\overline{\mathbf F_p(\lambda)}\) for every prime power \(q=p^a\ge2\)**; in particular, in characteristic \(2\), **\(X_{t,t,t}\cong K_3(c^2)\) is unconditionally noncompact over \(\overline{\mathbf F_2(t)}\)**.

## Part 4: Exact equation, \(V\)-orbit linearization, uniqueness, and noncompactness of the genus-two Shimura curve \(X^{R_1}\cong X_2(T)\) in \(\mathcal M_2^{\mathrm{ord}}(\overline{\mathbf F}_2)\)

Over \(\mathbf P^1_d\setminus\{0,1,\infty\}\) in characteristic \(2\), define the explicit isosceles genus-two family
\[
  X_2(d) :\quad y^2 + x(x+1)y \;=\; d(d+1)(x^6+x^4) + d(d+1)^3,
  \qquad X_1(d) := X_2(d+1),
\]
and its separable degree-\(2\) pullback \(X_2(T):=X_2\bigl(\frac{T}{(T+1)^2}\bigr)\) (and \(X_1(T):=X_1\bigl(\frac{T}{(T+1)^2}\bigr)=X_2\bigl(\frac{T^2+T+1}{(T+1)^2}\bigr)\)) over \(\mathbf P^1_T\).

1. **Exact \(V\)-orbit linearization and \(100\%\) Frobenius instability:** On the isosceles plane \(\{Z_2=Z_3\}\) (\((x:y:1:1)\mapsto\bigl(ab(x+y):\frac{a}{b}\frac{xy+1}{x+y}:1:1\bigr)\)), put \(s_0:=d^{1/4}\) for \(X_2(d)\) (respectively \((d+1)^{1/4}\) for \(X_1(d)\)), \(X_k:=x_k^{2^{k-1}}\), \(Y_k:=y_k^{2^{k-1}}\) (\(k\ge1\)). Then the entire \(V\)-orbit of the tangent class \(Z^{(0)}\) lies on the invariant line
   \[
     X_k = 1 + (s_0+1)w_k,\qquad Y_k = 1 + s_0 w_k,\qquad w_k = \frac{z_k}{s_0(s_0+1)},
   \]
   where \(z_1=s_0^2+s_0\) and \(z_{k+1}=z_k^2+s_0\), hence \(z_k=\sum_{j=0}^k s_0^{2^j}\) for all \(k\ge1\). Consequently, \(E_{v(d)}\) is **Frobenius-unstable at every closed point \(d\in\overline{\mathbf F}_2\setminus\{0,1\}\)** with exact first instability step
   \[
     e(d) \;=\; \begin{cases} m & \text{if }\operatorname{Tr}_{\mathbf F_{2^m}/\mathbf F_2}(d)=0, \\ 2m & \text{if }\operatorname{Tr}_{\mathbf F_{2^m}/\mathbf F_2}(d)=1, \end{cases}
     \qquad m := [\mathbf F_2(d):\mathbf F_2].
   \]
   Since \(d=\frac{T}{(T+1)^2}\) satisfies \(\operatorname{Tr}_{\mathbf F_{2^m}/\mathbf F_2}(d)=0\) identically, \(X_2(T)\) has exact first instability step \(e(X_2(T))=\deg(\mathfrak p)\) and destabilizing clump size \(2^{\deg(\mathfrak p)}-1\) at every good prime \(\mathfrak p\subset\mathbf F_2[T]\).
2. **Elliptic splitting, Igusa discriminant, and exact boundary equality:** On all of \((\mathbf G_m)^3_{u,v,w}\), the Igusa invariants satisfy \(J_{10}/J_2^5=uvw\) identically; on the isosceles locus \(\{v=w\}\) (with \(c^2+c=\sqrt u\)), the two elliptic quotients \(E_1,E_2\) of \(X_{u,v,v}\) have exact \(j\)-invariants \(j(E_1)=(c^4v)^{-1}\) and \(j(E_2)=((c+1)^4v)^{-1}\). For \(X_2(T)\) (respectively \(X_1(T)\)), these give \(j(E_1)=j(E_{A2})=\frac{(T+1)^{12}}{T^3(T^2+T+1)^3}\) and \(j(E_2)=j(E_{B1})=\frac{(T+1)^{12}}{T(T^2+T+1)^5}\) (respectively \(j(E_{B2})=\frac{(T+1)^{12}}{T^5(T^2+T+1)}\)). Over \(\mathbf P^1_T\) (with \(s=T+1\)), the explicit \(\mathbf F_2(T)\)-model
   \[
     \widetilde X_2(T) :\quad Y^2 + \bigl(1+(s+s^2)Z^2+s^2Z^3\bigr)Y \;=\; s + Z + (s+s^3)Z^2 + (s+s^2)Z^3 + (s^2+s^5)Z^4 + Z^5 + (s^4+s^5+s^7)Z^6
   \]
   is isomorphic to \(X_2(T)\) over \(\overline{\mathbf F_2(T)}\), has smooth supersingular good reduction \(Y^2+Y=Z^5+Z\) at \(T=1\), four \(D^{(2)}\) \(\Theta\)-graph fibres at \(T=0,\infty\) (thicknesses \((1,1,1)\), \(\delta_0=3\), \(|\Phi|=3\)) and \(T=\omega,\omega^2\) (thicknesses \((1,3,3)\), \(\delta_0=7\), \(|\Phi|=15\)), and \(\deg(\det\mathbb E)=2\), attaining **exact equality** (\(-20=-20\) and \(4=4\)) in both the genus-two boundary-thickness inequality and the genus-two coreless Arakelov bound.
3. **Isosceles invariant-line uniqueness:** In the isosceles plane \(\{Z_2=Z_3\}\), a non-equilateral curve admits a \(V\)-invariant line \(x+1=c_k(y+1)\) through \(B_1\) **if and only if** \(a_k^4=b_k(a_k+b_k)\) identically, whose unique non-equilateral solution is \(X_1(d)=X_2(d+1)\).
4. **Identification with \(X^{R_1}\) and unconditional noncompactness:** Over \(F=\mathbf F_2(T)\), let \(\mathcal D_1\) be the quaternion division algebra ramified at \(R_1=\{(T),(T^2+T+1)\}\) (split at \(\infty\)), and let \(X^{R_1}/F\) be the moduli curve of \(\mathcal D_1\)-elliptic sheaves. Then \(X^{R_1}\) has genus \(2\), zero elliptic points, unconditionally noncompact \(\operatorname{Aut}_{\overline F}(M_{X^{R_1}})\) via its Hecke twin covers \(T_{\mathfrak p}\) of exact bidegree \((2^{\deg\mathfrak p}+1,2^{\deg\mathfrak p}+1)\to\infty\), \(\deg(\det\mathbb E)=2\), \(J(X^{R_1})\sim E_{A2}\times E_{B1}\) with faithful non-hyperelliptic Atkin–Lehner involution \(w_T\), and is isomorphic over \(\overline{\mathbf F_2(T)}\) to \(X_2(T)\) or \(X_1(T)\). In particular, **\(\operatorname{Aut}_{K_0}(M_{X_2(d)})\) is unconditionally noncompact over \(K_0=\overline{\mathbf F_2(d)}\)**, giving a second genuinely distinct \(100\%\)-unstable noncompact one-parameter family in \(\mathcal M_2^{\mathrm{ord}}(\overline{\mathbf F}_2)\) (whose Jacobian splits into two **non-isogenous** elliptic curves \(E_{A2}\not\sim E_{B1}\), unlike the \(3\)-isogenous splitting of \(X_{t,t,t}\)).

[Proof](../../Proofs/actions/dormant_oper_derangement_compactness_and_d_elliptic_sheaf_shimura_curves.md).
