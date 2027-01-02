# Weierstrass bridge rigidity, Hensel factorization on \(\mathcal H_+\), and Prym trace bounds in Regime 1B-jump

Work over \(k=\overline{\mathbf F}_p\) for an odd prime \(p\ge3\) in the Göpel \(V_4\) **Regime 1B-jump** setting of [bad-reduction Roquette tails in Regime 1B-jump](bad_reduction_roquette_tails_and_deep_subgroup_splitting_in_regime_1b_jump.md): \(\mathcal X_R/R\) (\(R=k[[t]]\)) is a smooth deformation of a bi-elliptic genus-\(2\) curve \(X_0:y^2=\prod_{i=1}^3(x^2-A_i)\) with supersingular \(E_{1,0}\) deforming to ordinary \(E_{1,\bar K}\) at \(m:=v_t(h_1(t))\ge2\), ordinary \(E_{2,0},E_{3,0}\), canonical plane quartic quotient \(\mathcal Q_R=\mathcal Y_R/\langle\tilde\iota\rangle\) degenerating to \(Q_0\xrightarrow{2:1}C_0\) (involution \(\bar\tau\), \(8\)-point Weierstrass locus \(W_8\)), and nonzero ordinary Prym obstructions \(d_2,d_3\ne0\). This theorem establishes an exact conic **Weierstrass bridge** at \(\{x=0\}\subset W_8\) on \(K_0(1^+)\) forcing **exact degree rigidity** \(N_-(\mathbf c)=N_+(\tau)=N_0\ge1\) across all \(\mathbf c\in\mathbf F_p^2\) and \(\tau\in\mathbf F_p^2\setminus\{0\}\), the sharp diagonal bound \(0\le N_+(0)\le 2N_0\), and scalar Jacobian action \(T^{(1)}(x)=(N_+(0)-N_0)\mathrm{id}\) on \(J(Q_{\bar K}^{(E_2,E_3)})\); unconditionally eliminates \(a_{\mathcal H_+(\tau)}\le1\) on \(K_0((1+\frac{1}{p})^+)\) and proves global Newton–Hensel Artin–Schreier factorization across \(\mathcal H_+(\tau)\) on \(K_0(2)\) when \(p\ge5\), \(2\le m<p-1\), \(d_1\ne0\); and computes the good-reduction Prym correspondence action on \(J(Q_{\bar K}^{(1)})_0\) at \(m=2\), establishing exact Lefschetz trace bounds, the **exact Type-(b) Weierstrass bridge identity** \(N_+(0)^{(b)}=\frac{p-1}{p}N_0\) (for all \(p\ge5\)), and for all \(p\ge7\) the Kummer Roquette-disk factorization forcing \(m_{j,\sigma,a}=\frac{N_0}{p}\) (\(a\in\mathbf F_p^\times\)), \(m_{j,\sigma,0}=N_+(0)^{(a)}\le\frac{2}{p}N_0\), the sharp universal diagonal window \(\frac{p-1}{p}N_0\le N_+(0)\le\frac{p+1}{p}N_0\), and uniform scalar diagonal Prym action \((N_+(0)-N_0)\mathrm{id}\) on every \(J(V_{j,\sigma})\).

## Part 1: Weierstrass bridge rigidity, exact degree equality, and sharp diagonal bound on \(K_0(1^+)\)

Assume \(p\ge3\) is odd, \(m\ge2\), and \(d_2,d_3\ne0\). Let \(Q_{\bar K}^{(E_2,E_3)}\to Q_{\bar K}\) be the good-reduction \((\mathbf Z/p\mathbf Z)^2\)-cover with \(\pi_1(Q_{\bar K}^{(E_2,E_3)})=U_Q^{(1)}=\ker(\chi_2)\cap\ker(\chi_3)\), and for \(x\in K_0(1^+)\setminus U_Q\) let \(W_{x,Q}^{(1)}:=M/(U_Q^{(1)}\cap x^{-1}U_Q^{(1)}x)\rightrightarrows Q_{\bar K}^{(E_2,E_3)}\) be the connected twin cover (degree \(d^{(1)}\)). By Part 2.1 of [bad-reduction Roquette tails](bad_reduction_roquette_tails_and_deep_subgroup_splitting_in_regime_1b_jump.md), the special-fibre correspondence cycle on \(Q_0^{(E_2,E_3)}\times Q_0^{(E_2,E_3)}\) takes the form
\[
  \overline{\Gamma}_{x,Q^{(1)},0} \;=\; N_+(0)\,\Delta \;+\; \sum_{\tau\in\mathbf F_p^2\setminus\{0\}} N_+(\tau)\,\Gamma_\tau \;+\; \sum_{\mathbf c\in\mathbf F_p^2} N_-(\mathbf c)\,\Gamma_{\bar\tau_{\mathbf c}},
\]
where \(\Gamma_\tau\) is the graph of the deck translation \(\tau\in\mathbf F_p^2\) and \(\Gamma_{\bar\tau_{\mathbf c}}\) is the graph of the involution \(\bar\tau_{\mathbf c}=\mathbf c\circ\bar\tau\) satisfying \(\bar\tau_{\mathbf c}^*(z_i)+z_i=c_i\) (\(i=2,3\)).

