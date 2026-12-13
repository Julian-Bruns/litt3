# Independent cyclic directions on the sheets

[Statement](../../Theorems/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md)

## Two ways of using induction

Write \(P=\pi_1(X)\), \(P_0=\pi_1(Z)\) and, for \(T=Z/E\), \(P_T\) for the preimage of \(E\le D\). Choose representatives \(u_i\in P\) for the sheets \(i\in I=D/E\), taking \(u_E=1\). Given a representation \(\varphi:P_T\to B\), induction sends \(x\in P\) to its image \(d\in D\) acting on the sheets with labels
\[
                    \varphi(u_{di}^{-1}xu_i)
\]
on the arrows \(i\to di\). For the natural representation to \(E\) these labels depend only on \(d\). This defines the map from \(D\) in the statement. The fibre product there surjects to \(D\) since all labels can be lifted. Apply the [finite lifting theorem](../../Theorems/quotient_geometry/local_actions/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md) to this surjection and \(P\to D\). The stabilizer of the identity sheet has the required label homomorphism onto \(B_i\). In particular all the different kernel coordinates occur independently.

For the cohomology construction we need a different operation. A cover of \(T\) has **already** been chosen and must be dominated by \(T'\) without losing \(D\). It suffices to find a subgroup of the induced image projecting onto \(D\) whose identity-sheet stabilizer has trivial label there. Take its inverse image as the new base subgroup. We give two cases.

1. For a Galois cover of \(T\) of order coprime to \(|D|\), the induced image has kernel over \(D\) of order coprime to \(|D|\), since it lies in \(B^I\). Take a complement by Schur–Zassenhaus. The indicated stabilizer has trivial label by coprimality.
2. Suppose \(B\) has an abelian normal subgroup \(M\) of order prime to \(\ell\) and quotient cyclic of prime order \(\ell\nmid |D|\). Require \([B,M]=M\), and assume that the \(\ell\)-characters on \(P_0\) supplied by all the conjugates of the cyclic step are independent. For a surjection \(P_T\to B\) the induced image is the full \(B^I\rtimes D\). Use its standard copy of \(D\).

To prove the second assertion, the image of \(P_0\) on each coordinate is all of \(B\). Otherwise \(B\) has a nontrivial quotient of order dividing \(|E|\), impossible since it is solvable with abelianization of order \(\ell\). The image on the product surjects onto \((B/M)^I\) by independence. Its commutator maps onto \(M\) in every coordinate and lies in \(M^I\). Commuting again with a lift of a generator on a single cyclic coordinate produces that whole copy of \(M\) alone. This proves the claim.

## Choosing the cyclic step

For arbitrarily large primes \(\ell\) away from the characteristic and \(|D|\), choose a cyclic cover of \(T\) of degree \(\ell\) with ordinary Prym and with the independence just required.

In fact \(H^1(T,\mathbf F_\ell)=H^1(Z,\mathbf F_\ell)^E\) by averaging. In \(H^1(Z,\mathbf F_\ell)\) there is a regular \(D\)-summand by the [surface module formula](../quotient_geometry/local_actions/wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md). The sum of the basis vectors over \(E\) in this summand has linearly independent translates indexed by \(D/E\). Thus failure of independence on the character space is contained in the zero set of a nonzero minor of degree \(|I|\), accounting for at most \(|I|\ell^{2g_T-1}\) characters.

On the other hand, at most \(O_T(\ell^{2g_T-1})\) characters have some nontrivial multiple on Raynaud theta. Indeed this is a [proper divisor](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md), meeting \(\ell\)-torsion in \(O_T(\ell^{2g_T-2})\) points by the [torsion count](torsion/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). Avoiding it for all nontrivial multiples makes Frobenius bijective on the sum of all nontrivial character spaces in first coherent cohomology, exactly the ordinary Prym condition. The two exceptional counts together leave a choice for large \(\ell\).

## Applying the line and bundle constructions

Use the [uniform positive-line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients) on \(T\), taking the avoided primes to include the characteristic and all primes dividing \(|D|\). We explain why every step can be made from the base.

* For the genus adjustment use the independent ordinary cyclic step just proved and the elementary abelian norm kernels of the line construction. The combined Galois group satisfies case 2, since vanishing norm and coprimality imply \(M=[B,M]\). On the resulting pullback of \(T\) the genus is one modulo each avoided prime, since the base degree is divisible by every one of them.
* Apply the Jacobian multiplication step on this actual pullback, with its own genus. Both that step and killing the residual torsion line are covered by case 1. We now have generation of all positive lines pulled from \(T\).
* On the new intermediate curve use another independent ordinary cyclic step followed by the Verschiebung cover of the Prym. Its group also satisfies case 2 by the norm calculation in the line construction. This kills the maps on \(H^1\) of all effective positive lines there, and hence the originally requested maps.

After each change \(Z'\) is still connected with group \(D\). Properties already achieved persist under further pullback. This allows successive treatment of any finite list of intermediate curves. To pass to the [uniform bundle theorem](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md), its initial degree increase can be made on \(X\) by a cyclic cover of large prime order. All subsequent operations are uniform positive-line steps on the current intermediate curve, so the very same filtration argument applies. Interpolation follows from the restriction sequence.

Finally, apply the first induction construction on the base itself with \(B=D\times C_m\). Taking the kernel of \(C_m\) after this lift keeps the image \(D\) and makes the total degree divisible by \(m\). To keep already realized additional finite actions during any further construction, enlarge the finite Galois cover being preserved to include their joint Galois closure.

## Descending the conclusion by trace

Suppose \(w:W\to T\) is any connected finite étale cover on which \(w^*E\) has a positive line filtration. Enlarge the Galois diagram over \(X\) to include \(W\). We will preserve this enlarged finite action too.

Trace
\[
             H^1(W,w^*E)\longrightarrow H^1(T,E)
\]
is onto, even for degrees divisible by \(p\). Indeed the sheaf trace is onto étale locally by summation, and its kernel has no \(H^2\). Trace commutes with the changes of base. On \(W\), use one uniform positive-line step per flag factor as proved above. This kills the map on first cohomology on \(W\), hence also on \(T\). The base-changed curve over \(T\) need not dominate \(W\). Interpolation follows as before.

For generation, first increase the base degree until even the smallest positive line degree on the new \(W\) exceeds \(\deg w\). The initial degrees are positive integers so this works uniformly. Then for **every** point \(z\) of the current \(T\) the pulled-back bundle twisted down by \(w^*z\) still has a positive filtration. Apply the same uniform argument to \(E(-z)\). Arbitrary values above any \(z\) now lift on all sheets, giving generation. No quotient onto the trivial line can occur, as pulling it to the new \(W\) would contradict its positive flag. The [elementary generation argument](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) therefore produces a positive flag on the new \(T\) itself.

Finally choose a rational \(h>t\) smaller than all jumps of \(P_{>t}E\), ignoring the zero subbundle. On a permitted level choose a line of normalized degree \(h\) by degree divisibility. Twist this subbundle down by that line. It has a positive flag on some auxiliary cover by definition. Apply the trace argument and undo the twist. Generation supplies individual line maps spanning the generic fibre and saturation can only increase their degrees. No larger subspace can occur because all the allowed levels are finite étale levels. The argument applies simultaneously to a finite list by enlarging the diagram and taking a common rank bound.
