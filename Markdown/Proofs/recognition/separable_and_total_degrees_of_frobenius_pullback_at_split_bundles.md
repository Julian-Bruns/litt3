# Counting antecedents of a block sum

[Statement](../../Theorems/recognition/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md). We prove dominance and both inequalities by induction on rank. Rank one with fixed determinant is immediate. Take \(r\ge2\) blocks of smaller ranks.

## Framed fibres in the smaller ranks

Use the smooth stacks of rank \(n\) bundles with a determinant trivialization. Relative pullback is representable, separated and locally of finite type. For one step its fibre over a family is the space of relative connections with zero \(p\)-curvature inducing the fixed connection on the determinant, by [Cartier descent in families](https://arxiv.org/pdf/2509.00444#page=4). This is a closed condition on the affine space of splittings of the relative jet sequence, represented locally on the base by linear equations and the \(p\)-curvature equations. Iterate for \(a\) steps.

For blocks allow variable determinants of degree zero as well. Choose general stable targets \(D_i\) with \(\bigotimes_i\det D_i\simeq\mathcal O\). For each \(i\) the choices of a determinant \(M_i\) upstairs with \(F^*M_i\simeq\det D_i\) form a torsor under
\[
 P=\ker(F^*:\operatorname{Pic}^0(X^{(a)})\to\operatorname{Pic}^0(X)).
\]
This Verschiebung kernel has length \(q^g\) and \(q^\gamma\) geometric points.

Over this torsor the framed antecedents of \(D_i\) are finite flat of rank \(d_{n_i}\), with \(s_{n_i}\) geometric points over each determinant. Indeed consider the map \(U\mapsto(F^*U,[\det U])\) to the bundle stack with a choice of determinant root in the Picard **scheme**. Its geometric fibres are the fixed-determinant fibres. The identification after pullback fixes the determinant identification uniquely, since the only automorphisms of a line are scalars. Twisting by an \(n_i\)-th root of \(M_i\) reduces them to the trivial-determinant problem. Only a geometric root is needed. By induction the map is generically finite of the asserted degrees. Shrink to its finite flat locus with constant geometric count. The projection forgetting the determinant root is finite, so a general \(D_i\) works for all roots simultaneously. Each block can vary freely subject to the single product condition, since another determinant can compensate.

Imposing \(\bigotimes_i M_i\simeq\mathcal O\) leaves a torsor under \(P^{r-1}\), again with trivialization fixed by the framing. Thus blockwise antecedents have exactly the length and point count on the right sides of the claimed inequalities. For line blocks their scheme is just that torsor.

## The blocks cannot mix formally

For all the indicated antecedents \(U_i\), require for \(i\ne j\)
\[
 \operatorname{Hom}(D_i,D_j)=0,\qquad
 H^1(U_i^\vee\otimes U_j)\longrightarrow H^1(D_i^\vee\otimes D_j)
                 \ \text{injective}.
\]
These are general conditions. For the second it suffices to have no sections of \(U_i^\vee\otimes U_j\) tensored with \(F_*\mathcal O/\mathcal O\). This holds on a sum of general lines with trivial total product, since every cross ratio varies dominantly and this bundle has a proper theta locus by [Raynaud's theorem](https://www.numdam.org/item/BSMF_1982__110__103_0/) for one step. For several steps filter by successive pushforwards of the one-step bundles and use dominance on the Picard varieties. The same specialization separates all target lines. The stack of block tuples with trivialized determinant product is smooth and irreducible, by the smooth determinant maps with irreducible fixed-determinant fibres. Thus the good open is dense, and on the generically finite block map the bad locus cannot dominate. This justifies the conditions for every antecedent of a general tuple.

At each such point the full formal fibre over \(\bigoplus D_i\) equals the blockwise one. Induct over small extensions of local Artin rings. Lift the blocks separately, keeping the total determinant fixed by smoothness. The difference from the given lift is a first cohomology class. Its off-diagonal components pull back to zero since the lower-order identification respects the blocks and the target deformation is constant. By injectivity these components already vanish. Thus the lift splits, and the framing remains diagonal since there are no off-diagonal homomorphisms on the target. The splitting respecting the framing is unique by faithful flatness of Frobenius. This proves the formal assertion, including isolation of the counted points.

## Passing to the geometric generic fibre

Take a smooth scheme chart of the target through this split bundle and base-change the source stack to it. The resulting space is smooth of the same dimension as the chart, since the two bundle stacks have equal dimension. At all the indicated isolated points of the fibre the map is quasi-finite and flat by miracle flatness. After strict henselization of the chart the points lie in disjoint finite flat neighborhoods, one per point, by the local structure of separated quasi-finite morphisms. Thus the geometric generic fibre has at least one point for each neighborhood and total length at least the sum of their ranks. This proves dominance and the two bounds on the stacks.

Over a stable target any antecedent is stable since a subbundle of slope at least zero would pull back to one. The stable determinant-trivialized stacks are \(\mu_n\)-gerbes over the stable moduli spaces, and relative pullback is the identity on the scalar stabilizer, also when \(p\mid n\). Thus the geometric generic fibre with identification computes the same degrees on coarse spaces. Finally the image of the excluded part of a dense open, on the domain of the rational map, has strictly smaller dimension. Remove its closure.
