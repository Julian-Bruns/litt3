# Proof by spreading the triple zeros of a logarithmic differential

[Statement](../../Theorems/cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md). At a zero of a Cartier-fixed differential, a leading term of order \(3j+2\) is impossible. It would yield a term of order \(j\) after applying Cartier. Hence every multiple zero costs at least three out of the canonical degree \(2(g_Y-1)\). The divisors pull back exactly through étale maps, so the [invariance theorem](../../Theorems/quotient_geometry/escaping_mass_of_divisors_on_etale_towers.md) applies.

## The full value

Use the [characteristic-three rotation construction](../quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md#two-rotations) based at \(H_1\). Its returns can be made from spans with monodromy of order \(2^i3^j\) on both sides. Indeed the self-products of a degree-five map have the diagonal component, leaving total degree four over either leg. Each component therefore has monodromy contained in \(S_4\). The other moves are isomorphisms or cyclic cubic legs. This collection has no finite point orbit and has an infinite-order return by the [two-rotation test and its commutator](../../Theorems/quotient_geometry/uniformly_small_fibre_intersections_from_one_infinite_return.md).

On the [étale cyclic cubic](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#prime-field-sections) of \(H_1\), write
\[
 P=x-x^3,\qquad y^2=P^2+(1+x^2)^3,\qquad t^3-t=P+y .
\]
Use the differential
\[
           h=t\,dx/y=t\,d\log(P+y)=-dt/(t^2-1).
\]
It is Cartier fixed by partial fractions. The simple poles of \(t\) above infinity cancel the simple zeros of \(dx/y\). At \(x=\pm\sqrt{-1},\ y=-P\), the function \(P+y\) has order three by the equation and \(P\ne0\). Over each of these two points exactly one sheet has \(t=0\), of order three. This accounts for the full canonical degree six.

The lower bound of the invariance theorem now gives \(2/3\) at \(H_1\), hence on the entire [Fermat quartic class](../../Theorems/quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The argument used only zeros of order three.

## Counting by residual divisors

For the unrestricted distinct count, étale pullback preserves the ratio exactly. A connected component of a fibre product transfers any witnessed ratio to any other endpoint with a common cover. It also transfers attainment. Forgetting the field, group and escape conditions can only increase the supremum.

On a further étale level different exact classes stay different. Their logarithmic differences are nonzero rational forms and separable pullback is injective. The residual divisor pulls back and both its degree and \(g_Y-1\) scale by the same factor. Composition and a connected component of a fibre product thus prove invariance for each \(j\).

A [generating fixed pair exists on some level](a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md), so there are forms to count. The [pair bijection](tango_pairs_and_five_term_relations_in_characteristic_three.md) identifies the possible residual divisors for \(j=2\) with the reduced remainders of \(\operatorname{div}h\) modulo three. Their degrees are \(2(g_Y-1)-3\sum_P\lfloor\operatorname{ord}_P(h)/3\rfloor\). This proves the formula and the two-class assertion. On the Galois closure over a base without a Tango class, a class and some conjugate are distinct. Indeed a fixed class would [descend](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md) since its logarithmic derivative in a base coordinate determines it. A Tango class requires \(3\mid 2g_X-2\) by degree.

## The rank formula

Serre duality pairs \(H\) perfectly with the stable image of Cartier, since Frobenius and Cartier are semilinear adjoints. On these spaces both are invertible. Vanishing on \(2D\) is orthogonality to the indicated principal parts. A \(\mathcal C^a\)-fixed form lies in the stable image and is orthogonal to \(P_D\) exactly when it is orthogonal to all \(F^{aj}P_D\). Once the growing sum stabilizes it is invariant under \(F^a\) and its inverse. The orthogonal space has dimension \(r_a(D)\) and is stable under \(\mathcal C^a\). By finite-field semilinear descent its fixed vectors form an \(\mathbf F_{3^a}\)-space of the same dimension. This gives the count after removing zero.
