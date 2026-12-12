# Primitive monodromy on the two smallest tame signatures

Write \(j=2\) or \(3\) for the common weight, and \(\mathcal S\) for the target. Hurwitz gives atlas degree \(j\ell\). An imprimitive action would give a proper intermediate orbicurve of degree \(j\) or \(\ell\) over \(\mathcal S\). If its first degree from \(R_Q\) is \(\ell\), it has trivial inertia since its orders divide \(j\) and \(\ell\), and has genus two by Hurwitz. A prime-to-five map of \(R_Q\) to genus two is excluded by the [Dieudonné period bound](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md), since \(4\mid n\).

If the first degree is \(j\), the intermediate is a quotient stack by a group of order \(j\), by [low-degree quotient rigidity](../../../Theorems/quotient_geometry/low_degree_positive_genus_roquette_quotients_are_galois.md). A group of order \(j\) that acts faithfully on the hyperelliptic line fixes at most four points on \(R_Q\), since a projective generator fixes at most two abscissae. But each downstairs inertia group of order \(j\) fixes at least \(\ell\bmod j\) sheets in the middle degree-\(\ell\) map and leaves that many intermediate marks. This gives at least six for \(j=2\) and eight for \(j=3\), since \(\ell\equiv11\bmod12\).

The only remaining group of order \(j\) is the hyperelliptic involution when \(j=2\). The intermediate coarse line is then the Roquette abscissa line. Above a target mark the local degree on that line is one at a Roquette Weierstrass abscissa and two at every other point. Pulling back the genus-two double of the target line branched at its six marks yields precisely \(R_Q\), because the normalized double has the full rational subline as its branch set. It gives an étale map of degree \(\ell\) to the genus-two double, again excluded by the period bound. This proves primitivity in both cases.

## Degree \(2\ell\)

The classification of primitive groups of degree twice a prime, outside the small exceptions, gives the alternating or symmetric group, or a projective group on a line over a field of size \(2\ell-1=Q-4\). But
\[
Q-4=(5^{n/2}-2)(5^{n/2}+2)
\]
is a product of coprime odd integers greater than one, hence is no prime power. At each mark the inertia permutation is a product of \(\ell\) transpositions, so the group is symmetric. [Liebeck–Saxl classification, as stated in Hasegawa–Hoshi–Yamasaki, Theorem 5.1](https://arxiv.org/pdf/1811.02145#page=18)

## Degree \(3\ell\)

Neumann's primitive group result implies double transitivity unless \(\ell\) is small or belongs to one of his three quadratic families. The first is \(1\bmod3\). In each of the other two, substituting \(2\ell=Q-3\) and completing the square gives \(3y^2=8Q-29\), which is impossible modulo five. The small primes in the list are below \(\ell\). [Neumann, §1](https://arxiv.org/pdf/2204.06926)

In the classification of doubly transitive groups, the affine case needs prime-power degree. The large odd nonalternating degrees to consider are projective repunits, unitary degrees \(r^3+1\) for even prime powers \(r\), and Suzuki degrees \(r^2+1\) for \(r=2^{2v+1}\). The unitary degree factors as \((r+1)(r^2-r+1)\), with both factors greater than three for \(r\ge4\). The Suzuki degree is divisible by five. Neither is \(3\ell\). [Double-transitive classification, Table 2](https://www.degruyterbrill.com/document/doi/10.1515/jgth-2023-0062/html)

For a projective degree \(1+r+\cdots+r^{s-1}=3\ell\), if \(s\) is composite its geometric-series factorization forces \(r=2\) and \(s\) even. The equation \(2^s=3\ell+1=(3Q-7)/2\equiv6\bmod8\) is impossible. For \(s=2\), \(r=3\ell-1=(3Q-11)/2\equiv4\bmod8\), which cannot be the required even prime power greater than four. For odd prime \(s\), divisibility by three forces \(r\equiv1\bmod3,\ s=3\). Then \((r^2+r+1)/3\equiv1\bmod3\), contrary to \(\ell\equiv2\bmod3\). Hence the group contains \(A_{3\ell}\). All inertia permutations are products of three-cycles, and inertia normally generates over a rational base. Thus the group is \(A_{3\ell}\).

## Connected endpoint fibre product

The smaller monodromy is a subgroup of \(S_{k a_q}\), of order less than either full larger monodromy since \(a_q<\ell\). For \(k=3\) the larger group is simple, so the two Galois closure fields have trivial intersection over the coarse base and the product group acts transitively on pairs of sheets. For \(k=2\) the only possible nontrivial common quotient is sign. Both sign covers are the double branched at the six marks, since \(a_q\) and \(\ell\) are odd. Thus the joint group is the product over this shared sign quotient. It acts transitively on pairs of sheets because the point stabilizer \(S_{2\ell-1}\) on the larger side contains an odd permutation, which can correct any sign discrepancy. This gives connectedness and the stated degree on the actual stack fibre product. Any common source over the specified core maps finite étale to this product.

The fibre product pushes forward a generic fibre over one endpoint to a whole pencil fibre on the other, since the base line's field is the common coarse field and the generic product is integral. These fibre divisors are linearly equivalent, so the mixed norm is zero. It stays zero after finite étale refinement by the degree formula for pushforward after pullback.

[Statement](../../../Theorems/quotient_geometry/local_actions/smallest_tame_roquette_cores_force_full_monodromy.md)
