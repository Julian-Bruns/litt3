# Proof via formal nodal expansions, section-shifted vertical multiplicities, tame averaging, and logarithmic duality

[Statement](../../Theorems/actions/wild_bad_reduction_destabilization_solvable_inertia_barriers_and_genus_two_toric_compactness.md). Throughout Parts 1–4, let \(k\) be an algebraically closed field of characteristic \(p\ge2\), \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g\ge2\) with nonzero Kodaira–Spencer class \(v(0)\in H^1(X_0,T_{X_0})\). Recall that for any smooth projective curve \(C/k\) of genus at least \(2\), the Frobenius pullback \(F^*:H^1(C,T_C)\to H^1(C,T_C^{\otimes p})\) is **injective**: twisting the exact sequence \(0\to\mathcal O_{C^{(p)}}\to F_*\mathcal O_C\to B_{1,C}\to0\) by \(T_{C^{(p)}}\) identifies \(\ker(F^*)\) with \(H^0(C^{(p)},B_{1,C}\otimes T_{C^{(p)}})\subseteq H^0(C^{(p)},F_*\Omega^1_C\otimes T_{C^{(p)}})=H^0(C,\Omega^1_C\otimes F^*T_{C^{(p)}})=H^0(C,(\Omega^1_C)^{\otimes(1-p)})=0\), since \((1-p)(2g(C)-2)<0\).

## Part 1: Universal \(e=1\) wild bad reduction destabilization

