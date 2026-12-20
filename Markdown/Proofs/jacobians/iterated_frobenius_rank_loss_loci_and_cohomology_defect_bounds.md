# Proof of the flag-bundle Chern class formula and cohomology defect bound

[Statement](../../Theorems/jacobians/iterated_frobenius_rank_loss_loci_and_cohomology_defect_bounds.md).

## Global rank-\(g\) bundles and their Chern classes

Put \(X_j=X^{(p^{e_m-e_j})}\) and \(x_{0,j}=x_0^{(p^{e_m-e_j})}\in X_j(k)\) for \(0\le j\le m\), where \(e_0=0\) and \(F_0=\mathrm{id}_{X_0}\). Let \(\mathcal P\) be the Poincaré line bundle on \(X_0\times J\) normalized along \(\{x_{0,0}\}\times J\) and \(X_0\times\{0\}\), and set
\[
  \mathcal M_j = p_1^*\mathcal O_{X_j}(-x_{0,j})\otimes(F_j\times\mathrm{id}_J)^*\mathcal P
  \qquad\text{on }X_j\times J.
\]
For every \(L\in J(k)\), the fibre \((F_j^*L)(-x_{0,j})\) on \(X_j\) has degree \(-1<0\), so \(H^0(X_j,(F_j^*L)(-x_{0,j}))=0\) and \(h^1(X_j,(F_j^*L)(-x_{0,j}))=g\) by Riemann–Roch. By cohomology and base change for the smooth projective morphism \(p_2:X_j\times J\to J\), we have \(p_{2*}\mathcal M_j=0\) and \(\widetilde{\mathcal E}^{(j)}=R^1p_{2*}\mathcal M_j\) is a locally free \(\mathcal O_J\)-module of rank \(g\) on all of \(J\) with fibre \(H^1(X_j,(F_j^*L)(-x_{0,j}))\) at every \(L\in J(k)\).

Let \(V_j=F_j^*:J=\operatorname{Pic}^0(X_0)\to\operatorname{Pic}^0(X_j)\) be the \(e_j\)-fold Verschiebung. Comparing fibres and the trivialization along \(\{x_{0,j}\}\times J\) via the seesaw theorem gives \((F_j\times\mathrm{id}_J)^*\mathcal P\cong(\mathrm{id}_{X_j}\times V_j)^*\mathcal P_j\), where \(\mathcal P_j\) is the normalized Poincaré bundle on \(X_j\times\operatorname{Pic}^0(X_j)\); hence \(\widetilde{\mathcal E}^{(j)}\cong V_j^*\widetilde{\mathcal E}_{X_j}^{(0)}\). Fix a prime \(\ell\ne p\) and work in \(H^*(-,\mathbf Q_\ell)\). Writing \(\gamma=c_1(\mathcal P)\in H^1(X_0,\mathbf Q_\ell)\otimes H^1(J,\mathbf Q_\ell)\), we have \(\gamma^3=0\) (as \(H^3(X_0,\mathbf Q_\ell)=0\)) and \(\gamma^2=-2[x_{0,0}]\otimes\theta\), so \(\operatorname{ch}(\mathcal P)=1+\gamma-[x_{0,0}]\otimes\theta\). Since \(\operatorname{ch}(p_1^*\mathcal O(-x_{0,0}))=1-[x_{0,0}]\otimes1\) and \(\operatorname{td}(T_{X_0})=1-(g-1)[x_{0,0}]\otimes1\), Grothendieck–Riemann–Roch gives
\[
  \operatorname{ch}\bigl(\widetilde{\mathcal E}^{(0)}\bigr)
  = -\operatorname{ch}(Rp_{2*}\mathcal M_0)
  = -p_{2*}\Bigl(\bigl(1+\gamma-[x_{0,0}]\otimes\theta\bigr)\bigl(1-g[x_{0,0}]\otimes1\bigr)\Bigr)
  = g+\theta.
\]
All power sums of Chern roots of \(\widetilde{\mathcal E}^{(0)}\) above degree one therefore vanish, so Newton's identities yield \(c(\widetilde{\mathcal E}^{(0)})=e^\theta=\sum_{r=0}^g\theta^r/r!\). Since \(F_J^{e_j}\circ V_j=[p^{e_j}]\) on \(J\) with \((F_J^{e_j})^*\theta=p^{e_j}\theta_j\) and \([p^{e_j}]^*\theta=p^{2e_j}\theta\), we have \(V_j^*\theta_j=p^{e_j}\theta\), whence
\[
  c\bigl(\widetilde{\mathcal E}^{(j)}\bigr) = e^{p^{e_j}\theta} = \sum_{r=0}^g\frac{p^{r e_j}}{r!}\,\theta^r
  \qquad(0\le j\le m).
\]

