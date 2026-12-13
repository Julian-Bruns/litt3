# Proof by constructing two successive orthogonal complements

[Statement](../../Theorems/equations/etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md). We work on first twists, using the equivalence of étale covers under Frobenius and returning to the untwisted curve for pencils. Write \(b=g-1\) on the current level and \(E=B_1\) for the [bundle of locally exact forms](../../Definitions/theta_cartier.md), with its perfect alternating pairing valued in the canonical line \(K\) of the twist. In a parameter \(t\), the four coefficients of degrees zero through three give a fibre of \(E\). The pairing is a nonzero scalar times
\[
 a_0 b_3-a_3 b_0+3(a_1 b_2-a_2 b_1).
\]
This follows by integrating and extracting the coefficient of \(t^4\). It works on formal discs over \(k[[t^5]]\), by using coefficients in that ring.

## A degree estimate

Every subbundle \(S\subseteq E\) of rank \(r\) satisfies
\[
 5\deg S\le b\,r(r+1).
\]
Pull back by Frobenius. The diagonal filtration of \(F^*E\) has lines \(\omega^i\), \(1\le i\le4\), with higher indices subbundles, using the functions-modulo-fifths description. The indices occurring for \(F^*S\) are \(1,\ldots,r\). Indeed in the generic tensor algebra modulo constants the derivative in the left factor preserves the pulled-back subspace. It lowers each leading order \(i>1\) in \(1\otimes t-t\otimes1\) by one, with nonzero coefficient. Summing the resulting degree bounds proves the estimate.

We repeatedly use the [strict quotient bound](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). If a bundle \(G\) satisfies that bound after twisting down by a finite divisor \(Z\), we can pass to an étale level, realize prescribed values modulo \(Z\) on all sheets, and vary freely in each fibre outside \(Z\). Indeed kill \(H^1(G(-Z))\) on pullback and achieve global generation of the pulled-back kernel. With a strict margin we can also vary any fixed number of jets at each point outside \(Z\). First pass to a level multiplying the margin sufficiently, then apply interpolation to the pulled-back kernel at the required length at any point. Openness of jet generation and properness give the assertion everywhere on one further level by finitely many choices and common refinement. These properties persist on further étale levels.

## Constructing the pair

First separate the prescribed points on a finite level. Take \(Z\) on its twist long enough to encode all the prescribed germs to the requested precision, extending the jets using the given germs. We can take \(n=\deg Z\) arbitrarily small compared with \(b\) by first increasing this level and marking only the specified points. Choose an effective divisor \(D\) away from \(Z\) of degree \(d\) with
\[
 3n<d,\qquad d+n<b/4 .
\]
In what follows pull back both divisors on every sheet and scale \(d,n,b\) together.

1. Construct a line subbundle \(A=\mathcal O(D)\subset E\) orthogonal to the prescribed \(\beta\) along \(Z\). Choose a local nonvanishing vector in that orthogonal complement there. The stable bundle \(E(-D-Z)\) has slope \(b-d-n>3b/4\), so we may realize the prescribed inclusion after an étale change. A general such section is nowhere zero since off \(Z\) vanishing costs four conditions at a point.

2. Construct \(\beta\) in \(A^\perp\). This bundle has rank three and degree \(2b+d\). For a quotient of rank \(s=1,2\) its kernel has rank \(3-s\) and degree strictly below \((3-s)b\) by stability of \(E\). Thus \(A^\perp(-Z)\) satisfies the strict bound in every rank. Interpolate \(\beta\) along \(Z\) and take it nowhere zero as a bundle section. Off \(Z\) it can have only simple zeros as a differential. Indeed vanishing of the first two coefficients in the four-dimensional fibre costs two conditions on \(A^\perp\) at a general point, since the degree-zero coefficient of \(A\) is generically nonzero. This last fact is generic evaluation of a nonzero rational exact form. At the finitely many exceptions the cost is still at least one. The dimension count applies since vanishing to order two is tested by those two coefficients.

