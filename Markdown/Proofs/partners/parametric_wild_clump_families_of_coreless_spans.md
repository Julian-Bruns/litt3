# Proof by Lagrange-adjoint additive polynomials

[Statement](../../Theorems/partners/parametric_wild_clump_families_of_coreless_spans.md). Write \(\wp_p(x)=x^p-x\) and \(\wp_{q_0}(x)=x^{q_0}-x\).

## The Lagrange-adjoint additive polynomial \(B_\theta(Y)\)

Inside the polynomial ring \(\mathbf F_{q_0}[\theta_1,\dots,\theta_d][Z]\), form the monic separable polynomial
\[
  A_\theta(Z)
  := \prod_{(c_1,\dots,c_d)\in\mathbf F_{q_0}^d}\Bigl(Z-\sum_{j=1}^d c_j\theta_j\Bigr)
   = \sum_{j=0}^d a_j(\theta)\,Z^{q_0^j},
\]
whose roots over \(\mathbf F_{q_0}(\theta_1,\dots,\theta_d)\) form the \(d\)-dimensional \(\mathbf F_{q_0}\)-vector space \(V_\theta=\bigoplus_{j=1}^d\mathbf F_{q_0}\theta_j\). Thus \(a_j(\theta)\in\mathbf F_{q_0}[\theta_1,\dots,\theta_d]\), \(a_d(\theta)=1\), and
\[
  a_0(\theta) = \prod_{0\ne(c_1,\dots,c_d)\in\mathbf F_{q_0}^d}\Bigl(-\sum_{j=1}^d c_j\theta_j\Bigr)
  \ \in\ \mathcal O(U_d)^\times.
\]
Define its **Lagrange adjoint** \(B_\theta(Y)\in\mathcal O(U_d)[Y]\) by
\[
  B_\theta(Y) := \sum_{k=0}^d b_k(\theta)\,Y^{q_0^k},\qquad
  b_k(\theta) := a_{d-k}(\theta)^{q_0^k}\quad (0\le k\le d).
\]
Then \(b_0(\theta)=1\), \(b_d(\theta)=a_0(\theta)^{q_0^d}\in\mathcal O(U_d)^\times\), \(B_\theta'(Y)=1\), and \(B_\theta(cY)=cB_\theta(Y)\) for every \(c\in\mathbf F_{q_0}\) (as \(c^{q_0^k}=c\)).

Let \(K\) be any algebraically closed field extension of \(k\) and \(\theta\in U_d(K)\). We compute the exact set of elements \(z\in K\) such that \(zB_\theta(Y)\in\wp_p(K[Y])\). For any \(c\in K\) and \(k\ge1\), the telescoping identity
\[
  \wp_{q_0}\!\left(\sum_{m=1}^k c^{q_0^{-m}}Y^{q_0^{k-m}}\right)
  = c Y^{q_0^k} - c^{q_0^{-k}}Y
\]
holds in every characteristic \(p\ge2\). Moreover, writing \(q_0=p^a\), every \(\wp_{q_0}(h)\) lies in \(\wp_p(K[Y])\) via \(h^{q_0}-h=\wp_p(\sum_{i=0}^{a-1}h^{p^i})\). Applying this termwise to \(zB_\theta(Y)\) gives
\[
  zB_\theta(Y) \equiv \left(\sum_{k=0}^d\bigl(z b_k(\theta)\bigr)^{q_0^{-k}}\right)Y \pmod{\wp_p(K[Y])}.
\]
Because \(\wp_p(K[Y])\) contains no nonzero scalar multiple of \(Y\), we have \(zB_\theta(Y)\in\wp_p(K[Y])\) if and only if the coefficient of \(Y\) vanishes. Raising that coefficient to the \(q_0^d\)-th power and substituting \(j=d-k\) yields
\[
  \sum_{k=0}^d b_k(\theta)^{q_0^{d-k}}z^{q_0^{d-k}}
  = \sum_{j=0}^d a_j(\theta)^{q_0^d}z^{q_0^j}
  = \Bigl(A_\theta\bigl(z^{q_0^{-d}}\bigr)\Bigr)^{q_0^d},
\]
which vanishes precisely when \(z\in V_\theta^{q_0^d}:=\bigoplus_{j=1}^d\mathbf F_{q_0}\theta_j^{q_0^d}\).

In particular, in the local field \(K((u))\), for any regular series \(r(u)\in K[[u]]\), the equation \(B_\theta(Y)=u^{-1}+r(u)\) defines an elementary abelian Galois \(p\)-extension \(K((u))(Y)/K((u))\) with group \(\ker(B_\theta)\cong(\mathbf F_{q_0})^d\). For every \(z\in V_\theta^{q_0^d}\), writing \(zB_\theta(Y)=\wp_p(g_z(Y))\) gives \(\wp_p(g_z(Y))=zu^{-1}+zr(u)\), so \([zu^{-1}]\in K((u))/(K[[u]]+\wp_p(K((u))))\) vanishes in \(K((u))(Y)\). Since the map \(z\mapsto[zu^{-1}]\) is injective on \(K\) (no element of \(K[[u]]+\wp_p(K((u)))\) has valuation \(-1\)), the \(q_0^d\) classes \(\{[zu^{-1}]:z\in V_\theta^{q_0^d}\}\) are pairwise distinct, forcing \([K((u))(Y):K((u))]=q_0^d\) and identifying the exact local Artin–Schreier subspace of \(K((u))(Y)/K((u))\) as
\[
  W_\theta(u) := V_\theta^{q_0^d}\cdot u^{-1}\ \subset\ K((u))/\bigl(K[[u]]+\wp_p(K((u)))\bigr).
\]
Every nontrivial character in \(W_\theta(u)\) has pole order \(1\) (conductor jump \(1\)), so the extension is totally ramified of degree \(q_0^d\) with lower ramification groups \(G_0=G_1=\ker(B_\theta)\), \(G_2=\{1\}\), and different exponent \(2(q_0^d-1)\).

## Construction of the smooth projective families \(\mathcal X\) and \(\mathcal Y\)

Replacing each formal uniformizer \(u_P\) (\(P\in S_X\)) by a rational function on \(X\) with the same \(1\)-jet at \(P\) and nonzero finite values at \(S_X\setminus\{P\}\) leaves all first-order transition coefficients \(c_z\) unchanged. Set \(U_{0,X}=X\setminus S_X\), and let \(U_{1,X}\subset X\) be an affine open neighborhood of \(S_X\) on which every \(u_P\) is regular and vanishes only at \(P\) (with order \(1\)). Both \(U_{0,X}\) and \(U_{1,X}\) are affine (since \(S_X\ne\varnothing\)), with \(U_{0,X}\cap U_{1,X}=U_{1,X}\setminus S_X\). Put
\[
  h_{0,X} := \sum_{P\in S_X} u_P^{-1} \ \in\ \mathcal O_X(U_{0,X}\cap U_{1,X}).
\]

Let \(F_{q_0}:H^1(X,\mathcal O_X)\to H^1(X,\mathcal O_X)\) be the \(q_0\)-semilinear iterate of absolute Frobenius. Because \(k\) is algebraically closed, Fitting decomposition splits \(H^1(X,\mathcal O_X)=V_{\mathrm{ss}}\oplus V_{\mathrm{nilp}}\), where \(V_{\mathrm{ss}}\) has a \(k\)-basis \(e_1,\dots,e_{\gamma_X}\) fixed by \(F_{q_0}\) (\(\gamma_X=\gamma(X)\) the \(p\)-rank) and \(V_{\mathrm{nilp}}\) has a \(k\)-basis \(w_1,\dots,w_{g_X-\gamma_X}\) on which \(F_{q_0}\) is strictly upper-triangular nilpotent (\(F_{q_0}(w_l)\in\operatorname{span}_k(w_1,\dots,w_{l-1})\)). Identify \(H^1(X,\mathcal O_X)\) with \(\mathbf A^{g_X}_k\) in this basis via coordinates \((x_1,\dots,x_{\gamma_X},y_1,\dots,y_{g_X-\gamma_X})\), and define the \(U_d\)-morphism
\[
  \Phi_X : \mathbf A^{g_X}_{U_d}\longrightarrow\mathbf A^{g_X}_{U_d},\qquad
  (\xi,\theta)\longmapsto\Bigl(\sum_{k=0}^d b_k(\theta)\,F_{q_0}^k(\xi),\ \theta\Bigr).
\]
On each \(x_i\), \(\Phi_X\) acts by \(x_i\mapsto B_\theta(x_i)\), which is finite étale of degree \(q_0^d\) over \(U_d\) since \(b_d(\theta)\in\mathcal O(U_d)^\times\) and \(B_\theta'(x_i)=1\). On the \(V_{\mathrm{nilp}}\)-coordinates, \(\Phi_X\) sends \(y_l\mapsto y_l+P_l(\theta;y_{l+1},\dots,y_{g_X-\gamma_X})\), a triangular polynomial automorphism of \(\mathbf A^{g_X-\gamma_X}_{U_d}\) with explicit inverse by back-substitution. Hence \(\Phi_X\) is **finite étale of degree \(q_0^{d\gamma_X}\)**.

Let \(\widetilde S_X=\Phi_X^{-1}(-[h_{0,X}])\to U_d\) be the fibre of \(\Phi_X\) over the constant section \(-[h_{0,X}]\in H^1(X,\mathcal O_X)\), and choose a connected component \(S_X^{\mathrm{base}}\) of \(\widetilde S_X\). Then \(S_X^{\mathrm{base}}\to U_d\) is finite étale, so \(S_X^{\mathrm{base}}\) is smooth, irreducible, affine of dimension \(d\). Lifting the chosen basis of \(H^1(X,\mathcal O_X)\) to Čech representatives \(\gamma_1,\dots,\gamma_{g_X}\in\mathcal O_X(U_{0,X}\cap U_{1,X})\) and denoting by \(\xi_1,\dots,\xi_{g_X}\in\mathcal O(S_X^{\mathrm{base}})\) the coordinate functions on \(S_X^{\mathrm{base}}\), the section
\[
  \tilde g_X := \sum_{i=1}^{g_X}\xi_i\otimes\gamma_i \ \in\ \mathcal O\bigl((U_{0,X}\cap U_{1,X})\times_k S_X^{\mathrm{base}}\bigr)
\]
satisfies \([B_\theta(\tilde g_X)+h_{0,X}]=\Phi_X(\xi,\theta)+[h_{0,X}]=0\) in \(H^1(X,\mathcal O_X)\otimes_k\mathcal O(S_X^{\mathrm{base}})\). By exactness of the Čech sequence tensored over the field \(k\) with \(\mathcal O(S_X^{\mathrm{base}})\), there exist \(f_{0,X}\in\mathcal O(U_{0,X}\times_k S_X^{\mathrm{base}})\) and \(f_{1,X}\in\mathcal O(U_{1,X}\times_k S_X^{\mathrm{base}})\) satisfying
\[
  h_{0,X}+f_{1,X} = f_{0,X}-B_\theta(\tilde g_X)\qquad\text{on }(U_{0,X}\cap U_{1,X})\times_k S_X^{\mathrm{base}}.
\]

Now cover \(X\) by \(U_{0,X}\) and the affine opens \(U_{1,X,P}:=U_{1,X}\setminus(S_X\setminus\{P\})\) (\(P\in S_X\)). On \(U_{1,X,P}\times_k S_X^{\mathrm{base}}\), write \(h_{0,X}+f_{1,X}=u_P^{-1}+r_P\) with \(r_P:=f_{1,X}+\sum_{P'\in S_X\setminus\{P\}}u_{P'}^{-1}\in\mathcal O(U_{1,X,P}\times_k S_X^{\mathrm{base}})\). Define:
* over \(U_{0,X}\times_k S_X^{\mathrm{base}}\), the finite étale degree-\(q_0^d\) cover \(\mathcal X_0=\operatorname{Spec}\mathcal O(U_{0,X}\times_k S_X^{\mathrm{base}})[Y_0]/(B_\theta(Y_0)-f_{0,X})\);
* over \(U_{1,X,P}\times_k S_X^{\mathrm{base}}\), the closed subscheme \(\mathcal X_{1,P}\subset(U_{1,X,P}\times_k S_X^{\mathrm{base}})\times\mathbf P^1_{[W_0:W_1]}\) cut out by the homogeneous degree-\(q_0^d\) equation
  \[
    F_P(W_0,W_1) := u_P\left(\sum_{k=0}^d b_k(\theta)\,W_0^{q_0^d-q_0^k}W_1^{q_0^k}\right) - W_0^{q_0^d}(1+u_P r_P) = 0.
  \]

Check the two affine charts of \(\mathcal X_{1,P}\):
* On \(W_0=1\) (\(Y_1=W_1/W_0\)), the equation \(u_P B_\theta(Y_1)=1+u_P r_P\) has no solutions with \(u_P=0\), and for \(u_P\ne0\) coincides with \(B_\theta(Y_1)=h_{0,X}+f_{1,X}\), which glues isomorphically to \(\mathcal X_0\) over \((U_{0,X}\cap U_{1,X,P})\times_k S_X^{\mathrm{base}}\) via \(Y_1=Y_0-\tilde g_X\). Since \(U_{1,X,P}\cap U_{1,X,P'}=U_{0,X}\cap U_{1,X}\) for \(P\ne P'\), the cocycle condition holds identically.
* On \(W_1=1\) (\(v=W_0/W_1\)), the equation \(u_P\bigl(b_d(\theta)+\sum_{k=0}^{d-1}b_k(\theta)v^{q_0^d-q_0^k}\bigr)-v^{q_0^d}(1+u_P r_P)=0\) meets \(\{u_P=0\}\) (and \(\{v=0\}\)) uniquely along the section \(\widetilde P=\{u_P=0,\,v=0\}\), where the relative partial derivative with respect to \(u_P\) equals \(b_d(\theta)\in\mathcal O(S_X^{\mathrm{base}})^\times\).

Each \(\mathcal X_{1,P}\to U_{1,X,P}\times_k S_X^{\mathrm{base}}\) is proper with finite fibres, hence finite; therefore the glued morphism \(\mathcal X\to X\times_k S_X^{\mathrm{base}}\) is **finite** (so \(\mathcal X\to S_X^{\mathrm{base}}\) is projective) and smooth of relative dimension \(1\) over \(S_X^{\mathrm{base}}\). On every geometric fibre \(\mathcal X_{\bar s}\), the group \(G_1=\ker(B_\theta)\cong(\mathbf F_{q_0})^d\) acts over \(X_{k(\bar s)}\) by \(Y_0\mapsto Y_0+\alpha\) and \([W_0:W_1]\mapsto[W_0:W_1+\alpha W_0]\), and every connected component of \(\mathcal X_{\bar s}\) surjects onto \(X_{k(\bar s)}\) and hence must pass through the unique point \(\widetilde P_{\bar s}\) over \(P\in S_X\). Thus \(\mathcal X_{\bar s}\) is connected and Galois over \(X_{k(\bar s)}\) of degree \(q_0^d\), totally ramified with local Artin–Schreier space \(W_\theta(u_P)\) and different exponent \(2(q_0^d-1)\) at each \(P\in S_X\). Riemann–Hurwitz gives
\[
  2g(\mathcal X_{\bar s})-2 = q_0^d(2g_X-2) + |S_X|\cdot 2(q_0^d-1)
  \implies g(\mathcal X_{\bar s}) = 1+q_0^d\bigl(g_X-1+|S_X|\bigr)-|S_X|.
\]
When \(|S_X|=1\) and \(\gamma_X=0\), Deuring–Shafarevich yields \(\gamma(\mathcal X_{\bar s})-1=q_0^d(0-1)+(q_0^d-1)=-1\), so \(\gamma(\mathcal X_{\bar s})=0\). Likewise, when \(X\) is ordinary (\(\gamma_X=g_X\)), Deuring–Shafarevich gives \(\gamma(\mathcal X_{\bar s})-1=q_0^d(g_X-1)+|S_X|(q_0^d-1)=g(\mathcal X_{\bar s})-1\), so every geometric fibre \(\mathcal X_{\bar s}\) is ordinary. Performing the identical construction for \((Y,S_Y,v_Q)\) gives \(\mathcal Y\to S_Y^{\mathrm{base}}\).

## Smooth common-cover lift \(\mathcal Z\to S'\)

Let \(S^\circ\) be a connected component of \(S_X^{\mathrm{base}}\times_{U_d}S_Y^{\mathrm{base}}\) (when \(X=Y\), \(S_X=S_Y\), and \(v_P=u_P\), take identical data for \(X\) and \(Y\) and set \(S^\circ=\Delta(S_X^{\mathrm{base}})\cong S_X^{\mathrm{base}}\), so \(\mathcal Y_{S^\circ}=\mathcal X_{S^\circ}\)). Then \(S^\circ\to U_d\) is finite étale and \(S^\circ\) is smooth, irreducible, affine of dimension \(d\). Put
\[
  \mathcal W_1 := \mathcal X_{S^\circ}\times_{X\times_k S^\circ}(Z\times_k S^\circ),\qquad
  \mathcal W_2 := \mathcal Y_{S^\circ}\times_{Y\times_k S^\circ}(Z\times_k S^\circ);
\]
the projections \(\mathcal W_1\to\mathcal X_{S^\circ}\) and \(\mathcal W_2\to\mathcal Y_{S^\circ}\) are finite étale, and \(\mathcal W_1,\mathcal W_2\to S^\circ\) are smooth projective families of curves.

Cover \(Z\) by \(V_0:=Z\setminus S_Z=f^{-1}(U_{0,X})=g^{-1}(U_{0,Y})\) together with affine open neighborhoods \(V_z\subset f^{-1}(U_{1,X,f(z)})\cap g^{-1}(U_{1,Y,g(z)})\) (\(z\in S_Z\)) chosen so that \(V_z\cap S_Z=\{z\}\) and both \(f^*u_{f(z)},g^*v_{g(z)}\) vanish on \(V_z\) only at \(z\) (to order \(1\)). Because \(g^*v_{g(z)}\equiv c_z f^*u_{f(z)}\pmod{(f^*u_{f(z)})^2}\), the difference \(c_z(g^*v_{g(z)})^{-1}-(f^*u_{f(z)})^{-1}\) is regular on \(V_z\), whence
\[
  \psi_z := c_z\,g^*(h_{0,Y}+f_{1,Y}) - f^*(h_{0,X}+f_{1,X}) \ \in\ \mathcal O(V_z\times_k S^\circ)
\]
is regular everywhere on \(V_z\times_k S^\circ\). Define \(\mathcal W\) over \(Z\times_k S^\circ\) by gluing:
* over \(V_0\times_k S^\circ\): \(\mathcal W|_{V_0}:=\mathcal W_1|_{V_0}\times_{V_0\times_k S^\circ}\mathcal W_2|_{V_0}\), finite étale of degree \(q_0^d\) over both \(\mathcal W_1|_{V_0}\) and \(\mathcal W_2|_{V_0}\);
* over \(V_z\times_k S^\circ\) (\(z\in S_Z\)):
  \[
    \mathcal W|_{V_z} := \mathcal W_1|_{V_z}\times_{V_z\times_k S^\circ}\operatorname{Spec}\mathcal O(V_z\times_k S^\circ)[W_z]/\bigl(B_\theta(W_z)-\psi_z\bigr),
  \]
  which is finite étale of degree \(q_0^d\) over \(\mathcal W_1|_{V_z}\) because \(b_d(\theta)\in\mathcal O(S^\circ)^\times\) and \(B_\theta'(W_z)=1\).

Over \((V_0\cap V_z)\times_k S^\circ\), since \(c_z\in\mathbf F_{q_0}^\times\) makes \(B_\theta\) commute with multiplication by \(c_z^{\pm1}\), the linear isomorphism \(W_z=c_z Y_2-Y_1\iff Y_2=c_z^{-1}(Y_1+W_z)\) identifies \(\mathcal W|_{V_z}\) isomorphically with \(\mathcal W|_{V_0}\) over \(\mathcal W_1\) (and triple overlaps lie in \(V_0\), so the cocycle condition holds automatically). Because \(\mathcal W\to\mathcal W_1\) is finite étale over each open in the cover \(\{\mathcal W_1|_{V_0},\mathcal W_1|_{V_z}\}\), it is globally **finite étale**, making \(\mathcal W\to S^\circ\) smooth and projective. Moreover, over each \(V_z\times_k S^\circ\), the projective coordinate change
\[
  [W_{0,1}:W_{1,1}] \longmapsto [W_{0,2}:W_{1,2}] = [c_z W_{0,1} : W_{1,1}+W_z W_{0,1}]
\]
is globally defined (as \(c_z\in\mathbf F_{q_0}^\times\)) with explicit inverse \([W_{0,2}:W_{1,2}]\mapsto[c_z^{-1}W_{0,2}:W_{1,2}-c_z^{-1}W_z W_{0,2}]\); because it matches the defining equations of \(\mathcal W_1|_{V_z}\) and \(\mathcal W_2|_{V_z}\) on the scheme-theoretically dense open locus \(\{W_{0,1}\ne0,\,f^*u_{f(z)}\ne0\}\) of the smooth (reduced) scheme \(\mathcal W|_{V_z}\), it defines an isomorphism \(\mathcal W|_{V_z}\xrightarrow{\sim}\mathcal W_2|_{V_z}\times_{V_z\times_k S^\circ}\{B_\theta(W_z)=\psi_z\}\). Hence the glued second projection \(\mathcal W\to\mathcal W_2\) is also **finite étale**.

Because \(\pi:\mathcal W\to S^\circ\) is smooth and proper, the number of geometric connected components of its fibres is locally constant on the connected scheme \(S^\circ\), so by cohomology and base change \(\pi_*\mathcal O_{\mathcal W}\) is a finite locally free \(\mathcal O_{S^\circ}\)-algebra whose geometric fibres are finite products of fields—hence **finite étale** over \(S^\circ\). Choosing a connected component \(S'\) of \(\operatorname{Spec}_{S^\circ}(\pi_*\mathcal O_{\mathcal W})\) and setting \(\mathcal Z:=\mathcal W\times_{\operatorname{Spec}(\pi_*\mathcal O_{\mathcal W})}S'\) produces a smooth irreducible affine \(d\)-dimensional base \(S'\) finite étale over \(U_d\), carrying the smooth projective geometrically connected family \(\mathcal Z\to S'\) with finite étale projections \(\tilde f:\mathcal Z\to\mathcal X_{S'}\) and \(\tilde g:\mathcal Z\to\mathcal Y_{S'}\). Clearly \(\tilde f^{-1}(\mathcal S_{\mathcal X})=\tilde g^{-1}(\mathcal S_{\mathcal Y})\) is the reduced preimage of \(S_Z\times_k S'\), and any disjoint matched clump of \(Z\) lies in \(V_0\) and pulls back to a disjoint matched clump of \(\mathcal Z\). This proves Part 1.

## Moduli dimension and corelessness on every fibre

For Part 2, fix \(s_0\in S'(k)\) and put \(W=\mathcal X_{s_0}\). Any \(s\in S'(k)\) with an isomorphism \(\psi:W\xrightarrow{\sim}\mathcal X_s\) gives a finite morphism \(\phi_s=\pi_s\circ\psi:W\to X\) of degree \(q_0^d\). Because \(g_X\ge2\), every \([\phi]\in\underline{\operatorname{Hom}}_k^{q_0^d}(W,X)(k)\) has \(\deg(\phi^*T_X)<0\) and therefore Zariski tangent space \(H^0(W,\phi^*T_X)=0\); hence \(\underline{\operatorname{Hom}}_k^{q_0^d}(W,X)(k)\) is finite. Given \(\phi=\pi_s\circ\psi\), the isomorphism \(\psi\) lies over \(X\), so \(\phi\) determines the completed local extension of \(\pi_s:\mathcal X_s\to X\) at any \(P\in S_X\), and hence its exact local Artin–Schreier subspace \(W_\theta(u_P)=V_\theta^{q_0^d}\cdot u_P^{-1}\) where \(\theta\in U_d(k)\) is the image of \(s\). Since \(z\mapsto[zu_P^{-1}]\) is injective and \(z\mapsto z^{q_0^d}\) is bijective on \(k\), this uniquely determines the \(d\)-dimensional \(\mathbf F_{q_0}\)-subspace \(V_\theta\subset k\), leaving at most \(|\mathrm{GL}_d(\mathbf F_{q_0})|\) ordered bases \(\theta\in U_d(k)\) and hence only finitely many \(s\in S'(k)\) (as \(S'\to U_d\) is finite étale). Thus \(\mu_X:S'\to\mathcal M_{g(\mathcal X_s)}\) has finite fibres everywhere, so \(\dim\mu_X(S')=\dim S'=d\), and symmetrically \(\dim\mu_Y(S')=d\).

Now assume \(X\xleftarrow{f}Z\xrightarrow{g}Y\) is coreless over \(k\), and let \(\bar s:\operatorname{Spec} K\to S'\) be **any** geometric point (closed or generic). First observe that \(f_K^*K(X_K)\cap g_K^*K(Y_K)=K\) inside \(K(Z_K)\): any nonconstant common function would give a \(K\)-point of the finite-type \(k\)-scheme \(\{(\phi_X,\phi_Y)\in\underline{\operatorname{Hom}}_k^{e_1}(X,\mathbf P^1)\times_k\underline{\operatorname{Hom}}_k^{e_2}(Y,\mathbf P^1):\phi_X\circ f=\phi_Y\circ g\}\) for some \(e_1,e_2\ge1\), and hence a \(k\)-point by the Nullstellensatz, contradicting corelessness over \(k\). Next, \(G_1\times G_2=\ker(B_\theta)\times\ker(B_\theta)\) acts over \(Z_K\) on \(\mathcal W_{\bar s}\) (via \(Y_{0,1}\mapsto Y_{0,1}+\alpha_1\), \(Y_{0,2}\mapsto Y_{0,2}+\alpha_2\), and \(W_z\mapsto W_z+c_z\alpha_2-\alpha_1\)), transitively on generic fibres of \(\mathcal W_{\bar s}\to Z_K\). The stabilizer \(G_0\le G_1\times G_2\) of the connected component \(\mathcal Z_{\bar s}\) acts simply transitively on the generic fibre of \(\mathcal Z_{\bar s}\to Z_K\), so \(K(\mathcal Z_{\bar s})/K(Z_K)\) is Galois with group \(G_0\). Every \((\alpha_1,\alpha_2)\in G_0\) restricts to \(\alpha_1\in\operatorname{Gal}(\mathcal X_{\bar s}/X_K)\) on \(\tilde f_{\bar s}^*K(\mathcal X_{\bar s})\) and to \(\alpha_2\in\operatorname{Gal}(\mathcal Y_{\bar s}/Y_K)\) on \(\tilde g_{\bar s}^*K(\mathcal Y_{\bar s})\), hence preserves \(L:=\tilde f_{\bar s}^*K(\mathcal X_{\bar s})\cap\tilde g_{\bar s}^*K(\mathcal Y_{\bar s})\). Because \(\mathcal X_{\bar s}\to X_K\) is totally ramified at \(P\in S_X\) while \(Z_K\to X_K\) is étale, every intermediate field of \(\mathcal X_{\bar s}/X_K\) inside \(K(Z_K)\) is everywhere unramified over \(X_K\) and hence equals \(f_K^*K(X_K)\); symmetrically \(\tilde g_{\bar s}^*K(\mathcal Y_{\bar s})\cap K(Z_K)=g_K^*K(Y_K)\). Thus
\[
  L^{G_0} = L\cap K(Z_K) = f_K^*K(X_K)\cap g_K^*K(Y_K) = K.
\]
Because \(G_0\) is finite and \(K\) is algebraically closed inside the regular extension \(K(\mathcal Z_{\bar s})\), this forces \(L=K\). Hence \(\mathcal Z_{\bar s}\) is coreless, and by the [coreless dichotomy](../../Theorems/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) \(\operatorname{Aut}_K(M_{\mathcal X_{\bar s}})\) is noncompact.

Finally, suppose both \(f:Z\to X\) and \(g:Z\to Y\) have monodromy primes contained in a set \(S\) containing \(p\) (in particular, \(S=\{p\}\)). On any geometric fibre \(\bar s\), the extension \(K(\mathcal Z_{\bar s})/K(Z_K)\) is Galois with finite \(p\)-group \(G_0\le(\mathbf F_{q_0})^{2d}\). Letting \(N_f/K(X_K)\) be the Galois closure of \(K(Z_K)/K(X_K)\) (whose Galois group is a finite \(S\)-group), the Galois closure of \(K(\mathcal Z_{\bar s})/K(X_K)\) is the compositum of the conjugates of \(K(\mathcal Z_{\bar s})\) over \(N_f\), hence is an extension of the \(S\)-group \(\operatorname{Gal}(N_f/K(X_K))\) by a finite \(p\)-group—still a finite \(S\)-group. Its subgroup fixing \(K(\mathcal X_{\bar s})\) contains the monodromy group of \(\tilde f_{\bar s}:\mathcal Z_{\bar s}\to\mathcal X_{\bar s}\), so \(\tilde f_{\bar s}\) has monodromy primes in \(S\), and symmetrically so does \(\tilde g_{\bar s}\). Applying Part 1 and Part 2 (in the common self-cover case \(X=Y=X_c\), \(S_X=S_{X_c}\), \(v_P=u_P\)) to any clumped coreless pure pro-\(p\) common self-cover of the ordinary curve \(X_c\) from [noncompactness of pro-\(p\) towers](../../Theorems/towers/compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md) yields, for every \(p\ge2\) and \(d\ge1\), a smooth \(d\)-parameter family \(\mathcal X\to S'\) of ordinary curves of exact moduli dimension \(d\) whose geometric fibres carry coreless pure pro-\(p\) common self-covers and therefore have noncompact \(\operatorname{Aut}_K(M_{\mathcal X_{\bar s}}^{\{p\}})\) (including at the geometric generic point \(K=\overline{k(S')}\)).
