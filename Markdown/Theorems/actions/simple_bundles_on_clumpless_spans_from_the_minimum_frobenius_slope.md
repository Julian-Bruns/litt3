# Simple bundles on clumpless spans from the minimum Frobenius slope

Let \(X\leftarrow C\to Y\) be a clumpless finite étale span of smooth projective hyperbolic curves over \(\overline{\mathbf F}_p\), **in any characteristic**. Use [compatible bundles and simplicity](simple_compatible_bundles_on_jet_dense_etale_spans.md), with the gluing isomorphism part of the data. Identify twists by absolute Frobenius conventions.

Each simple compatible bundle \(E\) is semistable. On connected finite étale levels of the endpoints it is a sum of copies of **one stable bundle** \(M(\alpha)\), stable even after every finite separable pullback. Up to such étale changes its type is determined by the number
\[
 \alpha=\lim_{j\to\infty}
 \frac{\mu_{\min}(F^{j*}E)}{p^j\deg\omega},
\]
the same on either endpoint. The sequence stabilizes. The multiplicity is \(\operatorname{rk}E/\operatorname{rk}M(\alpha)\). This describes the underlying bundles, without classifying their gluing matrices.

## Construction and rank

Write \(\alpha=b/(p^m N)\) with \(m\ge0,\ p\nmid N\) and \(p\nmid b\) if \(m>0\). Choose a line \(L\) with \(L^N=\omega^b\) on an étale level, taking \(N>0\). For \(m=0\) take \(M=L\). Otherwise use the [canonical orbit reduction](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md) to order \(p^m-1\). In these frames take inside \(F_*^m L\) the subspace spanned by
\[
 f'(z)^{b/N}\bmod z^{p^m},\qquad f\in H_{p^m-1}(k).
\]
Trivialize \(L\) using \(dz\) and the root data. Scalar choices are immaterial. This space is spanned by monomials. Write \(I\) for their exponents. Then \(M\) is the resulting subbundle, and
\[
 \operatorname{rk} M=|I|,\qquad
 \frac{\mu(M)}{\deg\omega}=\alpha+\frac{\sum_{i\in I}i}{p^m|I|}.
\]
For \(N=1\) the construction gives simple compatible bundles on the original span for **every** such \(\alpha\).

Let \(p^h\) be the maximal compatible Frobenius root order of \(\omega\). Then \(M\) has rank one exactly for \(m\le h\). In fact **every strongly semistable compatible bundle**, simple or not, becomes a sum of copies of such a line on finite étale levels. In degree zero it becomes trivial.

## Positive height

Suppose \(h>0\). In characteristic two exclude only the case \(h=1\) with [compatible projective charts over fourth powers](two_initial_breaks_force_dense_jet_orbits_in_characteristic_two.md). Put \(s=\min(m,h)\) and let \(A_s\) be the canonical compatible root with \(F^{s*}A_s=\omega\). On the chosen level take \(L_s^N=A_s^b\) with \(F^{s*}L_s=L\), using the given root data. Then
\[
 M(\alpha)=F_*^{m-s}L_s,\qquad
 \operatorname{rk}M=p^{m-s},\qquad
 \frac{\mu(M)}{\deg\omega}=\alpha+\frac{1-p^{s-m}}2.
\]
Thus in this range the height alone determines the correction to the minimum slope.

## Exponents in odd characteristic

For \(m>0\) the following gives \(I\) explicitly, with \(0\le i<p^m\) and \(\lambda=b/N\).

| Condition | Exponents \(i\) in \(I\) |
| --- | --- |
| \(h>0\) | Multiples of \(p^h\) |
| \(h=0\), dense jet orbits | All, omitting \(i\equiv-1\bmod p\) only when \(\lambda\equiv1\bmod p\) |
| \(h=0\), [maximal projective level](the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md) \(e\) with \(p^e>3\) | In the lowest \(\min(e,m)\) positions each base-\(p\) digit is at most the corresponding digit of \(-2\lambda\) |

In particular the [height](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#free-degrees-and-ranks) and, when needed, the [first free degree after two](the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md) can both be read off from the orbit dimensions. Thus in odd characteristic \(\alpha\) and those dimensions determine the ranks and slopes of the stable factors. For a span with dense jet orbits see also the [low-rank threshold and description by Frobenius pushforwards](simple_compatible_bundles_on_jet_dense_etale_spans.md).

[Proof](../../Proofs/actions/simple_bundles_on_clumpless_spans_from_the_minimum_frobenius_slope.md)
