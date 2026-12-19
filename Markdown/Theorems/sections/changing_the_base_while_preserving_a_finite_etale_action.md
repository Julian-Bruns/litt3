# Changing the base while preserving a finite étale action

Let \(X/k\) be a smooth projective connected curve of genus at least two over an algebraically closed field of positive characteristic. Fix a connected étale Galois cover \(Z\to X\) of finite group \(D\) and finitely many intermediate curves \(T_i=Z/D_i\). All base changes below are connected finite étale \(X'\to X\) with \(Z'=Z\times_X X'\) **connected**. In particular every \(T_i'=T_i\times_X X'\) stays connected and the original permutation actions on its sheets are unchanged.

**Cohomology and interpolation upstairs.** Fix a rank bound \(r\). One such change suffices for all \(T_i\) and every bundle \(E\) of rank at most \(r\) on \(T_i\) satisfying the [sharp quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md)
\[
      \deg Q>(\operatorname{rk} Q-1)(g_{T_i}-1)
                     \qquad(0\ne Q\text{ a quotient bundle of }E).
\]
On \(T_i'\) the pullback of \(E\) is globally generated and the pullback map on \(H^1\) vanishes. For a finite subscheme \(L\subset T_i\), if \(E(-L)\) satisfies the bound, all prescribed jets on \(L\) lift simultaneously on every sheet of \(T_i'\). Moreover fix \(n\ge1\). On that same final base, prescribe **independent** jets over the whole inverse image of any length-\(n\) subscheme of \(X'\), with different data on different sheets of \(T_i'/X'\). In particular this covers every subscheme of length at most \(n\) on \(T_i'\). The degree of \(X'/X\) may be required to be divisible by any fixed integer. The base change need not be Galois.

## The exact line filtration survives all these requirements

Fix bundles \(E_i\) on the \(T_i\). The [filtration by lines on the étale tower](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) is unchanged if one uses only the allowed changes of base. More precisely, for any real \(t_i\), the pullback of \(P_{>t_i}E_i\) has a full flag by lines of normalized degree \(>t_i\) on one such level. Its generic fibre is spanned by individual lines of these degrees there. Degrees on \(T_i'\) are divided by \([X':X]\). In particular all the jumps are unchanged, without asserting attainment at an endpoint.

The generation, annihilation and interpolation conclusions above also hold with the sharp quotient hypothesis replaced by the exact condition of a positive last jump, imposed on \(E(-L)\) for interpolation. This is uniform for bounded ranks whenever the positive flags can be obtained on fixed auxiliary covers of the \(T_i\). These auxiliary covers may be arbitrary and need not themselves be allowed changes of base.

These changes can be combined with [prescribed finite actions on each sheet](../recognition/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md#simultaneous-lifts-on-intermediate-curves). First realize the extra actions, then include their Galois closures in the diagram being preserved.

[Proof](../../Proofs/sections/changing_the_base_while_preserving_a_finite_etale_action.md) · [Line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md)
