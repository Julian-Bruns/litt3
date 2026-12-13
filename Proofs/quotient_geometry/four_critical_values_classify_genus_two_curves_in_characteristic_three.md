# Proof by normalizing the critical quartic

[Statement](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md). With \(\ell=(1,x)\), let
\[
          L=\begin{pmatrix}f_2&f_1\\ f_5&f_4\end{pmatrix}.
\]
In the basis \((1,x)dx/y\), Cartier on columns is \(c\mapsto (Lc)^{[1/3]}\) by extracting powers two modulo three. Hence ordinariness means \(\det L=M\ne0\). Also
\[
        f'=f_1+f_4 x^3-x(f_2+f_5 x^3)
\]
is the determinant of the rows \(\ell,\ell^{[3]}L\).

## Ordinary curves

Under \(f(x)=c(\gamma x+\delta)^6 g((\alpha x+\beta)/(\gamma x+\delta))\) with determinant \(d=\alpha\delta-\beta\gamma\), the quartic gains the factor \(cd(\gamma x+\delta)^4\). Thus \(L_f=cd\,U^{[3]}L_g U^{-1}\), where \(\ell U=(\gamma x+\delta,\alpha x+\beta)\), by the two-row formula and injectivity of \(L\mapsto f'\). Hence \(M_f=c^2 d^6 M_g\). At a critical point the second derivative gains the factor \(cd^2(\gamma x+\delta)^2\). These factors cancel in the displayed invariant.

Choose a Cartier-fixed basis. As in the [genus-two equation](../cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md), this gives \(L=1\) and
\[
             f(x)=(1+x^2)(1+x^4)+Q(1,x)^3 .
\]
Thus the critical points are the four prime-field points, and the values are as claimed. Evaluation of a quadratic at their prime-field representatives is injective with image the hyperplane of sum zero. Cubing preserves that hyperplane. Therefore any four nonzero values of sum one give a unique smooth model in this frame, since squarefreeness just excludes zero critical values. The group \(\operatorname{PGL}_2(\mathbf F_3)\) acts by all 24 permutations and preserves the normalization. Every isomorphism respects the critical sets and so induces one such permutation. This proves classification and the stabilizer claim.

For computation, take multiplication by \(M f/(f_2+f_5 x^3)^3\) modulo \(f'\). The characteristic polynomial counts the values at finite critical points once each. If \(f_5=0\), append the factor for \(M f_6/f_4^3\) at infinity.

## The other ranks

If \(M=0\), then \(L\) has rank one since otherwise the sextic is a cube. The quartic is a product of a cube of a linear form and a linear form. Moving the triple point to infinity gives \(f_4=f_5=0\). The three-rank is then one if \(f_2\ne0\), zero otherwise, by the stable rank of Cartier.

In the first case move the simple point to zero. Then \(ACD\ne0\) by the critical set and smoothness. The remaining transformations scale \(x\) and the whole polynomial. Set \(C=D=1\), leaving only a possible sign on \(B\). The recorded invariants are now \(A,B^2\). In the second case \(AC\ne0\), and translating \(x\) by \((B/A)^{1/3}\) removes the cubic term. The remaining scalings normalize \(A=C=1\), leaving the new constant up to fifth roots of unity. This proves the assertions including the stabilizers and counts. All multiple critical points are rational over the perfect coefficient field, so the formulas need no extension.

## Reconstructing ordinary models

The normalized critical configuration is the prime-field four-set with projective stabilizer \(S_4\). For any permutation of it, Lang's theorem supplies a projective change making Frobenius act by that permutation. The new critical quartic has a rational representative, and every binary quartic occurring this way has zero middle coefficient by the determinant formula. Thus we can precompute one derivative \(W\) per cycle type by varying \(f_1,f_2,f_4,f_5\) with \(M\ne0\).

Treat repeated critical values as separate entries, repeating the Frobenius cycles of the irreducible factors. Match the four entries equivariantly to the roots of the corresponding \(W\). The free part of the sextic is \(f_0+f_3x^3+f_6x^6\). Any three required values determine it by invertible quadratic interpolation in \(x^3\), with the usual leading coefficient at infinity. The fourth value follows from the sum-one identity, which holds even before asserting smoothness by the normalized-frame calculation. Uniqueness forces descent to the coefficient field. All values are nonzero, so the resulting sextic is squarefree.

## Counting rational models

Let \(G=\operatorname{PGL}_2\), let \(S\) be one geometric configuration, and let \(A\) be its finite stabilizer. If its orbit is stable under \(q\)-Frobenius \(F\), there are \(|A|\) elements \(u\) with \(uF(S)=S\). For each, the equation \(g^{-1}F(g)=u\) has exactly \(|G(\mathbf F_q)|\) solutions by Lang's theorem. The configurations \(gS\) are precisely the rational configurations in the orbit, each counted \(|A|\) times. Thus each stable orbit contributes \(q(q^2-1)\) configurations. The total is \(q^n-q^{n-2}\), by the squarefree count on the affine line in degrees \(n,n-1\). This proves the probability.