For each \(1\le j\le m\), the relative Frobenius pullback \(\mathcal O_{X_0}(-x_{0,0})\to F_{j*}\mathcal O_{X_j}(-p^{e_j}x_{0,j})\hookrightarrow F_{j*}\mathcal O_{X_j}(-x_{0,j})\) tensored with \(\mathcal P\) induces a global morphism of vector bundles \(\widetilde F^{(j)}:\widetilde{\mathcal E}^{(0)}\to\widetilde{\mathcal E}^{(j)}\) on \(J\). Because \(F_j=F_{j-1}\circ F_{j,j-1}\) for the relative Frobenius \(F_{j,j-1}:X_j\to X_{j-1}\) of degree \(p^{e_j-e_{j-1}}\), these morphisms factor compatibly as \(\widetilde F^{(j)}=\widetilde F_{j,j-1}\circ\widetilde F^{(j-1)}\) on all of \(J\).

We claim that \(\dim_k\ker(\widetilde F^{(j)}_L)=h^0(X_0,\mathcal B^{(j)}\otimes L)\) at **every** point \(L\in J(k)\). Consider the commutative diagram of short exact sequences on \(X_0\) obtained from \(0\to\mathcal O_{X_0}(-x_{0,0})\to\mathcal O_{X_0}\to k(x_{0,0})\to0\) and its pushforward analogue on \(X_j\), tensored by \(L\):
* If \(L=\mathcal O_{X_0}\), then \(H^0(\mathcal O_{X_0})\xrightarrow{\sim}k(x_{0,0})\) and \(H^0(\mathcal O_{X_j})\xrightarrow{\sim}k(x_{0,j})\), so \(\widetilde F^{(j)}_0\) identifies with \(F_j^*:H^1(X_0,\mathcal O_{X_0})\to H^1(X_j,\mathcal O_{X_j})\), whose kernel is \(H^0(X_0,\mathcal B^{(j)})\).
* If \(L\ne\mathcal O_{X_0}\) and \(F_j^*L\ne\mathcal O_{X_j}\), then \(H^0(X_0,L)=H^0(X_j,F_j^*L)=0\), and \(L|_{x_{0,0}}\to(F_j^*L)|_{x_{0,j}}\) is a \(k\)-linear isomorphism (as \(F_j\) is \(k\)-linear on residue fields). The snake lemma gives \(\ker(\widetilde F^{(j)}_L)\xrightarrow{\sim}\ker(F_j^*:H^1(X_0,L)\to H^1(X_j,F_j^*L))=H^0(X_0,\mathcal B^{(j)}\otimes L)\).
* If \(L\ne\mathcal O_{X_0}\) and \(F_j^*L\cong\mathcal O_{X_j}\), then \(H^0(X_0,L)=0\) while \(H^0(X_j,\mathcal O_{X_j})\xrightarrow{\sim}\mathcal O_{X_j}|_{x_{0,j}}\), so the \(1\)-dimensional line \(L|_{x_{0,0}}\subset\widetilde{\mathcal E}^{(0)}_L\) lies in \(\ker(\widetilde F^{(j)}_L)\) and \(\dim_k\ker(\widetilde F^{(j)}_L)=1+\dim_k\ker(F_j^*:H^1(X_0,L)\to H^1(X_j,\mathcal O_{X_j}))\). On the other hand, taking cohomology of \(0\to L\to F_{j*}\mathcal O_{X_j}\to\mathcal B^{(j)}\otimes L\to0\) gives \(0\to H^0(X_j,\mathcal O_{X_j})\to H^0(X_0,\mathcal B^{(j)}\otimes L)\to\ker(F_j^*)\to0\), so \(h^0(X_0,\mathcal B^{(j)}\otimes L)=1+\dim_k\ker(F_j^*)=\dim_k\ker(\widetilde F^{(j)}_L)\) in this case as well.

