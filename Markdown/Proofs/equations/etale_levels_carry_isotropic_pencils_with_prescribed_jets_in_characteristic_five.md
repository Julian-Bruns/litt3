# Proof by constructing two successive orthogonal complements

[Statement](../../Theorems/equations/etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md). We work on first twists, using the equivalence of étale covers under Frobenius and returning to the untwisted curve for pencils. Write \(b=g-1\) on the current level and \(E=B_1\) for the [bundle of locally exact forms](../../Definitions/theta_cartier.md), with its perfect alternating pairing valued in the canonical line \(K\) of the twist. In a parameter \(t\), the four coefficients of degrees zero through three give a fibre of \(E\). The pairing is a nonzero scalar times
\[
 a_0 b_3-a_3 b_0+3(a_1 b_2-a_2 b_1).
\]
This follows by integrating and extracting the coefficient of \(t^4\). It works on formal discs over \(k[[t^5]]\), by using coefficients in that ring.

## A degree estimate

For a line \(L\subset E\) and a rank-two subbundle \(S\subset E\),
\[
                  5\deg L\le 2b,\qquad 5\deg S\le6b .
\]
Indeed evaluation gives a nonzero map \(F^*L\to\omega\), and the Wronskian gives \(F^*\det S\to\omega^3\). The latter is nonzero since the ratio of two generic basis elements is not a fifth power. Together with \(E^\vee=E K^{-1}\) these estimates also give stability.

We use [uniform interpolation](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). A bundle satisfying the strict quotient bound after subtracting \(Z\) realizes data along \(Z\) on all sheets of a suitable étale cover. The variations vanishing along the pulled-back \(Z\) separate any fixed length on the **final level** off that divisor. The same holds for extensions of such bundles, since their twists admit filtrations by positive lines on a common preliminary level, by the first step of that proof. At each application take the level Galois over \(X\), including conjugates of preliminary covers before separating jets. Solvable steps and their conjugates suffice when no initial separation of marked points is needed.

## Constructing the pair

First separate the prescribed points on a finite level. Take \(Z\) on its twist long enough to encode all the prescribed germs to the requested precision, extending the jets using the given germs. We can take \(n=\deg Z\) arbitrarily small compared with \(b\) by first increasing this level and marking only the specified points. Choose an effective divisor \(D\) away from \(Z\) of degree \(d\) with
\[
 3n<d,\qquad d+n<b/4 .
\]
In what follows pull back both divisors on every sheet and scale \(d,n,b\) together.

1. Construct a line subbundle \(A=\mathcal O(D)\subset E\) orthogonal to the prescribed \(\beta\) along \(Z\). Choose a local nonvanishing vector in that orthogonal complement there. The stable bundle \(E(-D-Z)\) has slope \(b-d-n>3b/4\), so we may realize the prescribed inclusion after an étale change. A general such section is nowhere zero since off \(Z\) vanishing costs four conditions at a point.

2. Construct \(\beta\) in \(A^\perp\). This bundle has rank three and degree \(2b+d\). For a quotient of rank \(s=1,2\) its kernel has rank \(3-s\) and degree strictly below \((3-s)b\) by stability of \(E\). Thus \(A^\perp(-Z)\) satisfies the strict bound in every rank. Interpolate \(\beta\) along \(Z\) and take it nowhere zero as a bundle section. Off \(Z\) it can have only simple zeros as a differential. Indeed vanishing of the first two coefficients in the four-dimensional fibre costs two conditions on \(A^\perp\) at a general point, since the degree-zero coefficient of \(A\) is generically nonzero. This last fact is generic evaluation of a nonzero rational exact form. At the finitely many exceptions the cost is still at least one. The dimension count applies since vanishing to order two is tested by those two coefficients.

