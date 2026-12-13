# Counting the relations by coefficient characteristic

[Statement](../../../Theorems/quotient_geometry/local_actions/relators_and_the_largest_cohomology_defect_on_the_etale_tower.md)

Use the [additive presentation](../../../Theorems/cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md). It identifies \(d_P(V)\) with \(\dim\operatorname{Hom}_P(V^\vee,N)\), an additive function of \(V\). For simple \(V\) we have \(h^0(P,V)=0\) unless \(V\) is trivial, giving the bounds on \(B_X\). Every simple comes from a finite group and can be defined over a finite field, by the split semisimple quotient of its group algebra over \(\overline{\mathbf F}_p\).

An injection \(N^{\oplus a}\to R^j\) exists precisely if it exists on socles. Indeed \(R\) is injective and every nonzero submodule contains a simple one. Comparing multiplicities of \(V^\vee\) gives \(a d_P(V)\le j\dim V\) for all simple \(V\).

## The free presentation

A profinite surface group surjects onto \(P\) by [specialization](https://stacks.math.columbia.edu/tag/0C0R) from a smooth lift. The mod-\(\ell\) abelianization for any \(\ell\ne p\) requires \(2g\) generators. Apply the [normal generator formula](normal_generators_and_equivariant_first_cohomology.md) to a free profinite presentation on \(u\) generators. Put \(n=\dim V\), \(\delta=h^0(P,V)\). The free group has \(h^1=(u-1)n+\delta\) by specifying a cocycle on the generators, and \(h^2=0\). Thus the numerator there equals
\[
      (u-1)n+\delta-h^1(P,V)+h^2(P,V).
\]
In coefficient characteristic \(\ell\ne p\) this is \((u-1-2b)n\) by the étale Euler characteristic formula. In characteristic \(p\), \(h^2=0\), giving \((u-g)n+d_P(V)\). The latter supremum after division by \(n\) dominates the former. It also exceeds one, proving the relator count.

## Starting with a surface relation

Now start with an epimorphism from the profinite surface group of the same genus. In coefficient characteristic \(\ell\ne p\), \(h^1\) is the same on both groups by duality and Euler characteristic. Inflation on \(H^2\) is injective. For a nontrivial simple the source is zero. For the trivial module use the isomorphism on \(H^1\) and the nonzero cup pairing upstairs. Thus these primes contribute zero.

In characteristic \(p\) the surface group has \(h^1=2bn+2\delta\), since for simple \(V\) its dual has the same invariant dimension. Subtracting \(h^1(P,V)\) gives \(bn+\delta+d_P(V)\). The trivial module contributes \(2g-\gamma\), and omitting the extra \(\delta\) gives supremum \(b+B_X\) after division by \(n\). This proves the asserted maximum.

## Normalization and passage to the tower

For \(U=\pi_1(Y)\) of index \(m\), induction to \(P\) preserves the defect by Shapiro and Hurwitz, multiplying dimension by \(m\). Hence \(B_Y\le m B_X\). For \(p\)-group monodromy the permutation module on \(P/U\) has a filtration by trivial modules. Inducing a restricted \(P\)-module tensors it with this permutation module, so additivity gives the reverse inequality. For arbitrary \(U\) pass to a normal open subgroup inside it, then to the inverse image of a Sylow \(p\)-subgroup of the finite quotient. The latter level has prime-to-\(p\) index and the same normalized bound as the normal level.

The normalized values decrease under refinement. They have infimum at most one since a connected étale level with positive \(p\)-rank exists, for instance by [growth in a cyclic direction](../../jacobians/p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md). The normalized ceiling error tends to zero since genera grow cofinally. The subsystem dominating any given cover is cofinal, giving invariance of the limits. Finally a presentation of deficiency at least two at a level of genus \(h\) gives \(B\le h-2\) there. This yields the strict bound and the stated converse by the limit formula.