## Flag-bundle pushforward and localized top Chern classes

Form the tower of projective bundles (using the bundle-of-lines convention \(\mathbf P(Q)=\operatorname{Proj}(\operatorname{Sym} Q^\vee)\))
\[
  M_m=\operatorname{Fl}(1,\dots,m;\,\widetilde{\mathcal E}^{(0)})=\mathbf P(Q_{m-1})
  \xrightarrow{\ \pi_m\ }\cdots
  \xrightarrow{\ \pi_2\ } M_1=\mathbf P(\widetilde{\mathcal E}^{(0)})
  \xrightarrow{\ \pi_1\ } J,
\]
where \(Q_0=\widetilde{\mathcal E}^{(0)}\), \(0\to L_j\to\pi_j^*Q_{j-1}\to Q_j\to0\) on \(M_j=\mathbf P(Q_{j-1})\) with \(\operatorname{rk}(Q_j)=g-j\), \(L_j=K_j/K_{j-1}\), and \(h_j=c_1(L_j^\vee)=c_1(\mathcal O_{\mathbf P(Q_{j-1})}(1))\). By the Segre pushforward formula \(\pi_{j*}(h_j^n)=s_{n-(g-j)}(Q_{j-1})\) and the total Segre class
\[
  s(Q_{j-1}) = c(Q_{j-1})^{-1}
             = s(\widetilde{\mathcal E}^{(0)})\prod_{i=1}^{j-1}(1-h_i)
             = e^{-\theta}\prod_{i=1}^{j-1}(1-h_i),
\]
for every integer \(r\ge0\) with \(j+r\le g\) we compute
\[
  \pi_{j*}\!\left(h_j^r\,c_g\bigl(L_j^\vee\otimes\pi^*\widetilde{\mathcal E}^{(j)}\bigr)\right)
  = \sum_{a=0}^g \frac{(p^{e_j}\theta)^a}{a!}\,s_{j+r-a}(Q_{j-1})
  = [u_j^{j+r}]\left(e^{(p^{e_j}-1)\theta u_j}\prod_{i=1}^{j-1}(1-h_i u_j)\right),
\]
where \([u^n]\) denotes coefficient extraction in a formal variable \(u\) (there is no truncation error because \(s_{j+r-a}=0\) for \(a>j+r\) and \(j+r\le g\)). Pushing forward successively for \(j=m,m-1,\dots,1\), the exponent \(r\) of \(h_j\) contributed by \(\prod_{i=1}^{\ell-1}(1-h_i u_\ell)\) for \(j<\ell\le m\) is at most \(m-j\), so \(j+r\le m\le g\) holds at every step. Since \([u_j^{j+r}]F(u_j)=[u_j^j](u_j^{-r}F(u_j))\), iterating the pushforward gives
\begin{align*}
  \pi_*\!\left(\prod_{j=1}^m c_g\bigl(L_j^\vee\otimes\pi^*\widetilde{\mathcal E}^{(j)}\bigr)\right)
  &= [u_1^1 u_2^2\cdots u_m^m]\left(\prod_{1\le i<j\le m}\!\left(1-\frac{u_j}{u_i}\right)\cdot\prod_{j=1}^m e^{(p^{e_j}-1)\theta u_j}\right)\\
  &= [u_1^m u_2^m\cdots u_m^m]\left(\prod_{1\le i<j\le m}(u_i-u_j)\cdot\prod_{j=1}^m e^{(p^{e_j}-1)\theta u_j}\right),
