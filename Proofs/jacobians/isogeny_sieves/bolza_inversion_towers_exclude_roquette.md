# Proof by four elliptic restrictions of Raynaud theta

## The double of Bolza and its invariant character lines

Put \(W=T/A\), with involution \(\sigma\) over \(B\). The lifted \(\operatorname{PGL}_2(\mathbf F_5)\)-action on \(B\) is transitive on unordered pairs of Weierstrass points, which represent its nonzero two-torsion. Thus \(W\to B\) can be taken to be
\[
W:v^2=u^8-1\longrightarrow B,\quad (x,y)=(u^2,uv),\qquad \sigma(u,v)=(-u,-v).
\]
The product of \(\sigma\) with the hyperelliptic involution is \(\tau(u,v)=(-u,v)\). Its quotient \(f:W\to E\) has degree two and is ramified at four points. In coordinates \(s=u^2,\ v\) it gives \(E:v^2=s^4-1\). The change \(x=1/(s-1)\), \(Y=2vx^2\), \(z=ux\) gives
\[
E:Y^2=(x-1)(x^2+1)=g(x),\qquad z^2=x(x+1)=t(x).
\]
The point at infinity of the cubic is denoted by \(O\). The map \(f^*\) on Jacobians is injective by norm and the absence of an étale intermediate double for this ramified map.

A tame character of \(T/W\) gives a line bundle \(L\) on \(W^{(1)}\) such that \(\sigma^*L=L^{-1}\). Since the hyperelliptic involution acts by inversion on the Jacobian, \(L\) is invariant under \(\tau\). The invariant locus is a union of at most four translates of \(f^{(1)*}\operatorname{Pic}^0(E^{(1)})\). To see this, linearize \(L\) for the action of \(\tau\). The invariant line in \(f^{(1)}_*L\) pulls back to \(L\) with a simple zero at each ramification point having negative sign, and no other zero. The number of negative signs is therefore even by \(\deg L=0\). There are four even sign patterns up to simultaneous reversal. Two line bundles with the same pattern differ by one pulled back from the elliptic quotient, by descent with trivial stabilizer characters. Alternatively \(L^2\) is a pullback by norm, so each translate has a representative of order dividing two.

All the two-torsion of \(W\) is rational over \(\mathbf F_{25}\), as all roots of \(u^8-1\) are rational there. Thus the translates can be represented by line bundles defined over \(\mathbf F_{25}\). Their linearizations are defined over that field by scaling to act as the identity at a rational ramification point. The Frobenius twist has the same properties. In the following calculations a representative on \(W\) and its twist are used on the two sides of the relative Frobenius map.

## Properness and arithmetic of the four restrictions

In the translate through zero, split the relative Frobenius test into the two characters of \(\tau\). Its invariant part is Raynaud theta on the elliptic curve, a divisor of degree four. In the other character the coefficient line is \(\mathcal O_E(-2O)\), and the Frobenius map on twisted \(H^1\) is relative Frobenius followed by multiplication by \(t^2\), from \(z^5=z t^2\).

Here is one point at which the latter map is invertible. Use \(L_E=\mathcal O_E(P-O)\) for \(P=(0,2)\). By Serre duality a vector in the dual kernel is a differential \((A+B Y)\,dx/Y\) on \(E\) with pole order at most seven at \(O\) and a zero of order at least five at \(P\), killed by Cartier after multiplication by \(t^2\). The pole bound gives \(\deg A\le3,\deg B\le2\). The vanishing gives \(A g^2+2B\equiv0\bmod x^5\), since \(Y^5\equiv 2\bmod x^5\). Put \(A=a+bx+cx^2+dx^3\) and \(K=A g^2\). The coefficients of \(x^3,x^4\) in \(K\) vanish by the degree bound on \(B\). Cartier requires the coefficients of \(x^4,x^9\) in \(t^2K\) to vanish. The first is \(c\), and then the \(x^3,x^4\) equations in \(K\) give \(b=0,\ d=-a\). The \(x^9\) coefficient in \(t^2K\) is now \(2a\). Thus \(A=B=0\), proving invertibility.

Consequently the restriction through zero is proper. By the numerical Raynaud class its degree is \(4\cdot2=8\), since the elliptic map has degree two and norm is dual to pullback. The block decomposition of the determinant gives degree four for each of the two divisors. Both are defined over \(\mathbf F_5\).

