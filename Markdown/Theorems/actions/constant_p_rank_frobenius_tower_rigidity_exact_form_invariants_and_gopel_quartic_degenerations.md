# Constant-\(p\)-rank Frobenius-tower rigidity, exact-form invariants, and Göpel quartic degenerations

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem develops the full non-adjoint-ordinary single-point rigidity theory in **Regime 1B**: for **every** constant-\(p\)-rank curve \(\gamma(Y_0)=\gamma(Y_{\bar K})\in\{0,\dots,g(Y_0)\}\) across all \(p\ge2\) and \(g\ge2\) (with no ordinarity or adjoint-ordinarity hypothesis), it constructs a smooth good-reduction Frobenius-twisted double tower killing \(H^1(-,\mathcal O)\) integrally with zero denominator and proves unconditional full-\(M\) compactness whenever finite-height good-reduction trivialization holds (\(M_{\mathrm{good}}(N_0)=\infty\)); whenever \(\mathcal A(U_Y)\) is finite (automatic for **all** \(p\)-rank-\(0\) / \(100\%\) supersingular families in every genus \(g\ge2\) and characteristic \(p\ge2\)), it establishes the exact exponential-doubling threshold law \(M(N+g'-f')\ge2M(N)\), GFGA algebraization when \(M(N_0)=\infty\), exact leading valuation \(v_t(d\phi_N)=M(N-1)\) across all \(p\ge2\), a canonical nonzero exact-form subspace \(W_\infty\subseteq H^0(Y'_0,B_{1,Y'_0})\) with exact \(+1\) normalized pullback and rational-function invariance \(L_\infty\subseteq k(Y'_0)\) across all of \(K_0\), an Exact Non-Collision Lemma yielding a uniformly finite diagonal-coincidence reduction locus \(S_\infty\) when \(a(Y'_0)=1\), and unconditional full-\(M\) compactness whenever \(L_\infty=k(Y'_0)\); and in **Regime 1B-jump** (Göpel \(V_4\)-deformations with supersingular Prym \(E_{1,0}\) and ordinary \(X_0,E_{2,0},E_{3,0}\), such as Benchmark 1B-1 over \(\overline{\mathbf F}_5\)), it determines the exact canonical plane quartic quotient \(\mathcal Q_R=\mathcal Y_R/\langle\tilde\iota\rangle\), the exact \(K_0\)-degeneration \(\overline{\Gamma}_{x,Q,0}=n_+\Delta_{Q_0}+n_-\Gamma_{\bar\tau}\) with \(1\le n_+\le2n_-\), \((n_+-n_-)^2-2n_+n_-\le n_++n_-\), \(t_1t_2\le1/3\), universal inseparability \(a_C\ge1\) on \(\mathcal H_-\), \(p\)-divisibility \(p\mid n_-\) (sharpened to \(p^2\mid n_-\) or \(p^3\mid n_-\) via ordinary Prym obstructions), and exact infinite-order diagonal pro-\(p\) monodromy \(\mathcal A(\hat\gamma_1)\) of valuation \(1+m/(p-1)\) (\(m\ge2\)).

## Part 1: Smooth constant-\(p\)-rank double-tower trivialization and finite-height compactness (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\) with fraction field \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be **any** smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\) and minimal Galois Lange–Stühler cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) (\(U_Y\trianglelefteq U=\pi_1(X_{\bar K})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\le U_Y\), \(F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\), canonical pencil \(\psi_0=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\) at arbitrary \(r\ge0,i_0\ge0\)). Assume \(\mathcal Y_R\) has **constant \(p\)-rank**
\[
  f \;:=\; \gamma(Y_0) \;=\; \gamma(Y_{\bar K}) \;\in\; \{0,1,\dots,g(Y_0)\}.
\]
Let \(\mathcal Y_R^{(m)}\to\mathcal Y_R\) (\(m\ge0\), \(\mathcal Y_R^{(0)}=\mathcal Y_R\)) be the canonical good-reduction maximal elementary abelian \(p\)-tower over \(R\) (with Galois group \(P_m=\operatorname{Gal}(\mathcal Y_R^{(m)}/\mathcal Y_R)\), genus \(g_m\), and constant \(p\)-rank \(f_m:=\gamma(Y_0^{(m)})=\gamma(Y_{\bar K}^{(m)})\), \(d_m:=g_m-f_m\)). For each \(N\ge0\), write \(R_N:=k[[u_N]]\) (\(u_N=t^{1/p^N}\)), let \(\mathcal C_N:=\mathcal C^{(-N)}/R_N\) denote the \(N\)-th inverse relative Frobenius twist of any smooth \(R\)-curve \(\mathcal C/R\) (so relative Frobenius \(F_{\mathrm{rel}}^N:\mathcal C_N\to\mathcal C\times_R R_N\) is an \(R_N\)-morphism), and put \(\mathcal E_N:=(F_{\mathrm{rel}}^N)^*F_{\mathcal Y_R,\mathrm{abs}}^{r*}\mathcal E_{\mathcal Y}\) and \(\mathcal P_N:=\mathbf P(\mathcal E_N)\) on \(\mathcal Y_N\).

1. **Zero-denominator integral cohomology vanishing on the smooth double tower.** For **any** smooth projective connected curve \(\mathcal C\to\operatorname{Spec} R\) of genus \(g\) and constant \(p\)-rank \(f=\gamma(C_0)=\gamma(C_{\bar K})\) (\(d:=g-f\)):
   * the \(d\)-step Frobenius matrix \(B_d(t)=A(t)A^{[p]}(t)\cdots A^{[p^{d-1}]}(t)\) on \(H^1(\mathcal C,\mathcal O_{\mathcal C})\) has exact rank \(f\) over both \(K\) and \(k\), so by Smith normal form over \(R\) its image \(M^{\mathrm{ss}}:=\operatorname{im}(B_d(t))\subseteq H^1(\mathcal C,\mathcal O_{\mathcal C})\) is a free \(R\)-direct summand of rank \(f\) on which \(F^*\) acts via \(U(t)\in\mathrm{GL}_f(R)\);
   * solving \(X_0^{-1}U(0)X_0^{[p]}=I_f\) over \(k\) and forming the \(t\)-adically convergent infinite product \(\widetilde X(t)=\prod_{k=0}^\infty(X_0^{-1}U(t)X_0^{[p]})^{[p^k]}\in\mathrm{GL}_f(R)\) produces an \(F^*\)-fixed \(R\)-basis of \(M^{\mathrm{ss}}\), which by surjectivity of \(\wp:R\to R\) identifies \(M^{\mathrm{ss}}=R\otimes_{\mathbf F_p}H^1_{\mathrm{\acute{e}t}}(\mathcal C,\mathbf F_p)\);
   * consequently, pulling back along the composite morphism of **smooth** \(R_d\)-curves
     \[
       \bigl(\mathcal C^{(1)}\bigr)_d \;\xrightarrow{\ (\pi_1)_d\ }\; \mathcal C_d \;\xrightarrow{\ F_{\mathrm{rel}}^d\ }\; \mathcal C\times_R R_d
     \]
     induces the **identically zero** map \(H^1(\mathcal C\times_R R_d,\mathcal O)\to H^1((\mathcal C^{(1)})_d,\mathcal O)\) over \(R_d\).

   Iterating with \(N_0=0\) and \(N_{m+1}=N_m+d_m\) produces a smooth good-reduction Frobenius-twisted tower \(\mathcal Y_m:=(\mathcal Y_R^{(m)})_{N_m}/R_{N_m}\) on which \(\sigma_0\) lifts compatibly modulo \(t^{2^m}\) to global trivializations \(\sigma_m^{\mathrm{dt}}\) of \(\pi_m^*\mathcal E_{N_m}|_{\mathcal Y_m/(t^{2^m})}\), recovering the canonical evaluation map \(\widehat\Psi:\widetilde Y^{\mathrm{good}}(\mathbf C_t)\to\mathbf P^1(\mathbf C_t)\) and the global continuous homomorphism \(\mathcal A:G\to\mathrm{PGL}_2(\mathbf C_t)\) of Part 1 of [Frobenius–pro-\(p\) rigidity](frobenius_pro_p_rigidity_generic_ordinarity_and_supersingular_compactness.md) using **only smooth models over \(R_{N_m}\)** (no bad-reduction semistable models).

2. **Finite-height good-reduction compactness (arbitrary \(\mathcal A(U_Y)\), zero adjoint-ordinarity hypothesis).** For each \(N\ge0\), define the good-reduction trivialization threshold
   \[
     M_{\mathrm{good}}(N) \;:=\; \sup\Bigl\{\alpha\in\mathbf Q_{>0} \;:\; \exists\,m\ge0\text{ such that }\pi_m^*\mathcal P_N\big|_{(\mathcal Y_R^{(m)})_N/(t^\alpha)}\text{ is trivial}\Bigr\} \;\in\; \mathbf Q_{>0}\cup\{\infty\}.
   \]
   If \(M_{\mathrm{good}}(N_0)=\infty\) for **some** integer \(N_0\ge0\) (whether \(\mathcal A(U_Y)\) is finite or infinite, and for arbitrary \(r\ge0,i_0\ge0\)), then \(\mathcal P_{N_0}\) admits strictly compatible trivializations \(\sigma_m\) on \((\mathcal Y_R^{(k(m))})_{N_0}/(t^m)\) (\(m\ge1\)), whose maximal common relative-Frobenius factorization \(0\le j_0\le N_0+i_0\) produces a strictly nonzero \(\mathrm{GL}_2\)-, \(P_{k(m)}\)-, and \(\Gamma\)-invariant global pluricanonical differential
   \[
     \mathcal Q_{\mathcal X_{N_0}}^{(j_0)} \;\in\; H^0\Bigl(\mathcal X_{N_0}^{(p^{j_0})},\;\bigl(\Omega^1_{\mathcal X_{N_0}^{(p^{j_0})}/R_{N_0}}\bigr)^{\otimes(p^{j_0}+p^{r+N_0})}\Bigr)\setminus\{0\}
   \]
   satisfying \((f_2^{(p^{j_0-N_0})})^*(\mathcal Q_{\mathcal X_{N_0},\bar K}^{(j_0)})=(f_1^{(p^{j_0-N_0})})^*(\mathcal Q_{\mathcal X_{N_0},\bar K}^{(j_0)})\) on \(W_x^{(p^{j_0-N_0})}\) for every \(x\in G_0\). Its generic-fibre zero locus pulls back to a nonempty finite matched clump on \(X_{\bar K}\) for all of \(G_0\), forcing \(G_0\) compact and **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) unconditionally compact**.

## Part 2: Finite \(\mathcal A(U_Y)\), exact exponential doubling, canonical \(W_\infty\subseteq H^0(B_1)\), and Exact Non-Collision (all \(p\)-rank-\(0\) curves, all \(p\ge2,g\ge2\))

Keep the hypotheses of Part 1, and assume in addition that **\(\mathcal A(U_Y)\) is finite**—which holds **automatically** whenever \(f=\gamma(Y_0)=\gamma(Y_{\bar K})=0\) (every \(p\)-rank-\(0\) / \(100\%\) supersingular family in every genus \(g\ge2\) and characteristic \(p\ge2\)). Pass to the smooth good-reduction Galois \(p\)-cover \(\mathcal Y':=\mathcal Y_R^{(m_0)}\to\mathcal Y_R\) corresponding to \(U_{Y'}:=U_Y\cap\ker(\mathcal A)\le\ker(\mathcal A)\trianglelefteq G\) (with genus \(g'=g(Y'_0)\), constant \(p\)-rank \(f'=\gamma(Y'_0)=\gamma(Y'_{\bar K})\), \(d':=g'-f'\)). For each \(N\ge0\), put \(\mathcal Y'_N:=(\mathcal Y')_N/R_N\), \(\mathcal E'_N:=(F_{\mathrm{rel}}^N)^*F_{\mathcal Y',\mathrm{abs}}^{r*}\mathcal E_{\mathcal Y'}\), \(\mathcal P'_N:=\mathbf P(\mathcal E'_N)\), and
\[
  M(N) \;:=\; \sup\Bigl\{\alpha\in\tfrac{1}{p^N}\mathbf Z_{>0} \;:\; \mathcal P'_N\big|_{\mathcal Y'_N/(t^\alpha)}\text{ is trivial}\Bigr\} \;\in\; \tfrac{1}{p^N}\mathbf Z_{>0}\cup\{\infty\}.
\]

1. **Exact exponential-doubling law and finite-height algebraization.**
   * One has \(M(0)\ge1\), and for every \(N\ge0\) (by Part 1.1 combined with finite étale \(P_1\)-descent using \(U_{Y'}\le\ker(\mathcal A)\)),
     \[
       M(N+d') \;\ge\; 2\,M(N).
     \]
   * If \(M(N_0)=\infty\) for some \(N_0\ge0\), then \(\mathcal P'_{N_0}\) algebraizes via GFGA on \(\mathcal Y'_{N_0}/R_{N_0}\) to a global trivialization \(\phi_\tau:\mathcal Y'_{N_0}\to\mathbf P^1_{R_{N_0}}\) whose \(p^{N_0}\)-th power \(h:=\phi_\tau^{(p^{N_0})}\in K(Y')\setminus K\) satisfies \(h\circ f_2=B_x\cdot(h\circ f_1)\) (\(B_x\in\mathrm{PGL}_2(\bar K)\)) for every \(x\in G\); hence \(K_h:=\operatorname{Gal}(M/\bar K(h))\trianglelefteq G\) is a compact open normal subgroup, and **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact**.

2. **Exact leading differential \(v_t(d\phi_N)=M(N-1)\), canonical exact-form subspace \(W_\infty\), and full-\(M\) compactness criterion.** Suppose \(M(N)<\infty\) for all \(N\ge0\) (so \(d'\ge1\), \(M(N)\ge2^{\lfloor N/d'\rfloor}\), and \(S_B:=\{N\ge1:M(N)-M(N-1)>B\}\) is infinite for every \(B>0\)). Let \(\phi_N:\mathcal Y'_N/(t^{M(N)})\to\mathbf P^1_{R_N/(t^{M(N)})}\) be a trivialization of \(\mathcal P'_N\) reducing modulo \(t^{M(N-1)}\) to \(F_{\mathrm{rel}}^*\phi_{N-1}\) and modulo \(u_N\) to \(\psi_{N,0}=\psi_0\circ F_{\mathrm{rel}}^N\).
   * For **every** \(N\ge1\) with \(M(N)>M(N-1)\) and \(p^{r+N}>2\) (in **every** characteristic \(p\ge2\), with no factor of \(2\)), the relative differential \(d\phi_N\) has **exact** \(t\)-adic valuation
     \[
       v_t(d\phi_N) \;=\; M(N-1),
     \]
     and the leading pluricanonical differential \(Q_N:=t^{-M(N-1)}\,d\phi_N\otimes\det(\sigma_N^\vee)\bmod u_N\) is a **strictly nonzero** global section
     \[
       Q_N \;=\; \bigl(\beta_N+\psi_{N,0}\alpha_N-\psi_{N,0}^2\gamma_N\bigr)\otimes\eta_{N,0} \;\in\; H^0\Bigl(Y'_{N,0},\;\bigl(\Omega^1_{Y'_{N,0}}\bigr)^{\otimes(1+p^{r+N})}\Bigr)\setminus\{0\},
     \]
     with \((\alpha_N,\beta_N,\gamma_N)\in H^0(Y'_{N,0},B_{1,Y'_{N,0}})^3\setminus\{0\}\).
   * Identifying \(H^0(Y'_{N,0},B_{1,Y'_{N,0}})\xrightarrow{\sim}H^0(Y'_0,B_{1,Y'_0})\) via the \(N\)-th Frobenius twist \(\theta\mapsto\theta^{(p^N)}\), the descending subspaces
     \[
       W_B \;:=\; \operatorname{span}_k\Bigl\{\alpha_N^{(p^N)},\,\beta_N^{(p^N)},\,\gamma_N^{(p^N)} \;:\; N\ge B,\; M(N)-M(N-1)>B\Bigr\} \;\subseteq\; H^0\bigl(Y'_0,B_{1,Y'_0}\bigr)
     \]
     stabilize at a finite \(B_0\) to a canonical **nonzero** exact-form subspace \(W_\infty:=\bigcap_{B>0}W_B\subseteq H^0(Y'_0,B_{1,Y'_0})\) (\(1\le\dim_k W_\infty\le a(Y'_0)\)).
   * For **every** \(x\in K_0\) and **every** horizontal component \(C\in\mathcal H(W_{x,Y'})\), the canonical isomorphism \(\Phi_0:f_{1,0}^*E_{v_{Y'}(0)}\xrightarrow{\sim}f_{2,0}^*E_{v_{Y'}(0)}\) commutes with \(E_{v_{Y'}(0)}\twoheadrightarrow\mathcal O_{Y'_0}\) with **exact scalar \(+1\)**, forcing exact \(+1\) normalized pullbacks
     \[
       f_{2,0}^\star(\eta_0) \;=\; f_{1,0}^\star(\eta_0),
       \qquad
       f_{2,0}^\star(\theta) \;=\; f_{1,0}^\star(\theta)
       \qquad \forall\,\theta\in W_\infty,
     \]
     and consequently \(f_{2,0}^*|_{L_\infty}=f_{1,0}^*|_{L_\infty}\) in \(k(\widetilde C)\) on the canonical subfield
     \[
       L_\infty \;:=\; k\Bigl(s_0,\;F_\theta,\;\theta_1/\theta_2 \;:\; \theta,\theta_1,\theta_2\in W_\infty\setminus\{0\}\Bigr) \;\subseteq\; k(Y'_0),
       \qquad F_\theta := \frac{\theta^{\otimes p^r}}{\eta_0}\in k(Y'_0)^\times.
     \]
   * In particular, **whenever \(L_\infty=k(Y'_0)\)**, every \(x\in K_0\) satisfies \(f_{1,0}=f_{2,0}\) on all of \(W_{x,Y',0}\), forcing \(K_0=U_{Y'}\), \(G_0\) compact, and **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) unconditionally compact**.

3. **Exact Non-Collision Lemma and finite diagonal-coincidence locus when \(a(Y'_0)=1\).** Continue with \(M(N)<\infty\) for all \(N\ge0\), and let \(\mathcal L\) be the lower convex hull in \(\mathbf R^2\) of \(\mathcal S:=\{(1,0)\}\cup\{(p^{-m},M(m-1)):m\ge1\}\).
   * There are infinitely many strict vertices \((p^{-m_k},M(m_k-1))\) (\(1\le m_1<m_2<\cdots\to\infty\)) of \(\mathcal L\), every strict vertex automatically satisfies \(M(m_k)>M(m_k-1)\), and the nonempty open slope intervals \((\rho_k^-,\rho_k^+)\subset(0,+\infty)\) where \((x,y)\mapsto y+\rho x\) is uniquely minimized on \(\mathcal S\) at \((p^{-m_k},M(m_k-1))\) satisfy \(0<\rho_1^-<\rho_1^+\le\rho_2^-<\rho_2^+\le\cdots\to+\infty\) (cofinal in \((0,+\infty)\)).
   * **Exact Non-Collision Lemma:** For every strict vertex \(m_k\) with \(p^{r+m_k}>2\), every point \(P\in Y'_0(k)\setminus\operatorname{Supp}(Q_{m_k}^{(p^{m_k})})\) with local étale coordinate \(z\) on \(\mathcal Y'_R\), and any two points \(y_1,y_2\in\mathcal D_{Y'}(P)(\mathbf C_t)\) with \(\rho:=v_t(z(y_2)-z(y_1))\in(\rho_k^-,\rho_k^+)\), one has exact distance \(v_t(\widehat\Psi(y_2)-\widehat\Psi(y_1))=M(m_k-1)+\rho/p^{m_k}<\infty\) (after applying a fixed Möbius chart with \(\psi_0(P)\ne\infty\)), so **\(\widehat\Psi(y_1)\ne\widehat\Psi(y_2)\)**.
   * Consequently, for **every** \(x\in\ker(\mathcal A)\setminus U_{Y'}\) (where \(\widehat\Psi\circ f_2=\widehat\Psi\circ f_1\) identically on \(W_{x,Y'}(\mathbf C_t)\)):
     - every generic-fibre diagonal coincidence \(w_0\in W_{x,Y'}(\bar K)\) with \(f_1(w_0)=f_2(w_0)=y_0\) reduces into the liminf locus \(S_\infty:=\bigcup_{K\ge1}\bigcap_{k\ge K}\operatorname{Supp}(Q_{m_k}^{(p^{m_k})})\subseteq Y'_0(k)\);
     - when \(a(Y'_0)=1\) (\(H^0(Y'_0,B_{1,Y'_0})=k\cdot\theta_0\)), every \(Q_{m_k}^{(p^{m_k})}\) satisfies \(|\operatorname{Supp}(Q_{m_k}^{(p^{m_k})})|\le2g'-2+2d_0\) uniformly in \(k\) (where \(d_0=\deg(s_0)\)), so **\(S_\infty\) is a finite set of cardinality at most \(2g'-2+2d_0\)**; moreover, on any horizontal component \(C\in\mathcal H(W_{x,Y'})\) mapping to \(\Delta_{Y'_0}\) (\(f_{1,0}|_C=f_{2,0}|_C\)), the valuation \(v_t(z(f_2(w))-z(f_1(w)))\) is constant on every residue disk outside \(f_{1,0}^{-1}(S_\infty)\) and equal to \(\rho_C:=\operatorname{ord}_C(f_2-f_1)\notin\bigcup_{p^{r+m_k}>2}(\rho_k^-,\rho_k^+)\), with leading displacement \(D_C\in H^0(C^\circ,f_{1,0}^*T_{Y'_0})\setminus\{0\}\) nonvanishing outside \(f_{1,0}^{-1}(S_\infty)\).

## Part 3: Exact geometry, \(K_0\)-degeneration, and pro-\(p\) monodromy of Göpel \(V_4\) quartic degenerations (Regime 1B-jump)

Let \(p\ge3\) be an odd prime, let \(X_0:y^2=(x^2-A_1)(x^2-A_2)(x^2-A_3)\) (\(A_1,A_2,A_3\in k^\times\) pairwise distinct, \(A_1=1\)) be a smooth bi-elliptic genus-\(2\) curve over \(k=\overline{\mathbf F}_p\) with hyperelliptic involution \(\iota(x,y)=(x,-y)\), bi-elliptic involution \(\tau(x,y)=(-x,y)\), and Göpel \(V_4\)-cover \(\pi_0:Y_0\to X_0\) (\(g(Y_0)=5\)) defined by \(u_i^2=x^2-A_i\) (\(i=1,2,3\)), \(y=u_1u_2u_3\), with Prym elliptic curves \(E_{1,0}:w_1^2=(x^2-A_2)(x^2-A_3)\) (and cyclically \(E_{2,0},E_{3,0}\)). Let \(\mathcal X_R\to\operatorname{Spec} R\) (\(R=k[[t]]\)) be **any** smooth deformation of \(X_0\) tangent to the canonical strictly stable, strongly semistable Göpel \(V_4\)-direction \(v_{\mathrm{G\ddot{o}pel}}\in H^1(X_0,T_{X_0})\setminus\{0\}\) (\(r=0,i_0=0\)), with lifted Galois \(V_4\)-cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\).

1. **Transversality, canonical plane quartic quotient \(\mathcal Q_R\), and Benchmark 1B-1 realization.**
   * On \(X_0\), \(\tau^*(v_{\mathrm{G\ddot{o}pel}})=-v_{\mathrm{G\ddot{o}pel}}\) spans the unique \(\tau\)-anti-invariant line in \(H^1(X_0,T_{X_0})\) (transverse to the bi-elliptic divisor \(\mathcal H_4\)), so \(\tau\) does **not** lift to \(\mathcal X_R\).
   * The canonical degree-\(4\) separable Lange–Stühler pencil \(s_0=[u_1:u_2:u_3]:Y_0\to C_0\subset\mathbf P^2_k\) onto the smooth conic \(C_0:\{(A_2-A_3)u_1^2+(A_3-A_1)u_2^2+(A_1-A_2)u_3^2=0\}\) is Galois with automorphism group \(V_4^{\mathrm{aut}}=\langle\tilde\iota,\tilde\tau\rangle\) (\(\tilde\iota(x,u_i)=(x,-u_i)\) fixed-point-free, \(\tilde\tau(x,u_i)=(-x,u_i)\)). The involution \(\tilde\iota\) lifts uniquely to a free \(R\)-involution of \(\mathcal Y_R\), whose smooth genus-\(3\) quotient \(\mathcal Q_R:=\mathcal Y_R/\langle\tilde\iota\rangle\) has hyperelliptic double-conic special fibre \(Q_0\xrightarrow{2:1}C_0\) (hyperelliptic involution \(\bar\tau\), \(J(Q_0)\sim E_{1,0}\times E_{2,0}\times E_{3,0}\)) and **smooth non-hyperelliptic plane quartic** generic fibre \(Q_{\bar K}\); explicitly, for the factored family \(X_t:y^2=\prod_{i=1}^3(x^2+2c_itx-A_i)\) with \(C_0:=(A_2-A_3)c_1+(A_3-A_1)c_2+(A_1-A_2)c_3\ne0\), \(\mathcal Q_R\) has canonical plane quartic equation \((A_2-A_1)^2q_0(u)^2=4C_0^2t^2L_x(u)L_z(u)\) with \(L_x,L_z\) homogeneous quadrics cutting \(C_0\) in the \(8\) Weierstrass points of \(Q_0\to C_0\).
   * In characteristic \(5\), there are \(18\) explicit pairs \((A,B)\in\mathbf F_{25}^2\) with \(A_1=1,A_2=A,A_3=B\) and \(A/B=\omega\in\mathbf F_{25}\) (\(\omega^2-\omega+1=0\)) for which \(X_0,E_{2,0},E_{3,0}\) are **ordinary** while \(E_{1,0}\) is **supersingular** (\(j(E_{1,0})=0\)), realizing both **Regime 1B-const** (\(c=(1,0,0)\), constant supersingular \(E_{1,t}\), \(\gamma(Y_0)=\gamma(Y_{\bar K})=4<5\)) and **Regime 1B-jump** (**Benchmark 1B-1**, e.g. \(c=(0,1,0)\), where \(E_{1,\bar K}\) is ordinary with \(\gamma(Y_0)=4<5=\gamma(Y_{\bar K})\)).

2. **Exact \(K_0\)-degeneration, correspondence inequalities, universal inseparability, and \(p\)-divisibility on \(\mathcal Q_R\).** Put \(U_Q:=\langle U_Y,\tilde\iota\rangle\le K_0=\ker(\rho:G_0\to\mathrm{PGL}_2(k))\). For **every** \(x\in K_0\setminus U_Q\) with reduced irreducible image curve \(\Gamma_{x,Q}\subset Q_{\bar K}\times Q_{\bar K}\) of bidegree \((d_Q,d_Q)\):
   * the special-fibre cycle and induced Jacobian endomorphism take the exact form
     \[
       \overline{\Gamma}_{x,Q,0} \;=\; n_+\Delta_{Q_0} + n_-\Gamma_{\bar\tau}
       \qquad (n_++n_-=d_Q),
       \qquad
       T_{x,Q} \;=\; (n_+-n_-)\,\mathrm{id}_{J(Q_{\bar K})};
     \]
   * both multiplicities are positive and satisfy the sharp inequalities
     \[
       1 \;\le\; n_+ \;\le\; 2n_-,
       \qquad
       (n_+-n_-)^2 - 2n_+n_- \;\le\; n_+ + n_-,
     \]
     and any two distinct reduced curves \(\Gamma_{x_1,Q}\ne\Gamma_{x_2,Q}\) (\(x_1,x_2\in K_0\setminus U_Q\)) with ratios \(t_i:=(n_{+,i}-n_{-,i})/(n_{+,i}+n_{-,i})\in(-1,1/3]\) satisfy \(t_1t_2\le1/3\);
   * **every** horizontal component \(C\in\mathcal H_-(W_{x,Q})\) mapping to \(\Gamma_{\bar\tau}\) is **inseparable** (\(a_C\ge1\)), forcing **\(p\mid n_-\)** unconditionally;
   * writing the first-order lifting obstruction as \(\mathrm{obs}_1=\sum_{i=1}^3 d_i\,\alpha_i\otimes H_i\in(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O))^{V_4}\) (\(\alpha_i\in H^1(E_{i,0},\mathcal O)\setminus\{0\}\)), for each ordinary Prym \(E_{i,0}\) with \(d_i\ne0\) the separable factor \(\bar f_{1,C}:\widetilde C\to Q_0\) of every \(C\in\mathcal H_-(W_{x,Q})\) must factor through the good-reduction Artin–Schreier \(C_p\)-cover \(Q_0^{(E_i)}\to Q_0\)—forcing **\(p^2\mid n_-\)** whenever one ordinary Prym has \(d_i\ne0\), and **\(p^3\mid n_-\)** whenever two ordinary Pryms have \(d_i\ne0\).

3. **Exact pro-\(p\) monodromy valuation in Regime 1B-jump.** Assume \(E_{1,0}\) is supersingular while \(E_{1,\bar K}\) is ordinary, with Hasse invariant \(h_1(t)\in R\) on \(\mathcal E_{1,R}/R\). Then \(\tau\)-invariance of \(j(E_1)\) forces \(m:=v_t(h_1(t))\ge2\) on **every** smooth deformation \(\mathcal X_R/R\) tangent to \(v_{\mathrm{G\ddot{o}pel}}\) (with \(m=2\) generically, e.g. \(c=(0,1,0)\)), and adding \(t^2g_2(x^2-A_1)(x^2-A_3)\) to \(F(x,t)\) shifts \(d_1\) linearly by a nonzero multiple of \(g_2\) in every odd characteristic \(p\ge3\) (so \(d_1\ne0\) for every generic \(t^2\)-jet). Whenever \(d_1\ne0\) and \(m<\infty\), for any lift \(\hat\gamma_1\in\pi_1^{(p)}(Y_{\bar K})\) of the generator of the generic-fibre Artin–Schreier cover of \(E_{1,\bar K}\), the global homomorphism \(\mathcal A:G\to\mathrm{PGL}_2(\mathbf C_t)\) of [Frobenius–pro-\(p\) rigidity](frobenius_pro_p_rigidity_generic_ordinarity_and_supersingular_compactness.md) sends \(\hat\gamma_1\) (in a \(\sigma_1\)-diagonal frame) to a non-unipotent **infinite-order** diagonal matrix
   \[
     \mathcal A(\hat\gamma_1) \;=\; \operatorname{diag}\Bigl(1 + 2\tilde d_1\,t^{1+\frac{m}{p-1}} + O\bigl(t^{1+\frac{m}{p-1}+\varepsilon}\bigr),\; 1\Bigr) \;\in\; \mathrm{PGL}_2(\mathcal O_{\mathbf C_t})
     \qquad (\tilde d_1\in k^\times),
   \]
   showing that \(N\not\le\ker(\mathcal A)\) and \(\mathcal A(N)\) is infinite in Regime 1B-jump.

[Proof](../../Proofs/actions/constant_p_rank_frobenius_tower_rigidity_exact_form_invariants_and_gopel_quartic_degenerations.md).
