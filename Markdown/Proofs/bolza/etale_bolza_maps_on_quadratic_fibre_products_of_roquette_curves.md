# A missing Wronskian coefficient and a positive double cover

[Statement](../../Theorems/bolza/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md). All curves below are their smooth projective models. Work throughout with the additive subspace \(A\), translating and scaling so that the line is \(\mathbf F_5\). Its larger double has equation \(w^2=Q-x\) with \(Q\in k[x^5]\) additive of degree \(q=|A|\). Indeed adjoining one independent generator to a subspace replaces its monic polynomial \(H\) by \(H^5-c^4H\) for the nonzero value \(c\) at that generator. Normalize the linear term by rescaling \(w\). The field case has \(Q=x^q\).

Put \(K=k(x,y)\), \(G=x^5-x=y^2\), \(z=w/y\), \(X=x^5\), \(D=Q-X\) and \(\eta=dx/w\). Thus \(z^2=1+D/G\). The two distinct quadratic extensions are disjoint, and the branch set of the smaller double is contained in the larger one. Tame quadratic cancellation makes the normalized product \(V\) étale of degree two over the larger double, of genus \(q-2\). The projection to \(B\) branches over the two points above each \(x\in A\setminus\mathbf F_5\).

## Exact forms on the double

The three nontrivial characters of the biquadratic deck group split the regular differentials into the pullbacks from the larger double, \(B\), and \(T:z^2=(Q-x)/G\). Indeed their genera are respectively \((q-1)/2,2,(q-7)/2\) and add to \(q-2\); the character pullbacks are independent. Cartier respects these sign characters. The involution \(\tau\) over \(B\) negates \(w,z\). Every regular Cartier-killed form on \(V_q\) has the shape
\[
 [a+b x+(s+t x)z]\eta,\qquad a,b\in K^5,\quad s,t\in k .
\]
The functions \(a,b\) are regular away from infinity on \(B\) and have pole orders at most \(q-3\). For a polynomial \(H=\sum_{i=0}^4 r_i x^i,\ r_i\in k[x^5]\), of degree less than \(q-1\), exactness of \(H\eta\) is equivalent by Cartier to
\[
                        r_2-2Qr_3+Q^2r_4=0.
\]
Indeed multiply by \(w^5\) and take the coefficient of \(x^4\) over fifth powers. The leading degrees are separated by \(\deg Q=q\), so all three coefficients vanish. This covers the larger double. From \(T\) take \(r(x)dx/z=r(x)y\eta\), with \(\deg r\le(q-9)/2\). Multiplying by \(y^5\) gives \(H=rG^3\) of degree at most \((q+21)/2<q-1\). At each \(c\in\mathbf F_5\) its zero has order at least three and that order is zero or one modulo five. Thus \(G^5\) divides it, and \(r/G^2\) is a polynomial with the same two exponent residues. Now \(r y=y^5(r/G^2)\) gives the asserted coefficients and pole bounds. The invariant part comes from the two Bolza forms \(dx/y,x\,dx/y\). Functoriality of Cartier and injectivity under separable extension justify all kernel tests on the quotients.

## The coefficient of degree four

