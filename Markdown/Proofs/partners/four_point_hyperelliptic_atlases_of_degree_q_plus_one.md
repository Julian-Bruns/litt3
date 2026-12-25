# Proof of the degree-\((q+1)\) four-point atlas classification

[Statement](../../Theorems/partners/four_point_hyperelliptic_atlases_of_degree_q_plus_one.md).

## Exhausting the hyperelliptic atlases

Let \(b:C\to\mathbf P^1_u\) be the hyperelliptic double, with involution \(\sigma\), and \(f:C\to\mathbf P^1_z\) a separating degree-\((q+1)\) map with totally ramified fibres \((q+1)P_z\) over \(z\in\{0,1,\lambda,\infty\}\). As in the [norm proof for larger digit sum](ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md) (noting that the norm \(\operatorname{Nm}_b(\alpha s_0+\beta s_1)\) of a linear pencil is quadratic in \((\alpha,\beta)\) in every characteristic, including \(p=2\)), taking norms through \(b\) of the four pencil sections yields four nonzero scalar multiples of \((q+1)\)-st powers \(\ell_z^{q+1}\in H^0(\mathbf P^1_u,\mathcal O(q+1))\) satisfying a full-support linear relation, where each linear binary form \(\ell_z\) vanishes at \(b(P_z)\).

Every pure \((q+1)\)-st power \((aX+bY)^{q+1}=a^{q+1}X^{q+1}+a^qbX^qY+ab^qXY^q+b^{q+1}Y^{q+1}\) lies in the four-dimensional span of \(X^{q+1},X^qY,XY^q,Y^{q+1}\). At most two fibres of \(f\) can share an image on \(\mathbf P^1_u\), because \(b\) has degree two.

* If only two distinct points of \(\mathbf P^1_u\) occur, each occurs twice; the three quadratic norm coefficients span a two-dimensional space, giving a nondegenerate symmetric bilinear relation \(c_2z_1z_2+c_1(z_1+z_2)+c_0=0\) and hence \(f\circ\sigma=\alpha\circ f\) for a Möbius involution \(\alpha\) swapping the two pairs. Quotienting \(\mathbf P^1_z\) by \(\alpha\) produces precisely the three cyclic Kummer curves (including in characteristic two, where \(\alpha(z)=\lambda/z\) has quotient function \((z+1)(z+\lambda)/z=z+\lambda/z+1+\lambda\) with simple zeros at \(1,\lambda\) and simple poles at \(0,\infty\)).
* Three distinct points \(b(P_z)\) are impossible: moving them to \(\infty,0,1\) gives coordinate vectors \((0,0,0,1)\), \((1,0,0,0)\), and \((1,-1,-1,1)\) in the basis \((X^{q+1},X^qY,XY^q,Y^{q+1})\), which are linearly independent in every characteristic, contradicting a full-support relation in which the two singleton terms have nonzero coefficients.
* Suppose all four points \(b(P_\infty),b(P_0),b(P_1),b(P_\lambda)\) are distinct. Choose the unique coordinate \(u\) on \(\mathbf P^1_u\) sending them to \(\infty,0,1,r\) with \(r\in k\setminus\{0,1\}\). In the basis above, the four forms \(Y^{q+1},X^{q+1},(X-Y)^{q+1},(X-rY)^{q+1}\) have matrix
\[
  \begin{pmatrix}
    0 & 0 & 0 & 1\\
    1 & 0 & 0 & 0\\
    1 & -1 & -1 & 1\\
    1 & -r & -r^q & r^{q+1}
  \end{pmatrix},
\]
whose determinant is \(r^q-r\). Hence a linear relation exists if and only if \(r\in\mathbf F_q\setminus\{0,1\}\) (which is empty for \(q=2\)), and then it is unique up to scaling:
\[
  (u-r)^{q+1} - r(u-1)^{q+1} + (r-1)u^{q+1} - r(r-1) = 0.
\]