1. **Uniform \(\widehat\Psi\)-expansion at \(\{x=0\}\subset W_8\).** Each of the four points \(P\in\{x=0\}\subset W_8\) satisfies \(F_0(P,0)=0\) and \(s_0(x)=s_0(P)+\beta_Px^2+O(x^4)\) (\(\beta_P\in k^\times\)), and there exist constants \(K_P\in tR_2/(t^2)\) (independent of \(\sigma\in\mathbf F_p^2\)) and \(C_{P,\sigma}\in k\) such that on \(\{v_t(x)\ge\frac{1}{2}\}\subset\pi_{2,1}^{-1}(\mathcal D_{Q^{(E_2,E_3)}}(P_\sigma))(\mathbf C_t)\) one has \(v_t(g_{\mathrm{aff}})\ge\frac{1}{2p}\) and
   \[
     \widehat\Psi(\tilde y) \;=\; s_0(P) + K_P + \beta_P x^2 + t\,C_{P,\sigma} + O\bigl(t^{1+\frac{1}{2p}}\bigr).
   \]
   For every \(\tau\in\mathbf F_p^2\setminus\{0\}\), at least two of the four points \(P\in\{x=0\}\) satisfy \(\mu_P(\tau):=(C_{P,\sigma}-C_{P,\sigma+\tau})/\beta_P\in k^\times\).
2. **Exact conic bridge and degree rigidity.** For every \(\tau\in\mathbf F_p^2\setminus\{0\}\), every \(P\in\{x=0\}\) with \(\mu_P(\tau)\in k^\times\), and every \(\sigma\in\mathbf F_p^2\), let \(\mathcal U\) be the union of connected components \(U_u\) of \((f_1^{(1)})^{-1}(\mathcal D_{Q^{(E_2,E_3)}}(P_\sigma))\) in \((W_{x,Q}^{(1)})^{\mathrm{an}}\) with \(f_{2,0}^{(1)}(U_u)=P_{\sigma+\tau}\). For any sufficiently small \(\varepsilon>0\), setting \(z_i:=t^{-1/2}x_i\) and \(u:=z_2-z_1\) on \(\mathcal U^{(1/2-\varepsilon)}:=\{w\in\mathcal U:v_t(x_1(w))\ge\frac{1}{2}-\varepsilon\}\) yields \(z_2^2-z_1^2=\mu_P(\tau)+O(t^{\min(\delta,\frac{1}{2p})-2\varepsilon})\) and a finite flat affinoid morphism \(u:\mathcal U^{(1/2-\varepsilon)}\to\mathcal A_\varepsilon=\{|t|^\varepsilon\le|u|\le|t|^{-\varepsilon}\}\) whose boundary circles \(\{|u|=|t|^\varepsilon\}\) and \(\{|u|=|t|^{-\varepsilon}\}\) map isomorphically onto the \(\mathcal H_+(\tau)\)- and \(\mathcal H_-(2\sigma+\tau)\)-annuli of \(\{v_t(x_1)=\frac{1}{2}-\varepsilon\}\). Consequently, there exists a positive integer \(N_0\ge1\) such that
   \[
     N_-(\mathbf c) \;=\; N_+(\tau) \;=\; N_0 \;\ge\; 1
     \qquad \forall\,\mathbf c\in\mathbf F_p^2,\quad \forall\,\tau\in\mathbf F_p^2\setminus\{0\}.
   \]
