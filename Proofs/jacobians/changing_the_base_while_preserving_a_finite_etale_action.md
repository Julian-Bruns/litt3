# Proof by a Sylow normalizer and trace

[Statement](../../Theorems/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md). We show that each step of the [positive-line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients) on \(T=Z/E\) can be dominated by a permitted change of base. Include all primes of \(|D|\) among the avoided primes.

## Dominating a cover of an intermediate curve

Consider a Galois step over \(T\) of group \(B\). Work in a common Galois closure over \(X\) with group \(J\), kernel \(K\) over \(D\), chosen minimal. The subgroup over \(E\) maps onto \(B\) by restriction. The conjugates of this map on \(K\) embed \(K\) in a product of copies of \(B\). We need a subgroup of \(J\) surjecting to \(D\) whose intersection with the subgroup over \(E\) maps trivially to \(B\). Its fixed field gives the required base change.

If \(|B|\) is prime to \(|D|\), take a complement to \(K\) by Schur–Zassenhaus. Otherwise the construction uses a cyclic prime step of order \(\ell\nmid |D|\) followed by an abelian step \(M\) of order prime to \(\ell\), with cyclic norm zero. Thus \(B=M\rtimes C_\ell\) and a Sylow \(\ell\)-subgroup is self-normalizing since \(M^{C_\ell}=0\).

Every conjugate projection of \(K\) is onto \(B\), since the quotient is a quotient of \(E\) whereas every nontrivial quotient of \(B\) has order divisible by \(\ell\). For a Sylow \(\ell\)-subgroup \(S\le K\), its normalizer in \(J\) surjects onto \(D\) by conjugacy in \(K\). The kernel \(N_K(S)\) projects into a Sylow \(\ell\)-subgroup in each coordinate, so equals \(S\). Take a complement to \(S\) in this normalizer. Its elements over \(E\) normalize the image of \(S\) in \(B\), so have trivial image there by coprimality.

Apply the steps successively to the current pullbacks. Previously achieved generation and vanishing persist. The genus adjustment in the line construction, applied on the base itself, makes the degree divisible by any prescribed primes. Repeat for their powers. This gives the positive-line conclusion simultaneously on all intermediate curves.

## Descending the conclusion by trace

Suppose \(w:W\to T\) is any connected finite étale cover on which \(w^*E\) has a positive line filtration. Enlarge the Galois diagram over \(X\) to include \(W\). We will preserve this enlarged finite action too.

Trace
\[
             H^1(W,w^*E)\longrightarrow H^1(T,E)
\]
is onto, even for degrees divisible by \(p\). Indeed the sheaf trace is onto étale locally by summation, and its kernel has no \(H^2\). Trace commutes with the changes of base. On \(W\), use one uniform positive-line step per flag factor as proved above. The [strict quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md#a-uniform-positive-filtration) supplies such flags on one fixed auxiliary cover for all bundles of bounded rank satisfying it. This kills the map on first cohomology on \(W\), hence also on \(T\). The base-changed curve over \(T\) need not dominate \(W\). Interpolation follows as before.

For generation, first increase the base degree until even the smallest positive line degree on the new \(W\) exceeds \(\deg w\). The initial degrees are positive integers so this works uniformly. Then for **every** point \(z\) of the current \(T\) the pulled-back bundle twisted down by \(w^*z\) still has a positive filtration. Apply the same uniform argument to \(E(-z)\). Arbitrary values above any \(z\) now lift on all sheets, giving generation. No quotient onto the trivial line can occur, as pulling it to the new \(W\) would contradict its positive flag. The [elementary generation argument](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) therefore produces a positive flag on the new \(T\) itself.

Finally choose a rational \(h>t\) smaller than all jumps of \(P_{>t}E\), ignoring the zero subbundle. On a permitted level choose a line of normalized degree \(h\) by degree divisibility. Twist this subbundle down by that line. It has a positive flag on some auxiliary cover by definition. Apply the trace argument and undo the twist. Generation supplies individual line maps spanning the generic fibre and saturation can only increase their degrees. No larger subspace can occur because all the allowed levels are finite étale levels. The argument applies simultaneously to a finite list by enlarging the diagram and taking a common rank bound.