Write the minimal polynomial of \(z=f\) over \(k(u)\) as \(A(u)z^2+B(u)z+C(u)=0\) with \(A,B,C\in k[u]\) of degree at most \(q+1\) and no common factor. Evaluating at \(z=\infty,0,1,\lambda\) gives \(A=r(1-r)\) (after scaling), \(C=c_0u^{q+1}\), \(A+B+C=c_1(u-1)^{q+1}\), and \(\lambda^2A+\lambda B+C=c_\lambda(u-r)^{q+1}\) for nonzero constants \(c_0,c_1,c_\lambda\). Eliminating \(B\) between the last two identities yields
\[
  c_\lambda(u-r)^{q+1} - \lambda c_1(u-1)^{q+1} - (1-\lambda)c_0 u^{q+1} - \lambda(1-\lambda)r(r-1) = 0.
\]
Comparing with the unique relation above forces \(c_\lambda=\lambda(1-\lambda)\), \(c_1=r(1-\lambda)\), \(c_0=\lambda(1-r)\), and hence
\[
  B(u) = c_1(u-1)^{q+1}-A-C = (r-\lambda)(u^{q+1}+r) - r(1-\lambda)(u^q+u).
\]
This produces the stated equation \(F(z,u)=0\). At \(\lambda=r\) it factors as \(r(1-r)(z-u)(z-u^q)\), so \(\lambda\ne r\). Because the hyperelliptic involution of a curve of genus \(q\ge3\) is unique, any isomorphism \(C_{q,r,\lambda}\xrightarrow{\sim}C_{q,r',\lambda}\) over \((\mathbf P^1_z;0,1,\lambda,\infty)\) descends to a Möbius map on \(\mathbf P^1_u\) taking \((\infty,0,1,r)\) to \((\infty,0,1,r')\), forcing \(r=r'\).

## Smoothness, ramification, and \(\mathrm{PGL}_2(\mathbf F_q)\) monodromy

Fix \(q=p^a\ge3\) and \(r\in\mathbf F_q\setminus\{0,1,\lambda\}\). Put \(A=r(1-r)\) and \(C(u)=\lambda(1-r)u^{q+1}\). Consider the curve \(C_{q,r,\lambda}\subset\mathbf P^1_z\times\mathbf P^1_u\) of bidegree \((2,q+1)\) defined in affine coordinates by \(F(z,u)=Az^2+B(u)z+C(u)=0\). Using \(r^q=r\), direct substitution gives
\[
  \frac{z^2u^{q+1}}{r\lambda}F\Bigl(\frac{\lambda}{z},\frac{r}{u}\Bigr)=F(z,u),
\]
so the automorphism \(\iota_1(u,z)=(r/u,\lambda/z)\) of \(\mathbf P^1_u\times\mathbf P^1_z\) preserves \(C_{q,r,\lambda}\). Rewrite \(F(z,u)=0\) as
\[
  c(z)u^{q+1} + d(z)u^q - a(z)u - b(z) = 0,
\]
where the matrix
\[
  M_{r,\lambda}(z) = \begin{pmatrix} a(z) & b(z)\\ c(z) & d(z)\end{pmatrix}
  = \begin{pmatrix} r(1-\lambda)z & -rz\bigl((1-r)z+(r-\lambda)\bigr)\\ (r-\lambda)z+\lambda(1-r) & -r(1-\lambda)z\end{pmatrix}
\]
has \(\operatorname{tr} M_{r,\lambda}(z)=0\) and \(\det M_{r,\lambda}(z)=r(1-r)(r-\lambda)z(z-1)(z-\lambda)\) in every characteristic.

Suppose \((z_0,u_0)\in\mathbf A^1_z\times\mathbf A^1_u\) is a singular point of \(C_{q,r,\lambda}\), so \(F=\partial_zF=\partial_uF=0\) there. In characteristic \(p\), \(\partial_uF(z,u)=c(z)u^q-a(z)\), so \(c(z_0)u_0^q=a(z_0)\), and substituting into \(F(z_0,u_0)=u_0\partial_uF(z_0,u_0)+d(z_0)u_0^q-b(z_0)=0\) gives \(d(z_0)u_0^q=b(z_0)\). Eliminating \(u_0^q\) yields \(\det M_{r,\lambda}(z_0)=0\), hence \(z_0\in\{0,1,\lambda\}\). The relation \(c(z_0)u_0^q=a(z_0)\) then forces \(u_0=0,1,r\) respectively (using \(r^q=r\)). Using \(B(1)=-A-C(1)\) and \(\lambda B(r)=-\lambda^2A-C(r)\), direct evaluation of \(\partial_zF(z,u)=2Az+B(u)\) gives
\[
  \partial_zF(0,0)=r(r-\lambda),\qquad
  \partial_zF(1,1)=A-C(1)=(1-r)(r-\lambda),\qquad
  \lambda\partial_zF(\lambda,r)=\lambda^2A-C(r)=\lambda r(1-r)(\lambda-r),
\]
all nonzero in every characteristic \(p\ge2\). For points with \(z_0=\infty\) or \(u_0=\infty\), neither \((\infty,0)\) nor \((0,\infty)\) lies on \(C_{q,r,\lambda}\) (at \(z=\infty\) the leading coefficient \(A\) is constant, and at \(u=\infty\) we get \((r-\lambda)z+\lambda(1-r)=0\), whence \(z\ne0\)); every other point at infinity maps under \(\iota_1\) to a finite point of \(\mathbf A^1_z\times\mathbf A^1_u\), hence is also smooth. Thus \(C_{q,r,\lambda}\) is smooth on \(\mathbf P^1_z\times\mathbf P^1_u\). Any reducible divisor of bidegree \((2,q+1)\) has two components meeting positively (as \(C_{q,r,\lambda}\) contains no fibre of either projection, and \((1,a)\cdot(1,q+1-a)=q+1>0\)), producing a singular point; hence \(C_{q,r,\lambda}\) is irreducible, and adjunction gives genus \((2-1)(q+1-1)=q\).

From the evaluations of \(F(z,u)\) at \(z=0,1,\lambda,\infty\), the projection \(z_1:C_{q,r,\lambda}\to\mathbf P^1_z\) has degree \(q+1\) and is totally ramified of tame index \(q+1\) at \(P_0=(0,0)\), \(P_1=(1,1)\), \(P_\lambda=(\lambda,r)\), and \(P_\infty=(\infty,\infty)\). By Riemann–Hurwitz, \(2q-2=-2(q+1)+4q\), so \(z_1\) is unramified elsewhere and is a finite étale curve atlas of \(\mathcal O_{q+1}(\lambda)\). Vieta's formulas for \(F(z,u)=0\) give the exact norm identities
\[
  z_1z_2=\frac{\lambda}{r}u^{q+1},\qquad
  (z_1-1)(z_2-1)=\frac{1-\lambda}{1-r}(u-1)^{q+1},\qquad
  (z_1-\lambda)(z_2-\lambda)=\frac{\lambda(1-\lambda)}{r(1-r)}(u-r)^{q+1}.
\]

Let \(L/k(z_1)\) be the splitting field of \(F(z_1,u)=0\) and \(G=\operatorname{Gal}(L/k(z_1))\). Since \(u\) satisfies \(u^q=M_{r,\lambda}(z_1)\cdot u\) in fractional linear notation and \(F(z_1,u)\) has \(q+1\ge4\) distinct roots in \(L\), pick three distinct roots \(u_1,u_2,u_3\in L\) and let \(T\in\mathrm{PGL}_2(L)\) send \((0,1,\infty)\mapsto(u_1,u_2,u_3)\). Raising the entries of \(T\) to the \(q\)-th power gives \(T^{(q)}\in\mathrm{PGL}_2(L)\), and for \(w\in\{0,1,\infty\}\) we have \(T^{(q)}(w)=T(w)^q=M_{r,\lambda}(z_1)(T(w))\), whence \(T^{(q)}=M_{r,\lambda}(z_1)T\). For every root \(u\) of \(F(z_1,u)=0\), \(w=T^{-1}(u)\) satisfies \(T^{(q)}(w^q)=u^q=M_{r,\lambda}(z_1)T(w)=T^{(q)}(w)\), so \(w\in\mathbf P^1(\mathbf F_q)\). For every \(\gamma\in G\), the element \(\rho(\gamma)=T^{-1}\gamma(T)\in\mathrm{PGL}_2(L)\) satisfies \(\rho(\gamma)^{(q)}=\rho(\gamma)\), hence lies in \(\mathrm{PGL}_2(\mathbf F_q)\). This yields an injective homomorphism \(\rho:G\hookrightarrow\mathrm{PGL}_2(\mathbf F_q)\) identifying the root set with \(\mathbf P^1(\mathbf F_q)\) and the stabilizer of \(u\) with \(G\cap B(\mathbf F_q)\).

Because \(z_1\) is totally ramified of tame index \(q+1\) at the four marks and \(\mathbf P^1_z\) is simply connected, \(G\) is generated by inertia subgroups, each cyclic of order \(q+1\). Every cyclic subgroup \(C\) of order \(q+1\) in \(\mathrm{PGL}_2(\mathbf F_q)\) is disjoint from every Borel subgroup (since \(\gcd(q(q-1),q+1)=\gcd(2,q+1)<q+1\)). By Dickson's classification of subgroups of \(\mathrm{PSL}_2(\mathbf F_q)\):

* **Even \(q=2^a\ge4\).** Here \(\mathrm{PGL}_2(\mathbf F_q)=\mathrm{PSL}_2(\mathbf F_q)\) is simple and \(q+1\ge5\) is odd. Every proper subgroup is contained in a Borel subgroup, a dihedral subgroup \(D_{2d}\) (\(d\mid q\pm1\)), or a subfield subgroup \(\mathrm{PSL}_2(\mathbf F_{q_0})\) (\(q=q_0^e\), \(e\ge2\), maximal element order \(q_0+1<q+1\)). Thus \(G\) is either \(\mathrm{PGL}_2(\mathbf F_q)\) or contained in \(D_{2(q+1)}\).
* **Odd \(q=p^a\ge3\).** Here \(C'=C\cap\mathrm{PSL}_2(\mathbf F_q)\) has order \((q+1)/2\), and \(H_0=G\cap\mathrm{PSL}_2(\mathbf F_q)\) must be one of: \(\mathrm{PSL}_2(\mathbf F_q)\) (forcing \(G=\mathrm{PGL}_2(\mathbf F_q)\)); a dihedral subgroup containing \(C'\) (giving \(G\le N_{\mathrm{PGL}_2(\mathbf F_q)}(C')=D_{2(q+1)}\)); a subfield subgroup \(\mathrm{PSL}_2(\mathbf F_{q_0})\) or \(\mathrm{PGL}_2(\mathbf F_{q_0})\) with \(q=q_0^e\), \(e\ge2\) (impossible since its normalizer \(\mathrm{PGL}_2(\mathbf F_{q_0})\) has maximal element order \(q_0+1<q+1\)); or one of \(A_4,S_4,A_5\). Here \(H_0=A_4\) gives \(q+1\le4\), so \(q=3\) and \(G=S_4=\mathrm{PGL}_2(\mathbf F_3)\); \(H_0=S_4\) gives \((q+1)/2\le4\) and \(G\cong S_4\times C_2\) (as \(\operatorname{Aut}(S_4)=S_4\)), which has maximal element order \(4<q+1\) for \(q\ge5\); and \(H_0=A_5\) gives \((q+1)/2\le5\), leaving \(q=5\) (where \(G=\mathrm{PGL}_2(\mathbf F_5)\)) and \(q=9\) (where \(\operatorname{Cent}_{\mathrm{PGL}_2(\mathbf F_9)}(A_5)=1\) forces \(G\cong S_5\), which has no element of order \(10\)).

If \(G\le D_{2(q+1)}\), every element of order \(q+1\ge4\) lies in the unique subgroup \(C_{q+1}\triangleleft D_{2(q+1)}\), so the inertia generators force \(G=C_{q+1}\). Then \(z_1:C_{q,r,\lambda}\to\mathbf P^1_z\) would be Galois. Since \(g(C_{q,r,\lambda})=q\ge3\), the hyperelliptic involution \(\sigma\) is central in \(\operatorname{Aut}(C_{q,r,\lambda})\), hence commutes with \(G\) and descends to a nontrivial involution \(\alpha\in\operatorname{Aut}(\mathbf P^1_z)\) with \(z_1\circ\sigma=\alpha\circ z_1\). Because \(\alpha\) permutes \(\{0,1,\lambda,\infty\}\) and fixes at most two points of \(\mathbf P^1_z\) (at most one in characteristic two), it swaps at least one pair \(z_i\ne z_j\), forcing \(\sigma(P_{z_i})=P_{z_j}\) and thus \(b(P_{z_i})=b(P_{z_j})\), contradicting that \(b(P_0),b(P_1),b(P_\lambda),b(P_\infty)\) are distinct. Therefore \(G=\mathrm{PGL}_2(\mathbf F_q)\).

## Klein four-action and free étale quotients

We already verified that \(\iota_1(u,z)=(r/u,\lambda/z)\) preserves \(C_{q,r,\lambda}\) and commutes with \(\sigma\). By the uniqueness of \(C_{q,r,\lambda}\) from the cross-ratio \(r\), the coordinate change \((u,z)\mapsto(1-u,1-z)\) maps \(C_{q,r,\lambda}\) isomorphically onto \(C_{q,1-r,1-\lambda}\); conjugating \(\iota_1\) for \(C_{q,1-r,1-\lambda}\) by this change gives \(\iota_2(u,z)=((u-r)/(u-1),(z-\lambda)/(z-1))\), and conjugating by \((u,z)\mapsto(u/(u-1),z/(z-1))\) (which changes \(r\) to \(r/(r-1)=-r(1-r)/(1-r)^2\)) gives \(\iota_3=\iota_1\iota_2\). Thus \(V_4=\langle\iota_1,\iota_2\rangle\) acts faithfully on \(C_{q,r,\lambda}\) and commutes with \(\sigma\).

Now assume \(p\ge3\) and put \(\Delta(u)=B(u)^2-4AC(u)\). On \(y=r(1-r)(z_1-z_2)\) (satisfying \(y^2=\Delta(u)\)), the identity \(z_1z_2=(\lambda/r)u^{q+1}\) yields \(\iota_1(z_1)=rz_2/u^{q+1}\) and \((\sigma\iota_1)(z_1)=rz_1/u^{q+1}\), hence
\[
  \iota_1(y)=-\frac{r}{u^{q+1}}y,\qquad (\sigma\iota_1)(y)=+\frac{r}{u^{q+1}}y.
\]
Any fixed point of \(\iota_1\) or \(\sigma\iota_1\) lies over a fixed point \(u=\pm\sqrt{r}\) of \(u\mapsto r/u\), where \(u^q=\chi(r)u\) and \(u^{q+1}=\chi(r)r\), so \(r/u^{q+1}=\chi(r)\). At \(u=\pm\sqrt{r}\), \(\Delta(u)\) never vanishes: if \(\chi(r)=-1\) then \(B(u)=0\) and \(\Delta(u)=4r^2(1-r)^2\lambda\ne0\); if \(\chi(r)=+1\) then \(u\in\mathbf F_q^\times\setminus\{\pm1\}\) and \(B(u)=2r(u-1)(u+\lambda)\), giving \(\Delta(u)=4r^2(u-1)^2(r-\lambda)(1-\lambda)\ne0\). Thus \(y\ne0\) over \(u=\pm\sqrt{r}\), and \(\sigma^{\epsilon_1}\iota_1\) sends \(y\mapsto -(-1)^{\epsilon_1}\chi(r)y\) there. It therefore acts freely if and only if \((-1)^{\epsilon_1}=\chi(r)\).

By the \(S_3\)-conjugations above, \(\sigma^{\epsilon_2}\iota_2\) is free iff \((-1)^{\epsilon_2}=\chi(1-r)\) and \(\sigma^{\epsilon_3}\iota_3\) is free iff \((-1)^{\epsilon_3}=\chi(-r(1-r))\). For every odd \(q\ge3\), \(\sigma^{\epsilon_1}\iota_1\) gives a degree 2 cover quotient of genus \((q+1)/2\) by Riemann–Hurwitz. For \(q\equiv1\pmod4\), \(\chi(-1)=+1\), so \((-1)^{\epsilon_1+\epsilon_2}=\chi(r)\chi(1-r)=\chi(-r(1-r))\); hence \(H=\{1,\sigma^{\epsilon_1}\iota_1,\sigma^{\epsilon_2}\iota_2,\sigma^{\epsilon_1+\epsilon_2}\iota_3\}\cong V_4\) acts freely on \(C_{q,r,\lambda}\), giving a finite étale \(V_4\)-quotient of genus \(1+(q-1)/4=(q+3)/4\).

## Connected common self-cover, clumps, and \(p\)-rank companions

The Borel subgroup \(B(\mathbf F_q)\) surjects onto \(\mathrm{PGL}_2(\mathbf F_q)^{\mathrm{ab}}=\mathrm{PGL}_2(\mathbf F_q)/\mathrm{PSL}_2(\mathbf F_q)\) (trivially for \(p=2\), where \(\mathrm{PGL}_2(\mathbf F_q)=\mathrm{PSL}_2(\mathbf F_q)\) is simple; for odd \(q\ge3\), because \(B(\mathbf F_q)\) contains \(\operatorname{diag}(a,1)\) for all \(a\in\mathbf F_q^\times\), including \(S_3\twoheadrightarrow S_4/A_4\) at \(q=3\)). Thus \(k(C_{q,r,\lambda})=L^{B(\mathbf F_q)}\) meets the maximal abelian subextension \(L^{\mathrm{PSL}_2(\mathbf F_q)}\) of \(L/k(z_1)\) only in \(k(z_1)\), and is therefore linearly disjoint over \(k(z_1)\) from every abelian extension of \(k(z_1)\), in particular from \(k(K_{q+1}(\lambda))\). Hence \(Z_{q,r,\lambda}=\widetilde{C_{q,r,\lambda}\times_{\mathbf P^1_{z_1}}K_{q+1}(\lambda)}\) is smooth and connected. Because both curves are finite étale degree-\((q+1)\) atlases of the tame orbifold \(\mathcal O_{q+1}(\lambda)\), Abhyankar's lemma makes \(f_\lambda:Z_{q,r,\lambda}\to K_{q+1}(\lambda)\) and \(Z_{q,r,\lambda}\to C_{q,r,\lambda}\) finite étale of degree \(q+1\), whence \(g(Z_{q,r,\lambda})=1+(q+1)(q-1)=q^2\).

Combining the three Vieta identities gives
\[
  \frac{(z_1-1)(z_1-\lambda)}{z_1}\cdot\frac{(z_2-1)(z_2-\lambda)}{z_2}
  =\left(\frac{1-\lambda}{1-r}\right)^2\left(\frac{(u-1)(u-r)}{u}\right)^{q+1}.
\]
Setting \(x_2=(\beta/x_1)(u-1)(u-r)/u\) with \(\beta^{q+1}=((1-\lambda)/(1-r))^2\) gives \(x_2^{q+1}=(z_2-1)(z_2-\lambda)/z_2\), defining a second morphism \(g_\lambda:Z_{q,r,\lambda}\to K_{q+1}(\lambda)\). The involution \(\tilde\sigma(u,z_1,x_1)=(u,z_2,x_2)\) on \(Z_{q,r,\lambda}\) satisfies \(g_\lambda=f_\lambda\circ\tilde\sigma\), so \(g_\lambda\) is also finite étale of degree \(q+1\) and the common cover is symmetric. For \(p=2\), \(L\cap k(K_{q+1}(\lambda))=k(z_1)\) since \(\mathrm{PSL}_2(\mathbf F_q)\) is simple. For odd \(p\), every \((q+1)\)-cycle in \(\mathrm{PGL}_2(\mathbf F_q)\) lies outside \(\mathrm{PSL}_2(\mathbf F_q)\), so the quadratic subfield \(L^{\mathrm{PSL}_2(\mathbf F_q)}/k(z_1)\) is ramified at all four marks \(\{0,1,\lambda,\infty\}\) and therefore equals the unique quadratic subextension \(k(E_\lambda)\) of \(k(K_{q+1}(\lambda))/k(z_1)\). In every characteristic \(L\cap k(K_{q+1}(\lambda))=L^{\mathrm{PSL}_2(\mathbf F_q)}\), so the Galois closure \(L\cdot k(K_{q+1}(\lambda))/k(K_{q+1}(\lambda))\) of \(f_\lambda\) (and by \(\tilde\sigma\) also of \(g_\lambda\)) has Galois group \(\mathrm{PSL}_2(\mathbf F_q)\).

Now assume \(\lambda\in\mathbf F_q\setminus\{0,1,r\}\). If \(z_1\in\{0,1,\lambda,\infty\}\), then \(u\in\{0,1,r,\infty\}\subset\mathbf P^1(\mathbf F_q)\) and the quadratic equation \(F(z,u)=0\) has coefficients in \(\mathbf F_q\), so \(z_2\in\mathbf P^1(\mathbf F_q)\). If \(z_1\in\mathbf F_q\setminus\{0,1,\lambda\}\), then \(M=M_{r,\lambda}(z_1)\in\mathrm{GL}_2(\mathbf F_q)\) has \(\operatorname{tr} M=0\), so \(M^2=-(\det M)I_2\) acts trivially on \(\mathbf P^1\). Applying the \(q\)-th power to \(u^q=M\cdot u\) gives \(u^{q^2}=M^2\cdot u=u\), so every root \(u\) lies in \(\mathbf P^1(\mathbf F_{q^2})\). For \(u\in\mathbf F_{q^2}\), both \(u^q+u\) and \(u^{q+1}\) lie in \(\mathbf F_q\), so \(F(z,u)=0\) again has coefficients in \(\mathbf F_q\) and \(z_2\in\mathbf P^1(\mathbf F_q)\). Thus \(z_1^{-1}(\mathbf P^1(\mathbf F_q))=z_2^{-1}(\mathbf P^1(\mathbf F_q))\) on \(C_{q,r,\lambda}\). Its preimage in \(K_{q+1}(\lambda)\) is a matched clump of \(Z_{q,r,\lambda}\); the four branch points have one preimage each and the remaining \(q-3\) points of \(\mathbf P^1(\mathbf F_q)\) have \(q+1\) preimages each, for a total size of \(4+(q-3)(q+1)=(q-1)^2\).

In characteristic two with \(q=2^a\ge4\), putting \(w=z/(x^{q+1}+1+\lambda)\) writes \(K_{q+1}(\lambda)\) as the Artin–Schreier degree 2 approximate cover (not unramified) \(w^2+w=\lambda/(x^{q+1}+1+\lambda)^2\) of \(\mathbf P^1_x\). For \(\lambda\in k\setminus\{0,1\}\), the denominator \(x^{q+1}+1+\lambda\) has \(q+1\) distinct simple roots (since \(2\nmid(q+1)\)), and at each simple root a single Artin–Schreier reduction lowers the pole order to at most one. Since \(K_{q+1}(\lambda)\) has genus \(q\) and is unramified at \(x=\infty\), Riemann–Hurwitz gives different degree \(2q+2\) across these \(q+1\) points, forcing every root to branch with jump one. By the Deuring–Shafarevich formula, \(\gamma(K_{q+1}(\lambda))=1+2(0-1)+(q+1)=q\), so \(K_{q+1}(\lambda)\) is ordinary. Similarly, on \(C_{q,r,\lambda}\), putting \(w=Az/B(u)\) gives \(w^2+w=AC(u)/B(u)^2\), unramified at \(u=\infty\) and branching only at roots of \(B(u)=(r+\lambda)(u^{q+1}+r)+r(1+\lambda)(u^q+u)\). Since \(B'(u)=(r+\lambda)u^q+r(1+\lambda)\) and \(B(u)=uB'(u)+r(1+\lambda)u^q+r(r+\lambda)\), a common root \(u_0\) satisfies \(u_0^q=r(1+\lambda)/(r+\lambda)\) and \(B(u_0)=r(1+r)(r+\lambda^2)/(r+\lambda)\). Thus:

* For \(\lambda^2\ne r\), \(B(u)\) has \(q+1\) distinct simple roots; by the same genus-\(q\) Riemann–Hurwitz and Deuring–Shafarevich count, every root branches with jump one and \(\gamma(C_{q,r,\lambda})=q\).
* For \(\lambda=\sqrt{r}=r^{q/2}\in\mathbf F_q\setminus\{0,1,r\}\) (distinct from \(r\) as \(r\notin\mathbf F_2\)), we have \(r+\lambda=\lambda(\lambda+1)\), \(r(1+\lambda)=\lambda(r+\lambda)\), and \(\lambda^q=\lambda\), whence \(B(u)=(r+\lambda)(u+\lambda)(u^q+\lambda)=(r+\lambda)(u+\lambda)^{q+1}\). Thus \(C_{q,r,\sqrt{r}}\to\mathbf P^1_u\) branches only at the single point \(u=\lambda\), and Deuring–Shafarevich gives \(\gamma(C_{q,r,\sqrt{r}})=1+2(0-1)+1=0\).

Finally, take \(p=q=5\), \(r=4=-1\), and \(\lambda=w\in\mathbf F_{25}\) with \(w^2-w+1=0\). By [the four-point classification](ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md), every cyclic Kummer atlas of \(\mathcal O_6(w)\) is non-ordinary (and \(E_w\) is supersingular since \(5\equiv2\pmod3\)). On \(C_{5,4,w}\), we have \(B(u)=-(w+1)(u^6-1)+(1-w)(u^5+u)\) and \(\Delta(u)=B(u)^2+wu^6\). Expanding \(\Delta(u)^2\) in \(\mathbf F_5[w][u]\) yields the \(5\times5\) Hasse–Witt matrix \(H_{ij}=\operatorname{coeff}_{u^{5i-j}}(\Delta^2)\) (\(1\le i,j\le5\)):
\[
  H = \begin{pmatrix}
    4+w & 1+w & 3+2w & 2+2w & 1+4w\\
    4+4w & 2+3w & 1+w & 1+4w & 2+2w\\
    3+2w & 4+4w & 3+2w & 1+w & 3+2w\\
    3+3w & 1+4w & 4+4w & 2+3w & 1+w\\
    1+4w & 3+3w & 3+2w & 4+4w & 4+w
  \end{pmatrix}.
\]
Because \(H_{6-i,6-j}=(-1)^{i+j}H_{ij}\), changing to the basis \((e_1-e_5,e_2+e_4;\,e_1+e_5,e_2-e_4,e_3)\) block-diagonalizes \(H\) into
\[
  \begin{pmatrix} 3+2w & 3+3w\\ 2+2w & 3+2w\end{pmatrix}\qquad\text{and}\qquad
  \begin{pmatrix} 0 & 4+4w & 3+2w\\ 1+w & 1+4w & 1+w\\ 1+4w & 3+3w & 3+2w\end{pmatrix},
\]
whose determinants are \(3w\) and \(1\) respectively. Hence \(\det(H)=3w\ne0\), so \(C_{5,4,w}\) is ordinary of \(5\)-rank five. Being a finite étale quotient of \(C_{5,4,w}\), the genus-two curve \(C_{5,4,w}/H\) is also ordinary, and the connected span \(C_{5,4,w}/H\leftarrow C_{5,4,w}\leftarrow Z_{5,4,w}\to K_6(w)\) witnesses a common cover with \(K_6(w)\).