3. **Sharp diagonal bound and scalar Jacobian action.** Intersecting \(\overline{\Gamma}_{x,Q^{(1)},0}\) with \(\Delta\) on \(Q_0^{(E_2,E_3)}\times Q_0^{(E_2,E_3)}\) yields
   \[
     0 \;\le\; N_+(0) \;\le\; 2N_0,
     \qquad
     \frac{n_+}{n_-} \;\in\; \left[1-\frac{1}{p^2},\;1+\frac{1}{p^2}\right],
     \qquad
     \frac{|n_+-n_-|}{n_++n_-} \;\le\; \frac{1}{2p^2-1},
   \]
   and the induced correspondence endomorphism on \(J(Q_{\bar K}^{(E_2,E_3)})\) is exact scalar multiplication:
   \[
     T^{(1)}(x) \;=\; \bigl(N_+(0)-N_0\bigr)\cdot\mathrm{id}_{J(Q_{\bar K}^{(E_2,E_3)})}.
   \]

## Part 2: Elimination of \(a_{\mathcal H_+(\tau)}\le1\) on \(K_0((1+\frac{1}{p})^+)\) and global Hensel Artin–Schreier factorization on \(K_0(2)\)

Assume \(p\ge5\), \(2\le m<p-1\), and \(d_1,d_2,d_3\ne0\).

1. **Unconditional elimination of \(a_{\mathcal H_+(\tau)}=0\) and \(a_{\mathcal H_+(\tau)}=1\).** For every \(x\in K_0((1+\frac{1}{p})^+)\setminus U_Q\) and every \(\tau\in\mathbf F_p^2\setminus\{0\}\):
   * every component \(C_+\in\mathcal H_+(\tau)\) has inseparability exponent \(a_{C_+}\ge1\) (already on \(K_0(1^+)\));
   * on any component \(C_+\in\mathcal H_+(\tau)\) with \(a_{C_+}=1\), one has exact different \(\Delta_{C_+}=\frac{1}{p}\) and normalized differential \(f_{1,0}^\star(dv)=f_{1,0}^*(A/(dH_\tau/dv))\,d((f_{1,0}^*H_\tau)^{1/p})\), where \(A=\tilde d_1c\frac{q_{H_1}(s_0)\omega_1}{ds_0}\) and \(H_\tau=-c\frac{q_\tau(s_0)\omega_1}{ds_0}\) with \(q_\tau:=\tilde d_2\tau_2q_{H_2}+\tilde d_3\tau_3q_{H_3}\). At each \(R_j\in\{R_1,R_2,R_3,R_4\}\) with \(q_\tau(s_0(R_j))\ne0\) (at least two of the four) and every \(q\in\bar f_{1,C_+}^{-1}(\{\bar R_{j,\sigma}\})\), one has \(\operatorname{ord}_q(f_{1,0}^\star(dv))=2pe_q(\bar f_{1,C_+})+\mathrm{diff}_q(\bar f_{1,C_+})\ge2p>0\);
   * by semistable balancing on any connected component \(U_u\) of \((f_1^{(1)})^{-1}(\mathcal D_{Q^{(E_2,E_3)}}(\bar R_{j,\sigma}))\) meeting \(\mathcal H_+(\tau)\), **no such \(U_u\) can have all its horizontal boundary components of inseparability \(a=1\)**. Hence **for every \(\tau\in\mathbf F_p^2\setminus\{0\}\), \(\mathcal H_+(\tau)\) contains at least one horizontal component \(C_+\) with \(a_{C_+}\ge2\) and \(\Delta_{C_+}>\frac{1}{p}\)**.

