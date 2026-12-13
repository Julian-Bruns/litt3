# Proof by varying horizontal frames along a line flag

[Statement](../../../Theorems/quotient_geometry/local_actions/lifting_finite_actions_through_frobenius_of_special_linear_groups.md)

## Ratios

Frobenius pullback of a twisted torsor is extension of structure group by group Frobenius, as is seen on transition functions. Since \(F_H^a\) kills \(A\), this gives the displayed identification. The pointed reduction to \(H'\) maps onto \(G\) by saturation of \(u^*T\). Thus the homomorphism \(j\) lands in \(H'^{(q)}\), and the displayed identification restricts to that reduction. All the indicated points over \(x\) lie in it, because the reduction still maps onto the prescribed torsor and \(A\) is local. Consequently frame ratios belong to \(H'^{(q)}\). Their images in \(G^{(q)}\) are the identity because the corresponding frames come from the same point of the original torsor on \(X\).

For \(A=L[a]\), take ratios whose derivatives form a basis. Using a parameter at \(x\), multiply the resulting jets with independent variables to get a map
\[
         \operatorname{Spec} k[t_1,\ldots,t_d]/(t_1^q,\ldots,t_d^q)
                    \longrightarrow L^{(q)}[a],
          \qquad d=\dim L .
\]
It is an isomorphism on tangent spaces, hence a closed immersion by nilpotence and Nakayama. The lengths agree by smoothness of \(L\). Thus the ratios force \(H'\) to contain \(A\). Together with surjectivity to \(G\) this gives \(H'=H\).

## The bundle to descend

For the indicated fibre product, lifting amounts to giving an \(L\)-torsor with an identification of its extension by \(F^a\) with the given \(L^{(q)}\)-torsor. Indeed taking the fibre product of the two identified torsors gives the lift, locally trivial by faithful flatness of group Frobenius. The pointing is unique over the given one.

An \(L^{(q)}\)-torsor amounts to a finite étale sheet set \(S\to X\) with a determinant-trivialized rank-\(n\) bundle \(E\) on \(S\). This follows by labelling the sheets étale locally and specifying the determinant-one frames on each. Here \(E\) has finite monodromy on every component, since the finite \(G\)-torsor supplies the frames. In particular it is semistable of degree zero by pullback to a smooth curve dominating a reduced component of a trivializing torsor. Under scalar twists the lifting problem on \(S\) is ordinary Frobenius descent of \(E\) with determinant. The permutation action is unchanged.

Preserve a Galois diagram containing \(S\), the component torsor of \(T\) and any other required finite actions. This keeps \(T\) saturated. Indeed étale pullback preserves the connected kernel of Nori's group by [Esnault–Hô Hai–Sun, Theorem 3.5](https://page.mi.fu-berlin.de/esnault/preprints/helene/83nori070514c.pdf#page=13), and we retain the component image. If we are working over another base, include the Galois closures of these covers over that base.

## Forcing independent derivatives

Choose \(\epsilon>0\) so small that the widths of the [bounded flags](../../jacobians/line_flags_with_bounded_degrees_on_finite_etale_covers.md) with this error are strictly below \(\lambda_X\), using its scaled value on each component of \(S\). First increase the base degree to have enough distinct lifts of \(x\), one reference lift and one for each of the \(d=|I|(n^2-1)\) directions below. Mark all their sheets in \(S\). Increase degree sufficiently that the cost \(q\) times the number of marks on each component fits in the strict margin for [filtered descent with jets](../../jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md#filtered-descent-and-jets). Keep one lift of each marked base point at each subsequent step.

Fix a basis of the Lie algebra on each sheet consisting of rank-one traceless matrices \(v\otimes\phi\), with \(\phi(v)=0\), in the coordinates supplied by \(T_x\). Such matrices span, since they include the off-diagonal units, and
\[
                   (e_i+e_j)\otimes(e_i^\vee-e_j^\vee)
\]
adds each difference of diagonal units modulo the off-diagonal ones. At the base lift assigned to such a matrix prescribe the first flag line \(kv\) on the indicated sheet. Apply the bounded flag theorem with these values. Make a further permitted degree change to choose \(q\)-th roots of the line factors, taking their product trivial with its given determinant identification.

At each mark take a flag-adapted frame on the length-\(q\) disc inducing the chosen root frames on the graded pieces. Choose these frames with determinant one. Normalize each by a constant matrix on the right to make its value at the centre the given frame from \(T_x\). Normalize **after** making any allowed change to the adapted frame. In the adapted frame one may add an arbitrary multiple of \(t\) times the first column to any of the later columns. Thus the derivative of the normalized frame can be varied by any \(v\otimes\phi\) annihilating the first line. This operation does not move its central value or change the graded frames.

Use the reference lift to identify the frame torsor on \(qx\). For each assigned lift the derivative of the frame ratio with the reference is now a fixed vector plus an arbitrary scalar times the assigned basis vector. The determinant in these \(d\) scalars is nonzero as a polynomial, by its top term. Choose scalars giving a basis. Apply filtered descent with these adapted frames, before constant normalization. All the constant normalizations are horizontal too, by perfectness. The resulting lift is saturated by the ratio criterion, since its ratios map to exactly these matrices and \(A=L[a]\) maps identically to the kernel in \(L\).

Every step uses permitted changes of the base. The finitely many constructions can be made in succession, preserving the component images of those already lifted.
