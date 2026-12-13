# Critical-value interpolation and the degree spectrum of exact forms in characteristic three

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic three. For any connected finite étale \(Z\to X\) put \(b_Z=g_Z-1\). Given any nonzero rational exact differential \(\alpha\) let \(D_\alpha\) be the reduced divisor where its order is one modulo three. Define
\[
 \mathcal D_X=
     \left\{\frac{\deg D_\alpha}{b_Z}:\ \alpha\text{ on }Z,\quad Z\to X\text{ as above}\right\}.
\]

This is a common-cover invariant. It consists of **all rational numbers strictly above** some real \(\delta_X\in[0,1/2)\), possibly also the endpoint. Zero belongs precisely for a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) somewhere in the tower. Thus a positive answer requires \(\mathcal D_X=\mathbf Q_{\ge0}\) for every \(X\), by [examples with five such classes](tango_pairs_and_five_term_relations_in_characteristic_three.md).

The same spectrum **without its endpoint** is exactly the [normalized degrees of separable maps with different divisible by three](../quotient_geometry/symmetric_pencils_with_prescribed_poles_and_smallest_wild_different_on_etale_levels.md#exact-threshold-in-characteristic-three).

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

## Counting coincidences at a triple different

Alternatively take **one** separable \(t:X\to\mathbf P^1\) whose different is \(3D\) with \(D\) reduced. Such maps exist on every tower by the [sharp degree theorem](../quotient_geometry/symmetric_pencils_with_prescribed_poles_and_smallest_wild_different_on_etale_levels.md#exact-threshold-in-characteristic-three). The following formulas work on every connected finite étale level \(Z\), writing \(D,t\) for the pullbacks and \(n=\deg(t:Z\to\mathbf P^1)\).

Allow every morphism \(u:Z\to\mathbf P^1\), including constants. Denote by \(\Gamma(f,g)\) the coincidence divisor with multiplicities. Put
\[
  H_u=\sum_{\substack{P\in D\\u(P)^3=t(P)}}P,\qquad
  E_u=\Gamma(t,u^3)-3H_u,\qquad
  h(u)=\deg H_u-\deg u .
\]
Then \(E_u\) is reduced and effective. The following counts are exact.

1. \(E_u\) is the residual divisor of \([(t-u^3)dt]\). Its degree is \(n-3h(u)\). Thus \(\delta_X\) is the infimum of \((n-3h(u))/b_Z\) over all these choices. In particular a Tango class is exactly a function attaining \(h(u)=n/3\).
2. A pair of different \(u,v\) with **the same** \(E_u=E_v=E\) gives a nonzero regular Cartier-fixed form, and every such form occurs. Its divisor is
   \[
             E+3B,\qquad B=D+\Gamma(u,v)-H_u-H_v-E\ \ge0 .
   \]
   Consequently \(\delta_2\) is the infimum of \(\deg E/b_Z\) on such pairs, and the [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) \(\tau\) is the supremum of \(|\operatorname{supp}B|/b_Z\). The pair attains \(\tau=2/3\) exactly when \(E=0\) and \(B\) is reduced.

The individual optimization uses only the labelled points \((P,t(P)^{1/3})\). Equivalently, on the fixed base make the rank-two bundle \(G\) of pairs of functions allowed simple poles at \(D\), with polar vector at \(P\) lying in the line \(t(P)^{1/3}\in\mathbf P^1\). On each level its saturated lines correspond to the functions \(u\), with degree \(h(u)\). Thus the first optimization is also the [maximal line degree on the étale tower](../jacobians/positive_line_filtrations_and_cohomology_on_the_etale_tower.md).

[Proof](../../Proofs/cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md)
