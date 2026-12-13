# Proof by taking affine midpoints

[Statement](../../Theorems/cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md). The root description and the finite affine space are as in the [Cartier divisor test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md). Indeed the logarithmic derivative identifies ratios of cube roots with regular Cartier-fixed differentials, since a logarithmic derivative is regular exactly for triple orders and its kernel consists of cubes. Under a change of representative \(\Psi\) is unchanged. For nonzero values its divisor is \(3B_\alpha-R\) in that test, hence it has at most simple poles along \(R\). In a separating parameter \(x\), writing \(\alpha=a\,dx\) gives
\[
                         \Psi([\alpha])=-\frac{a''}a(dx)^2 .
\]
Replace \(a\) by \(fa\) and use \(f'/f=h/dx\) to obtain the translation formula. The identity for affine combinations follows by expansion at any origin. For the descent of the mean, an invariant class descends because its difference from any base class is an invariant regular fixed differential. Such a base class exists by divisibility on the Jacobian. Pullback on classes is injective by separability.

## Passing to a double

The pullback order of a differential at a ramified point is twice the old order plus one, giving exactly the displayed transformation of the remainder. Conversely an invariant class \([\beta]\) descends. For a rational differential \(\omega\ne0\) on \(X\), the differential
\[
                    \frac{(\beta\,\sigma^*\beta)^2}{(\pi^*\omega)^3}
\]
represents that same class and is invariant, so is a pullback. Cartier commutes with separable pullback. This proves the invariant assertion, including the necessity of the degree congruence downstairs. In general \(2g_Y-2-\deg R_Y\equiv 2(2g_X-2-\deg R)\bmod3\) by the double cover formula.

For a nonzero value, adjoining a square root as a differential uses exactly the points of odd order for branching. Indeed one divides by the square of a rational differential before extracting the root. On the resulting curve write \(w^2=\pi^*\Psi(A)\), allowing the identity map in the square case. With pullbacks understood, \(z=w/\mathcal C\alpha\) satisfies \(z^2=\mathcal C\alpha/\alpha\) and \(w=z^3\alpha\). Thus \(w\) is fixed and its class is \(\pi^*A\). The divisor formula follows by pullback of a quadratic differential. It shows regularity even at simple poles downstairs, since these are branch points. The [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md) now gives the exact pair of midpoint \(\pi^*A\) and difference \(w\). The calculation of that correspondence uses only rational differentiation, so applies also in genus zero or one.

Conversely, an exact class with invariant remainder either descends or makes a pair with its conjugate. In the latter case the midpoint descends as above and the difference is anti-invariant. Its square is the value at the midpoint and it generates the quadratic extension. This recovers the double and the pair uniquely.

For \(R=B\) the odd-order test says exactly that \(3B_\alpha=\operatorname{div}\Psi(A)+B\) is even. The ramification terms cancel in the divisor formula, giving the last assertion.
