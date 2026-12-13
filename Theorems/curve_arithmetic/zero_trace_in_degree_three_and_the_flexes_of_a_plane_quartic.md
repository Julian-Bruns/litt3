# Zero trace in degree three and the flexes of a plane quartic

Over an algebraically closed field of characteristic \(p\ge5\), let
\[
                     X\xleftarrow{f}W\xrightarrow{g}Y
\]
be finite étale maps of smooth projective connected hyperbolic curves, with \(\deg f=3\). Suppose
\[
                    \operatorname{Tr}_f g^*:H^0(K_Y)\to H^0(K_X)
                    \quad\text{is zero}.
\]
There are two alternatives.

* The mixed homomorphism \(g_*f^*:J_X\to J_Y\) is zero. Then [the two maps come from a cyclic cubic quotient of \(Y\)](zero_mixed_norm_reconstructs_etale_spans_over_pencils.md).
* \(Y\) is a smooth plane quartic. The moving divisors \(g_*f^*x\) are the intersections with lines through a varying point of \(Y\), with that point subtracted once. The point map \(X\to Y\) has inseparable degree **exactly \(p\)**. In particular this case is impossible for hyperelliptic \(X\).

In degree two and \(p\ne2\) only the first conclusion holds, with the hyperelliptic quotient in place of the cyclic cubic.

## All the exceptional families over a fixed quartic

In the second case let \(T\) normalize the image of \(X\to \operatorname{Sym}^3Y\). Write \(d\) for the separable degree of the point map \(T\to Y\). The normalization \(W_T\) of the incidence over \(T\) is connected and finite étale of degree \(e\) over \(Y\). Its cubic map to \(T\) may ramify. The following bounds hold for the **sum over all distinct image curves**, allowing \(X\) to vary.

| Characteristic | \(\sum d\) at most | \(\sum e\) at most |
| --- | ---: | ---: |
| 5 | 7 | 45 |
| 7 | 3 | 27 |
| 11, 13 | 1 | 13 |
| 17 | 1 | 15 |
| \(\ge19\) | 0 | 0 |

At a branch value of \(W_T\to T\) there is one point of index three. The separable map \(X\to T\) has index three everywhere there and is étale elsewhere. One recovers \(W\) by normalizing \(X\times_T W_T\), and \(W\to W_T\) is étale. Conversely these matching indices suffice for both projections of that normalization to be étale. Connectedness is required for a cubic first leg.

For each family write \(c=g_T-1\). If \(t\) fibres ramify and \(a\) other fibres have coincident points on \(Y\), the latter are all ordinary triple points of the incidence. Then
\[
        2e=3c+t,\qquad 2a=5c+t-2pd .
\]
All \(a+t\) incidences come from flex lines of \(Y\). The bounds are necessary conditions. They do not assert that any exceptional family occurs.

[Proof](../../Proofs/curve_arithmetic/zero_trace_in_degree_three_and_the_flexes_of_a_plane_quartic.md) · [Degree four with a genus-two target](../jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md)
