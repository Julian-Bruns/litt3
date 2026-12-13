# Symmetric pencils with prescribed poles and smallest wild different on étale levels

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Take a nonempty reduced divisor \(S\) and set \(D=\sum_{P\in S}\lambda_P P\), with \(1\le\lambda_P<p\). Assume a nonzero rational exact differential \(\alpha\) on \(X\) satisfies
\[
           \operatorname{div}\alpha + D + S\equiv0\pmod p .
\]
Put \(a=(2b+\deg D+\deg S)/p\). Suppose \(a>b\), or in characteristic three just \(a>(3-\rho)b/4\) with [\(\rho\) from a double](../jacobians/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md). One can always take \(\rho=0\). For \(\rho=1/3\), including every hyperelliptic curve, this last inequality is automatic. There is also a sharp simple-pole version below in characteristic three.

There is a connected finite étale \(v:Z\to X\) with a separable \(r:Z\to\mathbf P^1\) of full symmetric monodromy satisfying all the following.

* Its pole divisor is exactly \(v^*D\) and \(dr/v^*\alpha\) is a \(p\)-th power.
* Every finite ramification point has index \(p\) and different exponent \(p\). They have **pairwise distinct branch values**. There are \(a\deg v\) such points.
* The inertia in the Galois closure at each such value acts as the full affine group of \(\mathbf F_p\) on \(p\) letters and fixes the others. The last lower jump is one.

One cover \(Z\) suffices for every input satisfying the bounds on \(X\), with the maps chosen separately. At any fixed number of specified points of \(Z\) one can also prescribe compatible finite jets of bounded length, by increasing this uniform cover. Here compatible means locally admitting \(dr/\alpha\) a \(p\)-th power with the stated pole orders and with the stipulated finite ramification behaviour and distinct values already determined at the specified points.

## In particular

* In characteristic two, **every nonempty simple pole set** works, using any rational exact form. All finite ramification is simple wild ramification.
* In every odd characteristic take the simple zero divisor \(S\) of a regular exact differential, available [on every tower](../cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md). Then \(D=(p-2)S\) works.

The finite wild fibres have unramified sheets. This is a construction of a controlled ramified projection from an étale level, with no second étale leg asserted.

## Exact threshold in characteristic three

Write \(\delta_X\) for the [infimum of normalized residual degrees of exact forms](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md). Let \(R\) consist of the points where \(\operatorname{ord}\alpha\equiv1\bmod3\), and put \(c=\deg R/b\).

* For \(c>\delta_X\) the construction works with **any** admissible \(D\), including \(D=R\). One cover still suffices for all eligible data on \(X\).
* For \(c=\delta_X\) no nonconstant primitive \(r\) with \(dr/\alpha\) a cube and poles bounded by \(R\) exists on **any** finite étale level. Thus \(c>\delta_X\) is necessary and sufficient for the simple pole prescription. In particular every class with \(c>(1-3\rho)/8\) works by [ordinary character lifting](../jacobians/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md).

Consequently on connected finite étale levels \(Y\to X\), the degrees of separable maps \(t:Y\to\mathbf P^1\) whose **different divisor is a multiple of three** satisfy
\[
  \boxed{\quad
     \left\{\frac{\deg t}{g_Y-1}\right\}
             =\mathbf Q\cap(\delta_X,\infty).
        \quad}
\]
The same set results if one requires full symmetric monodromy and index and different exponent three at all ramification points, with distinct branch values.

There is a strict quantitative bound on concentration for any such map with different divisible by three. For every \(a\in\mathbf P^1\),
\[
 \deg t\ \ge\ \delta_X(g_Y-1)
              +3\sum_{P\mapsto a}\lfloor e_P(t)/3\rfloor .
\]
In particular any sequence approaching the lower endpoint has only \(o(g_Y-1)\) ramified points over any bounded number of values. On any one curve, allowing arbitrary degree and branch values, such a map with one fibre having all indices divisible by three is equivalent to a Tango class. Two such fibres are equivalent to a [Tango pair](../cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md).

[Proof](../../Proofs/quotient_geometry/symmetric_pencils_with_prescribed_poles_and_smallest_wild_different_on_etale_levels.md)
