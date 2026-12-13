# Compatible monodromy bounds local disagreement along every path

Let \(f:C\to X,\ g:C\to Y\) be finite separable maps of smooth projective connected hyperbolic curves over an algebraically closed field. Keep these endpoints and use the degrees \(d,e\) on this source. Put \(b_Z=g_Z-1\).

Call two finite monodromy actions **compatible** when they are representations of \(\Pi_X,\Pi_Y\) in the same finite group and their pullbacks to \(\Pi_C\) agree up to conjugacy. Their size here is the **smaller** order of the two images. Equivalently one can use paired finite étale covers with isomorphic pullbacks and take the orders of the permutation groups. Two connected such covers of degree \(m\) give size at least \(m\).

## A threshold for recovering a true cover

In positive characteristic suppose the maps [match at \(q=p^a>1\)](../sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md). This requires
\(k[[t^q,x(t)]]=k[[t^q,y(t)]]\)
at each source point, for parameters on the three curves. If
\[
                        q>4(b_X+b_Y)
\]
and there are compatible actions of unbounded size, the joint normalization of the two maps is an actual common finite étale cover.

In fact put \(\epsilon=1-4(b_X+b_Y)/q\). Unless the joint normalization is étale over both endpoints, **every** compatible pair has size at most
\[
                (de)^N,\qquad
       N=\left\lfloor\frac{d b_X+e b_Y}{q\epsilon^2}\right\rfloor+1.
\]
This holds with the degrees on any further finite separable source refinement. It also holds on any étale changes of the endpoints with the genera there. For Bolza and \(R_{125}\) the threshold is \(248\), so the first power of five covered is \(625\).

## The restriction in every characteristic

An alternating path uses the two maps and their reversals. Form the iterated fibre product over the intermediate curves and take the normalization of **any** component. At a point there compare the two completed endpoint fields inside the completed source field. Call the path at this point *disagreeing* if these embedded fields differ.

Suppose there are compatible actions of unbounded size. There are weights \(0\le t(v)\le1\) on the points of \(X\amalg Y\) such that **every** disagreeing path with endpoints \(v,w\), of any length, has
\[
             t(v)+t(w)\ge1.
\]
One can achieve the bounds
\[
  \sum_X t\le 4 b_X+2(e/d)b_Y,\qquad
  \sum_Y t\le 4 b_Y+2(d/e)b_X .
\]
For a match at \(q\) one can instead use \(\sum_X t\le4 b_X/q,\ \sum_Y t\le4 b_Y/q\). Thus outside the finite set where \(t\ge1/2\), all paths agree locally, even ones passing through that set. Any finite list of paths violating these inequalities bounds all compatible actions, with a [finite-length estimate](a_reversible_walk_bound_for_matching_labels_along_every_path.md) in the proof.

## Application to the joint fundamental group image

When both maps induce surjections of fundamental groups, unbounded size is equivalent to infinite index of the joint image in \(\Pi_X\times\Pi_Y\), by the [shared quotient](common_quotients_of_fundamental_groups_and_the_self_intersection_of_a_comparison.md). For any pair of maps one can first take the joint normalization and lift to the two largest étale intermediate targets to get surjections. In that diagram the large-\(q\) conclusion says that either both lifted maps are isomorphisms or the joint image is open with the indicated index bound. Use the **lifted genera** for the threshold.

The original threshold requires systems defined on the original endpoints. No converse on the original endpoints is used. The result tests the given maps and does not decide existence on a different source.

[Proof](../../Proofs/recognition/compatible_monodromy_bounds_local_disagreement_along_every_path.md) · [Other recovery tests](recovering_etale_maps_from_the_common_part_of_first_cohomology.md)
