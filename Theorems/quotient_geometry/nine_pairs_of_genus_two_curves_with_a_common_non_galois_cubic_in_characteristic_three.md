# Nine pairs of genus-two curves with a common non-Galois cubic in characteristic three

Over an algebraically closed field of characteristic three consider connected finite étale maps of degree three to smooth projective curves of genus two.

* A non-Galois map has hyperelliptic source, and a cyclic one never does. Thus the two types cannot share a source.
* Up to geometric isomorphism there are precisely **nine unordered pairs of distinct endpoints** admitting a common non-Galois cubic. Their eighteen endpoints are all distinct.

Here is the complete list in [critical-value coordinates](four_critical_values_classify_genus_two_curves_in_characteristic_three.md), up to simultaneous Frobenius. In each row take \(z\) a root of the indicated polynomial. A string \(a_0\ldots a_j\) denotes \(\sum a_i z^i\). Triples are ordinary, pairs have three-rank one.

| Polynomial | One endpoint | Other endpoint | Number of pairs |
|---|---|---|---:|
| \(z^2-z-1\) | \(01,21,22\) | \(12,02,11\) | 1 |
| \(z^3-z+1\) | \(101,211,222\) | \(000,001,212\) | 3 |
| \(z^4-z^3-1\) | \(0202,2001,1112\) | \(2101,0021,2210\) | 2 |
| \(z^2-z-1\) | \(20,11,12\) | \(11,11,11\) | 2 |
| \(z^2-z-1\) | \(01,00\) | \(12,00\) | 1 |

Every pair in the table comes from actual étale cubics on one smooth connected genus-four curve. This is a finite algebraic classification with an exact computation, with no bound on the field of definition. For compositions with primary moves see the [component theorem](primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md).

[Proof](../../Proofs/quotient_geometry/nine_pairs_of_genus_two_curves_with_a_common_non_galois_cubic_in_characteristic_three.md) · [Reproduce the elimination and the pairs](../../Proofs/quotient_geometry/genus_two_cubic_collisions.py)
