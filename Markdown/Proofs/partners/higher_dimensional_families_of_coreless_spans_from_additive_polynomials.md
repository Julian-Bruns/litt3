# Proof of higher-dimensional coreless families from additive polynomials

[Statement](../../Theorems/partners/higher_dimensional_families_of_coreless_spans_from_additive_polynomials.md).

## Constants and algebraic identities

For \(p\ge5\), \(p-2\ge3\) is odd and therefore admits an odd prime divisor \(\ell\ge3\) with \(c=1\). For \(p=3\), \(3^3-2=25\) gives \(c=3\), \(\ell=5\) (or \(3^2-2=7\) gives \(c=2\), \(\ell=7\)). In every case \(\ell\nmid p\), and since \(p^c\equiv2\not\equiv1\pmod\ell\), we have \(p\not\equiv1\pmod\ell\) and \(b=\operatorname{ord}_\ell(p)\) satisfies \(b\ge2\) and \(b\nmid c\). Moreover \(p^c\ge5\), because for \(p=3\) no odd prime divides \(3^1-2=1\) so \(c\ge2\) and \(3^c\ge9\).

Pick \(r\in\mathbf F_{p^b}^\times\) of exact order \(\ell\). Because \(\ell\) is odd, \(r\ne\pm1\) and \(r^4\ne1\), so \(r+1\ne0\) and \(r^2+1\ne0\). Hence \(\lambda=(r-1)/(r+1)\in\mathbf F_{p^b}\) satisfies \(\lambda\ne0,\pm1\),
\[
  1+\lambda^2=\frac{2(r^2+1)}{(r+1)^2}\ne0,\qquad
  \frac{2\lambda}{1+\lambda^2}=\frac{r^2-1}{r^2+1}.
\]
Since \(a=c+db\) and \(r^{p^b}=r\), we have \(r^q=r^{p^c}=r^2\) (as \(\ell\mid(p^c-2)\)). Therefore
\[
  \lambda^{p^{jb}}=\lambda\quad(1\le j\le d),\qquad
  \lambda^q=\frac{r^q-1}{r^q+1}=\frac{r^2-1}{r^2+1}=\frac{2\lambda}{1+\lambda^2}.
\]
With \(c_0^{q-1}=1+\lambda^2\) and \(c^2=c_0\), it follows that
\[
  (c_0\lambda)^q = c_0(1+\lambda^2)\cdot\frac{2\lambda}{1+\lambda^2}=2c_0\lambda.
\]

## Smoothness, étaleness, and connectedness on every fibre

Fix any algebraically closed field \(K\supseteq k\) and any \(\alpha=(\alpha_1,\dots,\alpha_d)\in K^d\) (covering both every closed point \(\alpha\in\mathbf A^d(k)\) and the geometric generic point over \(K_0=\overline{k(\alpha_1,\dots,\alpha_d)}\)).

Because \(L_{1,\alpha}'(x)=-1\) and \(L_{2,\alpha}'(X)=-1\), both additive polynomials are separable of odd degree \(q\), so \(X_{1,\alpha}\) and \(X_{2,\alpha}\) are smooth projective connected hyperelliptic curves of genus \(g=(q-1)/2\). The map \(y:X_{1,\alpha}\to\mathbf P^1_y\) is Galois with elementary abelian \(p\)-group \(\ker(L_{1,\alpha})\) and is ramified only at \(\infty_1\) (totally ramified), so the Deuring–Shafarevich formula gives \(p\)-rank \(0\) for \(X_{1,\alpha}\) and \(X_{2,\alpha}\).

On \(X_{1,\alpha}\), \(L_{1,\alpha}(0)=0\) and \(\infty_1\) is a Weierstrass point, so \(\operatorname{div}(x)=2(0,0)-2\infty_1\) is even. Hence \(z^2=x\) defines a connected finite étale double cover \(T_\alpha\to X_{1,\alpha}\) with smooth affine model \(w^2=z^{2q-2}+\sum_{j=1}^d\alpha_j z^{2p^{jb}-2}-1\) (\(w=y/z\)) and two points \(\infty_+,\infty_-\) above \(\infty_1\), where \(u=1/z\) is a local uniformizer and \(y/z^q\to\pm1\).