Assume \(h_K:Z_K\to X_K\) is a cover of degree \(d\ge2\) over \(K\) with bad reduction over \(R\), and suppose \(Z_K\) has semistable reduction over \(R\) (by Grothendieck's semistable reduction theorem, this holds if and only if \(I_K\) acts unipotently on \(H^1_{\mathrm{\acute{e}t}}(Z_{\bar K},\mathbf Q_\ell)\) for some—equivalently every—prime \(\ell\ne p\)). Let \(\mathcal Z^{\mathrm{st}}_R\to\operatorname{Spec} R\) be the unique Deligne–Mumford stable model of \(Z_K\) over \(R\), with reduced nodal special fibre \(Z_0\) of arithmetic genus \(g_Z=1+d(g-1)\).

### Extension of \(h_K\) to \(\mathcal Z^{\mathrm{st}}_R\) and component decomposition

Take a regular proper model \(\widetilde{\mathcal Z}_R\to\mathcal Z^{\mathrm{st}}_R\) resolving the \(A_{b-1}\)-singularities of \(\mathcal Z^{\mathrm{st}}_R\) and the indeterminacy of the rational map \(h_K:\mathcal Z^{\mathrm{st}}_R\dashrightarrow\mathcal X_R\). Every exceptional divisor of \(\widetilde{\mathcal Z}_R\to\mathcal Z^{\mathrm{st}}_R\) is a smooth rational curve \(\mathbf P^1\), and since \(g(X_0)=g\ge2\), every morphism \(\mathbf P^1\to X_0\) is constant. Thus \(\widetilde h:\widetilde{\mathcal Z}_R\to\mathcal X_R\) contracts every connected fibre of \(\widetilde{\mathcal Z}_R\to\mathcal Z^{\mathrm{st}}_R\) to a single closed point of \(X_0\). Since \(\mathcal Z^{\mathrm{st}}_R\) is normal, Zariski's main theorem implies that \(\widetilde h\) factors uniquely through a morphism \(h:\mathcal Z^{\mathrm{st}}_R\to\mathcal X_R\) over \(R\) extending \(h_K\).

Let \(Z_0=\bigcup_r C_r\) be the decomposition of the reduced special fibre into irreducible components, with normalization \(\nu:\widetilde Z_0=\bigsqcup_r\widetilde C_r\to Z_0\), genera \(g_r=g(\widetilde C_r)\), and node-branch counts \(n_r=|\nu^{-1}(\operatorname{Sing}(Z_0))\cap\widetilde C_r|\). Partition the index set into:
* \(\mathcal I\): components \(C_i\) for which \(h_0|_{C_i}:C_i\to X_0\) is dominant and **inseparable**, factoring through the \(a_i\)-fold relative Frobenius as \(\widetilde C_i\xrightarrow{F^{a_i}}\widetilde C_i^{(q_i)}\xrightarrow{\bar h_i}X_0\) with \(q_i=p^{a_i}\ge p\), \(\bar h_i\) finite separable, and \(d_i(h):=\deg(h_0|_{C_i})=q_i\deg(\bar h_i)\);
* \(\mathcal S\): components \(C_j\) for which \(h_0|_{C_j}:C_j\to X_0\) is dominant and **separable** of degree \(d_j(h)\ge1\);
* \(\mathcal V\): components \(C_k\) contracted by \(h_0\) to closed points of \(X_0\) (\(d_k(h)=0\)).

Since \(Z_0\) is reduced and \(\mathcal Z^{\mathrm{st}}_R/R\) is flat, pushing forward the fundamental cycle of the fibre gives \(\sum_{i\in\mathcal I}d_i(h)+\sum_{j\in\mathcal S}d_j(h)=d\), so in particular \(p^{a_i}=q_i\le d\) for every \(i\in\mathcal I\). The arithmetic genus formula for the reduced nodal curve \(Z_0\) yields
\[
  \sum_{i\in\mathcal I}(2g_i-2+n_i) + \sum_{j\in\mathcal S}(2g_j-2+n_j) + \sum_{k\in\mathcal V}(2g_k-2+n_k)
  = 2g_Z-2 = 2d(g-1)
  = \sum_{i\in\mathcal I}2d_i(h)(g-1) + \sum_{j\in\mathcal S}2d_j(h)(g-1).
\]
By Deligne–Mumford stability of \(Z_0\), \(2g_k-2+n_k\ge1\) for every \(k\in\mathcal V\). By Riemann–Hurwitz on each separable component \(j\in\mathcal S\), \(2g_j-2=2d_j(h)(g-1)+\deg(R_{h_0|_{\widetilde C_j}})\ge2d_j(h)(g-1)\).

We first verify \(\mathcal I\ne\varnothing\). If \(\mathcal I=\varnothing\), subtracting \(\sum_{j\in\mathcal S}2d_j(h)(g-1)\) from the genus identity gives \(\sum_{j\in\mathcal S}(\deg(R_{h_0|_{\widetilde C_j}})+n_j)+\sum_{k\in\mathcal V}(2g_k-2+n_k)=0\). Since every term is nonnegative and \(2g_k-2+n_k\ge1\) on \(\mathcal V\), we obtain \(\mathcal V=\varnothing\), \(n_j=0\) for all \(j\in\mathcal S\), and \(\deg(R_{h_0|_{\widetilde C_j}})=0\). Thus \(Z_0\) is smooth (hence irreducible by connectedness) and \(h_0:Z_0\to X_0\) is finite étale. Since \(\mathcal Z^{\mathrm{st}}_R\) and \(\mathcal X_R\) are smooth proper \(R\)-curves and \(h\) is finite flat with étale special fibre, \(h\) is finite étale over \(R\), contradicting bad reduction. Hence \(\mathcal I\ne\varnothing\).

Let \(E(\mathcal I,\mathcal S)\) be the number of nodes of \(Z_0\) joining a branch in \(\mathcal I\) to a branch in \(\mathcal S\), and for each \(i\in\mathcal I\) let \(m_i\) be the number of node branches on \(\widetilde C_i\) whose opposite branch lies in \(\mathcal S\), so \(\sum_{i\in\mathcal I}m_i=E(\mathcal I,\mathcal S)\). Because each node counted by \(E(\mathcal I,\mathcal S)\) contributes \(1\) to \(\sum_{i\in\mathcal I}n_i\) and \(1\) to \(\sum_{j\in\mathcal S}n_j\), we have \(\sum_{i\in\mathcal I}n_i\ge E(\mathcal I,\mathcal S)\) and \(\sum_{j\in\mathcal S}n_j\ge E(\mathcal I,\mathcal S)\). Substituting these bounds together with \(2g_j-2\ge2d_j(h)(g-1)\) and \(2g_k-2+n_k\ge0\) into the genus identity yields
\[
  \sum_{i\in\mathcal I}(2g_i-2) + 2E(\mathcal I,\mathcal S) \le \sum_{i\in\mathcal I}2d_i(h)(g-1),
\]
and dividing by \(2\) gives
\[
  \sum_{i\in\mathcal I}m_i = E(\mathcal I,\mathcal S) \le \sum_{i\in\mathcal I}\bigl(d_i(h)(g-1)-(g_i-1)\bigr).
\]
For every \(i\in\mathcal I\), \(\widetilde C_i\) dominates \(X_0\), so \(g_i\ge g\ge2\) and \(g_i-1\ge1\). Since \(\mathcal I\ne\varnothing\), it follows that \(\sum_{i\in\mathcal I}m_i<\sum_{i\in\mathcal I}d_i(h)(g-1)\), so there exists an index \(i\in\mathcal I\) satisfying
\[
  m_i \le d_i(h)(g-1) - (g_i-1) < d_i(h)(g-1).
\]

### First-order formal expansion and pole bound on \(\widetilde C_i\)

Fix such an index \(i\in\mathcal I\) and put \(S_i=\nu^{-1}(\operatorname{Sing}(Z_0))\cap\widetilde C_i\) and \(U_i=\widetilde C_i\setminus S_i\). The open subscheme \(\mathcal U_i:=\mathcal Z^{\mathrm{st}}_R\setminus\bigl(\operatorname{Sing}(Z_0)\cup\bigcup_{r\ne i}C_r\bigr)\) is smooth over \(R\) with special fibre \(U_i\). Cover \(\mathcal X_R\) by affine opens \(\{V_\alpha\}\) with étale coordinates \(x_\alpha:V_\alpha\to\mathbf A^1_R\) and transition functions
\[
  x_\alpha = \psi_{\alpha\beta}(x_\beta,t) = \psi_{\alpha\beta,0}(x_\beta) + t\,\xi_{\alpha\beta}(x_\beta) + O(t^2),
\]
so that the Čech \(1\)-cocycle \(\{\xi_{\alpha\beta}(x_\beta)\,\partial_{x_\alpha}\}\) represents \(v(0)\in H^1(X_0,T_{X_0})\). Cover \(\mathcal U_i\) by affine opens \(\{W_\alpha\}\) with \(h(W_\alpha)\subseteq V_\alpha\), étale coordinates \(z_\alpha:W_\alpha\to\mathbf A^1_R\), and transition functions \(z_\alpha=\phi_{\alpha\beta}(z_\beta,t)=\phi_{\alpha\beta,0}(z_\beta)+t\,\phi_{\alpha\beta,1}(z_\beta)+O(t^2)\). On \(W_\alpha\), expand \(h^*(x_\alpha)=h_{\alpha,0}(z_\alpha)+t\,h_{\alpha,1}(z_\alpha)+O(t^2)\). Because \(h_0|_{C_i}\) factors through \(F^{a_i}\) with \(q_i=p^{a_i}\ge p\ge2\), we have \(h_{\alpha,0}(z_\alpha)=\tilde h_{\alpha,0}(z_\alpha^{q_i})\), whence in characteristic \(p\),
\[
  h_{\alpha,0}\bigl(\phi_{\alpha\beta}(z_\beta,t)\bigr)
  = \tilde h_{\alpha,0}\Bigl(\phi_{\alpha\beta,0}(z_\beta)^{q_i} + t^{q_i}\phi_{\alpha\beta,1}(z_\beta)^{q_i} + O(t^{2q_i})\Bigr)
  \equiv h_{\alpha,0}\bigl(\phi_{\alpha\beta,0}(z_\beta)\bigr) \pmod{t^2}.
\]
Equating \(t^1\)-coefficients in the identity \(\psi_{\alpha\beta}(h_\beta(z_\beta,t),t)=h_\alpha(\phi_{\alpha\beta}(z_\beta,t),t)\) on \(W_\alpha\cap W_\beta\) yields
\[
  h_{\alpha,1}\bigl(\phi_{\alpha\beta,0}(z_\beta)\bigr) - \psi'_{\alpha\beta,0}\bigl(h_{\beta,0}(z_\beta)\bigr)\,h_{\beta,1}(z_\beta)
  = \xi_{\alpha\beta}\bigl(h_{\beta,0}(z_\beta)\bigr).
\]
Thus \(\{h_{\alpha,1}\}\) splits the pulled-back Kodaira–Spencer extension \((h_0|_{\widetilde C_i})^*E_{v(0)}\) over the open curve \(U_i\).

Now examine the behaviour of \(h_{\alpha,1}\) at each branch \(P\in S_i\), lying over a node \(Q\in\operatorname{Sing}(Z_0)\). We have \(\widehat{\mathcal O}_{\mathcal Z^{\mathrm{st}}_R,Q}\cong k[[\zeta,\tau,t]]/(\zeta\tau-t^b)\) for some integer \(b\ge1\), where the branch \(P\) on \(\widetilde C_i\) is \(\{\tau=0\}\) with local uniformizer \(\zeta\) and the opposite branch \(P'\) on \(\widetilde C_j\) (possibly \(j=i\) if \(Q\) is a self-node) is \(\{\zeta=0\}\) with local uniformizer \(\tau\). Choosing \(x_\alpha\) centered at \(h_0(Q)\), the element \(h^*(x_\alpha)\in k[[\zeta,\tau,t]]/(\zeta\tau-t^b)\) admits a unique expansion
\[
  h^*(x_\alpha) = \sum_{r\ge0} a_r(t)\,\zeta^r + \sum_{\ell\ge1} c_\ell(t)\,\tau^\ell, \qquad a_r(t),c_\ell(t)\in k[[t]].
\]
On \(U_i\) near \(P\), substituting \(\tau=t^b/\zeta\) produces \(h^*(x_\alpha)=\sum_{r\ge0}a_r(t)\zeta^r+\sum_{\ell\ge1}c_\ell(t)t^{b\ell}\zeta^{-\ell}\). Extracting the \(t^1\)-coefficient shows that:
* the first sum contributes \(\sum_{r\ge0}a_{r,1}\zeta^r\), which is regular at \(P\);
* the second sum contributes a pole at \(P\) if and only if \(b=1\), \(\ell=1\), and \(c_{1,0}\ne0\), in which case the pole is \(c_{1,0}\zeta^{-1}\) of order at most \(1\).

Since \(c_{1,0}\) is the coefficient of \(\tau^1\) in \(h^*(x_\alpha)|_{\zeta=0,t=0}=h_0|_{P'}(\tau)\), we have \(c_{1,0}=0\) whenever \(P'\) lies in \(\mathcal V\) (where \(h_0|_{P'}\equiv0\)) or in \(\mathcal I\) (where \(h_0|_{P'}(\tau)\) is a power series in \(\tau^{q_j}\) with \(q_j\ge p\ge2\)). Therefore \(h_{\alpha,1}\) is regular at every branch of \(S_i\) whose opposite branch lies in \(\mathcal I\cup\mathcal V\), and has at most a simple pole at each of the \(m_i\) branches whose opposite branch lies in \(\mathcal S\).

Let \(D_i\subset\widetilde C_i\) be the reduced effective divisor of those \(m_i\) branches, so \(\deg(D_i)=m_i\). Then \(\{h_{\alpha,1}\}\) yields a nonzero injection of vector bundles
\[
  \mathcal O_{\widetilde C_i}(-D_i)\hookrightarrow (h_0|_{\widetilde C_i})^*E_{v(0)}
\]
whose source has degree \(-m_i>-d_i(h)(g-1)=\mu\bigl((h_0|_{\widetilde C_i})^*E_{v(0)}\bigr)\). Hence \((h_0|_{\widetilde C_i})^*E_{v(0)}\) is strictly unstable on \(\widetilde C_i\). Since \(k=\bar k\), identifying \(F^{a_i}\) with the \(a_i\)-fold Frobenius gives \((h_0|_{\widetilde C_i})^*E_{v(0)}\cong(\bar h_i^{(1/q_i)})^*(F^{a_i*}E_{v(0)})\) for the finite separable morphism \(\bar h_i^{(1/q_i)}:\widetilde C_i\to X_0^{(1/q_i)}\). Because semistability is preserved by finite separable pullback, \(F^{a_i*}E_{v(0)}\) is strictly unstable on \(X_0\).

The contrapositive yields unipotent-inertia good reduction whenever \(E_{v(0)}\) is strongly semistable. For the function-field consequence over \(k=\overline{\mathbf F}_p\), suppose a coreless common cover \(X_{\bar\eta}\leftarrow Z_{\bar\eta}\to Y_{\bar\eta}\) over \(K_0=\overline{k(S)}\) descends to \(K=\widehat{k(S)}_{s_0}\) with semistable reduction over \(R=\widehat{\mathcal O}_{S,s_0}\). By the contrapositive, \(Z_K\to X_K\) has good reduction over \(R\); since \(Z_K\) is smooth over \(R\) and \(Y_K\) is hyperbolic, \(Y_K\) also has good reduction over \(R\) (any rational map from the smooth surface \(\mathcal Z_R\) to \(\mathcal Y^{\mathrm{st}}_R\) contracts all blown-up \(\mathbf P^1\)-components, forcing \(Y_0\) to be smooth and \(Z_K\to Y_K\) to have good reduction as well, or directly by Part 1 of [universal clopen corelessness](../../Theorems/actions/universal_clopen_corelessness_constant_p_rank_specialization_and_genus_two_jacobian_compactness.md), no coreless common cover over \(K\) can have good reduction over \(R\) at a strongly semistable point \(s_0\)).

## Part 2: Universal \(e\ge p\) ramification barrier for solvable Galois covers

Let \(R\hookrightarrow R'\) be a finite local extension of complete discrete valuation rings over \(k\) of ramification index \(e=e(R'/R)\ge1\), with uniformizer \(v\in R'\) (so \(t=c_ev^e+O(v^{e+1})\) with \(c_e\in k^\times\)) and fraction field \(K'\). We prove by induction on \(|G|\) that every connected finite solvable \(G\)-torsor \(h_{K'}:Z_{K'}\to X_{K'}\) with bad reduction and semistable reduction over \(R'\) satisfies \(e\ge p\).

### Base case: \(G\cong\mathbf Z/p\mathbf Z\)

Let \(h_{K'}:W_{K'}\to X_{K'}\) be a connected \(\mathbf Z/p\mathbf Z\)-torsor over \(X_{K'}\) with bad reduction and Deligne–Mumford semistable model \(\mathcal W^{\mathrm{st}}_{R'}\) over \(R'\). As in Part 1, \(h_{K'}\) extends uniquely to a \(G\)-invariant morphism \(h:\mathcal W^{\mathrm{st}}_{R'}\to\mathcal X_{R'}\) over \(R'\), and the special fibre \(W_0\) has \(\mathcal I\ne\varnothing\). Since \(d=\deg(h_{K'})=p\) and every component in \(\mathcal I\) has degree divisible by \(p\), there is a **unique** horizontal component \(C_1\in\mathcal I\), with \(d_1(h)=q_1=p\) and \(\mathcal S=\varnothing\). Thus \(h_0|_{C_1}:C_1\to X_0\) is purely inseparable of degree \(p\) (giving \(C_1\cong X_0^{(1/p)}\) smooth of genus \(g\), fixed pointwise by \(G\)).

Let \(T_1,\dots,T_N\) be the connected components of \(W_0\setminus C_1\), each consisting solely of contracted components in \(\mathcal V\). Since \(T_k\) is connected, \(h_0(T_k)=\{x_k\}\) is a single closed point of \(X_0\); because \(h_0|_{C_1}:C_1\to X_0\) is purely inseparable (hence bijective on closed points), \(T_k\) meets \(C_1\) at the unique point \(Q_k=(h_0|_{C_1})^{-1}(x_k)\), and the attachment points \(Q_1,\dots,Q_N\in C_1\) are pairwise distinct. For each \(k\in\{1,\dots,N\}\), let \(E_k\subset T_k\) be the unique irreducible component meeting \(C_1\) at \(Q_k\), with formal node equation \(\zeta\tau=v^{b_k}\) (\(b_k\ge1\)), where \(C_1=\{\tau=0\}\) and \(E_k=\{\zeta=0\}\).

**Section-shifted vertical multiplicity bound (\(m_{E_k}=p b_k\)).** Fix \(k\in\{1,\dots,N\}\), pick any smooth closed point \(P\in E_k^{\mathrm{sm}}(k)\subset W_0^{\mathrm{sm}}(k)\), lift \(P\) to a section \(\widetilde P:\operatorname{Spec} R'\to\mathcal W^{\mathrm{st}}_{R'}\), and set \(\sigma:=h\circ\widetilde P:\operatorname{Spec} R'\to\mathcal X_{R'}\). Choosing a local coordinate \(x\) on \(\mathcal X_R\) centered at \(x_k\), the shifted coordinate \(w_\sigma:=x-\sigma(v)\in\widehat{\mathcal O}_{\mathcal X_{R'},x_k}\) vanishes identically along \(\sigma\). On the minimal regular resolution \(\widetilde{\mathcal W}\to\mathcal W^{\mathrm{st}}_{R'}\) (which replaces the \(A_{b_k-1}\)-singularity at \(Q_k\) by a chain \(F_1,\dots,F_{b_k-1}\) of \((-2)\)-curves connecting \(F_0=C_1\) to \(F_{b_k}=E_k\)), write the principal divisor of \(h^*w_\sigma\) as \(\operatorname{div}(h^*w_\sigma)=H+\sum_V m_V V\), where \(H=\overline{h_{K'}^{-1}(\sigma_{K'})}\) is horizontal of degree \(p\) over \(R'\) and \(m_{C_1}=0\). Because \(G=\mathbf Z/p\mathbf Z\) fixes \(C_1\) pointwise, \(G\) fixes \(Q_k\) and stabilizes \(E_k\); since \(\widetilde P\subset H\) meets \(E_k^{\mathrm{sm}}\) and \(G\) acts transitively on the \(p\) geometric points of \(H\), all \(p\) branches of \(H\) meet \(E_k^{\mathrm{sm}}\). Hence \(H\cdot T_k=p\) and \(H\cdot F_r=0\) for \(1\le r\le b_k-1\). Because \(\operatorname{div}(h^*w_\sigma)\) has intersection number \(0\) with every vertical curve, we obtain
\[
  m_{E_k}-m_{F_{b_k-1}} = H\cdot T_k = p,
  \qquad
  m_{F_{r-1}}-2m_{F_r}+m_{F_{r+1}} = -H\cdot F_r = 0 \quad (1\le r\le b_k-1).
\]
Since \(m_{F_0}=m_{C_1}=0\), induction gives \(m_{F_r}=pr\) and in particular \(m_{E_k}=p b_k\).

Now expand \(h^*w_\sigma\in A:=k[[\zeta,\tau,v]]/(\zeta\tau-v^{b_k})\) uniquely as
\[
  h^*w_\sigma = \sum_{r\ge0}a_r(v)\zeta^r + \sum_{j\ge1}c_j(v)\tau^j, \qquad a_r(v),c_j(v)\in k[[v]].
\]
In the localization \(A_{\mathfrak p}\) at the height-one prime \(\mathfrak p=(v,\zeta)\) defining \(E_k\), \(\tau\) is a unit, \(v\) is a uniformizer, and \(\zeta=v^{b_k}/\tau\), embedding \(A_{\mathfrak p}\hookrightarrow k((\tau))[[v]]\) as \(\sum_{r\ge0}a_r(v)v^{b_k r}\tau^{-r}+\sum_{j\ge1}c_j(v)\tau^j\). Since \(\{\tau^{-r}\}_{r\ge0}\) and \(\{\tau^j\}_{j\ge1}\) are linearly independent over \(k\), the divisibility \(v^{pb_k}\mid h^*w_\sigma\) in \(A_{\mathfrak p}\) implies \(v_v(c_j(v))\ge pb_k\) for **every** \(j\ge1\). Adding back the constant \(\sigma(v)\in R'\) alters only \(a_0(v)\), so the expansion of \(h^*x=h^*w_\sigma+\sigma(v)\) has the exact same \(c_j(v)\) for all \(j\ge1\). Substituting \(\tau=v^{b_k}/\zeta\) on \(U_1=C_1\setminus\{Q_1,\dots,Q_N\}\), every polar term \(c_j(v)\tau^j=c_j(v)v^{b_k j}\zeta^{-j}\) (\(j\ge1\)) has \(v\)-valuation at least
\[
  pb_k + b_k j = b_k(p+j) \ge p+1.
\]
Consequently, for **every** \(1\le r\le p\), the \(v^r\)-coefficient \(h_{\alpha,r}\) of \(h^*(x_\alpha)\) on \(U_1\) is **regular at every node \(Q_k\)**, hence regular everywhere on \(C_1\).

Suppose for contradiction that \(1\le e<p\). Because \(q_1=p>e\), the transition functions \(\phi_{\alpha\beta}(z_\beta,v)\) on \(\mathcal U_1\) satisfy \(h_{\alpha,0}(\phi_{\alpha\beta}(z_\beta,v))\equiv h_{\alpha,0}(\phi_{\alpha\beta,0}(z_\beta))\pmod{v^p}\). For \(1\le r<e\), equating \(v^r\)-coefficients in \(\psi_{\alpha\beta}(h_\beta,t)=h_\alpha(\phi_{\alpha\beta},v)\) (using \(t=c_ev^e+O(v^{e+1})\)) shows successively by induction on \(r\) that \(\{h_{\alpha,r}\}\) is a global section in \(H^0(C_1,F^*T_{X_0})=0\) (since \(\deg(F^*T_{X_0})=-2p(g-1)<0\)), so \(h_{\alpha,r}=0\) for all \(1\le r<e\). At \(r=e<p\), equating \(v^e\)-coefficients yields
\[
  h_{\alpha,e}\bigl(\phi_{\alpha\beta,0}(z_\beta)\bigr) - \psi'_{\alpha\beta,0}\bigl(h_{\beta,0}(z_\beta)\bigr)\,h_{\beta,e}(z_\beta) = c_e\,\xi_{\alpha\beta}\bigl(h_{\beta,0}(z_\beta)\bigr),
\]
where \(h_{\alpha,e}\) is regular everywhere on \(C_1\). Dividing by \(c_e\in k^\times\) shows that \(F^*(v(0))=0\) in \(H^1(C_1,F^*T_{X_0})\). By injectivity of \(F^*:H^1(X_0,T_{X_0})\hookrightarrow H^1(X_0^{(1/p)},F^*T_{X_0})\), we obtain \(v(0)=0\), contradiction. Hence \(e\ge p\).

### Induction step for general finite solvable \(G\)

Assume \(|G|>1\) and the claim holds for all finite solvable groups of order strictly smaller than \(|G|\). Since \(G\) is solvable, choose a normal subgroup \(N\trianglelefteq G\) of prime index \(\ell=[G:N]\), and let \(W_{K'}:=Z_{K'}/N\to X_{K'}\) be the intermediate connected \(\mathbf Z/\ell\mathbf Z\)-torsor over \(X_{K'}\). For any prime \(r\ne p\), the injection \(H^1_{\mathrm{\acute{e}t}}(W_{\bar K},\mathbf Q_r)\hookrightarrow H^1_{\mathrm{\acute{e}t}}(Z_{\bar K},\mathbf Q_r)\) shows that \(I_{K'}\) acts unipotently on \(H^1_{\mathrm{\acute{e}t}}(W_{\bar K},\mathbf Q_r)\), so \(W_{K'}\) also has semistable reduction over \(R'\).
* If \(\ell=p\) and \(W_{K'}\to X_{K'}\) has bad reduction over \(R'\), the base case immediately gives \(e\ge p\).
* Otherwise, either \(\ell\ne p\) (in which case \(W_{K'}\to X_{K'}\) automatically has good reduction over \(R'\) by Grothendieck's prime-to-\(p\) specialization theorem) or \(\ell=p\) and \(W_{K'}\to X_{K'}\) has good reduction over \(R'\). In both cases, \(W_{K'}\to X_{K'}\) extends to a relative \(\mathbf Z/\ell\mathbf Z\)-torsor \(\mathcal W_{R'}\to\mathcal X_{R'}\) over \(R'\). By Grothendieck's invariance of covers over complete local rings (\(\mathrm{FEt}(\mathcal X_R)\xrightarrow{\sim}\mathrm{FEt}(X_0)\xleftarrow{\sim}\mathrm{FEt}(\mathcal X_{R'})\)), the cover \(\mathcal W_{R'}\to\mathcal X_{R'}\) is canonically isomorphic to \(\mathcal W_R\times_R R'\) for a unique relative \(\mathbf Z/\ell\mathbf Z\)-torsor \(\pi_R:\mathcal W_R\to\mathcal X_R\) over \(R\). Its special fibre \(\pi_0:W_0\to X_0\) is a cover of hyperbolic curves, so the induced pullback \(\pi_0^*:H^1(X_0,T_{X_0})\to H^1(W_0,T_{W_0})\) is injective (by Hochschild–Serre, \(\ker(\pi_0^*)=H^1(\mathbf Z/\ell\mathbf Z,H^0(W_0,T_{W_0}))=0\)), whence \(v_W(0)=\pi_0^*(v(0))\ne0\). Because \(Z_{K'}\to X_{K'}\) has bad reduction while \(W_{K'}\to X_{K'}\) has good reduction, the connected \(N\)-torsor \(Z_{K'}\to W_{K'}\) has bad reduction and semistable reduction over \(R'\), so the induction hypothesis for \(|N|<|G|\) gives \(e\ge p\).

For sharpness of the Galois hypothesis, at \(\lambda=-1\) in characteristic \(3\), the smooth curve \(K_4(-1)\) (genus \(3\)) has the non-Galois degree-\(4\) cover \(Z_{3,-1,\lambda}\to K_4(\lambda)\) (monodromy group \(A_4\), solvable) whose special fibre over \(R=k[[\lambda+1]]\) is the reduced nodal curve \(C_1\cup C_2\) (\(C_1\) inseparable of degree \(3\), \(C_2\) separable of degree \(1\), meeting at \(4\) nodes), so \(e=1<3\); by Part 2, its Galois closure \(\widetilde Z_{3,-1,\lambda}\to K_4(\lambda)\) (an \(A_4\)-torsor) requires \(e\ge3\).

## Part 3: Tame-inertia good reduction for solvable \(G\)-torsors

We first verify the equivalence of the inertia hypothesis: if \(P_K\) acts trivially on \(V=H^1_{\mathrm{\acute{e}t}}(Z_{\bar K},\mathbf Q_\ell)\) (\(\ell\ne p\)), then by Grothendieck's \(\ell\)-adic monodromy theorem an open subgroup \(J\le I_K\) acts unipotently on \(V\); its image in the pro-prime-to-\(p\) quotient \(I_K/P_K\) has finite prime-to-\(p\) index \(e\), so \(K'=(K^{\mathrm{sep}})^{JP_K}\) is a finite tame extension of \(K\) of degree \(e\) (\(p\nmid e\)) over which \(Z_K\) acquires semistable reduction. Conversely, if \(Z_K\) has semistable reduction over a finite tame extension \(K'/K\), then \(P_K\le I_{K'}\) acts both unipotently and through finite \(p\)-power quotients on the \(\mathbf Q_\ell\)-vector space \(V\), hence trivially.

Now let \(h_K:Z_K\to X_K\) be a connected finite solvable \(G\)-torsor over \(X_K\) with bad reduction over \(R\) and semistable reduction over the finite tame extension \(K'/K\) of degree \(e\) (\(p\nmid e\)). Since \(k=\bar k\) and \(p\nmid e\), we may choose a uniformizer \(v\in R'\) with \(t=v^e\), so \(\operatorname{Gal}(K'/K)\cong\mu_e\) acts via \(v\mapsto\zeta_e v\).

### Reduction to a bad-reduction \(\mathbf Z/p\mathbf Z\)-torsor over a good-reduction cover

By the same induction on \(|G|\) as in Part 2—observing at each good-reduction step \(\pi_R:\mathcal W_R\to\mathcal X_R\) over \(R\) that \(v_W(0)=\pi_0^*(v(0))\) and \(F^*E_{v_W(0)}\cong\pi_0^*(F^*E_{v(0)})\) preserve both semistability and the normalized maximal slope \(\mu_{\max}(F^*E_{v_W(0)})/\deg(\pi_0)=\mu_{\max}(F^*E_{v(0)})\) (since Harder–Narasimhan filtrations commute with finite separable pullback)—we reduce to the case where \(W_K\to X_K\) is a connected **\(\mathbf Z/p\mathbf Z\)-torsor over \(X_K\)** (defined over \(K\) with its \(G=\mathbf Z/p\mathbf Z\)-action) with bad reduction over \(R\) and semistable model \(\mathcal W^{\mathrm{st}}_{R'}\) over \(R'=k[[v]]\) (\(t=v^e\), \(p\nmid e\)).

### \(\mu_e\)-equivariance and pole-order bound at each vertical tree

Because \(W_K\) and its \(G=\mathbf Z/p\mathbf Z\)-action are defined over \(K\), the canonical actions of \(\mu_e=\operatorname{Gal}(K'/K)\) and \(G\) on \(\mathcal W^{\mathrm{st}}_{R'}\) over \(\mathcal X_R\) **commute elementwise**. As in Part 2, the special fibre decomposes as \(W_0=C_1\cup\bigcup_{k=1}^N T_k\), where \(C_1\cong X_0^{(1/p)}\) is the unique horizontal component and each connected component \(T_k\subset\mathcal V\) meets \(C_1\) at a unique node \(Q_k\) (distinct across \(k\)) with root component \(E_k\subset T_k\) and node thickness \(b_k\ge1\). Since \(W_0\) has arithmetic genus \(1+p(g-1)\) and \(g(C_1)=g\), we have
\[
  \sum_{k=1}^N p_a(T_k) = (p-1)(g-1), \qquad p_a(T_k)\ge1\text{ for all }k.
\]
Because \(\mu_e\) commutes with the purely inseparable map \(h_0|_{C_1}:C_1\to X_0\), \(\mu_e\) fixes \(C_1\) pointwise, fixes every node \(Q_k\), and stabilizes every \(T_k\) and \(E_k\). Since \(p\nmid e\), averaging local coordinates over \(\mu_e\) yields \(\mu_e\)-invariant coordinates \(z_\alpha\) on \(\mathcal U_1=W^{\mathrm{st}}_{R'}\setminus\bigcup T_k\), so both \(\phi_{\alpha\beta}(z_\beta,v)\) and \(h_\alpha(z_\alpha,v)\) depend only on \(v^e=t\):
\[
  \phi_{\alpha\beta}(z_\beta,v)=\phi_{\alpha\beta,0}(z_\beta)+O(v^e),\qquad
  h_\alpha(z_\alpha,v)=h_{\alpha,0}(z_\alpha)+v^e h_{\alpha,e}(z_\alpha)+O(v^{2e}).
\]
Since \(p\ge2\), \(\phi_{\alpha\beta}(z_\beta,v)^p=\phi_{\alpha\beta,0}(z_\beta)^p+O(v^{pe})\) contributes nothing at order \(v^e\), so equating \(v^e\)-coefficients in \(\psi_{\alpha\beta}(h_\beta,v^e)=h_\alpha(\phi_{\alpha\beta},v)\) gives
\[
  h_{\alpha,e}\bigl(\phi_{\alpha\beta,0}(z_\beta)\bigr)-\psi'_{\alpha\beta,0}\bigl(h_{\beta,0}(z_\beta)\bigr)\,h_{\beta,e}(z_\beta)=\xi_{\alpha\beta}\bigl(h_{\beta,0}(z_\beta)\bigr)
\]
on \(U_1=C_1\setminus\{Q_1,\dots,Q_N\}\).

At each node \(Q_k\), choose \(\mu_e\)-eigencoordinates \((\zeta,\tau)\) with \(\zeta\tau=v^{b_k}\): since \(\mu_e\) fixes \(\zeta\) and scales \(v\mapsto\zeta_e v\), it scales \(\tau\mapsto\zeta_e^{b_k}\tau\), of exact order \(d_k:=e/\gcd(e,b_k)\) (note \(p\nmid d_k\) and \(e/b_k\le d_k\)). By the section-shifted multiplicity bound of Part 2, every polar term \(c_j(v)\tau^j=c_j(v)v^{b_k j}\zeta^{-j}\) (\(j\ge1\)) in \(h^*x\) satisfies \(v_v(c_j(v))\ge pb_k\), so it can contribute to \(v^e\) only if \(pb_k+b_k j\le e\). Thus the pole order \(j_k\ge0\) of \(h_{\alpha,e}\) at \(Q_k\) satisfies
\[
  j_k \le \max\!\left(0,\ \left\lfloor\frac{e}{b_k}\right\rfloor-p\right) \le \max(0,\ d_k-p).
\]

### Tame-averaging bound \(d_k\le\frac{2p_a(T_k)}{p-1}+1\)

Form the normal quotient \(\mathcal X'_{R'}:=\mathcal W^{\mathrm{st}}_{R'}/G\), a proper model of \(X_{K'}\) over \(R'\). Its minimal regular resolution \(\widetilde{\mathcal X}'_{R'}\) is an iterated blowup of the smooth model \(\mathcal X_{R'}\), so every exceptional component over \(x_k\in X_0\) is a smooth \(\mathbf P^1\) forming a tree; contracting \((-2)\)-chains preserves these properties, so the image \(\bar T_k=T_k/G\subset\mathcal X'_{R'}\) is a tree of smooth \(\mathbf P^1\)'s, and the root component \(\bar E_k=E_k/G\cong\mathbf P^1_W\) (with \(\bar Q_k=\infty\)) is a smooth \(\mathbf P^1\). Because \(G\) fixes \(Q_k\) with degree \(p\), the local uniformizer \(W^{-1}\) at \(\bar Q_k=\infty\) satisfies \(W^{-1}=u(\tau)\tau^p\) (\(u(0)\ne0\)), so a generator \(\gamma\in\mu_e\) acts on \(\bar E_k=\mathbf P^1_W\) by \(\bar\gamma(W)=\zeta_e^{-pb_k}W\), which still has exact order \(d_k\) since \(p\nmid e\). There are two cases for the degree-\(p\) map \(E_k\to\bar E_k\cong\mathbf P^1_W\):

* **Case A: \(E_k\to\bar E_k\) is separable (an Artin–Schreier \(\mathbf Z/p\mathbf Z\)-approximate cover (not unramified) of \(\mathbf P^1_W\)).** Let \(\widetilde E_k\to\bar E_k\) be the normalization, given by \(Y^p-Y=f(W)\) with generator \(\sigma(Y)=Y+1\) of \(G\). Because \(\gamma\) commutes with \(\sigma\), we have \(\sigma(\gamma(Y))=\gamma(Y)+1\), so \(c(W):=\gamma(Y)-Y\in k(W)\) and \(f(\bar\gamma(W))-f(W)=\wp(c(W))\) where \(\wp(u)=u^p-u\). Since \(p\nmid d_k\), \(d_k\) is invertible in \(k\); averaging over \(\langle\bar\gamma\rangle\) shows that \(\bar f(W):=\frac{1}{d_k}\sum_{r=0}^{d_k-1}f(\bar\gamma^r(W))\) differs from \(f(W)\) by an element of \(\wp(k(W))\) and satisfies \(\bar f(\bar\gamma(W))=\bar f(W)\), so \(\bar f(W)=F(W^{d_k})\) for some \(F(U)\in k(U)\). After adding an element of \(\wp(k(U))\), the pole of \(F(U)\) at \(U=\infty\) has order \(a_\infty\ge0\) with \(p\nmid a_\infty\) if \(a_\infty>0\). Because \(\widetilde E_k\to\mathbf P^1_W\) is totally ramified at \(\bar Q_k=\infty\) (as \(Q_k\) is the unique preimage of \(\bar Q_k\)), we must have \(a_\infty\ge1\), so the Artin–Schreier conductor at \(W=\infty\) is \(m_k=d_k a_\infty\ge d_k\). By Artin–Schreier Riemann–Hurwitz for \(\widetilde E_k\to\mathbf P^1_W\),
  \[
    2g(\widetilde E_k)-2 = -2p + (p-1)(m_k+1) + \sum_{P\in\mathbf A^1_W}(p-1)(m_P+1) \ge -2p + (p-1)(m_k+1),
  \]
  whence \(d_k\le m_k\le\frac{2g(\widetilde E_k)}{p-1}+1\le\frac{2p_a(T_k)}{p-1}+1\).

* **Case B: \(E_k\to\bar E_k\) is purely inseparable.** Then \(E_k\cong\mathbf P^1\) is radicial over \(\bar E_k\cong\mathbf P^1\). If \(\bar E_k\) met \(\bar T_k\setminus\bar E_k\) only at \(W=0\), then \(E_k\) would carry only two nodes (over \(W=0,\infty\)), contradicting Deligne–Mumford stability of \(W_0\). Hence \(\bar E_k\) has at least one node in \(\mathbf A^1_W\setminus\{0\}\), generating a free \(\bar\gamma\)-orbit of \(d_k\) nodes on \(\bar E_k\). Because \(\bar T_k\) is a tree, these \(d_k\) nodes lead to \(d_k\) pairwise disjoint subtrees \(\bar S_1,\dots,\bar S_{d_k}\) of \(\bar T_k\setminus\bar E_k\), whose preimages \(S_1,\dots,S_{d_k}\subset T_k\) are pairwise disjoint connected subcurves (each meeting \(E_k\) at one node). On each \(S_i\), \(G\) cannot act trivially on every leaf (otherwise that leaf would be a \(\mathbf P^1\) with one node, unstable). Along the path in the tree \(\bar S_i\) from the attachment node to a component where \(G\) acts nontrivially, let \(\bar M\) be the first component whose preimage \(M\subset S_i\) is not purely inseparable over \(\bar M\cong\mathbf P^1\). Since \(M\) meets the preceding purely inseparable component at a single node and \(W_0\) is nodal (at most two branches per node), \(M\) cannot split into \(p\) branches over \(\bar M\); hence \(M\) is irreducible with faithful \(G\)-action over \(\bar M\cong\mathbf P^1\), totally ramified at the attachment node \(\bar P_0\in\bar M\). Either \(M\to\bar M\) has conductor \(m\ge2\) at \(\bar P_0\) or another branch point in \(\bar M\setminus\{\bar P_0\}\) (in both cases Artin–Schreier Riemann–Hurwitz gives \(g(\widetilde M)\ge(p-1)/2\)), or \(M\cong\mathbf P^1\) with conductor \(1\) at \(\bar P_0\) and no other branch points (so \(G\) acts freely on \(M\setminus\{P_0\}\); stability forces a free \(G\)-orbit of \(p\) further nodes on \(M\), leading to \(p\) disjoint subcurves of arithmetic genus \(\ge1\), giving \(p_a(S_i)\ge p>(p-1)/2\)). In all cases \(p_a(S_i)\ge(p-1)/2\), so \(p_a(T_k)\ge\sum_{i=1}^{d_k}p_a(S_i)\ge d_k(p-1)/2\) and \(d_k\le\frac{2p_a(T_k)}{p-1}<\frac{2p_a(T_k)}{p-1}+1\).

### Slope lower bound and comparison with Cartier's connection

Let \(I_+=\{k\in\{1,\dots,N\}:j_k\ge1\}\) and put \(D=\sum_{k=1}^N j_k Q_k\) on \(C_1\). Then \(\{h_{\alpha,e}\}\) yields a nonzero injection \(\mathcal O_{C_1}(-D)\hookrightarrow F^*E_{v(0)}\) on \(C_1\cong X_0^{(1/p)}\).
* If \(I_+=\varnothing\), then \(D=0\) and \(F^*(v(0))=0\), contradicting \(v(0)\ne0\) by injectivity of \(F^*\).
* Hence \(|I_+|\ge1\), and summing the bound \(j_k\le d_k-p\le\frac{2p_a(T_k)}{p-1}+1-p\) over \(k\in I_+\) yields
  \[
    \deg(D) = \sum_{k\in I_+}j_k
    \le \frac{2}{p-1}\sum_{k\in I_+}p_a(T_k) - |I_+|(p-1)
    \le \frac{2}{p-1}(p-1)(g-1) - (p-1)
    = 2(g-1) - (p-1) < 2(g-1).
  \]
Thus \(\mu_{\max}(F^*E_{v(0)})\ge-\deg(D)>-2(g-1)\ge-p(g-1)=\mu(F^*E_{v(0)})\), proving that \(F^*E_{v(0)}\) is strictly unstable with \(\mu_{\max}(F^*E_{v(0)})>-2(g-1)\).

Now suppose \(E_{v(0)}\) is semistable, and let \(L\subset F^*E_{v(0)}\) be its maximal destabilizing line bundle with quotient \(Q=F^*E_{v(0)}/L\) (\(\deg(L)+\deg(Q)=-2p(g-1)\)). Equip \(F^*E_{v(0)}\) with Cartier's canonical connection \(\nabla_{\mathrm{can}}:F^*E_{v(0)}\to F^*E_{v(0)}\otimes\Omega^1_{X_0}\). The \(\mathcal O_{X_0}\)-linear second fundamental form \(\theta:L\hookrightarrow F^*E_{v(0)}\xrightarrow{\nabla_{\mathrm{can}}}F^*E_{v(0)}\otimes\Omega^1_{X_0}\twoheadrightarrow Q\otimes\Omega^1_{X_0}\) cannot vanish: if \(\theta=0\), then \(L\) is horizontal under \(\nabla_{\mathrm{can}}\), so by Cartier descent \(L=F^*L_0\) for a line subbundle \(L_0\subset E_{v(0)}\) of degree \(\deg(L)/p>- (g-1)=\mu(E_{v(0)})\), contradicting semistability of \(E_{v(0)}\). Hence \(\theta\ne0\), so \(\deg(L)\le\deg(Q)+(2g-2)=-2p(g-1)-\deg(L)+2(g-1)\), giving
\[
  \mu_{\max}\bigl(F^*E_{v(0)}\bigr) = \deg(L) \le -(p-1)(g-1).
\]
For every odd prime \(p\ge3\), we have \(-(p-1)(g-1)\le-2(g-1)\), contradicting \(\mu_{\max}(F^*E_{v(0)})>-2(g-1)\). For \(p=2\), strict instability of \(F^*E_{v(0)}\) directly contradicts semistability of \(F^*E_{v(0)}\).

### Verification of the sharpness examples

* **Characteristic \(2\):** On \(X_t:w^2+x(x+t)w=x+x^5\) over \(R=k[[t]]\), at \(t=0\) the fibre \(X_0:w^2+x^2w=x+x^5\) is smooth of genus \(2\) (branch points \(W_0=(0,0)\) of jump \(3\) and \(W_\infty\) of jump \(1\), \(2\)-rank \(1\)), while \(X_K\) is smooth ordinary of genus \(2\) (branch points at \(x=0,t,\infty\), each of jump \(1\)). The meromorphic lift \(V_0\) of \(\partial_t\) killing \(x\) satisfies \(V_0(w)=w/(x+t)\); at \(t=0\), \(V_0(w)=w/x=1/w+O(w^2)\) at \(W_0\) (since \(x=w^2+w^5+\dots\)) and \(V_0(W)=XW\) at \(W_\infty\) (\(X=1/x,W=w/x^3\)), so \(v(0)=v_{W_0}\in C_{\mathrm{Sch}}(X_0)\) is nonzero and strongly semistable by [strong semistability and Schiffer avoidance](../../Theorems/actions/strong_semistability_schiffer_avoidance_and_compact_one_parameter_families.md). On \(X_K\), expanding \(x=w^2+tw^3+t^2w^4+(1+t^3)w^5+\dots\) at \(W_0\) gives \(t^{-2}x^{-1}+\wp(t^{-1}w^{-1})=(w^3+t^2w^5+\dots)/(t^2x)=t^{-2}w+O(w^2)\), regular at \(W_0\), and \(t^{-2}x^{-1}\) is regular off \(W_0\); since \(H^0(X_K,\mathcal O(W_0))=K\), \(Z_K:z^2+z=t^{-2}x^{-1}\) is a connected \(\mathbf Z/2\mathbf Z\)-torsor over \(X_K\). Setting \(Z=tz\) gives \(Z^2+tZ=x^{-1}=X\) near \(W_\infty\) (where \(X=W^2+W^3+W^4+\dots\)), and \(Z_1=Z+W\) satisfies \(Z_1^2+tZ_1=tW+W^3+W^4+\dots\), a Weierstrass cubic over \(k((t))\) with discriminant \(\Delta=t^4\); shifting \(W=r^2+X_1\) and \(Z_1=y_0+rX_1+Y_1\) where \(r^4+tr+t=0\) (wild degree \(4\)) and \(y_0^2+ty_0=r^6+tr^2\) (wild degree \(2\)) transforms the principal part to \(Y_1^2+tY_1=X_1^3+O(t^2)\), which acquires smooth supersingular reduction \(Y^2+Y=X^3+1\) over \(t^{1/3}\), giving minimal semistable ramification index \(e_{\mathrm{st}}=24\) (wild inertia of order \(8\)).
* **Characteristic \(3\):** On \(X_t:y^2=(x-t)(x^4+x^3+x^2+x+1)\) over \(R=k[[t]]\), the special fibre \(X_0\) is smooth of genus \(2\) with Hasse–Witt matrix \(H(t)=\begin{pmatrix}1-t&1\\1-t&1-t\end{pmatrix}\) (\(\det H(t)=t^2-t\), so \(\gamma(X_0)=1<2=\gamma(X_K)\)) and Kodaira–Spencer class \(v(0)=v_{W_0}\in C_{\mathrm{Sch}}(X_0)\) (strongly semistable). In the Čech basis \(e_1=[s^{-1}],e_3=[s^{-3}]\) of \(H^1(X_t,\mathcal O)\) at \(\infty\) (\(x=s^{-2}\)), Frobenius acts by \(F(e_1)=e_3\) and \(F(e_3)=c_1(t)e_1+c_3(t)e_3\) with \(c_1(t)=t-t^2+O(t^4)\) and \(c_3(t)=-1-t+O(t^3)\). The bad-reduction Artin–Schreier solutions \(v=\alpha e_1+\beta e_3\) satisfy \(c_1^3\beta^8+c_3\beta^2=1\), whose Newton polygon gives \(v_t(\beta)=-1/2\); setting \(t=u^2\) and expanding \(c_1^3\beta^6+c_3=\beta^{-2}\) modulo \(u^4\) yields a cubic equation with nonzero constant term \(-1-1=1\ne0\) for the \(u^{-1/3}\)-coefficient of \(\beta\), forcing \(3\mid e_{\mathrm{st}}\) already for the field of definition of the cover.

## Part 4: Potentially good reduction with inseparable special fibre

Let \(f:\mathcal Z_{R'}\to\mathcal X_{R'}\) be finite flat between smooth projective connected \(R'\)-curves of genera \(g_Z,g_X\ge2\) with \(f_{K'}\) a cover of degree \(d\) and \(f_0=g_0\circ F=\bar f_0\circ F^a\) inseparable (\(q=p^a\ge p\)).

* **\(\deg(\bar f_0)\ge2\):** If \(\deg(\bar f_0)=1\), then \(\bar f_0:Z_0^{(q)}\xrightarrow{\sim}X_0\) is an isomorphism, so \(g_Z=g_X\), contradicting Riemann–Hurwitz \(g_Z-1=q(g_X-1)>g_X-1\) for the degree-\(q\) cover \(f_{K'}\).
* **Tango bundle and \(a\)-number bound:** Because \(f_{K'}\) is étale, the relative differential \(df:f^*\Omega^1_{\mathcal X_{R'}/R'}\to\Omega^1_{\mathcal Z_{R'}/R'}\) is an injective map of line bundles on the regular surface \(\mathcal Z_{R'}\) whose cokernel is supported on the irreducible Cartier divisor \(Z_0=\{v=0\}\). Since \(f_0\) is inseparable, \(df|_{Z_0}=0\), so \(df\) vanishes along \(Z_0\) to an exact integer order \(m\ge1\). Setting \(\psi:=v^{-m}df\) and restricting to \(Z_0\) yields a nonzero morphism of line bundles \(\psi_0:f_0^*\Omega^1_{X_0}\to\Omega^1_{Z_0}\). Both line bundles have degree \(d(2g_X-2)=2g_Z-2\), so \(\psi_0\) is an **isomorphism**.

  In local coordinates \(x\) on \(\mathcal X_{R'}\) and \(z\) on \(\mathcal Z_{R'}\) with \(f^*(x)=\sum_{r\ge0}h_r(z)v^r\), the minimality of \(m\) gives \(h'_r(z)=0\) for \(0\le r<m\) and \(h'_m(z)\ne0\), whence \(\psi_0(f_0^*dx)=h'_m(z)\,dz=d(h_m(z))\in B_{1,Z_0}\subset F_*\Omega^1_{Z_0}\). Under a coordinate change \(x'=\phi(x,v)\) on \(\mathcal X_{R'}\), we have \(\psi_0(f_0^*dx')=\phi'_0(h_0(z))\,d(h_m(z))=d(\phi'_0(h_0(z))h_m(z))\) because \(h_0(z)\) is a \(p\)-th power (so \(d(\phi'_0(h_0(z)))=0\)). Hence the adjoint of \(\psi_0:F^*(g_0^*\Omega^1_{X_0})\xrightarrow{\sim}\Omega^1_{Z_0}\) factors through an injection of vector bundles on \(Z_0^{(p)}\),
  \[
    \widetilde\psi_0:\ g_0^*\Omega^1_{X_0}\hookrightarrow B_{1,Z_0}\subset F_*\Omega^1_{Z_0},
  \]
  whose source has exact degree \(\deg(g_0)(2g_X-2)=(d/p)(2g_X-2)=(2g_Z-2)/p\). Taking global sections gives an injection \(H^0(X_0,\Omega^1_{X_0})\hookrightarrow H^0(Z_0^{(p)},g_0^*\Omega^1_{X_0})\hookrightarrow H^0(Z_0^{(p)},B_{1,Z_0})\), whence \(a(Z_0)=\dim_k H^0(Z_0^{(p)},B_{1,Z_0})\ge g_X\ge2\). Moreover, for every nonzero \(\omega_0\in H^0(X_0,\Omega^1_{X_0})\), the image \(\eta=\widetilde\psi_0(g_0^*\omega_0)\in H^0(Z_0^{(p)},B_{1,Z_0})\) is a nonzero holomorphic exact \(1\)-form on \(Z_0\) satisfying
  \[
    \operatorname{div}_{Z_0}(\eta) = \operatorname{div}_{Z_0}\bigl(\psi_0(f_0^*\omega_0)\bigr) = f_0^*\bigl(\operatorname{div}_{X_0}(\omega_0)\bigr) = p\,g_0^*\bigl(\operatorname{div}_{X_0}(\omega_0)\bigr) = q\,\bar f_0^*\bigl(\operatorname{div}_{X_0}(\omega_0)\bigr),
  \]
  giving a \(g_X\)-dimensional linear family of holomorphic Tango structures on \(Z_0\), so \(\delta_{Z_0}=0\) and \(\beta_{Z_0}=1\) by [residual degrees of exact squares](../../Theorems/primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md).
* **Complete splitting for \(1\le e<q\):** Since \(\mathcal Z_{R'}\) is smooth (no nodes) and \(q=p^a>e\), the formal coordinate expansion of Part 1 on \(\mathcal Z_{R'}\) has no poles anywhere on \(Z_0\) and no contribution from \(\phi_{\alpha\beta}(z_\beta,v)^q\equiv\phi_{\alpha\beta,0}(z_\beta)^q\pmod{v^q}\). By induction on \(1\le r<e\), \(f_{\alpha,r}\in H^0(Z_0,f_0^*T_{X_0})=0\); at \(r=e<q\), \(\{c_e^{-1}f_{\alpha,e}\}\) is a global regular splitting of \(f_0^*E_{v(0)}\), proving \(f_0^*E_{v(0)}\cong f_0^*T_{X_0}\oplus\mathcal O_{Z_0}\). Since \(f_0^*E_{v(0)}\cong(\bar f_0^{(1/q)})^*(F^{a*}E_{v(0)})\) with \(\bar f_0^{(1/q)}\) finite separable, \(F^{a*}E_{v(0)}\) is strictly unstable on \(X_0\).

## Part 5: Toric-rank vanishing of \(\det(\theta_{\overline{\mathcal X}})\) and genus-two compactness

Let \(\pi:\overline{\mathcal X}\to\overline S\) be a semistable non-isotrivial family of genus-\(g\) curves over a smooth projective connected curve \(\overline S/k\) (\(k=\overline{\mathbf F}_p\), \(p\ge2\)) with singular-fibre locus \(D\subset\overline S\), Hodge bundle \(\mathbb E=\pi_*\omega_{\overline{\mathcal X}/\overline S}\), and logarithmic Kodaira–Spencer map \(\theta_{\overline{\mathcal X}}:\operatorname{Sym}^2(\mathbb E)\to\Omega^1_{\overline S}(\log D)\).

Fix any boundary point \(s\in D\) with local uniformizer \(u\in\widehat{\mathcal O}_{\overline S,s}\) and special fibre \(X_s\) of toric rank \(r(s)\in\{0,\dots,g\}\). Put \(M(0):=\theta_{\overline{\mathcal X}}(u\partial_u)|_{u=0}:H^0(X_s,\omega_{X_s})\to H^1(X_s,\mathcal O_{X_s})\), which is cup product with the logarithmic Kodaira–Spencer class \(v_{\log}(s)\in H^1(X_s,T_{X_s}^{\log})\) induced by \(u\partial_u\). Consider the normalization exact sequence on \(X_s\) (with normalization \(\widetilde X_s=\bigsqcup_i A_i\) and node-branch divisor \(S_{A_i}\subset A_i\)):
\[
  0 \longrightarrow \bigoplus_{P\in\operatorname{Sing}(X_s)} k_P \xrightarrow{\ \delta\ } H^1(X_s,T_{X_s}^{\log}) \longrightarrow \bigoplus_i H^1\bigl(A_i,T_{A_i}(-S_{A_i})\bigr) \longrightarrow 0.
\]
Away from \(\operatorname{Sing}(X_s)\), \(\pi\) is smooth, so the derivation \(\partial_u\) already lifts locally to regular vector fields; multiplying by \(u\) yields a lift of \(u\partial_u\) vanishing at \(u=0\). Thus the image of \(v_{\log}(s)\) in \(\bigoplus_i H^1(A_i,T_{A_i}(-S_{A_i}))\) is zero, and \(v_{\log}(s)=\delta\bigl((a_P)_{P\in\operatorname{Sing}(X_s)}\bigr)\) where \(a_P\in\mathbf Z_{>0}\) is the local node thickness (\(xy=u^{a_P}\)) and the generator of \(T_{X_s}^{\log}\) at \(P\) is \(\xi_P=x\partial_x-y\partial_y\). Pairing \(\xi_P\) with any \(\omega\in H^0(X_s,\omega_{X_s})\) evaluates to \(\operatorname{Res}_{P^+}(\omega)\) on both branches (since \(\operatorname{Res}_{P^+}(\omega)+\operatorname{Res}_{P^-}(\omega)=0\)). In particular, every holomorphic \(1\)-form \(\omega\in H^0(\widetilde X_s,\Omega^1_{\widetilde X_s})\subseteq H^0(X_s,\omega_{X_s})\) has zero residue at every node and therefore satisfies \(M(0)(\omega)=0\). Since \(\dim_k H^0(\widetilde X_s,\Omega^1_{\widetilde X_s})=g(\widetilde X_s)=g-r(s)\), we conclude \(\operatorname{rk}(M(0))\le r(s)\). Because the determinant of a \(g\times g\) matrix over \(k[[u]]\) whose reduction mod \(u\) has rank at most \(r(s)\) is divisible by \(u^{g-r(s)}\), the section
\[
  \det(\theta_{\overline{\mathcal X}}) \in H^0\Bigl(\overline S,\ (\det\mathbb E)^{\otimes(-2)}\otimes\bigl(\Omega^1_{\overline S}(\log D)\bigr)^{\otimes g}\Bigr)
\]
vanishes at \(s\) to order at least \(g-r(s)\).

Now specialize to genus \(g=2\), and suppose \(X_{\bar\eta}\) over \(K_0=\overline{k(\overline S)}\) admits a coreless common cover to a hyperbolic curve over \(K_0\). By Part 3 of [universal clopen corelessness and genus-two Jacobian compactness](../../Theorems/actions/universal_clopen_corelessness_constant_p_rank_specialization_and_genus_two_jacobian_compactness.md), there is an open dense locus of closed points \(s\in(\overline S\setminus D)(k)\) where the common cover specializes with good reduction and nonzero Kodaira–Spencer class outside \(C_{\mathrm{Sch}}(X_s)\), where \(\det\theta_{J(X_s)}(v(s))\ne0\). Hence \(\det(\theta_{\overline{\mathcal X}})\not\equiv0\), while at every smooth Schiffer point \(s\in S_{\mathrm{Sch}}\) we have \(\operatorname{rk}\theta_{J(X_s)}(v(s))=1\) and hence \(\operatorname{ord}_s(\det\theta_{\overline{\mathcal X}})\ge1\). Summing the local vanishing orders at \(D^{(0)}\) (order \(\ge2\)), \(D^{(1)}\) (order \(\ge1\)), and \(S_{\mathrm{Sch}}\) gives
\[
  2|D^{(0)}| + |D^{(1)}| + \sum_{s\in S_{\mathrm{Sch}}}\operatorname{ord}_s(\det\theta_{\overline{\mathcal X}})
  \le \deg\Bigl((\det\mathbb E)^{\otimes(-2)}\otimes\bigl(\Omega^1_{\overline S}(\log D)\bigr)^{\otimes2}\Bigr)
  = -2\deg(\det\mathbb E) + 2\bigl(2g(\overline S)-2+|D^{(0)}|+|D^{(1)}|+|D^{(2)}|\bigr).
\]
Cancelling \(2|D^{(0)}|\) and rearranging yields
\[
  2\deg(\det\mathbb E) + \sum_{s\in S_{\mathrm{Sch}}}\operatorname{ord}_s(\det\theta_{\overline{\mathcal X}})
  \le 4g(\overline S) - 4 + 2|D^{(2)}| + |D^{(1)}|.
\]
For any non-isotrivial semistable family \(\overline{\mathcal X}\to\overline S\), the Torelli morphism sends \(\overline S\) onto a curve in the Satake compactification \(\mathcal A_2^*\), on which \(\det\mathbb E=\lambda_1\) is ample, so \(\deg(\det\mathbb E)\ge1\). Therefore any family satisfying \(2\deg(\det\mathbb E)+|S_{\mathrm{Sch}}|>4g(\overline S)-4+2|D^{(2)}|+|D^{(1)}|\)—in particular every compact-type family (\(D^{(1)}=D^{(2)}=\varnothing\)) over \(\mathbf P^1\) or an elliptic curve \(E\), and every family over \(\mathbf P^1\) with \(2|D^{(2)}|+|D^{(1)}|\le5\) (where the right-hand side is at most \(1<2\le2\deg(\det\mathbb E)\))—admits no coreless common cover over \(K_0\), and hence has compact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) by the [coreless dichotomy](../../Theorems/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md).
