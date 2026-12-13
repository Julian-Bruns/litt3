# Proof by leaving room for a diagonal permutation group

[Statement](../../../Theorems/quotient_geometry/local_actions/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md).

## One independent finite quotient

Put \(N=\ker\alpha\). Choose a finite quotient \(D\) detecting an element of \(N\) and a prime \(n>\max(4,p,|D|,|B|+2)\). Take the [high-rank wreath quotient](wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md)
\[
                 \psi:\Pi\to J\le A^D\rtimes D .
\]
Then \(\psi(N)\) contains \(S^D\). The group \(S\) is projective special linear or unitary in dimension \(n\), with \(A\) the corresponding projective general group. Use the identity Hermitian form in the unitary case.

Embed \(B\) in the alternating group on \(n-1\) letters by the regular action corrected by a disjoint transposition for odd permutations. Even permutation matrices give an embedding in \(S\). The subgroup \(T\le A\) scaling just the last coordinate, by norm-one scalars in the unitary case, maps onto \(A/S\) by determinant. It centralizes \(B\) and meets \(B\) trivially. Consequently
\[
               R=\Delta B\times(T^D\rtimes D)
                         \ \le\ A^D\rtimes D
\]
maps onto the quotient by \(S^D\), with \(\Delta B\) diagonal in \(S^D\). In particular \(V=\psi^{-1}(R)\) satisfies \(NV=\Pi\). Projection to \(\Delta B\) on \(V\) maps \(N\cap V\) onto \(B\), proving joint surjectivity. Taking the preimage of a fibre product imposes the finite relation without reducing the image in \(H\).

For a general finite embedding problem and a further finite quotient, take \(H\) to be the joint finite image, which has nontrivial kernel since \(\Pi\) is infinite. This even preserves the joint image with the new solution exactly up to the prescribed relation.

## Countable products and projective groups

The [normal subgroup theorem](wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md) implies that \(N\) is infinite. Starting on \(V\), apply the first part repeatedly with the accumulated image \(H\times B_1\times\cdots\times B_j\). Its kernel has finite index in \(N\) and remains nontrivial. Intersect the nested open subgroups. The resulting closed group maps onto \(H\times\prod_i B_i\) by compactness, since every finite initial tuple has compatible preimages at all further stages. Any countably based \(B\) embeds as a closed subgroup of a countable product of finite groups. Take the preimage of \(H\times B\) or of the graph of any surjection \(B\to H\).

For the last assertion fix a lift and a congruence modulo an open normal \(U\triangleleft\Pi\). Replace \(H\) by \(H'=\Pi/(N\cap U)\) with the map from \(P\) induced by that lift. Use the product construction for \(H'\times P\). Projectivity gives a lift of the map \(P\to H'\times P\) with second coordinate the identity, so the resulting map into \(\Pi\) is injective and has the desired congruence. An initial lift exists by projectivity. For each member \(P_i\) of a countable neighborhood basis of open normal subgroups of \(P\), the condition that the kernel be contained in \(P_i\) is open by compactness of \(P\setminus P_i\). Intersect these conditions. Use a free profinite group of finite rank for the tuple assertion.

## Two ramified maps

For a finite separable map \(f:C\to X\), the image of \(\pi_1(C)\) is open of index at most \(\deg f\). Indeed any connected étale level to which \(f\) lifts has degree at most \(\deg f\). If the map of groups were injective, the corresponding étale intermediate \(X'\) would have genus \(g_C\), detected by first cohomology away from \(p\). Hurwitz forces \(C\to X'\) to have degree one. Thus ramification makes the kernel nontrivial. Two nontrivial closed normal subgroups of \(\pi_1(C)\) have nontrivial intersection, by taking a joint detecting quotient and using the common socle of its wreath refinement. This proves the assertion for the joint image.
