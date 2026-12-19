# Proof by avoiding the whole Frobenius orbit

[Statement](../../Theorems/sections/an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md). The slope of \(B_1\) is \(g-1\) by the sequence for \(F_*\mathcal O\). For any finite-order line \(U\) of order prime to \(p\) on \(Y\), the sequence
\[
              0\to U\to F_*U^p\to B_Y\otimes U\to0
\]
identifies \(H^0(B_Y\otimes U)\) with the kernel of Frobenius on \(H^1(U)\). Indeed the map on global sections of the first two terms is an isomorphism, also for the trivial line. Thus ordinariness is equivalent to vanishing for the whole power orbit. The exact-forms bundle commutes with étale pullback.

When \(\epsilon=-1\) we may replace \(U\) by \(U^{-1}\) without changing the vanishing, by the perfect alternating Cartier pairing \(B_1^\vee K_X=B_1\), Serre duality and Euler characteristic zero. In fact for odd \(p\) the pairing on local primitives is \((a,b)\mapsto\mathcal C(a\,db)\), nondegenerate by the local power basis. Thus we need to test
\[
          T\otimes u^*\bigl((\beta z)^{(\epsilon p)^i}\bigr)
\]
for every \(i\), since \(T^{em}=1\).

By the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md), meeting \(W_s(B_1)\) in even one of the indicated cosets forces nonvanishing for every \(z\) at that step. If they all miss, for each of the finitely many powers of \(\beta\) only a proper closed subset of twists in \(P\) can fail. Choose \(z\) of large prime order with all nonzero multiples avoiding the union by [cyclic avoidance](a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). The section assertion follows from the same transform calculation since the twist \(z\) is absorbed in \(P\).

For the uniform assertion, properness on the quotient gives a proper exceptional locus in \(J_X\). Apply cyclic avoidance directly on \(J_X\), then absorb the twist in \(A\).

For the rank-two assertion Mukai–Sakai gives a saturated line of degree at least \((\deg E-g)/2\), hence nonnegative. In degree zero use [ordinary lifting](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) since \(g-1\ge g-h+s\). A positive line already suffices otherwise. The deck translations lie in \(\ker(m\lambda)\), so preserve \(M^m\) and the twisting character. Ordinary lifting gives a solvable Galois cover over \(X\). Apply [uniform interpolation over that level](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) for the remaining conclusions.
