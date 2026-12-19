# A Cartier pairing on regular exact differentials

Let \(X/k\) be a smooth projective connected curve over an algebraically closed field of odd characteristic \(p\). There is an alternating pairing on its regular Cartier-killed differentials,
\[
(dU,dV)\longmapsto C(U\,dV)\in H^0(X,\omega_X),
\]
semilinear in both arguments with the inverse Frobenius on scalars. Rational primitives may be used. The result is independent of them, is regular, and commutes with separable pullback. On rational exact differentials it is nondegenerate over \(k(X)^p\), using the inverse Frobenius to identify the scalar field of the target.

On a hyperelliptic curve the regular pairing is zero, so the rational span of the global Cartier kernel has dimension at most \((p-1)/2\). On any finite étale span with two pulled-back rational Lagrangians \(L_1,L_2\), the cross matrix has rank
\[
(p-1)/2-\dim_{k(Z)^p}\bigl(L_1\cap L_2\bigr).
\]
See the [local lower bound by orders](local_orders_bound_cartier_pairings_and_exclude_additive_solutions_on_hyperelliptic_levels.md) for primitive powers, including Roquette endpoints. If the mixed map on Jacobians is zero, the cross entries have zero trace to both endpoints. More precisely each trace is the Cartier pairing against the corresponding pullback followed by trace. More generally, under an abelian automorphism group of order prime to \(p\), the entry from weights \(\chi,\psi\) has weight \((\chi\psi)^{1/p}\).

## A maximal system with short zero orders

Put \(m=(p-1)/2\). Suppose an isotropic space \(P\) of regular exact forms has dimension \(m\) and no nonzero member has a zero of order at least \(p\). Then \(P\) equals its full perpendicular among the regular exact forms. This holds after every finite étale pullback, taking the pulled-back \(P\) and testing against **all** exact forms on the new level. If the pairing on that level vanishes, in particular on a hyperelliptic level, its entire Cartier kernel is pulled back and has dimension \(m\).

Any hyperelliptic curve admitting an étale map to a superspecial curve of genus \(m\ge2\) must therefore have \(a=m\) and a basepoint-free Cartier kernel. **All such maps on that source give a single embedded field**, and the target is \(R_p\). More generally take two finite étale maps on any smooth connected projective source to superspecial curves of genus \(m\ge2\), the first hyperelliptic. Their embedded fields coincide exactly when every cross pairing of pulled-back canonical forms vanishes.

In the [branch interpolation range](../partners/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md) \(r\ge-1\) the only possibility is an isomorphism, with both curves isomorphic to \(R_p\).

[Proof](../../Proofs/equations/pairing_of_regular_exact_differentials.md)
