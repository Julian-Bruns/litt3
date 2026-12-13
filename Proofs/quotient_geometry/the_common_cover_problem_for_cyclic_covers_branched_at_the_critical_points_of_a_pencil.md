# Proof by comparing two critical sets

[Statement](../../Theorems/quotient_geometry/the_common_cover_problem_for_cyclic_covers_branched_at_the_critical_points_of_a_pencil.md). Transitivity uses a connected component of the fibre product over the middle curve. Over any fixed base, covers with the same tame ramification index on every sheet at each point have a common finite étale source. Indeed a component of the normalized fibre product adds nothing to either completed field, since there is just one tame extension of a given degree there.

In particular denote by \(D_S(X)\) any cyclic degree-\(m\) cover branched exactly at a nonempty finite set \(S\) of points of \(X\), up to this equivalence. Doubles exist for even cardinality, triples for every cardinality at least two. For triples choose exponents one and two summing to zero modulo three, and take a cube root using divisibility of the Jacobian. These conditions hold for the critical sets in the test by Riemann–Hurwitz.

If \(S\subsetneq T\), the normalized product of \(D_S(X)\) and \(D_T(X)\) is connected by their distinct branch sets and prime degree. It is étale over \(D_T(X)\), and a cyclic \(m\)-cover over \(D_S(X)\) branched at the inverse image of \(T\setminus S\). Thus
\[
          D_T(X)\sim D_{\pi^{-1}(T\setminus S)}(W),
             \qquad \pi:W=D_S(X)\longrightarrow X .
\]

It suffices to compare \(X\) with arbitrary \(D_S(X)\). For doubles this follows from the [bounded branch test](a_bounded_branch_double_cover_test_for_the_full_common_cover_problem.md). For triples in characteristic two choose [maps with only triple ramification](tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md) on two arbitrary curves, in large degree with disjoint branch sets and one critical point over each branch value. In the compositum of their Galois closures over the line each completion over either curve is tame of degree one or three, the same on every sheet. On each curve the set of points with nontrivial inertia has size at least two, already using the branch values of the other pencil. A cyclic triple with that set therefore shares an étale source with the compositum. The two comparisons suffice by transitivity.

We may assume \(N\mid b=g_X-1\) and \(2N\mid |S|\). Indeed first pull back by a connected étale cover of degree divisible by \(2N\). The marked cyclic cover stays connected by ramification and maps étale to the original one. Such étale degrees are available by cyclic steps for prime-to-characteristic factors. In characteristic \(p>0\) first acquire positive \(p\)-rank using an [ordinary Prym](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes) and take successive étale \(p\)-steps, retaining positive rank by Deuring–Shafarevich. Now \(N\mid g_W-1\) as well.

## Doubles from a square and a square root

First suppose \(f\) on a curve \(V\) has simple zeros and poles, with union \(B\), and only simple ramification, with critical set \(C\). Let \(W_f\) be the double \(u^2=f\). There are two simple pencils
\[
  f^2:V\longrightarrow\mathbf P^1,\qquad
  u:W_f\longrightarrow\mathbf P^1 .
\]
Their critical sets are \(B\cup C\) and the preimage of \(C\), respectively. Indeed at \(B\) the function \(u\) is unramified and away from \(B\) both root and square operations are étale on the target. Consequently the two ramified doubles in the tests share a finite étale cover by the nested-set calculation above. The tests imply \(V\sim W_f\) whenever \(N\mid g_V-1,\deg f\), since the two pencil degrees are \(2\deg f,\deg f\) and \(g_{W_f}-1=2(g_V-1)+\deg f\).

Now write \(|S|=2v\) and take \(L^2=\mathcal O_X(S)\). Choose mutually disjoint reduced divisors \(C_i,D_i\), disjoint also from \(S\), with
\[
 \mathcal O(C_1-D_1)=L,\qquad \mathcal O(C_0-D_0)=L^{-1}.
\]
Take \(\deg D_1,\deg C_0\) large multiples of \(N\), so all four degrees are multiples of \(N\). Put \(E=C_0+C_1+D_0+D_1\). Both divisors
\[
            C_0+C_1-D_0-D_1,\qquad S+C_0+D_1-C_1-D_0
\]
are principal. Their functions \(f_E,f_{S+E}\) may be taken simply ramified and \(f_E\) unramified at \(S\). Indeed choose the large line bundles with the prescribed differences and take general sections. Varying the section for \(C_0\) gives independent jets through order two away from the fixed supports. A nonsimple critical point imposes two conditions at one varying point. At fixed simple zeros and poles there is no ramification, and at \(S\) the first function still has free jets.

Apply the square and root argument to \(f_{S+E}\) on \(X\), and to \(f_E\circ\pi\) on \(W\). The latter is simply ramified because \(f_E\) is unramified at \(S\). This gives
\[
               X\sim D_{S+E}(X)\sim D_{\pi^{-1}E}(W)\sim W .
\]

## Triples in characteristic two

Take \(T\) containing \(S\), of arbitrarily large cardinality divisible by \(N\). By [prescribing the entire critical set](prescribing_every_critical_point_of_a_map_in_characteristic_two.md) on \(X\) and on \(W\), realize \(T\) and \(\pi^{-1}(T\setminus S)\) by simply ramified pencils with distinct branch values. Their degrees are \(|T|-b\) and \(3(|T|-|S|)-(g_W-1)\), both divisible by \(N\). The same nested-set calculation gives \(X\sim D_T(X)\sim W\).

The converse is immediate. Every comparison used only equality along the tested pairs and along finite étale maps, so the argument applies unchanged to any invariant with those equalities.