3. Now \(G=\beta^\perp\) has rank three and degree \(2b\), exactly on the boundary of the strict bound. **Use the positive line \(A\subset G\)**. The quotient \(G/A\) has rank two and degree \(2b-d\). Every line quotient of it has degree at least \(4b/5\), by applying the degree estimate to the rank-two kernel in \(G\). Thus both \(A(-Z)\) and \((G/A)(-Z)\) satisfy the strict bound. Apply the extension case to \(G(-Z)\), asking for length six.

Choose \(\alpha\) in \(G\) with the given jets. Off \(Z\), dependence on \(\beta\) in a fibre costs two conditions, and hence can be avoided everywhere. At the finitely many zeros of \(\beta\) off \(Z\), where its first-order coefficient is nonzero, the pairing shows that the constant coefficient of \(\alpha\) is free. Avoid zero there. The input conditions now hold globally.

## The output and ramification

At a zero of \(w\), a constant basis change makes the two forms start with orders zero and at least two. If the latter order were at least three, isotropy would force its third coefficient to vanish as well, contradicting independence. Thus the order is two and \(w\) has a simple zero. By the [trilinear calculation](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md) the tensors
\[
 T(\alpha,\beta;\alpha)=\gamma^5,\qquad
 T(\alpha,\beta;\beta)=\delta^5
\]
define regular output forms and give the identity of the statement. The outputs have no common zero. Away from the zeros of \(w\) use the identity, and at one of its simple zeros the formula for \(T\) gives the input pair times \(-2w'\) in local coefficients. Hence both pencils have degree \(2b\). Constancy of either ratio would contradict basepoint freeness. The determinant identity gives the asserted coincidence divisor.

## Separating branch values

Vary \(\alpha\) with \(\beta\) fixed. Away from the prescribed fibres at a unit of \(\beta\), the value and first derivative of \(1/x\) are independent parameters, since the first two coefficients of \(\alpha\) are free in \(G\). Zeros of \(\beta\) there are simple and unramified for \(x\).

For \(y\) work in the twist coordinate \(t^5\), reading the outputs as \(\gamma^5,\delta^5\). Their projective ratio has surjective differential as a function of the input fibre. When \(\delta\ne0\), adding \(u^5\beta\) to \(\alpha\) adds \(u^5\delta^5\) to \(\gamma^5\) and fixes \(\delta^5\). When \(\delta=0\), \(\beta\) is a unit since at a simple zero of \(\beta\) we have \(\delta^5=\beta' w\ne0\). Now the degree-two coefficient of \(\alpha\) is free, the pairing determining the third. It has nonzero multiplier in \(\delta^5=\beta' w-2\beta w'\). Thus after the fibre value is fixed the first and second derivatives of \(y\) can be varied successively by the next two twist coefficients.

Consequently higher ramification of \(y\) and simultaneous ramification each cost two conditions at one point. Ramification with prescribed value also costs two for either pencil. At two distinct points, ramification at each with equal branch values costs three, for any choice of pencils, by independent length-three interpolation at both points. These incidence loci miss a general section since the points vary in dimension one and two respectively. Include the finitely many marked values among the forbidden values, extending prescribed jets first to fix both outputs there. The derivative calculation also ensures separability off the marks.

Without marks each branch inertia acts by one transposition. They and their conjugates generate monodromy since the projective line has no nontrivial connected étale cover. A transitive group generated by transpositions is symmetric, by connectivity of the graph of those transpositions.

## Recognizing coincidence of the pencils

A regular differential \(\eta\) belongs to \(\langle\alpha,\beta\rangle\) precisely when its first jet at each zero of \(w\) lies on the line of their first jets. Indeed the coefficients expressing its first jet in this basis away from the zeros are ratios of Wronskians with denominator \(w\). The condition makes both regular everywhere by simplicity of the zeros. Thus they are constants. Applying this to \(\gamma,\delta\) proves the local test. Equality of the pencils gives an actual finite étale map by the [Bolza criterion](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Conversely the canonical pencil on Bolza has the required input properties. Its Wronskian has six simple zeros, so the two forms are independent in every exact-form fibre by the same order test, and the cubic equations imply isotropy. These conditions persist on étale pullback.
