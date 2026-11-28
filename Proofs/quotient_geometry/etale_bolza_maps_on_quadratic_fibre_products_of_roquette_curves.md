# A missing Wronskian coefficient and a positive double cover

[Statement](../../Theorems/quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md). All curves below are their smooth projective models. Put \(K=k(x,y)\), \(F=K(w)\), \(G=x^5-x=y^2\), \(z=w/y\), \(X=x^5\), \(Q=x^q\), \(D=Q-X\) and \(\eta=dx/w\). Thus \(z^2=1+D/G\). The branch locus of \(B\) on the line is strictly contained in that of \(B_q\). The two distinct quadratic extensions are disjoint, and local tame quadratic cancellation makes \(V_q\to B_q\) étale. Its genus is \(q-2\). The projection to \(B\) branches over the two points above each \(x\in\mathbf F_q\setminus\mathbf F_5\).

## Exact forms on the double

The three nontrivial characters of the biquadratic deck group split the regular differentials into the pullbacks from \(B_q,B\), and \(T:z^2=(x^q-x)/G\). Indeed their genera are respectively \((q-1)/2,2,(q-7)/2\) and add to \(q-2\); the character pullbacks are independent. Cartier respects these sign characters. The involution \(\tau\) over \(B\) negates \(w,z\). Every regular Cartier-killed form on \(V_q\) has the shape
\[
 [a+b x+(s+t x)z]\eta,\qquad a,b\in K^5,\quad s,t\in k .
\]
The functions \(a,b\) are regular away from infinity on \(B\) and have pole orders at most \(q-3\). To check the anti-invariant part, the [old-plane calculation](degree_gap_from_shared_cartier_spaces_on_roquette_covers.md) gives the assertion for forms from \(B_q\). A form from \(T\) is \(r(x)dx/z=r(x)y\eta\), with \(\deg r\le(q-9)/2\). Multiply by the fifth power \(y^5\); the coefficient of \(\eta\) becomes \(rG^3\), of degree at most \((q+21)/2<q-1\). The three exponent intervals in the Cartier calculation on \(B_q\) are disjoint in this degree as well. Exactness requires \(rG^3\in k[x^5]+xk[x^5]\). At each \(c\in\mathbf F_5\) its zero has order at least three and that order is zero or one modulo five. Thus \(G^5\) divides it, and \(r/G^2\) is a polynomial with the same two exponent residues. Now \(r y=y^5(r/G^2)\) gives the asserted coefficients and pole bounds. The invariant part comes from the two Bolza forms \(dx/y,x\,dx/y\). Functoriality of Cartier and injectivity under separable extension justify all kernel tests on the quotients.

## The coefficient of degree four