\end{align*}
where the second equality clears the denominator \(\prod_{1\le i<j\le m}u_i=\prod_{j=1}^m u_j^{m-j}\). Expanding the Vandermonde determinant \(\prod_{1\le i<j\le m}(u_i-u_j)=\det(u_j^{m-i})_{1\le i,j\le m}\) and extracting \([u_j^m]\) column by column yields
\[
  \det\!\left(\frac{(p^{e_j}-1)^i\theta^i}{i!}\right)_{1\le i,j\le m}
  = \frac{\displaystyle\prod_{j=1}^m(p^{e_j}-1)\;\prod_{1\le i<j\le m}(p^{e_j}-p^{e_i})}{\displaystyle\prod_{j=1}^m j!}\,\theta^{\,m(m+1)/2}
  = C_{e_1,\dots,e_m}(p)\,\theta^{\,m(m+1)/2}.
\]

Now let \(Y\subseteq J\) be any irreducible closed subvariety of dimension \(d\ge m(m+1)/2\), and restrict the flag bundle to \(M_m|_Y\xrightarrow{\pi}Y\). Define closed subschemes \(M_m|_Y=Z_0\supseteq Z_1\supseteq\cdots\supseteq Z_m\) and cycle classes \(\alpha_j\in A_{\dim(M_m|_Y)-jg}(Z_j)\) inductively: set \(\alpha_0=[M_m|_Y]\); given \(Z_{j-1}\) on which \(\widetilde F^{(j-1)}|_{K_{j-1}}=0\) scheme-theoretically, the factorization \(\widetilde F^{(j)}=\widetilde F_{j,j-1}\circ\widetilde F^{(j-1)}\) makes \(\widetilde F^{(j)}|_{K_{j-1}}=0\) on \(Z_{j-1}\), so \(\widetilde F^{(j)}|_{K_j}\) descends to a global section \(s_j\) of \((L_j^\vee\otimes\pi^*\widetilde{\mathcal E}^{(j)})|_{Z_{j-1}}\). Let \(Z_j=Z(s_j)\subseteq Z_{j-1}\) be its zero scheme (so \(\widetilde F^{(j)}|_{K_j}=0\) on \(Z_j\)) and let \(\alpha_j=s_j^!(\alpha_{j-1})\in A_{\dim(M_m|_Y)-jg}(Z_j)\) be the localized top Chern class (Fulton, *Intersection Theory*, §14.1). By induction, the pushforward of \(\alpha_m\) to \(M_m|_Y\) equals \(\prod_{j=1}^m c_g(L_j^\vee\otimes\pi^*\widetilde{\mathcal E}^{(j)})\cap[M_m|_Y]\).

At every point \(z\in Z_m\) over \(L=\pi(z)\in Y\), the \(j\)-dimensional subspace \(K_{j,z}\subset\widetilde{\mathcal E}^{(0)}_L\) lies in \(\ker(\widetilde F^{(j)}_L)\) for all \(1\le j\le m\), so \(h^0(X_0,\mathcal B^{(j)}\otimes L)=\dim_k\ker(\widetilde F^{(j)}_L)\ge j\), whence \(\pi(Z_m)\subseteq Z(e_1,\dots,e_m)\cap Y\). Set \(\beta_m=(\pi|_{Z_m})_*(\alpha_m)\in A_{d-m(m+1)/2}(\pi(Z_m))\). Comparing via the \(\ell\)-adic cycle class map and capping with \(\theta^{d-m(m+1)/2}\) gives
\[
  \int_{\pi(Z_m)}\theta^{d-m(m+1)/2}\cap\beta_m
  = \int_Y \theta^{d-m(m+1)/2}\cdot C_{e_1,\dots,e_m}(p)\,\theta^{m(m+1)/2}\cap[Y]
  = C_{e_1,\dots,e_m}(p)\,\deg_\theta(Y) > 0,
\]
since \(\theta|_Y\) is ample and \(C_{e_1,\dots,e_m}(p)>0\). Therefore \(\beta_m\ne0\), which forces \(\dim(Z(e_1,\dots,e_m)\cap Y)\ge\dim\pi(Z_m)\ge d-m(m+1)/2\). This proves Part 1.