3. Now \(G=\beta^\perp\) has rank three and degree \(2b\), exactly on the boundary of the strict bound. **Use the positive line \(A\subset G\)**. The quotient \(G/A\) has rank two and degree \(2b-d\). Every line quotient of it has degree at least \(4b/5\), by applying the degree estimate to the rank-two kernel in \(G\). Thus both \(A(-Z)\) and \((G/A)(-Z)\) satisfy the strict bound with a positive margin. The same interpolation and generation conclusions follow for \(G\). Indeed first lift sections of the quotient after killing the first cohomology of the subline, including for the twisted bundles. To generate a jet one can correct the lifted jet in the subline. For cohomology first kill the image in the quotient and then the lift from the subline.

Choose \(\alpha\) in \(G\) with the given jets. Off \(Z\), dependence on \(\beta\) in a fibre costs two conditions, and hence can be avoided everywhere. At the finitely many zeros of \(\beta\) off \(Z\), where its first-order coefficient is nonzero, the pairing shows that the constant coefficient of \(\alpha\) is free. Avoid zero there. The input conditions now hold globally.

## The output and ramification

At a zero of \(w\), a constant basis change makes the two forms start with orders zero and at least two. If the latter order were at least three, isotropy would force its third coefficient to vanish as well, contradicting independence. Thus the order is two and \(w\) has a simple zero. By the [trilinear calculation](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md) the tensors
\[
 T(\alpha,\beta;\alpha)=\gamma^5,\qquad
 T(\alpha,\beta;\beta)=\delta^5
\]
define regular output forms and give the identity of the statement. The outputs have no common zero. Away from the zeros of \(w\) use the identity, and at one of its simple zeros the formula for \(T\) gives the input pair times \(-2w'\) in local coefficients. Hence both pencils have degree \(2b\). Constancy of either ratio would contradict basepoint freeness. The determinant identity gives the asserted coincidence divisor.

Here are details for the optional genericity of \(y\). Arrange generation of length-three jets for the varying section \(\alpha\) of \(G\) away from \(Z\), in the twist coordinate \(t^5\). The two output coefficients are algebraic functions of the coefficients of \(\alpha\) in an exact-form frame on the twist, with \(\beta\) fixed. Equivalently compute the fifth powers and read them in \(k[[t^5]]\). The differential of the map to their projective ratio is onto at each allowed value. When \(\delta\ne0\), adding \(u^5\beta\) to \(\alpha\) adds \(u\delta\) to \(\gamma\) and fixes \(\delta\). If \(\delta=0\) then \(\beta\) cannot vanish there, since at a simple zero of \(\beta\) we have \(\delta^5=\beta' w\ne0\). When \(\beta\) is a unit the coefficient of degree two of \(\alpha\) is free in \(G\), with the third determined by the pairing. That second coefficient has nonzero multiplier in \(\delta^5=\beta' w-2\beta w'\). This proves the claim, also in the twist coordinates by raising the displayed changes to fifth powers. Consequently the first and second jet coefficients of \(y\) can be varied successively with the fibre value held fixed. Higher ramification of \(y\) costs two conditions. Simultaneous ramification also costs two, since \(w=0\) costs one condition on the fibre value when \(\beta\) is a unit and is impossible at its simple zeros. Thus a general choice gives the assertion, including separability.

## Recognizing coincidence of the pencils

A regular differential \(\eta\) belongs to \(\langle\alpha,\beta\rangle\) precisely when its first jet at each zero of \(w\) lies on the line of their first jets. Indeed the coefficients expressing its first jet in this basis away from the zeros are ratios of Wronskians with denominator \(w\). The condition makes both regular everywhere by simplicity of the zeros. Thus they are constants. Applying this to \(\gamma,\delta\) proves the local test. Equality of the pencils gives an actual finite étale map by the [Bolza criterion](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Conversely the canonical pencil on Bolza has the required input properties. Its Wronskian has six simple zeros, so the two forms are independent in every exact-form fibre by the same order test, and the cubic equations imply isotropy. These conditions persist on étale pullback.
