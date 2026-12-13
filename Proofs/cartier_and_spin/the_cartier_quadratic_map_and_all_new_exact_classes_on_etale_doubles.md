# Proof by taking affine midpoints

[Statement](../../Theorems/cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md). The root description and the finite affine space are as in the [Cartier divisor test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md). Indeed the logarithmic derivative identifies ratios of cube roots with regular Cartier-fixed differentials, since a logarithmic derivative is regular exactly for triple orders and its kernel consists of cubes. Under a change of representative \(\Psi\) is unchanged. For nonzero values its divisor is \(3B_\alpha-R\) in that test, hence it has at most simple poles along \(R\). In a separating parameter \(x\), writing \(\alpha=a\,dx\) gives
\[
                         \Psi([\alpha])=-\frac{a''}a(dx)^2 .
\]
Replace \(a\) by \(fa\) and use \(f'/f=h/dx\) to obtain the translation formula. The identity for affine combinations follows by expansion at any origin. For the descent of the mean, an invariant class descends because its difference from any base class is an invariant regular fixed differential. Such a base class exists by divisibility on the Jacobian. Pullback on classes is injective by separability.

For \(\Psi(A)\ne0\) even orders exclude poles as well. If \(w^2=\Psi(A)\) and \(\alpha\) represents \(A\), put \(z=w/\mathcal C\alpha\). Then \(z^2=\mathcal C\alpha/\alpha\) and \(w=z^3\alpha\). This proves fixedness and identifies the realizing level, which is étale by evenness. By the [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md), the exact pair with difference \(w\) has midpoint \([w]=A\). Its two members are \(A\pm w\), giving the stated action.

Conversely, an exact class on a double either descends or makes a pair with its conjugate. In the latter case the midpoint descends as above and the difference is anti-invariant. Its square is the value at the midpoint, so has even divisor already downstairs. This recovers the double and the pair uniquely.
