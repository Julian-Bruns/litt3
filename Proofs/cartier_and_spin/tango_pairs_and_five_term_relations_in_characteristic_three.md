# Proof using the logarithmic derivative and its first derivative

[Statement](../../Theorems/cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md). In a separating coordinate \(u\), write \(\alpha_i=v_i\,du\) and \(A_i=v_i'/v_i\). Exactness gives \(v_i''=0\), hence \(A_i'=-A_i^2\). A change of frame translates the logarithmic derivatives by the same form. Their differences are regular since the ratios have triple orders, and determine the differences of classes since the kernel of differentiation is the cube subfield.

## Pairs

For a distinct pair the coefficient \(A_1-A_2\) has only triple zero orders. Indeed locally take \(u\) a parameter and make the \(v_i\) units by cube factors. The numerator \(v_1'v_2-v_2'v_1\) has zero derivative. Moreover the difference determines the sum
\[
                     A_1+A_2=-(A_1-A_2)'/(A_1-A_2).
\]
Thus the pair is unique. Conversely a Cartier-fixed form is logarithmic by the Cartier criterion. For regular \(h=dx/x\), the divisor of \(x\) is triple. When the divisor of \(h\) is also triple, \(h/x\) and \(xh\) are exact with triple orders, and their logarithmic difference is \(h\). This proves the bijection and count. An affine dependence with three distinct entries would equate two successive differences since the characteristic is three. One with four nonzero coefficients would equate two disjoint differences.

## The first possible dependence

For five entries the coefficients have to be \(1,1,1,1,-1\) up to permutation and sign. Write \(a_i=(A_i-A_5)du\) for \(1\le i\le4\). The relation and its derivative give \(\sum a_i=\sum a_i^2=0\). Normalizing by \(s=a_1\) and putting \(t=(a_2-a_3)/s\), these two identities give
\[
             (a_1,a_2,a_3,a_4)=s(1,(t+1)^2,(t-1)^2,t^2).
\]
The ratio \(t\) separates, since Cartier fixes \(s,t s\) and a cube ratio would be in \(\mathbf F_3\), forcing a zero entry. The [Cartier reconstruction](projective_images_of_generating_cartier_fixed_systems_by_frobenius_descent.md#prime-field-rational-normal-curve) uses only rational forms to recover the scalar. Hence \(s=\pm dt/(t^3-t)\) even with common zeros. By the pair result all four forms have triple divisors. Their ratios give triple divisors of \(t-a\) for all three finite values, and then \(dt\) also has triple divisor.

Put \(f=t^3-t\). Conversely, for such a \(t\), all five displayed classes are defined. They are exact since the coefficients are linear in \(t\) over the cubes. Subtracting \([f\,dt]\) from the other four gives precisely the displayed four forms with \(s=dt/f\). They are distinct and nonzero, and their sum is zero. The negative sign for \(s\) in the reconstruction would reverse all four ordered pairs by uniqueness, leaving no shared second member. Thus every relation has the stated form.

The four differences span \(s,t s,t^2 s\). The prime-field rational normal curve criterion gives the generating assertion in both directions. Indeed for any such map the four fibres have indices divisible by three, and \(\operatorname{div}(dt)\) has triple orders since its coefficients are the differents less twice the pole orders. Differentiation identifies the canonical line with the pullback of \(\mathcal O(2)\), proving the degree. Existence follows from the [logarithmic pullback construction](../quotient_geometry/tame_covers/realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md). Classes remain distinct, and generating differences stay generating, under étale pullback.
