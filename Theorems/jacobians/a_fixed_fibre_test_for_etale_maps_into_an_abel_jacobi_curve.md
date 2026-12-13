# A fixed fibre test for étale maps into an Abel–Jacobi curve

Let \(X,Y\) be smooth projective connected hyperbolic curves over an algebraically closed field. Write \(b_Z=g_Z-1\), embed \(Y\) in \(J_Y\) by an Abel map \(j\), and use a theta divisor \(\Theta\) for the canonical polarization. Fix
\[
           c=\frac{g_Y b_X}{b_Y},\qquad s=\lfloor c\rfloor+1.
\]
Choose **any** effective divisor \(S\) of degree \(s\) on \(X\), for example \(s\) distinct points or one point of length \(s\).

For every connected finite étale \(f:C\to X\) of degree \(d\), take a homomorphism \(u:J_C\to J_Y\) and a translate \(v:C\to J_Y\) of its composite with an Abel map. Put
\[
                 h_X(u)=\deg_C v^*\Theta/d .
\]
Require \(h_X(u)=c\) and \(dv\ne0\) generically. Then the following are equivalent.

* \(v=jg\) for a finite étale \(g:C\to Y\).
* \(v\) sends \(f^*S\) into \(j(Y)\) as schemes.
* The part of \(f^*S\) sent into \(j(Y)\) has length **strictly greater than** \(cd\).

Thus failure has a gap independent of degree. With one point of length \(s\), the jets through order \(s-1\) on its entire fibre suffice. In this version the differential condition can be replaced by a nonzero first derivative on at least one of the tested branches.

## One set with a fundamental group action

Run over pointed connected finite étale covers of \(X\) and form
\[
     L_X(Y)=\varinjlim_C \operatorname{Hom}(J_C,J_Y)
\]
using precomposition with norm. The height is a positive definite quadratic form, and the geometric fundamental group \(\Pi_X\) acts by isometries. Take the elements of height \(c\) with nonzero differential passing the test **for some translate**. These conditions are unchanged on refinement.

The orbits of this subset are in bijection with [jointly minimal spans](../../Definitions/correspondences.md) from \(X\) to \(Y\). Each orbit size is the degree over \(X\). The translate giving the map is unique once the Abel maps are fixed. In particular the least orbit size, with empty minimum \(+\infty\), is [the least common degree over \(X\)](../quotient_geometry/least_genus_and_the_order_of_common_etale_covers.md).

This is a test of a proposed homomorphism on any level. The bound on the test divisor is independent of the level. It gives no cutoff for the levels to be searched.

[Proof](../../Proofs/jacobians/a_fixed_fibre_test_for_etale_maps_into_an_abel_jacobi_curve.md) · [Realizing the orbits by irreducible representations](../quotient_geometry/one_character_separates_all_etale_correspondences_and_their_refinements.md)