## Prime-to-\(p\) torsion density and cohomology defect bound

Assume now that \(k=\overline{\mathbf F}_p\) and \(d_{\max}(X)\ge2\), and take \(1\le m\le m(X)\) with \(e_j=j\) (\(1\le j\le m\)), so \(q=p^m\) and \(d_{\max}(X)-m(m+1)/2\ge1\). Let \(A\subseteq J=\operatorname{Pic}^0(X^{(q)})\) be any simple abelian subvariety of dimension \(d_{\max}(X)\). By Part 1, \(Z(1,\dots,m)\cap A\) has an irreducible component \(W\) of dimension at least \(d_{\max}(X)-m(m+1)/2\ge1\). Because \(A\) is simple and \(\dim W\ge1\), the abelian subvariety of \(A\) generated by differences of points of \(W\) is all of \(A\). Applying [prescribing primary components](../../Theorems/sections/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md) to \(W\subset A\) with \(S=\{p\}\) and \(t=0\) shows that \(W\cap A[p']\) is Zariski dense in \(W\) (and in particular infinite).

Choose any nontrivial \(L\in W\cap A[p']\), write \(L=(L')^{(q)}\) for a unique nontrivial \(L'\in J(X)[p']\), and let \(\chi:\pi_1(X)\to k^\times\) be the corresponding prime-to-\(p\) character of order \(r\) (\(p\nmid r\)), so \(E_\chi\cong L'\) and \(E_{\chi^q}\cong L'^{\otimes q}\cong F_m^*L\) are both nontrivial. From \(0\to L\to F_{m*}(F_m^*L)\to\mathcal B^{(m)}\otimes L\to0\) and \(H^0(X^{(q)},L)=H^0(X,F_m^*L)=0\), we have
\[
  \dim_k\ker\bigl(F_m^*:H^1(X^{(q)},L)\to H^1(X,F_m^*L)\bigr) = h^0(X^{(q)},\mathcal B^{(m)}\otimes L) \ge m.
\]
On the cyclic Galois cover \(Y_r\to X\) of degree \(r\) trivializing \(\chi\), the \(m\)-th iterate \((F_{\mathrm{abs}}^*)^m\) of absolute Frobenius maps \(H^1(X,E_\chi)\) to \(H^1(X,E_{\chi^q})\) with kernel of dimension \(h^0(X^{(q)},\mathcal B^{(m)}\otimes L)\ge m\), while restricting to an injection on the stable summand \(H^1_{\mathrm{cont}}(\pi_1(X),\chi)\subseteq H^1(X,E_\chi)\). Hence
\[
  h^1_{\mathrm{cont}}(\pi_1(X),\chi)\ \le\ (g-1)-m,
  \qquad
  d_{\pi_1(X)}(\chi) = (g-1)-h^1_{\mathrm{cont}}(\pi_1(X),\chi)\ \ge\ m.
\]
Combining this with the lower bound \(B_X\ge\max(1,g-\gamma_X)\) and relator formulas of [relators and the largest cohomology defect](../../Theorems/jacobians/relators_and_the_largest_cohomology_defect_on_the_etale_tower.md) proves Part 2.