2. **Global Newton–Hensel Artin–Schreier factorization on \(\mathcal H_+(\tau)\) on \(K_0(2)\).** Let \(x\in K_0(2)\setminus U_Q\), fix \(\tau\in\mathbf F_p^2\setminus\{0\}\), and choose lifts \(A_{\bar K},H_{\tau,\bar K}\in\bar K(Q_{\bar K})\) reducing modulo \(t\) to \(A,H_\tau\in k(Q_0)\). On the entire horizontal affinoid tube \(\mathcal U_+(\tau)\subset(W_{x,Q}^{(1)})^{\mathrm{an}}\) reducing into \(\mathcal H_+(\tau)\setminus f_{1,0}^{-1}(W_8\cup\{R_1,R_2,R_3,R_4\}\cup\{s_0=\infty\})\):
   * the global function \(\widetilde G:=g_{\mathrm{aff}}(f_2)-g_{\mathrm{aff}}(f_1)\in\mathcal O(\mathcal U_+(\tau))\) satisfies \(E_0:=\widetilde G^p+tA_{\bar K}(f_1)\widetilde G-tH_{\tau,\bar K}(f_1)=O(t^2)\), and the Newton–Hensel series \(\widetilde G_{\mathrm{exact}}:=\widetilde G+\sum_{n=0}^\infty\delta_n\) (\(\delta_0=-E_0/(tA_{\bar K}(f_1))\), \(\delta_{n+1}=-\delta_n^p/(tA_{\bar K}(f_1))\)) converges uniformly in \(\mathcal O(\mathcal U_+(\tau))\) to an exact solution of
     \[
       \widetilde G_{\mathrm{exact}}^p + tA_{\bar K}(f_1)\,\widetilde G_{\mathrm{exact}} \;=\; tH_{\tau,\bar K}(f_1),
     \]
     factoring \(\mathcal U_+(\tau)\) finite-étalely through the degree-\(p\) approximate cover (not projective) \(T^p+tA_{\bar K}T=tH_{\tau,\bar K}\);
   * over every residue disk \(\mathcal D_{Q^{(E_2,E_3)}}(P_\sigma)\) with \(P\in Q_0\setminus(W_8\cup\{R_1,R_2,R_3,R_4\})\) and every closed subdisk \(D_\rho=\{v_t(x-x(P))\ge\rho\}\) (\(\rho>0\)), setting \(W:=\widetilde G_{\mathrm{exact}}/(-tA_{\bar K})^{\frac{1}{p-1}}\) factors \(U_u^{(\rho)}\to D_\rho\) finite-étalely through the exact degree-\(p\) Artin–Schreier approximate cover (not projective)
     \[
       C_{P,\tau}^{(\rho)} \;:\; W^p - W \;=\; t^{-\frac{1}{p-1}}\,\Phi_\tau(x_1),
       \qquad
       \Phi_\tau := \frac{H_\tau}{(-A)^{\frac{p}{p-1}}},
       \qquad
       \frac{d\Phi_\tau}{\Phi_\tau} = \frac{d\psi_\tau}{\psi_\tau},
     \]
     where \(\psi_\tau=\frac{u_1(\beta_2u_2+\beta_3u_3)}{x}\) (\(\beta_i\ne0\iff\tau_i\ne0\)) has exact differential
     \[
       d\psi_\tau \;=\; \left(\beta_2\frac{x^4-A_1A_2}{u_2} + \beta_3\frac{x^4-A_1A_3}{u_3}\right)\frac{dx}{x^2u_1},
     \]
     vanishing at every zero \(P\in Q_0\setminus(W_8\cup\{R_j\})\) of order \(m_P\ge1\) with \(p\nmid(m_P+1)\) to sprout a genus-\(\frac{(p-1)m_P}{2}\) smooth Artin–Schreier component in \(C_{P,\tau}^{(\rho)}\) at \(v_t(x-x(P))=\frac{1}{(m_P+1)(p-1)}\).

## Part 3: Good-reduction Prym block-diagonality, Type-(b) Weierstrass bridge, and Kummer Roquette-disk rigidity

