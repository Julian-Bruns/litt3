# Proof using integral fibre correspondences and the ramification character

## From orbit matrices to Jacobian maps

Set \(C=Z/G\) and delete the branch points to get \(C^\circ\). Over \(C^\circ\) the cover \(Z^\circ\to C^\circ\) is a \(G\)-torsor. A finite \(G\)-set \(S\) gives a disjoint union \(X_S\) of the smooth quotients \(Z/H\) for its orbits \(G/H\). Over \(C^\circ\) its fibre is the \(G\)-set \(S\).

A \(G\)-equivariant map \(\mathbf Z[S]\to\mathbf Z[T]\) is a matrix on \(T\times S\) constant on the \(G\)-orbits. Each orbit corresponds to a component of \(X_S^\circ\times_{C^\circ} X_T^\circ\). Take the smooth projective normalization of its closure and use pullback and norm on its two finite projections. The sum of the resulting homomorphisms \(JX_S\to JX_T\), with the orbit coefficients, acts on point divisors over \(C^\circ\) by that matrix in each fibre. Composition and the identity therefore agree with matrix composition and the diagonal. Every degree-zero class on a smooth curve is represented by a divisor away from the deleted points, by Riemann–Roch. Hence these descriptions give the required identities on Jacobians. This is the fibre-correspondence construction for integral permutation modules. [Konstantinou and Morgan, Theorem 4.14](https://arxiv.org/abs/2407.18258)

Orbit matrices lift from \(\mathbf F_p\) to \(\mathbf Z\) coefficient by coefficient. Their maps on Jacobian \(p\)-torsion are independent of the lifts, since changing a coefficient by a multiple of \(p\) acts by zero there. This gives a functor on the modular permutation modules, and applying Dieudonné theory gives a contravariant functor to Dieudonné modules. In either direction an idempotent splits. If \(U\) is a summand of two permutations, project onto \(U\) in each and include into the other. The two compositions are the corresponding idempotents, so their Dieudonné images are isomorphic.

## Computing the dimension

The integral orbit matrices over \(\mathbf Z_p\) form a complete algebra, and idempotents lift modulo \(p\). For example, start with a lift \(a\) and iterate \(a\mapsto a-(a^2-a)(2a-1)^{-1}\). The inverse exists since \((2a-1)^2\equiv1\bmod p\). The error squares at each step. An orbit matrix with \(\mathbf Z_p\) coefficients acts compatibly at all levels of the Jacobian's \(p\)-divisible group by reducing the coefficients modulo \(p^r\) on \(p^r\)-torsion. Thus the rank of the lifted idempotent on rational crystalline cohomology equals the dimension of its reduction on the Dieudonné module.

Over \(K=\operatorname{Frac}W(k)\), put \(M=H^1_{\mathrm{cris}}(Z/W(k))\otimes K\). Pullback identifies the rational cohomology of \(Z/H\) with \(M^H\), by the norm and pullback identities. These identifications are natural for the orbit matrices. Indeed, after pulling an orbit correspondence back to a sheet \(Z\to Z/H\), its second projections are the maps from \(Z\) indexed by the nonzero entries of that column. Pullback on cohomology is their weighted sum. This is the precomposition action on \(\operatorname{Hom}_{K[G]}(K[S],M)\). Consequently the rank of the idempotent is \(\dim_K\operatorname{Hom}_{K[G]}(V\otimes K,M)\).

In the rational character group of \(G\) the cohomology character is
\[
[M]=2[1]+(2h-2)[K[G]]
  +\sum_{i,s\ge0}\frac{|I_{i,s}|}{|I_i|}
       \bigl([K[G]]-[K[G/I_{i,s}]]\bigr).
\]
At the identity this is Riemann–Hurwitz with the different. At \(g\ne1\) the cohomology trace is two minus the intersection number of its graph with the diagonal. At a fixed point this multiplicity is the valuation of \(g(t)-t\) for a uniformizer \(t\), hence the number of lower ramification groups containing \(g\). The groups \(I_{i,s}\) are normal in \(I_i\). It follows that \(\frac{|I_{i,s}|}{|I_i|}\) times the number of \(g\)-fixed cosets in \(G/I_{i,s}\) counts the points above the \(i\)-th branch point whose \(s\)-th group contains \(g\). This proves the formula on all elements, including elements of \(p\)-power order. [Crystalline Lefschetz formula](https://www.numdam.org/item/AIF_1988__38_4_33_0/)

Pair with \(V\) and apply induction and restriction. For any subgroup \(A\le G\), the invariants of \(\mathbf Z_p[S]\) have the \(A\)-orbit sums as a basis. Reduction therefore commutes with taking these invariants. Since \(\widetilde U\) is the image of an idempotent on \(\mathbf Z_p[S]\), reduction also commutes with taking its \(A\)-invariants. This gives \(\dim V^A=\dim U^A\) and proves the modular formula. For a representable étale atlas, the map \(Z\to Z/H\) is étale, so \(H\) meets each conjugate of inertia trivially and inertia acts freely on \(G/H\). On restricting to a lower ramification group of positive index, \(U\) is a projective module over the group algebra of a \(p\)-group. It is free since that group algebra is local. Its invariant dimension is the free rank.

The [Roquette period theorem](../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) gives the divisibility. A nonzero common image \(D(U)\) would have an indecomposable appearing in both endpoints' \(p\)-torsion, which the distinct valuations exclude. In the Galois-refinement application the two quotients are exactly the targets of the two finite étale legs from \(Z\). In the orbifold application the joint Galois closure is a smooth curve finite étale over both endpoint atlases, and the same two quotient identities hold.

For \(u,v\) in opposite directions, write each sheet module as the stable image plus the stable kernel of \(vu\) or \(uv\), respectively. The two maps carry stable images into stable images by intertwining the two composites. On those images the composites are invertible, so the two stable images are isomorphic. This gives the incidence test without finding a decomposition into indecomposables.

With rational coarse curve and \(U^G=0\), six conjugate tame inertia groups give dimension \(4\dim U-6\dim U^{I_1}\). Four such groups give \(2\dim U-4\dim U^{I_1}\). Divisibility by four at even \(j\) gives the two parity tests.

[Statement](../../Theorems/cartier_and_spin/permutation_summands_obey_roquette_periods.md)