For another translate choose the two-torsion representative \(M\), with a linearization having two signs of each kind. Both eigensheaves of \(f_* M\) are lines \(\mathcal A\) of degree \(-1\), by the same evaluation formula at the branch points. Frobenius preserves the two characters. In either one its linearization on the twist is a nonzero map of bundles
\[
\mathcal A^{(1)}\ \longrightarrow\ F_{E,*}\mathcal A .
\]
This is a subbundle. Indeed the bundle on the right is stable of rank five and degree \(-1\). Its Frobenius pullback has a filtration with graded lines \(\mathcal A\otimes\Omega_E^{\otimes i}\) for \(0\le i<5\), by the powers of the diagonal ideal in \(E\times_{E^{(1)}}E\). All have the same slope \(-1\), proving semistability of the pushforward by flat pullback. Coprimality gives stability. A saturation of \(\mathcal A^{(1)}\) of larger degree would contradict stability. The quotient has rank four and degree zero, and is semistable. A positive-degree subbundle of it would pull back to a proper subbundle of \(F_{E,*}\mathcal A\) of nonnegative degree.

A semistable degree-zero bundle of rank \(m\) on an elliptic curve has a filtration by \(m\) degree-zero lines. Indeed its twist by a point has \(m\) sections by Riemann–Roch and semistability. The evaluation determinant of these sections either vanishes identically or has a zero because its degree is \(m\). A section vanishing at a point gives a degree-zero subline of the original bundle, with no saturation defect by semistability. Induct on the semistable quotient. Thus the twists having a nonzero section are supported at at most \(m\) points. Apply this to the rank-four quotient above. After twisting by a degree-zero line the other two bundles have zero \(H^0\) by negativity and semistability. Hence a kernel in \(H^1\) is detected by \(H^0\) of the quotient. Each eigensector has proper support with at most four points defined as a locus over \(\mathbf F_{25}\). The translated Raynaud divisor therefore is proper and has total degree eight, by the same numerical class calculation.

In each of the four cosets the supporting elliptic coordinates are rational over some \(\mathbf F_{25^j}\) with \(1\le j\le4\), since each Frobenius-stable sector has support of size at most four. The cubic model gives \(\#E(\mathbf F_5)=8\) and trace \(-2\). The recurrence for powers of the roots of \(X^2+2X+5\) gives
\[
\bigl(\#E(\mathbf F_{25^j})\bigr)_{j=1}^4=(32,640,15392,391680).
\]
Their prime factors form the set \(\{2,3,5,13,17,37\}\). Translation by a two-torsion representative cannot introduce another prime into the order of a character line.

## The wild part, descent, and the second leg

The abelian wild part of \(T/W\) comes from an étale isogeny of \(E\). Indeed the same involution identity makes its characters \(\tau\)-invariant. On \(\mathbf Z/5^j\) characters the norm and pullback for \(f\) split the invariants since two is invertible, and the ordinary elliptic curve has rank one in these characters. Thus the wild part is cyclic, with its formal character direction the formal completion of \(f^{(1)*}\operatorname{Pic}^0(E^{(1)})\). On each tame character in a coset, the [formal Cartier block formula](../../../Theorems/cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md) bounds its entire contribution to \(a(T)\) by the multiplicity of the restricted theta there. The tame characters give distinct line bundles. Summing uses at most eight in each of four cosets, giving \(a(T)\le32\).

For \(\ell\notin\{2,3,5,13,17,37\}\), any tame character nontrivial on \(A_\ell\) misses Raynaud theta. Tensoring by the wild pushforward preserves vanishing of the space of exact differentials, since that pushforward has a filtration with trivial quotients. The prime-to-five projector for \(A_\ell\) therefore cuts out an ordinary Prym, as its noninvariant part has zero Cartier kernel. The subgroup \(A_\ell\) is normal in the closure group because it is characteristic in \(A\).

Given a second étale map out of \(Z\), first pull it back along \(T\to Z\), keeping both actual étale legs. If the second endpoint \(Y\) has purely nonordinary Jacobian, the [isogeny descent criterion](../../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md) descends the second map to \(T/A_\ell\), since the discarded Prym is ordinary. The first leg to \(B\) is still étale, and the descended second leg is étale. Its degree over \(B\) is prime to \(\ell\), contradicting Riemann–Hurwitz if \(\ell\mid g(Y)-1\).

For \(R_{25}\) and \(R_{125}\), the genus minus one is respectively eleven and sixty-one, and the Jacobians have \(5\)-rank zero by their lower Weil bounds. For \(r\ge4\), \(R_{5^r}\) has more than \(32\) independent Cartier-killed differentials. In its basis \(x^i\,dx/y\), each index \(i\equiv0,1\bmod5\) is killed, from the three monomials of \((x^{5^r}-x)^2\); there are \(5^{r-1}+1\) such indices. Pullback would inject that kernel into the kernel on \(T\), which is impossible.
