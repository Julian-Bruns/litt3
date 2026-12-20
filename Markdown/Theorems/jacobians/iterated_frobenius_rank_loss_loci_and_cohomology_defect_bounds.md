# Iterated Frobenius rank-loss loci and lower bounds on cohomology defects

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field \(k\) of characteristic \(p>0\). Fix any integer \(1\le m\le g\) and any strictly increasing integers \(1\le e_1<e_2<\cdots<e_m\), put \(q=p^{e_m}\), and for each \(1\le j\le m\) let \(F_j:X^{(p^{e_m-e_j})}\to X^{(q)}\) be the \(e_j\)-fold relative Frobenius and \(\mathcal B^{(j)}=F_{j*}\mathcal O_{X^{(p^{e_m-e_j})}}/\mathcal O_{X^{(q)}}\) on \(X^{(q)}\) (so \(\mathcal B^{(m)}=F^{e_m}_*\mathcal O_X/\mathcal O_{X^{(q)}}\cong B_{e_m,X}^\vee\otimes\omega_{X^{(q)}}\)). Write \(J=\operatorname{Pic}^0(X^{(q)})\) with principal polarization class \(\theta\), and define the monotone iterated Frobenius rank-loss locus
\[
  Z(e_1,\dots,e_m)
  = \Bigl\{L\in J : h^0\bigl(X^{(q)},\mathcal B^{(j)}\otimes L\bigr)\ge j\text{ for all }1\le j\le m\Bigr\}
  \ \subseteq\
  \Bigl\{L\in J : h^0\bigl(X^{(q)},\mathcal B^{(m)}\otimes L\bigr)\ge m\Bigr\}.
\]

1. **Exact flag-bundle Chern class and dimension lower bound.** Fix a basepoint \(x_0\in X(k)\) and form the rank-\(g\) vector bundles \(\widetilde{\mathcal E}^{(j)}=R^1p_{2*}(p_1^*\mathcal O(-x_0^{(p^{e_m-e_j})})\otimes(F_j\times\mathrm{id}_J)^*\mathcal P)\) on \(J\) (\(0\le j\le m\), with \(e_0=0,F_0=\mathrm{id}\)). On the partial flag bundle \(\pi:\operatorname{Fl}(1,2,\dots,m;\,\widetilde{\mathcal E}^{(0)})\to J\) with tautological flag \(0=K_0\subset K_1\subset\cdots\subset K_m\subset\pi^*\widetilde{\mathcal E}^{(0)}\) and line quotients \(L_j=K_j/K_{j-1}\), the pushforward of the product of top Chern classes equals
   \[
     \pi_*\!\left(\prod_{j=1}^m c_g\bigl(L_j^\vee\otimes\pi^*\widetilde{\mathcal E}^{(j)}\bigr)\right)
     = C_{e_1,\dots,e_m}(p)\cdot\theta^{\,m(m+1)/2}
     \qquad\text{in }H^{m(m+1)}(J,\mathbf Q_\ell)\ (\ell\ne p),
   \]
   where
   \[
     C_{e_1,\dots,e_m}(p)
     = \frac{\displaystyle\prod_{j=1}^m\bigl(p^{e_j}-1\bigr)\;\prod_{1\le i<j\le m}\bigl(p^{e_j}-p^{e_i}\bigr)}{\displaystyle\prod_{j=1}^m j!}
     \ >\ 0.
   \]
   Consequently, for **every** irreducible closed subvariety \(Y\subseteq J\) of dimension \(d\ge m(m+1)/2\), the intersection \(Z(e_1,\dots,e_m)\cap Y\) is **nonempty** of dimension
   \[
     \dim\bigl(Z(e_1,\dots,e_m)\cap Y\bigr)\ \ge\ d-\frac{m(m+1)}{2}.
   \]
   In particular, taking \(e_j=j\) (\(1\le j\le m\)) gives nonemptiness of \(\{L\in J(X^{(p^2)}):h^0(\mathcal B_{2,X}\otimes L)\ge2\}\) on every curve of genus \(g\ge3\) (with \(C_{1,2}(p)=\frac12p(p-1)^3(p+1)\)), even though the single-step rank-two locus \(\{h^0(B_{1,X}\otimes L)\ge2\}\) has expected codimension \(4>3\).
2. **Prime-to-\(p\) torsion density on simple isogeny factors and lower bound on \(B_X\).** Assume now that \(k=\overline{\mathbf F}_p\), and let \(d_{\max}(X)\in\{1,\dots,g\}\) be the largest dimension of a simple abelian subvariety of \(J(X)\) (equivalently, of a simple isogeny factor of \(J(X)\)). Put \(m(X)=0\) if \(d_{\max}(X)=1\), and for \(d_{\max}(X)\ge2\) put
   \[
     m(X) = \left\lfloor\frac{\sqrt{8\,d_{\max}(X)-7}-1}{2}\right\rfloor
          = \max\Bigl\{m\ge1 : \frac{m(m+1)}{2}\le d_{\max}(X)-1\Bigr\}.
   \]
   Then for every simple abelian subvariety \(A\subseteq J(X^{(p^m)})\) of dimension \(d_{\max}(X)\) and every \(1\le m\le m(X)\), the intersection \(Z(1,2,\dots,m)\cap A\) has an irreducible component \(W\) of dimension at least \(d_{\max}(X)-m(m+1)/2\ge1\), and \(W\cap A[p']\) is **Zariski dense** in \(W\). Every nontrivial \(L\in W\cap A[p']\) yields a nontrivial prime-to-\(p\) character \(\chi:\pi_1(X)\to k^\times\) with cohomology defect \(d_{\pi_1(X)}(\chi)\ge m\). Hence the [cohomology defect supremum and relator count](relators_and_the_largest_cohomology_defect_on_the_etale_tower.md) satisfy
   \[
     B_X\ \ge\ \max\bigl(1,\ g-\gamma_X,\ m(X)\bigr),
     \qquad
     r_X\ \ge\ g+\max\bigl(1,\ g-\gamma_X,\ m(X)\bigr),
   \]
   with profinite deficiency at most \(\min\bigl(g-1,\ \gamma_X,\ g-m(X)\bigr)\). In particular, every curve \(X/\overline{\mathbf F}_p\) with simple Jacobian of genus \(g\ge4\) satisfies \(B_X\ge2\) (and \(B_X\ge\lfloor(\sqrt{8g-7}-1)/2\rfloor\)), giving \(r_X\ge g+2\) and deficiency at most \(g-2\).

[Proof](../../Proofs/jacobians/iterated_frobenius_rank_loss_loci_and_cohomology_defect_bounds.md).