Assume \(p\ge5\), \(m=2\), and \(d_1,d_2,d_3\ne0\), and let \(x\in K_0(2)\setminus U_Q\). Let \(Q_{\bar K}^{(1)}=Q_{\bar K}^{(E_1,E_2,E_3)}\to Q_{\bar K}^{(E_2,E_3)}\) be the degree-\(p\) cover with \(\pi_1(Q_{\bar K}^{(1)})=U_Q^{[1]}=\ker(\chi_1)\cap U_Q^{(1)}\) and deck generator \(\zeta_1\), and let \(W_{x,Q}^{[1]}:=M/(U_Q^{[1]}\cap x^{-1}U_Q^{[1]}x)\rightrightarrows Q_{\bar K}^{(1)}\) have index \(r_x:=d^{(1)}/\deg(W_{x,Q}^{[1]}/Q_{\bar K}^{(1)})\in\{1,p\}\). Define the \(\zeta_1\)-invariant effective correspondence \(\widetilde W_x\) of bidegree \((d^{(1)},d^{(1)})\) on \(Q_{\bar K}^{(1)}\times Q_{\bar K}^{(1)}\) by \(\widetilde W_x:=W_{x,Q}^{[1]}\) if \(r_x=1\) and \(\widetilde W_x:=\bigsqcup_{a\in\mathbf F_p}(\zeta_1^a\times\zeta_1^a)(W_{x,Q}^{[1]})\) if \(r_x=p\), with induced endomorphism \(\widetilde T^{[1]}(x)\in\operatorname{End}(J(Q_{\bar K}^{(1)}))\). According to the universal Type-(a)/Type-(b) dichotomy of Part 2.3 of [bad-reduction Roquette tails](bad_reduction_roquette_tails_and_deep_subgroup_splitting_in_regime_1b_jump.md), split \(N_+(0)=N_+(0)^{(a)}+N_+(0)^{(b)}\) into the total degrees of Type-(a) (\(\rho_{C_+}\ge3,\tau_1=0\)) and Type-(b) (\(\rho_{C_+}=\frac{p}{p-1}\)) components of \(\mathcal H_+(0)\).