Suppose an étale \(h:V\to B\) exists. For its two canonical pullbacks write the rows of coefficients as \((a,b,s,t)\) and \((c,d,u,v)\) in the preceding expression. Their Wronskian satisfies [the Bolza sextic identity](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Put \(\kappa=K^5\). Since \(z^2\) is separating on \(K\), the degree of \(z\) over \(\kappa\) is ten. In terms of a formal variable \(Z\) taking the value \(z\) one has
\[
 x=(XZ^2-Q)/(Z^2-1),\qquad \eta=e(Z^2-1)dZ,\qquad e=2y^5/D^2\in\kappa .
\]
Thus the two forms are \(A(z)dz,B(z)dz\) for cubics over \(\kappa\). The first cubic has coefficients \(e(-a-bQ),e(-s-tQ),e(a+bX),e(s+tX)\), in ascending order. The other uses the second row. Each fifth power \(A(z)^5,B(z)^5\) is linear in \(z^5\) over \(\kappa\). Both sides of the sextic identity, after this reduction, are polynomials of degree at most eight; equality at \(z\) implies equality as polynomials. The right side has zero coefficient in degree four. Put \(p_{ij}=A_iB_j-A_jB_i\). The coefficients of \(AB'-BA'\) are \(p_{01},2p_{02},3p_{03}+p_{12},2p_{13},p_{23}\). The degree-four coefficient of its square equals \((3p_{03}-p_{12})^2\) by \(p_{01}p_{23}-p_{02}p_{13}+p_{03}p_{12}=0\) in characteristic five.

Insert the two rows into \(p_{12}=3p_{03}\) and separate the constant and linear terms in \(Q\). Each coefficient is regular away from infinity with pole order at most \(q+7<2q\), whereas \(Q\) has pole order \(2q\). A nonzero function regular away from infinity has nonnegative pole order there. Thus both coefficients vanish. On writing \(L=ua-sc,\ M=ub-sd,\ N=va-tc,\ O=vb-td\), the equations are
\[
 4L+X(M+3N)=0,\qquad N+3M+4XO=0 .
\]
These equations persist under constant row operations. If the trace rows \((s,t),(u,v)\) have rank zero, both Bolza forms lie in the old Cartier plane, contrary to the [étale degree gap](../partners/degree_gap_from_shared_cartier_spaces_on_roquette_covers.md). At rank one put \((u,v)=(0,0)\). The resulting linear system for \(c,d\) has determinant \(2(s+tX)^2\ne0\), so the second form vanishes, impossible.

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
Take fifth roots \(P=p^5,\ b=t_0^5,\ D=d_0^5,\ d_0=(Q-X)^{1/5}\), and put \(m=d_0/G\). Thus
\[
 p^5-Gt_0^5=(2p^2+1)d_0t_0-3p^3-p,\qquad
 p^5+Gt_0^5=m(p+p^3-d_0t_0).
\]
Adding and factoring gives
\[
 (2p^2+1-m)(p+p^3-d_0t_0)=0.
\]
If the second factor vanishes then \(p^5+Gt_0^5=0\). Since \(dG\ne0\), this forces \(p=t_0=0\), recovering the old ramified projection to \(B\). Hence \(2p^2=m-1=(d_0-G)/G\), with \(d_0\) additive and zero on \(\mathbf F_5\).

For \(q\ge125\), \(d_0-G\) is nonzero and additive of degree \(q/5\). Every root has the same multiplicity, a power of five. A root outside \(\mathbf F_5\) would give odd order on the unramified part of \(Y:y^2=G\). Hence \(d_0-G=\lambda G^{5^j}\) for \(j\ge1\) and some nonzero \(\lambda\). Write \(\ell=(5^j-1)/2,\ m=1+\lambda G^{2\ell},\ p=\mu G^\ell,\ 2\mu^2=\lambda\). The second quintic equation then gives
\[
 t_0^5+(1+\lambda G^{2\ell})^2t_0
 =\mu G^{\ell-1}+3\mu^3G^{3\ell-1}+\mu^5G^{5\ell-1}.
\]
The polynomial \(m\) has simple zeros at nonzero values of \(G\), unramified in \(K/k(G)\). Any nonzero difference of solutions would have fourth power \(-m^2\), impossible at a simple zero of \(m\). Thus \(t_0\) is invariant under the Galois group of \(K/k(G)\) generated by \(x\mapsto x+1\) and \(y\mapsto-y\). It has no finite pole and has degree at most \(\ell\) in \(G\) by the displayed equation. The coefficient at \(\ell-1\) equals \(\mu\), as \(\ell\equiv2\bmod5\). At \(5\ell-1\) the left coefficient is therefore \(\lambda^2\mu\), whereas the right gives \(\mu^5=\lambda^2\mu/4\), impossible.

For \(q=25\), \(d_0=mG\) for a nonzero constant \(m\). Thus \(p\) is constant. Since \(t_0\) has no finite poles, the second equation at \(G=0\) gives \(m(p+p^3)-p^5=p(p^2-1)^2=0\). If \(p=\pm1\), the normalized pair has a common zero over \(G=0,\ z=-P\), since \(P=p^5\) and \(z^2=1\) there. Thus \(p=0,\ m=1,\ Q=X+G^5=x^{25}\). The equation for \(t_0\) reduces to \(t_0^5+t_0=0\). Zero gives the ramified projection. Thus \(b=t_0^5\) is one of the four roots of \(b^4=-1\), and substituting \(P=0\) in the two rows gives exactly the normalized pair below.

## The positive map and its pointed action

For \(q=25\) one has \(z^2=1+G^4\). With \(b^4=-1\) set
\[
 \alpha=(z-bG)\eta,\qquad \beta=(xz-bx^5G)\eta .
\]
These forms are regular. Their ratio is the function \(U\) in the statement. Differentiation gives \(dU/\alpha=V\). To check \(V^2=U^5-U\), write \(\delta=z-bG\): after clearing \(\delta^6\) the equality reads
\[
 G(z^3+bG^5/2)^2=G^5\delta^6-G^5 z^5\delta+Gz\delta^5 .
\]
It follows by \(z^2=1+G^4,\ b^5=-b\). The two forms have no common zero at finite points: \(\beta-X\alpha=-Gz\eta\); at \(G=0\) one has \(z=\pm1\), and at \(z=0\) one has \(G\ne0\). At either point above infinity \(\eta\) has order 22, \(xz\) has pole order 22 and \(x^5G\) has pole order 20. Thus \(\beta\) is a unit there. The separating map's canonical pullbacks are exactly \(\alpha,\beta\), and their common zero divisor is its different. Its degree follows from its genus 23. The two maps on this same \(V_{25}\) prove existence. Undoing the initial affine change gives precisely the stated subspaces.

Projection onto the invariant part over \(B\) sends each normalized pair to \((dx/y,x\,dx/y)\). Hence its plane determines the pair uniquely and recovers \(b\). The four planes are distinct. Conversely the normalization was by a Bolza automorphism and a common scalar with square one, absorbed by hyperelliptic inversion. This proves exhaustiveness, and multiplying by \(|\operatorname{Aut}(B)|=240\) counts the maps. None descends to \(B_{25}\) by the [degree gap](../partners/degree_gap_from_shared_cartier_spaces_on_roquette_covers.md) on that curve. Thus each generates the full quadratic extension with the larger endpoint field.

The deck involution over \(B_{25}\) fixes \(x,w\) and negates \(y,z\). Thus the trace of the Bolza forms \(\alpha,\beta\) is
\[
                   -2bG\,dx/w,\qquad -2b x^5G\,dx/w .
\]
They are independent. This is the cotangent map of the mixed norm, proving surjectivity of its differential. Apply the [unitary dichotomy](../towers/roquette_jacobians_define_irreducible_unitary_representations.md) at the identity translate.

The affine transformations \(x\mapsto d^2 x+c,\ w\mapsto d w\) with \(d^2\in\mathbf F_{25}^\times,\ c\in\mathbf F_{25}\) fix infinity on \(B_{25}\). There are 1,200. For \(c\ne0,\ d=1\), the leading term of the displacement in the parameter \(x^{12}/w\) has order three, since \(12\ne0\bmod5\) and \(1/x\) has order two. The [pointed transfer theorem](../towers/pointed_finite_actions_on_common_covers.md) gives the actual finite action on a Bolza level. The [genus-two atlas bound](../towers/genus_two_orbifold_bound_characteristic_five.md) forces constant total intersection for the translation plane.

Finally \({\rm PGL}_2(\mathbf F_q)\) acts on the old branch line and lifts to \(B_q\). Its stabilizer of the standard subline is \({\rm PGL}_2(\mathbf F_5)\), by three-point determination. Different six-point sublines give different quadratic extensions over \(k(B_q)\): the only two line square classes yielding the same nontrivial quadratic extension after this quadratic base change differ by the full branch square class. Two six-point subsets here cannot be complementary. For \(q=125\) the orbit size is \(125(125^2-1)/120=16275\).

For the even-exponent Hodge–Higgs consequence, commensurability \(B\sim B_{25}\) and invariance of [Hodge–Higgs spectra](../../Theorems/lifts/normalized_hodge_higgs_spectra_of_abelian_schemes.md) give \(1\in\mathcal H(B_{25})\) with all four extra conditions and strongly semistable Hodge bundle, avoiding any prescribed finite set of points. For \(q=5^{2k}\) (\(k\ge1\)), let \(v:Y\to B_{25}\) be the [tame power morphism](../../Theorems/partners/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md) from \(Y=B_q\) (for odd \(k\)) or from its connected étale double \(t^2=x\) (for even \(k\)), with pullback ratio \(\frac{(25-3)(q-1)}{(25-1)(q-3)}=\frac{11(q-1)}{12(q-3)}\). Given any finite set \(T\subset B_q\), choose a value-\(1\) family on \(B_{25}\) ordinary at the two branch values of \(v\) and at \(v(u^{-1}T)\) (where \(u:Y\to B_q\) is the identity or double cover). Pulling back along \(v\) preserves all four extra conditions (including simple Hasse exponents, since the branch values are ordinary) and strong semistability of the Hodge bundle (since \(v\) is finite separable), and transfer down \(u\) places \(\frac{11(q-1)}{12(q-3)}\) in \(\mathcal H(B_q)\). Rational convexity with the existing values tending to \(0\) in \(\mathcal H(B_q)\) gives the entire interval \(\mathbf Q\cap(0,\frac{11(q-1)}{12(q-3)}]\).

## The affine orbit of the positive control

On the pointed refinement, an affine element stabilizing the Bolza field must stabilize its compositum with \(k(B_{25})\). Thus it preserves the standard line \(\mathbf F_5\) by the square-class calculation. Conversely the affine orbit of the line consists of all \(25\cdot24/(5\cdot4)=30\) affine lines. Over the standard line the pointed lifts of \(x\mapsto\lambda x\), \(\lambda\in\mathbf F_5^\times\), send \(z\mapsto\lambda^2 z\), since they preserve \(z\sim G^2\) at the chosen point. The formula for \(U\) then sends its abscissa to \(\lambda U_{b/\lambda}\). This permutes the four distinct fields transitively. It gives \(30\cdot4=120\) pencils, with stabilizer of order ten.

Finally \(U=x-b+O(x^{-5})\), with \(b\in\mathbf F_{25}\). Modulo target affine changes over \(\mathbf F_5\), the first two coefficients therefore have orbit size \(25\cdot24/(5\cdot4)=30\) by the [Laurent formula](../../Theorems/towers/pointed_finite_actions_on_common_covers.md#orbit-size-of-a-target-through-a-fixed-point).
