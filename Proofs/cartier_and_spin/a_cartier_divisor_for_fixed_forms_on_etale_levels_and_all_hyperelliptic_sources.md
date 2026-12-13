# Proof by extracting a root of the Cartier ratio

[Statement](../../Theorems/cartier_and_spin/a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md). The root line is \(\mathcal O(A)\). Conversely choose a rational section of the root, take its \(p\)-th power and include into \(\omega_X\). Changing the isomorphism contributes only a constant. Cartier locally keeps exponents \(pj+p-1\) and replaces them by \(j\), so its order is at least \(A_P\). Multiplying by \(u^p\) adds \(\operatorname{div}u\) both to \(A\) and to \(\operatorname{div}(\mathcal C\alpha)\). The construction is natural for étale maps.

On a realizing level we must have \(h=z^p\alpha\), suppressing pullbacks. The fixedness equation is exactly \(z^{p-1}=\mathcal C\alpha/\alpha\). The ratio has divisor \((p-1)(D_\alpha-A)\). Thus étaleness forces integrality, and the divisor of \(h\) forces effectivity. Conversely integrality gives an étale Kummer cover, since units have roots in the completed local rings. The same equation proves existence, factorization, and uniqueness up to \(\mathbf F_p^*\).

## The invariant class

An étale map from a hyperelliptic curve \(Y\) to \(X\) intertwines the involutions. The hyperelliptic coordinate downstairs is a ratio of regular differentials, hence invariant after pullback. The involution upstairs cannot induce the identity on \(X\), since that would give a nonconstant map from the line to \(X\). On \(Y\) every regular differential is anti-invariant. This forces the remainder to be invariant also on \(X\) by surjectivity.

For invariant \(R\), the classes form a nonempty torsor under \(\operatorname{Pic}^0(X)[p](k)\) by the degree condition and surjectivity of multiplication by \(p\). The involution acts by inversion on this group. As \(p\) is odd, the affine involution has one fixed point. Its pullback is therefore the unique invariant class on \(Y\). This proves the claimed exhaustiveness.

Write the invariant representative as \(a(x)\,dx/y\). Indeed at each branch root use an order of \(a\) congruent to \(R_P/2\bmod p\), and at all unbranched fibres use the common remainder. The last order at infinity follows by the degree condition, using reciprocal coordinates for \(dx/y\). Thus the ratio \(r=\mathcal C\alpha/\alpha\) is on the line. Étaleness says that every order of \(r\) on the line is divisible by \(m=(p-1)/2\), and away from the branch set by \(2m\). Hence \(r=s^m\) for a rational function \(s\) on the line. A component just adjoins \(\sqrt s\), after a constant adjustment. The odd orders of \(s\) give the first part of the partition. Empty or full gives degree one, since the base curve already adjoins \(\sqrt f\).

In the nontrivial case the realizing double is the compositum of the two double lines branched at the two parts. It is hyperelliptic if either double line is rational. Conversely on any hyperelliptic realizing source the involution takes \(\sqrt s\) to \(\pm\sqrt s\) and \(y\) to \(-y\). Thus either \(\sqrt s\) or \(y\sqrt s\) descends to its rational quotient. One of the two double lines is rational, which forces a part of size two.

## Binary test

For \(R=0\) take \(\alpha=dx/y\). Then \(\mathcal C\alpha=P\,dx/y\) by using \(y^{p-1}=f^m\). Since \(\operatorname{div}\alpha\) is \(b\) times the fibre at infinity, \(B_\alpha\) is the pullback of the binary zero divisor of \(P\). Integrality of \(D_\alpha=B_\alpha/(p-1)\) requires multiplicity divisible by \(m\) at the branch roots and by \(2m\) elsewhere. This gives exactly the factorization. Reducedness of \(D_\alpha\) requires multiplicity \(m\) at any branch root used and \(2m\) at each other root. The complementary part has degree at least \(2b+4-2b/p>2\).

## Search over genus two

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

The check option enumerates all these choices without orbit reduction over the field of three elements, and compares the possible last doubles with direct construction on test models of genera four and seven. No failed finite list rules out the unrestricted maximum.
