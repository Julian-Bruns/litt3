# Critical-value interpolation and the degree spectrum of exact forms in characteristic three

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic three. For any connected finite étale \(Z\to X\) put \(b_Z=g_Z-1\). Given any nonzero rational exact differential \(\alpha\) let \(D_\alpha\) be the reduced divisor where its order is one modulo three. Define
\[
 \mathcal D_X=
     \left\{\frac{\deg D_\alpha}{b_Z}:\ \alpha\text{ on }Z,\quad Z\to X\text{ as above}\right\}.
\]

This is a common-cover invariant. It consists of **all rational numbers strictly above** some real \(\delta_X\in[0,1/2)\), possibly also the endpoint. Zero belongs precisely for a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) somewhere in the tower. Thus a positive answer requires \(\mathcal D_X=\mathbf Q_{\ge0}\) for every \(X\), by [examples with five such classes](tango_pairs_and_five_term_relations_in_characteristic_three.md).

The same spectrum **without its endpoint** is exactly the [normalized degrees of separable maps with different divisible by three](../quotient_geometry/symmetric_pencils_with_prescribed_poles_and_smallest_wild_different_on_etale_levels.md#exact-threshold-in-characteristic-three). Every exact class strictly above the endpoint supplies such a map with prescribed simple poles on a further level.

## One interpolation problem

Fix **any** separable \(t:X\to\mathbf P^1\) of degree \(n\) with only simple ramification, and let \(R\) be its ramification divisor. On \(Z\) of degree \(m\) over \(X\), use \(t\) also for its pullback. Seek any morphism \(u:Z\to\mathbf P^1\) satisfying
\[
                  u(P)^3=t(P)\qquad(P\text{ above }R).
\]
The degree satisfies the sharp conditional bound
\[
                   \deg u\ \ge\ mn+\tfrac43 b_Z .
\]
On each level equality solutions correspond bijectively to Tango classes. Equality means exactly that \(t=u^3\) has no coincidences outside the prescribed points. Infinity counts throughout.

Allowing all levels, the numbers
\[
           \frac{3\deg u-3mn-4b_Z}{b_Z}
\]
from these interpolations belong to \(\mathcal D_X\) and include **every rational number above \(\delta_X\)**. One can even require \(u\) to be separable for the latter assertion. In particular degree strictly below \(mn+3b_Z/2\) always occurs.

## Testing arbitrary parameters

For any separating \(t\) on a level, let \(d_P\) be its different exponent at \(P\) and \(i_P\) the multiplicity of the diagonal at \((t,u^3)\). Then
\[
       0\le i_P\le d_P+1,\qquad
       D_\alpha=\sum_{d_P+i_P\equiv1\bmod3} P,
       \qquad \alpha=(t-u^3)dt ,
\]
using \(\alpha=dt\) for \(u\equiv\infty\). As \(u\) varies, \(\alpha\) runs once through the rational exact classes modulo cubes. Thus one can compute the spectrum by including imperfect interpolations too.

[Proof](../../Proofs/cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md)