Because \(M_\alpha'(V)=-1\ne0\), the cover \(Z_\alpha\to T_\alpha\) defined by \(M_\alpha(V)=2z^q y\) is finite étale of degree \(q\) away from \(\{\infty_+,\infty_-\}\). At \(\infty_\pm\), put
\[
  \epsilon=\sum_{j=1}^d\alpha_j z^{2p^{jb}-2q}-z^{2-2q}.
\]
The largest intermediate exponent is \(p^{db}=q/p^c\), so \(\operatorname{ord}_u(\epsilon)\ge2q(1-p^{-c})\), whence
\[
  \operatorname{ord}_u\bigl(z^{2q}\epsilon^2\bigr)
  \ge -2q+4q(1-p^{-c}) = (2-4p^{-c})q > 0,
\]
since \(p^c\ge5\). Expanding \(y=\pm z^q(1+\epsilon)^{1/2}=\pm z^q(1+\frac{1}{2}\epsilon)+O(u^{(1-4p^{-c})q})\) gives
\[
  2z^q y = \pm\left(2z^{2q}+\sum_{j=1}^d\alpha_j z^{2p^{jb}}-z^2\right)+O\bigl(u^{(2-4p^{-c})q}\bigr)
         = M_\alpha(\pm z^2)+O\bigl(u^{(2-4p^{-c})q}\bigr).
\]
Setting \(V=\pm z^2+\widetilde V\) and using additivity of \(M_\alpha\) yields \(M_\alpha(\widetilde V)=O(u^{(2-4p^{-c})q})\). Since \(M_\alpha'(0)=-1\ne0\), the cover \(Z_\alpha\to T_\alpha\) is completely split and étale at both \(\infty_+\) and \(\infty_-\). Thus \(f_\alpha:Z_\alpha\to X_{1,\alpha}\) is finite étale of degree \(2q\).

To see that \(Z_\alpha\) is connected, let \(W=\ker(M_\alpha)\cong\mathbf F_p^a\) be the additive group of roots of \(M_\alpha\) in \(K\). If \(Z_\alpha\to T_\alpha\) were disconnected, its Galois group would lie in a proper \(\mathbf F_p\)-hyperplane \(H\subset W\), so the additive polynomial \(A_H(V)=\prod_{\omega\in H}(V-\omega)\) would satisfy \(M_\alpha(V)=\psi(A_H(V))\) for a separable degree-\(p\) additive polynomial \(\psi(u)=\gamma u^p+\delta u\) (\(\gamma,\delta\in K^\times\)), and \(\psi(u)=2z^q y\) would split over \(K(T_\alpha)\). Scaling \(u\) reduces this to \(u^p-u=2\mu z^q y=2\mu z^{q+1}w\) for some \(\mu\in K^\times\) and \(u\in K(T_\alpha)\). Let \(\tau:(z,w)\mapsto(z,-w)\) be the hyperelliptic involution of \(T_\alpha\); taking the \(\tau\)-anti-invariant part \(u_-=\frac{1}{2}(u-\tau^*u)\) yields \(u_-^p-u_-=2\mu z^{q+1}w\). Since \(2\mu z^{q+1}w\) is regular away from \(\infty_\pm\) and has pole order \(2q\) at \(\infty_\pm\), the function \(u_-\) is regular away from \(\infty_\pm\) with pole order at most \(2q/p\) at \(\infty_\pm\). On the other hand, \(\tau\)-anti-invariance on the smooth affine curve \(T_\alpha\setminus\{\infty_+,\infty_-\}\) forces \(u_-=g(z)w\) for a nonzero polynomial \(g(z)\in K[z]\), whose pole order at \(\infty_\pm\) is \(\deg(g)+q-1\ge q-1\). Since \(p\ge3\) and \(q=p^{c+db}\ge p^3\ge27\), we have \(q-1>2q/p\), a contradiction. Hence \(Z_\alpha\) is connected and \(Z_\alpha\to T_\alpha\) is Galois with group \(W\).

Now verify the second projection \(h_\alpha=(X,Y):Z_\alpha\to X_{2,\alpha}\). Using additivity of \(L_{2,\alpha}\), \(c_0^{q-1}=1+\lambda^2\), \((c_0\lambda)^q=2c_0\lambda\), and \(\lambda^{p^{jb}}=\lambda\),
\[
  L_{2,\alpha}(c_0 z^2)
  = c_0(1+\lambda^2)z^{2q}+\sum_{j=1}^d c_0\alpha_j z^{2p^{jb}}-c_0 z^2
  = c_0\bigl(L_{1,\alpha}(z^2)+\lambda^2 z^{2q}\bigr),
\]
\[
  L_{2,\alpha}(c_0\lambda V)
  = c_0\lambda\left(2V^q+\sum_{j=1}^d\alpha_j V^{p^{jb}}-V\right)
  = c_0\lambda M_\alpha(V) = 2c_0\lambda z^q y.
\]
Summing gives \(L_{2,\alpha}(X)=c_0(y^2+2\lambda z^q y+\lambda^2 z^{2q})=c^2(y+\lambda z^q)^2=Y^2\). Because \(\lambda\ne\pm1\), at both \(\infty_+\) and \(\infty_-\) the function \(Y=c(y+\lambda z^q)=c(\pm1+\lambda)z^q+O(z^{q/p^c})\) has a pole of exact order \(q\) and no other poles on \(T_\alpha\). Pulling back along the unramified degree-\(q\) cover \(Z_\alpha\to T_\alpha\) shows that \(Y\) has poles of order \(q\) at all \(2q\) points of \(f_\alpha^{-1}(\infty_1)\) and nowhere else, so \(\deg(Y)=2q^2\) and \(\deg(h_\alpha)=2q^2/q=2q\), with \(h_\alpha^{-1}(\infty_2)=f_\alpha^{-1}(\infty_1)\). Furthermore \(dY=c\,d(y+\lambda z^q)=c\,dy\). On \(X_{1,\alpha}\), \(dy=-dx/(2y)\) has divisor \((q-3)\infty_1\), and identically on \(X_{2,\alpha}\), \(dY_{X_2}=-dX/(2Y)\) has divisor \((q-3)\infty_2\). Thus \(h_\alpha^*(\operatorname{div}dY_{X_2})=(q-3)h_\alpha^*(\infty_2)=(q-3)f_\alpha^*(\infty_1)=\operatorname{div}(dy)=\operatorname{div}(dY)\), showing that \(h_\alpha\) is separable and unramified everywhere, hence finite étale of degree \(2q\).

## Corelessness and unique single-point clump

Every \(\omega\in W=\operatorname{Gal}(Z_\alpha/T_\alpha)\) sends \(V\mapsto V+\omega\) while fixing \(x,y,z,Y\), and shifts \(X\mapsto X+c_0\lambda\omega\). Since \(|W|=q=[K(X_{2,\alpha}):K(Y)]\) and \(c_0\lambda\ne0\), the \(W\)-invariants in \(K(X_{2,\alpha})\) are precisely \(K(Y)\). Hence \(L:=K(X_{1,\alpha})\cap K(X_{2,\alpha})\) is contained in \(K(Y)\cap K(X_{1,\alpha})=K(U)\cap K(T_\alpha)^\iota\), where \(U=y+\lambda z^q\) and \(\iota:(z,y)\mapsto(-z,y)\) is the deck involution of \(T_\alpha/X_{1,\alpha}\), sending \(U\) to \(U'=y-\lambda z^q\).

Suppose \(L\ne K\). If \(f\in K(U)\) satisfies \(f^p\in L\), then \(f^p=(\iota f)^p\) in \(K(T_\alpha)\), so \(f=\iota f\in L\) by uniqueness of \(p\)-th roots; hence \(K(U)/L\) is separable, and \(L\) is rational by Lüroth's theorem. In a finite Galois closure \(N\) of \(K(T_\alpha)/L\), the group \(\operatorname{Gal}(N/L)\) is generated by \(\operatorname{Gal}(N/K(U))\) and a lift of \(\iota\), both of which preserve the set of places above \(\{\infty_+,\infty_-\}\) (the unique poles of \(U\) on \(T_\alpha\)). Consequently the place of \(L\) below \(U=\infty\) has only \(U=\infty\) above it in \(\mathbf P^1_U\to\mathbf P^1_L\), so choosing a coordinate \(F\in L\) whose only pole is at that place gives a nonconstant polynomial \(F\in K[U]\) with \(F(U)=F(U')\). Take such a nonconstant polynomial \(F\) of minimal degree. Differentiating using \(dU=dy=dU'\ne0\) gives \(F'(U)=F'(U')\), so by minimality \(F'\) is a constant \(a_0\in K\). If \(a_0=0\), then \(F(U)=G(U)^p\) with \(G\in K[U]\) of smaller positive degree satisfying \(G(U)=G(U')\), contradicting minimality. Hence \(a_0\ne0\) and \(F(u)=a_0u+G(u)^p\) for some \(G\in K[u]\). At either point of \(T_\alpha\) with \(z=0\), \(z\) is a local uniformizer (as \(w^2=-1\ne0\) there), \(U\) and \(U'\) are regular, \(U-U'=2\lambda z^q\) has exact order \(q\), and \(G(U)^p-G(U')^p=(G(U)-G(U'))^p\) has order at least \(pq>q\). Thus \(F(U)-F(U')=a_0(U-U')+(G(U)-G(U'))^p\) has order \(q\) and cannot vanish, a contradiction. Therefore \(K(X_{1,\alpha})\cap K(X_{2,\alpha})=K\), proving corelessness for every \(\alpha\in K^d\).

At any closed point \(\alpha\in\mathbf A^d(k)\), a coreless span over \(k=\overline{\mathbf F}_p\) has at most one nonempty finite matched clump (two distinct clumps would yield disjoint nonempty matched sets after Boolean operations, whose degree-zero torsion difference in the Jacobians over \(\overline{\mathbf F}_p\) produces a nonconstant common function on the two endpoints). Hence \(\{\infty_1\}\) is the unique clump at every closed point.

## Moduli dimension and noncompactness

To bound the fibres of \(\mu:\mathbf A^d_k\to\mathcal M_g\), fix \(\alpha\in\mathbf A^d(k)\) and suppose \(X_{1,\alpha}\cong X_{1,\alpha'}\) over \(k\). Since \(g\ge2\), the hyperelliptic projection is canonical, so any isomorphism descends to \(\gamma\in\operatorname{PGL}_2(k)\) mapping the branch set \(W_\alpha=\ker(L_{1,\alpha})\cup\{\infty\}\) bijectively onto \(W_{\alpha'}\). There are \(q+1\) choices for \(P_0=\gamma^{-1}(\infty)\in W_\alpha\). Fixing \(P_0\) and one reference Möbius map \(\gamma_0\) sending \(P_0\mapsto\infty\) gives a fixed \(q\)-element set \(E=\gamma_0(W_\alpha\setminus\{P_0\})\subset k\) and writes \(\gamma=\tau\circ\gamma_0\) for an affine map \(\tau(u)=Au+B\) (\(A\in k^\times,B\in k\)) carrying \(E\) onto \(\ker(L_{1,\alpha'})\). Since \(0\in\ker(L_{1,\alpha'})\) there are at most \(q\) choices for \(B\in -A\cdot E\), and comparing the linear coefficients in the monic identity \(L_{1,\alpha'}(Au+B)=A^q\prod_{e\in E}(u-e)\) fixes \(A^{q-1}\) (hence at most \(q-1\) choices for \(A\)). Each choice of \(\tau\) determines \(\ker(L_{1,\alpha'})=\tau(E)\) and hence the monic polynomial \(L_{1,\alpha'}\) and \(\alpha'\) uniquely. Thus every fibre of \(\mu\) has size at most \((q+1)q(q-1)\).

At every point \(\alpha\in\mathbf A^d_k\), since \(L_{1,\alpha}'(x)=-1\), the derivations \(V_j=\partial_{\alpha_j}+x^{p^{jb}}\partial_x\) (\(1\le j\le d\)) satisfy \(V_j(y^2-L_{1,\alpha}(x))=0\), commute pairwise, and are regular on \(\mathcal X_1\setminus\infty_1\). In the local coordinate \(t=x^{-1/2}\) at \(\infty_1\) (\(\partial_x=-\frac{1}{2}t^3\partial_t\)), the principal part of \(V_j\) is \(-\frac{1}{2}t^{-(2p^{jb}-3)}\partial_t\), with strictly increasing pole orders \(r_j=2p^{jb}-3\). Because \(p^c\ge5\) and \(q\ge27\), the largest pole order satisfies
\[
  r_d = 2\frac{q}{p^c}-3 \le \frac{2}{5}q-3 < \frac{q-1}{2}-2 = g-2 < 2g-2,
\]
so \(H^0(X_{1,\alpha},T_{X_{1,\alpha}}(r_d\infty_1))=0\). Thus the coboundary map \(H^0(T_{X_{1,\alpha}}(r_d\infty_1)/T_{X_{1,\alpha}})\to H^1(X_{1,\alpha},T_{X_{1,\alpha}})\) is injective, making \(d\mu_\alpha:T_\alpha\mathbf A^d_k\to H^1(X_{1,\alpha},T_{X_{1,\alpha}})\) injective at every \(\alpha\in\mathbf A^d_k\). Hence \(\mu\) is everywhere unramified and \(\dim\mu(\mathbf A^d_k)=d\). The same holds for \(\mathcal X_2\) since \(\alpha_j\mapsto c_0^{1-p^{jb}}\alpha_j\) is a linear automorphism of \(\mathbf A^d_k\).

Finally, for every \(\alpha\in K^d\) (both over \(K_0\) and at every closed point \(\alpha\in\mathbf A^d(k)\)), corelessness of the bi-étale span \(X_{1,\alpha}\leftarrow Z_\alpha\to X_{2,\alpha}\) implies noncompactness of \(\operatorname{Aut}(M)\) for \(X_{1,\alpha}\) and \(X_{2,\alpha}\) by the [coreless dichotomy](../towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md). Since \(\{\infty_1\},\{\infty_2\}\) form a matched clump of \(Z_\alpha\), [tame clump branching](../towers/tame_branching_along_a_clump_preserves_noncompactness.md) yields \((X_{1,\alpha},m[\infty_1])\sim(X_{2,\alpha},m[\infty_2])\) with noncompact \(\operatorname{Aut}(M)\) for every integer \(m\ge1\) not divisible by \(p\).
