# Proof by the two orders of the prime steps

[Statement](../../Theorems/cartier_and_spin/testing_imprimitive_tango_sextics_in_genus_two_in_characteristic_three.md). Imprimitivity in degree six gives a double and a cubic, hence solvable monodromy by the wreath product. A primitive solvable permutation group has prime power degree by its regular elementary abelian minimal normal subgroup.

## Cubic first

The [cyclic test](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md) covers the first row. A non-Galois cubic has an étale double as quadratic resolvent. Over that double take a cyclic cubic negated by the involution. Its character comes from the elliptic factor of the Jacobian since the complementary factor is from \(X\) and two is invertible. This requires an ordinary elliptic curve, and there is a unique line of such characters. Thus the cubic is the hyperelliptic source in the [elliptic construction](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). All first occurrences on its doubles are covered by the [binary](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) and [mixed](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md) tests. Indeed every new class is paired with its conjugate. If the cubic itself has a class, it already has a pair, by the elliptic construction or the [cyclic classification](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md). Pull back to any connected étale double.

## Double first

Every double is the hyperelliptic curve obtained by selecting a pair of the six marks. The [polar equations](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md) exhaust the cubics. Their Galois closure **over the double** gives a triple at degree six or twelve over \(X\). The joint cover with the opposite triple has degree six, twelve or thirty-six. The trace and its product with the triple coordinate have no common zero, and both are spanned by differences. This proves generation.

For the even monic octic \(F\) of the double, write the trace as \((u t^2+v t+w)dt/y\). Its fixed equations are
\[
           u^3=F_6u+w,\quad v^3=F_4v,\quad w^3=F_0u+F_2w.
\]
If \(u=0\) the trace comes from the elliptic curve. Otherwise \(x=w/u\) solves \((F_6+x)x^3=F_2x+F_0\) with \(F_6+x\ne0\). The same ratios are obtained by pulling the zero of each projective fixed line from \(X\) to the double. In the coordinate \(t^2=(z-a)/(z-b)\) a zero \(z_0\) gives \(x=-(z_0-a)/(z_0-b)\). For \(X\) with branch polynomial \(f\), the finite zeros solve \((f_4-z f_5)z^3=f_2z-f_1\) with \(f_4-z f_5\ne0\). Include infinity for \(f_5=0,\ f_2\ne0\). These equations follow from the two Cartier rows. Add either zero or the elliptic component, discarding a repeated zero direction. For a mixed trace one sign suffices since the deck transformation exchanges them. For the other traces it acts on the splits. The program uses the tests before moving the zeros and then the original polar equations by gcd in \(s/r\). It reconstructs both polynomial coefficients up to a common factor and checks the differential equation before counting zeros.

## The extra bridge

The curve \(C_5\) of the [triangle construction](../quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md) has a hyperelliptic model \(v^2=1+x^5\) over the algebraic closure, of key \((0,0)\) by inversion. The spans to \(H_1\) and from there to \(H_{-1}\) have degrees five and three on either side. Their fibre product is connected by coprimality, giving a common degree of fifteen. This certifies the score even though the [imprimitive sextic test](imprimitive_degree_six_and_the_first_tango_degree_in_three_rank_zero_genus_two.md) is negative.

## Hyperelliptic sources and orbit reductions

Every intervening curve below a hyperelliptic source is hyperelliptic, and the [line classification](../quotient_geometry/solvable_etale_maps_between_hyperelliptic_curves_by_prime_quartic_nine_and_sixteen_steps.md) applies to each double and cubic. Start with one of the [critical-value representatives](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md). A double puts a pair of marks at zero and infinity and takes the square roots of the other marks. To make a cubic put four marks at infinity and the roots of \(t^3+t^2+c\). This normalization is possible precisely when the elliptic double is ordinary. Use
\[
  U=s^3-cs+c^3,\quad V=(s+c)^2,\quad t=U/V,\qquad
  F(s)=(s^3+s^2+c^3)\prod_{a}(U-aV),
\]
where \(a\) ranges over the unused marks. Indeed \(t^3+t^2+c=(s^3+s^2+c^3)(dt/ds)^2\) by substitution. The map has a double pole at \(-c\), three other simple ramification points at the roots of \(U-c(s+c)\), and one unramified point above each of the four marks. Thus \(F\), including infinity, is the upper branch set.

The program uses \(P\) with coefficients cubed, and cubes the coefficients of \(F\) when testing common factors. A preliminary affine gcd with \(F''\) detects whether that is needed. Strip the common radical with the branch polynomial repeatedly. Alternating the degrees of the removed layers counts the branch roots of odd multiplicity. The remaining polynomial must be a geometric square. Each branch root contributes one distinct point, every other root two, before multiplying by the degree of the realizing cover. Infinity is handled separately.

Before constructing the upper polynomial in genus seven, use the [test at a lower branch root](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md#testing-a-branch-root-without-lifting-it) when the extracted quartic has four simple finite roots. The coefficients are given by [linear extraction](a_conic_explains_the_extra_triple_zeros_after_a_genus_two_double.md#no-second-divisor). For \(F=HG\) with \(G=t^4+g_3t^3+g_2t^2+g_1t+g_0\), at a root of \(G\) put \(D=G',\ Z=tD-g_2H\). Then \(R=Z/(HD)\) and the required test is \(Z^3+(HD-Z)HD^2=0\). Failure at all four roots excludes any descendant. All other cases still use the full binary calculation.

Enumerate the fifteen four-subsets of the six marks and the seventy four-subsets above each of fifteen doubles. Supersingular elliptic choices are skipped. The counts in the output are for labelled choices. One representative per Frobenius orbit suffices by invariance of all the tests under field automorphisms. On return to a distinguished pair the square-root coordinates transform by Frobenius, followed by inversion if the endpoints were exchanged, up to simultaneous sign. The sign itself is an automorphism above the base. This explains the second orbit reduction.

For each hyperelliptic cubic, use the [quartic norm](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md) for its mixed doubles. Each positive partition contributes at least two distinct triple-or-higher zeros on a genus-seven double. The middle coefficient certifies four distinct triple zeros. The standard check compares the line algebra to the direct test on all 210 four-and-six partitions for every cubic representative over the smallest field.

The check option enumerates all \(27\cdot15\cdot70\) hyperelliptic marked choices in the double-then-cubic step over the first field without orbit reduction. It compares possible last doubles with direct construction on test models of genera four and seven. For each representative first double it also recomputes the traces from the octic and runs the polar equations on all splits before the exclusions. The aligned pairs on hyperelliptic cubics must reproduce the binary verdict on distinct zeros.
