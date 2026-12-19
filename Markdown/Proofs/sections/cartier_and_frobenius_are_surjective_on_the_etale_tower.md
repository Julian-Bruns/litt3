# Proof by killing cohomology of the Cartier kernels

[Statement](../../Theorems/sections/cartier_and_frobenius_are_surjective_on_the_etale_tower.md).

## Semistability with coefficients

At one Frobenius step write \(U=F^*E\), assumed semistable. Pull back a subbundle of \(F_*U\) and filter by the diagonal ideal. In the graded factors \(U\otimes\omega^i,\ 0\le i<p\), the ranks obtained are nonincreasing in \(i\) by differentiating on the first factor at the generic point. A leading term of order \(i>0\) gives one of order \(i-1\) with factor \(-i\) in a separating parameter. This proves semistability of \(F_*U\) by bounding the weighted mean index by \((p-1)/2\). The same proof applies to any semistable \(U\).

For a subbundle of \(B_1\otimes E\), take its preimage in \(F_*F^*E\). On pullback the included \(F^*E\) maps isomorphically to grade zero. The remaining grades \(1\le i<p\) therefore filter the pulled-back subbundle itself, with nonincreasing ranks. Their mean index is at most \(p/2\), giving the slope bound \(\mu(E)+g-1\) after division by \(p\). This is the actual slope by Riemann–Roch. At higher steps the filtration of \(B_a\) has factors the successive Frobenius pushforwards of the one-step bundles. Tensor by \(E\) and use the projection formula. Intermediate pullbacks are semistable since the last one is. The one-step calculation and preservation of semistability by pushforward give semistable factors of the same asserted slope. Dualize the result for \(E^\vee\) and twist by the canonical line for the other bundle.

## Lifting and interpolation

The [strict quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) applies to both bundles after twisting down by a divisor of degree \(d\) by the displayed inequality, with the stated uniformity and avoidance. All constructions commute with étale base change. Tensor the sequence
\[
  0\to\mathcal O\to F_*\mathcal O_X\to B_a\to0
\]
and its canonical dual by \(E\). The first sequence identifies the obstruction to Frobenius lifting in first cohomology with a class in \(H^1(B_a\otimes E)\). In the second the map \(F_*\omega_X\to\omega_{X^{(a)}}\) is iterated Cartier. To prescribe jets, choose compatible local lifts. Their differences lie in the dual kernel tensored with \(E\) and twisted down by the indicated divisor. Kill the first cohomology map for this bundle. This proves both uniform statements.

For the extra jets let \(K=B_a^\vee\otimes\omega\otimes E\). After matching the base prescriptions, the required correction is a section of the pullback of \(K(-D)\) restricted to \(Z\), even when the supports overlap. Indeed iterated Cartier is a vector bundle surjection, so its kernel commutes with both restrictions. Use the same quotient bound with length \(n\) to extend this correction on the final Galois cover. For slope zero take \(d=0\) and let \(n\) grow. Evaluation gives at least \(n(q-1)r\) sections for each of the two bundles. For inverse-limit points first separate them on a finite level.

## Scalar differentials and the two limits

For \(a=1\), the kernel on forms is the bundle of locally exact forms, whose global sections are exact in the function field. Take the uniform cover for \(E=\mathcal O,d=0,n=2\). In odd characteristic the constant and linear coefficients of an exact differential at each point are independent. In characteristic two the coefficients of orders zero and two are independent and all odd terms vanish. Thus excess vanishing imposes two conditions at a varying point, so a general section avoids it.

The kernel on forms has infinite dimension by jet interpolation. The Frobenius kernel at a fixed level is identified with \(H^0(B_1)\) by the first sequence since constants map onto constants. It injects on further levels, and \(B_1\) is identified with locally exact forms by differentiation. All spaces in question have at most countable dimension since the étale fundamental group of a proper smooth curve is topologically finitely generated, so there are only countably many pointed finite étale levels. On \(H^1(\mathcal O)\) the Frobenius-stable part at each level disappears in the limit by the [degree-zero criterion](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), leaving local nilpotence. On \(H^0(\omega)\) the decomposition at each level into the stable and nilpotent parts for Cartier is functorial. The stable part in the limit has a basis of fixed forms by semilinear algebra. Its dimension is infinite by the ordinary Pryms of unbounded dimension used in the [line theorem](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). Finally each locally nilpotent part has a surjective operator and is a direct sum of infinite chains. Lift a basis of the kernel successively. These lifts form a basis by induction on the power killing a vector, which proves independence of the curve.
