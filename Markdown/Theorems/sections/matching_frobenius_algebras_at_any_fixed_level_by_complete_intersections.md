# Matching Frobenius algebras at any fixed level by complete intersections

Fix \(q=p^e>1\) over an algebraically closed field of characteristic \(p\). Let \(X_1,\ldots,X_r\) be any finite list of smooth projective connected curves of genus at least two, \(r\ge2\).

**There is a smooth projective connected curve \(C\) with finite separable maps \(f_i:C\to X_i\) whose [Frobenius algebras](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md) all coincide**
\[
 \mathcal O_C^q[f_i^{-1}\mathcal O_{X_i}]
   =\mathcal O_C^q[f_j^{-1}\mathcal O_{X_j}]\quad\text{for every }i,j .
\]
In particular the maps have exactly the same different divisor. One may arrange all of the following simultaneously.

* At every ramified point all indices are two. In characteristic two the different exponent is two. For each map the branch values are distinct and can avoid a prescribed finite set.
* The map to the product induces a surjection on geometric étale fundamental groups. Each map to a factor has full symmetric monodromy. The degrees can be made arbitrarily large and the maps can be required to ramify.
* The projections to any two factors are jointly birational onto their image. Each such pair can be taken **coreless and without a clump** in the [fibre sense](../../Definitions/correspondences.md). In fact no nonzero rational differential tensors of the same nonzero integral weight on those factors have equal pullbacks.

Thus **no single finite level can separate two curves** by nonexistence of a match. This does not settle the common étale cover problem. The curve depends on \(q\), and a ramified example must have [degree cost at least \(q\)](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md). For a construction with all ramification arising over one value on the line see [equal differents via exact differentials](../pencils/equal_differents_from_one_branch_value_in_every_characteristic.md).

## The space of algebra isomorphisms

Write \(S=\prod X_i^{(e)}\), and \(E_i\) for the pullback to \(S\) of \((F_{X_i}^e)_*\mathcal O_{X_i}\). The scheme over \(S\)
\[
 U=\prod_{i=2}^r\operatorname{Isom}_{\rm alg}(E_i,E_1)
\]
is smooth over the ground field, integral of dimension \(1+(r-1)q\), and has a normal projective compactification with boundary of codimension at least two. After finite purely inseparable base change and reduction the compactification comes from a join of curves and a weighted projective space. A general complete intersection curve avoids the boundary. We cut **on the original space** to keep the maps separable. The curve \(C^{(e)}\subset U\) can be required to pass through any finite list of distinct points of \(U\), with arbitrary finite jets of smooth branches transverse to the projections there, while retaining all conclusions above.

For two factors let \(\rho:U\to X_1^{(e)}\). Its relative tangent bundle is
\[
 T_{U/X_1^{(e)}}\simeq \rho^*(F_{X_1}^e)_* T_{X_1}.
\]
If a smooth complete curve in \(U\) maps étale to the first factor, this bundle restricts to its normal bundle, which cannot be ample. This explains why the ample complete intersections here necessarily retain ramification.

[Proof](../../Proofs/sections/matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md)