1. **Exact congruence kernel.** One has \(U_Q\cap K_0(2)=U_Q(2)=U_Q^{[1]}\).
2. **Good-reduction Prym block-diagonality and Type-\((-)\) vanishing.** On the compact-type special fibre Jacobian \(J(Q_{\bar K}^{(1)})_0=J((Q_0^{(E_2,E_3)})^{(-1)})\times\prod_{j=1}^4\prod_{\sigma\in\mathbf F_p^2}J(V_{j,\sigma})\) over \(R_1\), \(\widetilde T^{[1]}(x)\) preserves both \(\pi_1^*J(Q_{\bar K}^{(E_2,E_3)})\) (acting as \((N_+(0)-N_0)\mathrm{id}\)) and \(P_{\mathrm{Prym}}=\operatorname{Prym}(Q_{\bar K}^{(1)}/Q_{\bar K}^{(E_2,E_3)})\); on \(P_{\mathrm{Prym},0}=\prod_{j,\sigma}J(V_{j,\sigma})\), every Type-\((-)\) block \(J(V_{j,\sigma})\to J(V_{\bar\tau(j),\sigma'})\) vanishes identically, every off-diagonal Type-\((+)\) block \(J(V_{j,\sigma})\to J(V_{j,\sigma+\tau})\) (\(\tau\ne0\)) vanishes whenever \(q_\tau(s_0(R_j))\ne0\), and each diagonal block \(J(V_{j,\sigma})\to J(V_{j,\sigma})\) is of the form
   \[
     \widetilde T_0^{[1]}(x)\Big|_{J(V_{j,\sigma})} \;=\; \sum_{a\in\mathbf F_p} m_{j,\sigma,a}\,(\zeta_1^a)_*,
     \qquad
     m_{j,\sigma,a}\in\mathbf Z_{\ge0},
     \qquad
     \sum_{a\in\mathbf F_p} m_{j,\sigma,a} \;=\; N_+(0).
   \]
3. **Exact Lefschetz trace bounds and Type-(b) Weierstrass bridge (all \(p\ge5\)).** For every \(b\in\mathbf F_p\), intersecting \(\Gamma_{\widetilde W_x}\) with \(\Gamma_{\zeta_1^b}\) on \(Q_{\bar K}^{(1)}\times Q_{\bar K}^{(1)}\) yields
   \[
     0 \;\le\; \Gamma_{\widetilde W_x}\cdot\Gamma_{\zeta_1^b} \;=\; 8p^2N_0 - p\sum_{j=1}^4\sum_{\sigma\in\mathbf F_p^2} m_{j,\sigma,b},
     \qquad\text{hence}\qquad
     \sum_{j=1}^4\sum_{\sigma\in\mathbf F_p^2} m_{j,\sigma,b} \;\le\; 8pN_0.
   \]
   Every connected component \(U_u\) of \((f_1^{(1)})^{-1}(\mathcal D_{Q^{(E_2,E_3)}}(\bar R_{j,\sigma}))\) whose boundary lies entirely on Type-(a) components of \(\mathcal H_+(0)\) (regardless of inseparability, and in particular every smooth preimage \(q\in C_+^\circ\cap(f_{1,0}^{(1)})^{-1}(\bar R_{j,\sigma})\) on a separable \(C_+\in\mathcal H_+(0)\)) contributes its full degree \(d_u\) to \(m_{j,\sigma,0}\). Moreover, over every \(P\in\{x=0\}\subset W_8\) and \(\sigma\in\mathbf F_p^2\), on the \(\tau=(0,0)\) subdomain \(\mathcal B_\varepsilon=\{w\in\mathcal U_0:v_t(x_1(w))\ge\frac{p}{2p-1}-\varepsilon,\;|\tilde g(w)|\ge|t|^{\frac{\varepsilon}{p-1}}\}\) (\(\tilde g:=t^{-\frac{1}{2p-1}}\widetilde G\)), the finite flat affinoid morphism \(\tilde g:\mathcal B_\varepsilon\to\{|t|^{\frac{\varepsilon}{p-1}}\le|\tilde g|\le|t|^{-\frac{\varepsilon}{p}}\}\) links all of \(\mathcal H_-(2\sigma)\) (outer circle, degree \(pD=N_0\)) to all Type-(b) components of \(\mathcal H_+(0)\) (inner circle, degree \((p-1)D=N_+(0)^{(b)}\)), proving the **exact universal identity**
   \[
     N_+(0)^{(b)} \;=\; \frac{p-1}{p}\,N_0 \;\ge\; p-1,
     \qquad\text{hence}\qquad
     N_+(0) \;=\; N_+(0)^{(a)} + \frac{p-1}{p}\,N_0 \;\ge\; \frac{p-1}{p}\,N_0.
   \]
4. **Kummer Roquette-disk factorization, sharp diagonal window, and uniform scalar Prym action (all \(p\ge7\)).** Assume \(p\ge7\). Over every branch point \(\bar R_{j,\sigma}\), on \(\mathcal U_{+,0}^{(1/2-\varepsilon)}(\bar R_{j,\sigma})=\{w\in\mathcal U_{+,0}(\bar R_{j,\sigma}):v_t(v_1(w))\ge\frac{1}{2}-\varepsilon\}\), the normalized function \(Y:=h_1(t)^{-\frac{1}{p-1}}\widetilde G\) satisfies
   \[
     Y^p + \bigl(a_j\tilde v^2 - 1\bigr)Y \;=\; E,
     \qquad
     \tilde v:=t^{-1/2}v_1,
     \qquad
     a_j\in k^\times,
     \qquad
     \|E\| \;\le\; |t|^{\frac{p-5}{2(p-1)}-\varepsilon} \;<\; 1,
   \]
   whose characteristic polynomial over \(\mathbf C_t\langle\tilde v\rangle\) reduces modulo \(\mathfrak m_{\mathbf C_t}\) to \(T^{N_+(0)^{(a)}}(T^{p-1}+a_j\tilde v^2-1)^{N_0/p}\). Evaluating at \(\tilde v=0\) yields, for **every** \((j,\sigma)\in\{1,2,3,4\}\times\mathbf F_p^2\):
   \[
     m_{j,\sigma,a} \;=\; \frac{N_0}{p} \quad (\forall\,a\in\mathbf F_p^\times),
     \qquad
     m_{j,\sigma,0} \;=\; N_+(0)^{(a)} \;\le\; \frac{2}{p}\,N_0,
   \]
   whence the **exact universal diagonal window**
   \[
     \frac{p-1}{p}\,N_0 \;\le\; N_+(0) \;\le\; \frac{p+1}{p}\,N_0,
     \qquad
     \frac{n_+}{n_-} \;\in\; \left[1-\frac{1}{p^3},\;1+\frac{1}{p^3}\right],
   \]
   and uniform scalar diagonal Prym action \(\widetilde T_0^{[1]}(x)|_{J(V_{j,\sigma})}=(N_+(0)-N_0)\mathrm{id}_{J(V_{j,\sigma})}\) matching the action on \(\pi_1^*J(Q_{\bar K}^{(E_2,E_3)})\).

[Proof](../../Proofs/actions/weierstrass_bridge_rigidity_hensel_factorization_and_prym_trace_bounds_in_regime_1b_jump.md).