Suppose an étale \(h:V_q\to B\) exists. For its two canonical pullbacks write the rows of coefficients as \((a,b,s,t)\) and \((c,d,u,v)\) in the preceding expression. Their Wronskian satisfies [the Bolza sextic identity](../cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Put \(\kappa=K^5\). Since \(z^2\) is separating on \(K\), the degree of \(z\) over \(\kappa\) is ten. In terms of a formal variable \(Z\) taking the value \(z\) one has
\[
 x=(XZ^2-Q)/(Z^2-1),\qquad \eta=e(Z^2-1)dZ,\qquad e=2y^5/D^2\in\kappa .
\]
Thus the two forms are \(A(z)dz,B(z)dz\) for cubics over \(\kappa\). The first cubic has coefficients \(e(-a-bQ),e(-s-tQ),e(a+bX),e(s+tX)\), in ascending order. The other uses the second row. Each fifth power \(A(z)^5,B(z)^5\) is linear in \(z^5\) over \(\kappa\). Both sides of the sextic identity, after this reduction, are polynomials of degree at most eight; equality at \(z\) implies equality as polynomials. The right side has zero coefficient in degree four. Put \(p_{ij}=A_iB_j-A_jB_i\). The coefficients of \(AB'-BA'\) are \(p_{01},2p_{02},3p_{03}+p_{12},2p_{13},p_{23}\). The degree-four coefficient of its square equals \((3p_{03}-p_{12})^2\) by \(p_{01}p_{23}-p_{02}p_{13}+p_{03}p_{12}=0\) in characteristic five.

Insert the two rows into \(p_{12}=3p_{03}\) and separate the constant and linear terms in \(Q\). Each coefficient is regular away from infinity with pole order at most \(q+7<2q\), whereas \(Q\) has pole order \(2q\). A nonzero function regular away from infinity has nonnegative pole order there. Thus both coefficients vanish. On writing \(L=ua-sc,\ M=ub-sd,\ N=va-tc,\ O=vb-td\), the equations are
\[
 4L+X(M+3N)=0,\qquad N+3M+4XO=0 .
\]
These equations persist under constant row operations. If the trace rows \((s,t),(u,v)\) have rank zero, both Bolza forms lie in the old Cartier plane, contrary to the [étale degree gap](degree_gap_from_shared_cartier_spaces_on_roquette_covers.md). At rank one put \((u,v)=(0,0)\). The resulting linear system for \(c,d\) has determinant \(2(s+tX)^2\ne0\), so the second form vanishes, impossible.

At rank two normalize the trace rows to \((1,0),(0,1)\). This yields \(d=2a-2Xb,\ c=4Xa+3X^2b\). In particular
\[
 (c+dx)-x(a+bx)=(x-X)(a-(x+3X)b).
\]
At every point over a finite \(x=i\in\mathbf F_5\), the two forms project to the ratio \(i\). Indeed \(\eta\) is a unit there, and a zero denominator would give a common zero, impossible for an étale map. The difference of the ratio from \(i\) has order at least two because \(x-i\) does. These five different values must therefore be branch values of the transformed Bolza hyperelliptic pencil. A projectivity taking three different points of \(\mathbf P^1(\mathbf F_5)\) to three such points belongs to \({\rm PGL}_2(\mathbf F_5)\). Consequently the row normalization is projectively induced by an actual Bolza automorphism (all projectivities preserving the branch divisor lift to the tame double). After composing the map with this automorphism, its true canonical forms are a common scalar \(k_0\) times the normalized pair.

## Two equations in the genus-two field

Set \(P=a+Xb\in\kappa\), and define
\[
 f(Z)=(Z^2-1)(Z+P)-Db,\qquad g(Z)=Z+2P .
\]
The true pullbacks now have coefficient polynomials \(k_0 e f\) and \(k_0 e(Xf-Dg)\). In particular \(f(z)=(z^2-1)(P-Gb+z)\). Let \(J=gf'-f\), so
\[
 J/2=Z^3+PZ^2+2P^2Z+(Db-P)/2 .
\]
In the sextic identity use \((z^2-1)^5=D^5/G^5,\ X^5-X=G^5\). The coefficient of \(Z^6\) gives \(4=(k_0e)^2D^4/G^5=4k_0^2\). The entire polynomial equation becomes
\[
 (J/2)^2=g(Z)\big[Z^5+(P-Gb)^5\big]-(G^5/D)(P+Gb)^5 f(Z).
\]
Comparing degrees three and one gives, with \(r=Db\),
\[
 (G^5/D)(P+Gb)^5=P+P^3-r,\qquad (P-Gb)^5=(2P^2+1)r-3P^3-P .
\]
Take fifth roots \(P=p^5,\ b=t_0^5,\ D=d_0^5,\ d_0=x^{q/5}-x\), and put \(m=d_0/G\). Thus
\[
 p^5-Gt_0^5=(2p^2+1)d_0t_0-3p^3-p,\qquad
 p^5+Gt_0^5=m(p+p^3-d_0t_0).
\]
Adding and factoring gives
\[
 (2p^2+1-m)(p+p^3-d_0t_0)=0.
\]
If the second factor vanishes then \(p^5+Gt_0^5=0\). Since \(dG\ne0\), this forces \(p=t_0=0\), recovering the old ramified projection to \(B\). Hence \(2p^2=m-1=(x^{q/25}-x)^5/G\). For \(a\ge4\), choose \(x\in\mathbf F_{5^{a-2}}\setminus\mathbf F_5\). The right side has odd order five there on \(B\), an impossibility.

At \(a=3\) one has \(m=1+G^4\) and \(p=\lambda G^2,\ \lambda^2=1/2\). The second equation becomes
\[
 t_0^5+m^2 t_0=\lambda G+3\lambda^3G^5+\lambda^5G^9.
\]
There is at most one solution in \(K\): a nonzero homogeneous solution has fourth power \(-m^2\), which would make \(m\) a square up to a scalar. The simple zeros at \(x\in\mathbf F_{25}\setminus\mathbf F_5\) exclude this. Since \(K/k(G)\) is Galois (the independent quadratic \(y^2=G\) and Artin–Schreier \(x^5-x=G\)), uniqueness forces \(t_0\in k(G)\). It has no finite poles and is a polynomial of degree at most two, by comparing the degrees of \(t_0^5\) and \(m^2t_0\). In degrees one and nine the coefficient of \(G\) in \(t_0\) must equal both \(\lambda\) and \(\lambda^5=-\lambda\). This excludes \(a=3\).

## The positive map and its pointed action

For \(q=25\) one has \(z^2=1+G^4\). With \(b^4=-1\) set
\[
 \alpha=(z-bG)\eta,\qquad \beta=(xz-bx^5G)\eta .
\]
These forms are regular. Their ratio is the function \(U\) in the statement. Differentiation gives \(dU/\alpha=V\). To check \(V^2=U^5-U\), write \(\delta=z-bG\): after clearing \(\delta^6\) the equality reads
\[
 G(z^3+bG^5/2)^2=G^5\delta^6-G^5 z^5\delta+Gz\delta^5 .
\]
It follows by \(z^2=1+G^4,\ b^5=-b\). The two forms have no common zero at finite points: \(\beta-X\alpha=-Gz\eta\); at \(G=0\) one has \(z=\pm1\), and at \(z=0\) one has \(G\ne0\). At either point above infinity \(\eta\) has order 22, \(xz\) has pole order 22 and \(x^5G\) has pole order 20. Thus \(\beta\) is a unit there. The separating map's canonical pullbacks are exactly \(\alpha,\beta\), and their common zero divisor is its different. Its degree follows from its genus 23. The two maps on the same \(V_{25}\) prove the unmarked positive.

The affine transformations \(x\mapsto d^2 x+c,\ w\mapsto d w\) with \(d^2\in\mathbf F_{25}^\times,\ c\in\mathbf F_{25}\) fix infinity on \(B_{25}\). There are 1,200. For \(c\ne0,\ d=1\), the leading term of the displacement in the parameter \(x^{12}/w\) has order three, since \(12\ne0\bmod5\) and \(1/x\) has order two. The [pointed transfer theorem](local_actions/pointed_finite_actions_on_common_covers.md) gives the actual finite action on a Bolza level. The [genus-two atlas bound](local_actions/genus_two_orbifold_bound_characteristic_five.md) forces constant total intersection for the translation plane.

Finally \({\rm PGL}_2(\mathbf F_q)\) acts on the old branch line and lifts to \(B_q\). Its stabilizer of the standard subline is \({\rm PGL}_2(\mathbf F_5)\), by three-point determination. Different six-point sublines give different quadratic extensions over \(k(B_q)\): the only two line square classes yielding the same nontrivial quadratic extension after this quadratic base change differ by the full branch square class. Two six-point subsets here cannot be complementary. For \(q=125\) the orbit size is \(125(125^2-1)/120=16275\).

The map identity for the positive case was also author-checked symbolically in the quadratic extension of \(\mathbf F_{25}(G)\) defined by \(z^2=1+G^4\).

## Arbitrary finite additive subspaces

Translate and scale the chosen affine line to \(\mathbf F_5\). The larger subspace is still additive after translation by one of its elements. Its normalized subspace polynomial has shape \(Q-x\), with \(Q\in k[x^5]\) of degree \(q=|A|\), and with all terms additive. Indeed the monic polynomial of any finite additive subspace is additive by induction: adding one independent generator replaces a subspace polynomial \(H\) by \(H^5-c^4H\), where \(c\ne0\) is its value at that generator. Rescale the square-root coordinate so the linear coefficient is \(-1\).

The old Cartier calculation through the two quintic equations above still holds for this \(Q\). In place of disjoint monomial intervals, if a coefficient polynomial of degree \(<q-1\) is expanded as \(\sum_{i=0}^4 r_i x^i,\ r_i\in k[x^5]\), the Cartier coefficient of its product with \((Q-x)^2\) is \(r_2-2Qr_3+Q^2r_4\). The pole-degree intervals for these three powers of \(Q\) are disjoint in the sense of leading degree, so each coefficient vanishes. The old-plane degree gap persists: the finite branch points of \(Q-x\) are distinct, and the cubic \(\eta^2dx\) has the same orders at those points and at infinity. The separation in powers of \(Q\) in the trace calculation needs only \(\deg Q=q\). Throughout the polynomial Wronskian computation \(Q\) is a fifth power, and \(X^5-X=G^5\) is unchanged.

In the nontrivial case we have \(d_0=(Q-X)^{1/5}\) additive, \(d_0\) vanishes on \(\mathbf F_5\), and \(2p^2=(d_0-G)/G\). For \(q\ge125\), \(d_0-G\) is nonzero and additive of degree \(q/5\). Every root has the same multiplicity, a power of five. A root outside \(\mathbf F_5\) would give odd order on the unramified part of \(Y:y^2=G\). Hence \(d_0-G=\lambda G^{5^j}\) for \(j\ge1\) and some nonzero \(\lambda\). Write \(\ell=(5^j-1)/2,\ m=1+\lambda G^{2\ell},\ p=\mu G^\ell,\ 2\mu^2=\lambda\). The second quintic equation then gives
\[
 t_0^5+(1+\lambda G^{2\ell})^2t_0
 =\mu G^{\ell-1}+3\mu^3G^{3\ell-1}+\mu^5G^{5\ell-1}.
\]
The polynomial \(m\) has simple zeros at nonzero values of \(G\), unramified in \(K/k(G)\). The same uniqueness and descent as above make \(t_0\) a polynomial in \(G\) of degree at most \(\ell\). The coefficient at \(\ell-1\) equals \(\mu\), as \(\ell\equiv2\bmod5\). At \(5\ell-1\) the left coefficient is therefore \(\lambda^2\mu\), whereas the right gives \(\mu^5=\lambda^2\mu/4\), impossible.

For \(q=25\), \(d_0=mG\) for a nonzero constant \(m\). Thus \(p\) is constant. Since \(t_0\) has no finite poles, the second equation at \(G=0\) gives \(m(p+p^3)-p^5=p(p^2-1)^2=0\). If \(p=\pm1\), the normalized pair has a common zero over \(G=0,\ z=-P\), since \(P=p^5\) and \(z^2=1\) there. Thus \(p=0,\ m=1,\ Q=X+G^5=x^{25}\). Conversely the explicit positive map applies. Undoing the coordinate normalization gives precisely the additive subspaces in the statement.

For recognition from any squarefree hyperelliptic equation of degree \(q\) or \(q+1\), the branch set is projectively \(\mathbf P^1(\mathbf F_q)\) exactly when the homogeneous degree-\(q+1\) branch form belongs to the span of \(X^{q+1},X^qZ,XZ^q,Z^{q+1}\). This space is invariant under all changes of projective coordinate. Move three distinct roots to \(0,1,\infty\); their three equations leave just the line spanned by \(X^qZ-XZ^q\). Thus geometric recognition needs only one check of coefficient support.

## The affine orbit of the positive control

At the specified branch write \(z_0=z\), \(X=x-b\) and use \(U=x-bG^2/(z_0-bG)\). Since \(z_0/G^2=1+O(X^{-20})\) and \(b^5=-b\), the expansion is
\[
U=X-\frac{b^2}{X^5-X+2b}+O(X^{-20})
=X-b^2X^{-5}-b^2X^{-9}+2b^3X^{-10}+O(X^{-13}).
\]
The \(\mathbf F_5\) translations and the central involution preserve the indicated quadratic subfield under the pointed lift. They preserve the branch \(z_0\sim G^2\) and act on \(U\) by translations and trivially, respectively. Equality of a transformed abscissa to an affine target change implies equality of Bolza fields: the ordinates then differ by the corresponding square root multiplier and a sign.

Any other pencil stabilizer fixes the chosen point above infinity, so compares \(U\) with an affine target change. Since \(b\in\mathbf F_{25}\), the source affine action in the centered \(X\)-coordinate is still over \(\mathbf F_{25}\). The first two coefficients imply \(X\mapsto\lambda X+\mu\) with \(\lambda\in\mathbf F_5^\times,\mu\in\mathbf F_5\). Remove \(\mu\) with a known translation. The nonzero coefficient of \(X^{-10}\) then forces \(\lambda^{11}=1\) by the [higher Laurent comparison](../../Theorems/quotient_geometry/local_actions/pointed_finite_actions_on_common_covers.md#orbit-size-of-a-target-through-a-fixed-point), hence \(\lambda=1\). This leaves precisely the translations and inversion, of order ten. For the first two coefficients alone the stabilizer has order forty. The ambient affine group has order 1200, giving the two orbit sizes.
