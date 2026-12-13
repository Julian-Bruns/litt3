# Proof by keeping all diagonal antecedents

[Statement](../../Theorems/recognition/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md). Dominance alone also follows from [Cao–Su, Theorem 3.15 and Lemma 3.19](https://arxiv.org/pdf/2509.00444#page=9). We keep track of the fibres instead.

## The special fibre with identification

Use the smooth stacks of rank \(n\) bundles with a determinant trivialization. Relative pullback is representable, separated and locally of finite type. For one step its fibre over a family is the space of relative connections with zero \(p\)-curvature inducing the fixed connection on the determinant, by [Cartier descent in families](https://arxiv.org/pdf/2509.00444#page=4). This is a closed condition on the affine space of splittings of the relative jet sequence, represented locally on the base by linear equations and the \(p\)-curvature equations. Iterate for \(a\) steps.

Put \(P=\ker(F^*:\operatorname{Pic}^0(X^{(a)})\to\operatorname{Pic}^0(X))\). This is the kernel of Verschiebung, of length \(q^g\) with \(q^\gamma\) geometric points. Choose a general sum \(D=\bigoplus L_i\) of degree-zero lines with product trivial on the twist. Require that the \(F^*L_i\) be distinct and, for **every** \(T\in P(k)\), that each off-diagonal \(L_iL_j^{-1}T\) avoid the theta locus of \(F_*\mathcal O_X/\mathcal O_{X^{(a)}}\). This locus is proper by [Raynaud's theorem](https://www.numdam.org/item/BSMF_1982__110__103_0/) for one step. For several steps use the successive pushforwards of the one-step bundles and dominance of pullbacks on the degree-zero Picard varieties. Each ratio varies dominantly as the lines vary with product fixed. Thus \(F^*\) on first cohomology of every indicated ratio is injective.

Over \(F^*D\) take the points
\[
          D_T=\bigoplus_i L_i T_i,\qquad
               T_i\in P(k),\quad\prod_i T_i=1,
\]
with diagonal identifications of the pullbacks. These are distinct because the target summands are distinct. At each point the formal fibre equals the formal fibre for diagonal deformations alone.

Indeed induct over small extensions of local Artin rings. Lift the lines separately subject to their product by lifting the first \(n-1\). Compare this diagonal lift with the given deformation in first cohomology. After pullback the comparison is diagonal, since the prescribed lower-order identification is diagonal by vanishing of off-diagonal homomorphisms, and both bundles upstairs are sums of line deformations. Off-diagonal injectivity forces the comparison downstairs to be diagonal as well. This gives a splitting with the required determinant and the new identification is again diagonal. Choices of diagonal scalars of product one in the identification are absorbed by the identical scalars downstairs. The formal fibre therefore equals the completion of \(P^{n-1}\) at the chosen tuple. This gives the stated lengths.

## Passing to the geometric generic fibre

Take a smooth scheme chart of the target through this split bundle and base-change the source stack to it. The resulting space is smooth of the same dimension as the chart, since the two bundle stacks have equal dimension. At all the indicated isolated points of the fibre the map is quasi-finite and flat by miracle flatness. After strict henselization of the chart the points lie in disjoint finite flat neighborhoods, one per point, by the local structure of separated quasi-finite morphisms. Thus the geometric generic fibre has at least one point for each neighborhood and total length at least the sum of their ranks. This proves dominance and the two bounds on the stacks.

Over a stable target any antecedent is stable since a subbundle of slope at least zero would pull back to one. The stable determinant-trivialized stacks are \(\mu_n\)-gerbes over the stable moduli spaces, and relative pullback is the identity on the scalar stabilizer, also when \(p\mid n\). Thus the geometric generic fibre with identification computes the same degrees on coarse spaces. Finally the image of the excluded part of a dense open, on the domain of the rational map, has strictly smaller dimension. Remove its closure.
