# Proof by taking two traces of a quadratic differential

[Statement](../../Theorems/deformations/separating_two_etale_maps_by_deforming_the_target.md). By Riemann–Hurwitz both maps have degree \(d\) and \(g_W-1=d(g-1)\). A tangent class lifts as required exactly when its pullbacks by \(u,v\) agree in \(H^1(W,T_W)\), by [marked deformation theory](../../Definitions/marked_curve_deformations.md). By Serre duality it suffices to bound the rank of the difference of the traces on quadratic differentials.

Choose \(g-2\) points of \(T\) such that all their fibres for both maps are disjoint. This is possible successively, avoiding the finite coincidence set and the finitely many images of points already used. On the union \(E\) of these fibres prescribe arbitrary values of a quadratic differential. The obstruction is dual to \(H^0(W,T_W(E))\), which vanishes since
\[
                  2d(g-2)<2d(g-1).
\]
At each chosen point the two traces sum the transported values over disjoint sets. One nonzero value on a single sheet realizes an arbitrary difference there. This proves the rank bound.

## Passing to curves over the ground field

For fixed \(d\), use the stack of a target, a source and two distinct étale maps. It is of finite type. Indeed the genera are fixed, maps are parametrized by graphs of fixed Hilbert polynomial using tricanonical embeddings, and the étale condition is open. The isomorphism identifying the two maps' sources is part of the data when starting from two separate covers. The relative tangent space over the target is zero. Étale covers lift uniquely through nilpotent thickenings and the source has no infinitesimal automorphisms. Equivalently a morphism to the fixed target has no infinitesimal variation since the pulled-back tangent line is negative.

Thus in étale charts the tangent dimensions are at most \(3g-3-(g-2)=2g-1\), also in positive characteristic. Taking the closure of the finite union of the images through degree \(D\) gives the claimed bound. In particular no generic point is in any of the images.

## Ensuring the group action

Start with a rational nodal stable curve obtained by identifying \(g\) disjoint pairs of points. Take a copy of the normalization for each element of \(G\). For the \(i\)-th node glue from copy \(s\) to copy \(s h_i\), with the \(h_i\) generating \(G\). This gives a connected étale cover with left \(G\)-action, including at the nodes. Every subgroup quotient has rational components. For all these curves Frobenius on \(H^1(\mathcal O)\) in positive characteristic is bijective by the normalization sequence, which computes it on the cohomology of the dual graph.

Smooth the base nodes in the given characteristic, using the [deformation space of stable curves](https://stacks.math.columbia.edu/tag/0E99) with a smoothing parameter for each node. The cover and group action extend over a complete local trait by [invariance of finite étale covers for a proper family over a henselian local ring](https://stacks.math.columbia.edu/tag/0BQC). The lifted map is a torsor by the same equivalence. Geometric connectedness follows from upper semicontinuity of \(h^0(\mathcal O)\). Invertibility of Frobenius on \(H^1(\mathcal O)\) persists on the smooth generic fibres by cohomology and base change and openness of nonvanishing of the determinant.

The stack of such connected étale \(G\)-covers is étale over the smooth target moduli stack in the sense of étale local charts, by finite type and unique infinitesimal lifting including the action. Its nonempty ordinary locus (or the full stack in characteristic zero) therefore has open image. Intersect with the dense open above and take a point over the algebraically closed ground field.

## All spans at the chosen bound

The two composites from the source to \(T\) agree by uniqueness. The source therefore maps to one component of the fibre product over \(T\), and the map to that component is étale. The components correspond to the diagonal \(G\)-orbits on \(G/A\times G/B\), with stabilizers as displayed. Conversely both projections from any component are étale by base change.
