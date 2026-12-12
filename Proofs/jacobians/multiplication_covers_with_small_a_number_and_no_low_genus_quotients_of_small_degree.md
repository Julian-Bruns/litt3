# Proof by character counting and conjugate subfields

[Statement](../../Theorems/jacobians/multiplication_covers_with_small_a_number_and_no_low_genus_quotients_of_small_degree.md). Connectedness follows from the Abel universal property as in the [multiplication-cover proof](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md). The deck group \(G\) is the full group of \(2\ell\)-torsion points. Its order gives the genus.

The bundle \(B_1\) of locally exact forms pulls back along étale maps. Its number of sections is the a-number. In the character decomposition only characters on the proper locus
\[
    \{\alpha\in\operatorname{Pic}^0 X:\ h^0(B_1\otimes\alpha)>0\}
\]
can contribute. Here one may use absolute Frobenius. Properness follows for instance from the existence of a prime cyclic étale cover with ordinary Prym by [Raynaud's theorem](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). Frobenius is injective on the nontrivial summands for that cover. A divisor containing the locus contains \(O_X(\ell^{2g-2})\) torsion points of order dividing \(2\ell\) by the [hyperplane count](torsion/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). Each summand contributes a bounded amount by semicontinuity.

## Descending a unique subfield

Suppose a degree-\(q\) map \(C\to Y\), \(2\le q\le6\), has \(G\)-invariant subfield. Write \(K\) for the kernel of the action on \(Y\). Each stabilizer in \(G\) of a point of \(Y\) has order at most \(q\), since it acts freely on the points of the fibre. In particular \(K\) and the stabilizers lie in the two-primary part. Quotienting \(Y\) by that part first therefore leaves a free action of \((\mathbf Z/\ell)^{2g}\). It follows that \(Y/G\) has genus at least \(g\), by the rank of its étale first cohomology. The map \(X\to Y/G\) of degree \(q/|K|\) is separable and must be an isomorphism. Thus \(Y=C/K\), with \(j=1+4s/q\).

## When two different subfields exist

Take a distinct conjugate and let their compositum have index \(d\) in \(k(C)\). For \(d=1\), Castelnuovo–Severi gives
\[
                       4s+1\le 2qj+(q-1)^2 .
\]
Thus the asserted bounds hold for prime \(q\), apart from possible equality \(j=s\) for doubles. Use \(j\ge s\) for now. For \(q=4,\ j<s/4\), an intermediate compositum would have index two and genus at most \(4j+1<s\), using \(4\mid s\) from the genus formula. This contradicts the double bound. For \(q=6,\ j\le s/20\) an intermediate compositum of index two has genus at most \(6j+4<s\), and one of index three has genus at most \(4j+1<s/2\). The case \(d=1\) already contradicts both proposed exceptions.

Finally, two distinct double quotients of genus \(s\) would give equality in Castelnuovo–Severi. The image divisor on the product would be smooth and its line bundle an external product of degree-two lines. Indeed adjunction and the Hodge index theorem bound its arithmetic genus by \(4s+1\). Equality makes the difference from a divisor of the same bidegree pulled from the two factors numerically trivial. The mixed homomorphism of Jacobians is then zero, since a numerically trivial line has a power in the product of the degree-zero Picard varieties and homomorphisms have no torsion. The see-saw principle gives the assertion. Each degree-two line has at least two sections by irreducibility and dominance over both curves. Composing a double quotient with its degree-two pencil gives a separable degree-four rational quotient, already excluded.
