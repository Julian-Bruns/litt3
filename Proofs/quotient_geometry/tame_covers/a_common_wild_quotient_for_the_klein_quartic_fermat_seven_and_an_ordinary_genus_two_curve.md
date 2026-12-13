# Proof by the two degree-seven quotients

[Statement](../../../Theorems/quotient_geometry/tame_covers/a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md). Start with the [genus-three model at \(a=1\)](matching_all_alternating_group_poles_for_a_family_of_ordinary_genus_three_curves_in_characteristic_two.md) and set \(x=w,\ y=w^2+1/z\). Then \(x^2+y=1/z,\ y^2+x=z\). Thus the equation is \((x^2+y)(y^2+x)=1\). Fix a primitive cube root \(\zeta\). In the coordinates
\[
                 X=x+y,\qquad Y=\zeta x+\zeta^2 y,\qquad Z=1
\]
one has \(xy=X^2+XY+Y^2,\ x^3+y^3=XY(X+Y)\). This gives the stated plane quartic. It is smooth since its normalization has genus three.

## The linear group

Write \(Q=X^2+Y^2+Z^2+XY+YZ+ZX\). The equation \(Q^2+XYZ(X+Y+Z)=0\) is preserved by permutations and \(X\mapsto X+Y\), hence by the full group of order 168. In an eigenbasis for a generator of order seven, the eigenvalues can be taken to be \(\rho,\rho^2,\rho^4\) for \(\rho\) a primitive seventh root. The invariant quartic monomials then give the three cyclic terms of Klein's equation, with nonzero coefficients by smoothness.

The stabilizer of the line \(Z=0\) is the \(S_4\) of the previous model over \(J=z^3+z^{-3}\). Indeed translations by \(c\in\mathbf F_4\) in \(x\) and \(c^2\) in \(y\), the scaling by \((\zeta,\zeta^2)\), and the interchange of \(x,y\) preserve \(J\) and give the 24 affine transformations over \(\mathbf F_2\) in the new coordinates.

On each of the seven prime-field lines there are two geometric points of the quartic, as seen on \(Z=0\). They are distinct across the lines since there is no prime-field point. They form one orbit, with stabilizer \(A_4\) already in the line stabilizer. The different exponent is 14, by the tower of tame degree three and weak four-group. On the \(J\)-line these fourteen points lie over infinity and zero. For the latter, \(z^3=1\) gives \(w\in\mathbf F_4\), and each point with coordinates in \(\mathbf F_4\) lies on a prime-field line.

The three eigenpoints of each order-seven subgroup lie on the quartic since the polynomial is invariant of degree four. Their coordinates in an \(\mathbf F_8\)-representative span \(\mathbf F_8\) over \(\mathbf F_2\), by irreducibility of the order-seven action. Hence a stabilizing matrix is determined by its eigenvalue and has only seven possibilities. There are eight such subgroups, by the order 21 of the normalizer (multiplication and field automorphisms of \(\mathbf F_8\)). This gives one orbit of 24 points. They have \(Z\ne0\). In the affine chart the original \(x,y\) are interchanged by eighth powering, so \(z^8=1/z\). The case \(z^3=1\) was already excluded, hence \(J=1\).

The quotient is rational since the map factors through the \(J\)-line. The contributions \(14\cdot14+24\cdot6=340\) exhaust Riemann–Hurwitz. The degree-seven map from that line has one zero at \(1\) of order seven and poles of orders six and one at zero and infinity. Normalize
\[
                          R=(J+1)^7/J^6.
\]
At \(J=\infty\) the difference \(R-J\) is regular. A cube root of \(R\) thus differs from a suitable cube root of \(J\) by a regular term, which does not affect the additive extension. This proves the local description.

## The common source

On the genus-five compositum of the previous theorem write \(L=r^4+r=z+1/z=t^2+t\), with \(r,t\) its coordinates for \(C_1,H\). Then
\[
              I=(L+1)^3/L^2,\qquad J=L^3+L,\qquad
              \frac{(I+1)^7}{I^4}
                =\frac{(L^3+L+1)^7}{L^6(L+1)^{12}}
                =\frac{(J+1)^7}{J^6}.
\]
It follows that \(H\) has exactly the same completed fields over \(R\), since both legs from this source are étale.

On \(B\) quotient by any subgroup of order seven. It has three fixed points, so the quotient has genus zero and the three indices are seven. Use this new line with the branch points at \(0,1,\infty\). The full abelian seventh-root cover of the three marks is Fermat seven, obtained by adjoining seventh roots of the parameter and its translate by one. Every cyclic degree-seven cover branched only there is a subfield by Kummer theory, since the line has trivial degree-zero Picard group. In particular Fermat maps to \(B,C_7\) by étale maps of degree seven. Its degree-seven map to \(B\) and the genus-five double over \(B\) have connected fibre product by coprimality. This is the claimed simultaneous source. Over \(R\) the map from \(C_7\) uses the same line as the order-seven quotient of \(B\).

For clarity, matching the completed fields over \(R\) gives an atlas of \([B/\mathrm{GL}_3(\mathbf F_2)]\). The normalization of the base change by the Galois cover \(B\) is a torsor over the curve in question, with equivariant étale map to \(B\). This also proves sufficiency of the first tower test. For the second normalize with \(C_7\) instead, using uniqueness of tame completed extensions of index seven. Conversely a common finite étale source with \(B\) gives both maps by composition.
