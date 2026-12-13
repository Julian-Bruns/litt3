# Testing generators on minimal normal quotients

[Statement](../../../Theorems/quotient_geometry/local_actions/normal_generators_and_equivariant_first_cohomology.md)

This is the relative form of the normal-generation argument for profinite presentations. Compare [Lubotzky, *Pro-finite presentations*](https://doi.org/10.1006/jabr.2001.8805) and [Liu, §3](https://doi.org/10.2140/ant.2025.19.835).

Work first over prime fields. The space in the numerator is \(\operatorname{Hom}_P(K,V)\), continuous homomorphisms to the additive group intertwining conjugation and the given action. Evaluation on a normally generating list is injective. The second formula is the five-term exact sequence.

Conversely suppose the displayed maximum is \(a<\infty\). It suffices to find a tuple in \(K^a\) escaping each maximal proper open \(P\)-invariant subgroup of \(K\), meaning that at least one entry is outside. Indeed the closed normal span of a failing tuple would be proper and would remain proper in some finite image, hence would lie in such a subgroup. The tests are clopen, so compactness reduces the problem to any finite list of distinct maximal subgroups.

In the resulting simultaneous quotient of \(K\), each individual image is minimal normal in the corresponding quotient of \(P\). Thus it is either an elementary abelian simple module for \(H\) or a product of nonabelian finite simple groups. The projections on any two entries of the list are surjective onto their product since the two maximal subgroups multiply to \(K\). Consequently all the nonabelian groups occur in full direct product. Indeed a subdirect product of nonabelian simple groups is a product of diagonals by Goursat's lemma, and no diagonal across factors is possible here. This perfect part is independent of the abelian image, again by Goursat. Choose the first entry of the tuple nontrivial in every nonabelian factor.

The abelian image is a finite semisimple \(H\)-module. On a component \(V^m\) put \(D=\operatorname{End}_H(V)\). Then
\[
         m\le\dim_D\operatorname{Hom}_P(K,V)\le a\dim_D V .
\]
Choose \(m\) independent columns in \(V^a\) over \(D\) and take the \(a\) rows as generators of \(V^m\). No nonzero equivariant map to \(V\) kills them all, so their span under the group action is the whole component. Combine the rows for all isomorphism types and lift the tuple. This passes every test on the list.

Finally scalar extension commutes with the cohomology and invariants here by continuous cochains with finite image. Each simple module over a finite prime field splits over its algebraic closure into Galois conjugate simples of the same dimension and with the same numerator. Every absolutely simple module with finite image occurs this way by finite group algebra theory. Hence the supremum is unchanged.
