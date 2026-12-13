# The index of every projection from the cohomology of a joint image

Let \(P_i=\pi_1(X_i)\) for smooth projective connected curves of genera \(g_i\ge2\) over algebraically closed fields. Let \(H\le\prod_{i=1}^s P_i\) be closed and project onto each factor. Assume
\[
                   A_i=H\cap P_i\ne1
\]
where \(P_i\) stands alone on its coordinate axis. Write \(b_i=g_i-1\). Use continuous cohomology with discrete coefficients.

Fix **one** prime \(\ell\) invertible on every curve and put \(k=\overline{\mathbf F}_\ell\). For each \(i\) choose a simple finite-dimensional \(k\)-representation \(V_i\) of \(P_i\) on which \(A_i\) acts nontrivially. Such choices exist.

For any nonempty set \(I\) of \(t\) coordinates let \(P_I=\prod_{i\in I}P_i\), write \(H_I\) for the projection and \(L_I\) for its kernel on \(H\). Set \(V_I=\boxtimes_{i\in I}V_i\). Then
\[
 \boxed{\quad
     h^t(H,V_I)=[P_I:H_I]\prod_{i\in I} (2b_i\dim V_i).
 \quad}
\]
An infinite index means infinite dimension. Thus a single list of coefficients measures the indices of **all** projections.

In fact let \(W\) be any finite-dimensional continuous \(k\)-representation of \(H\) trivial on \(A_i\) for all \(i\in I\). Then the cohomology of \(V_I\otimes W\) vanishes below \(t\) and
\[
       h^{t+j}(H,V_I\otimes W)
         =[P_I:H_I]\, h^j(L_I,W)\prod_{i\in I}(2b_i\dim V_i)
         \qquad(j\ge0),
\]
with zero when \(h^j(L_I,W)=0\).

## Finiteness and individual maps

For \(2\le m\le s\), the following are equivalent.

1. Every projection to \(m\) coordinates has open image.
2. \(H\) is of type \(\mathrm{FP}_m\) over \(\widehat{\mathbf Z}\), meaning that the trivial module has a profinite projective resolution finitely generated through degree \(m\).
3. Every open subgroup of \(H\) has finite-dimensional \(\mathbf F_\ell\)-cohomology through degree \(m\).

In degree two this is also equivalent to finite presentability as a profinite group.

For the joint image of finitely many epimorphisms from any profinite group, first discard a coordinate whenever its kernel contains another. This leaves the joint group unchanged up to isomorphism and ensures the axis hypothesis. For separable maps out of one curve, lift to the largest étale intermediate targets before doing this. The result applies afresh on every cover. In particular with two incomparable kernels, their [largest common quotient](../common_quotients_of_fundamental_groups_and_the_self_intersection_of_a_comparison.md) has order exactly
\[
             \frac{h^2(H,V_1\boxtimes V_2)}
                  {4b_1b_2\dim V_1\dim V_2}.
\]
The formula uses cohomology of the joint **image**. It does not supply a finite algorithm for computing this dimension from the source curve.

[Proof](../../../Proofs/quotient_geometry/local_actions/the_index_of_every_projection_from_the_cohomology_of_a_joint_image.md)
