# Proof by a positive line in the kernel of the constant terms

[Statement](../../../Theorems/quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md). For nonempty \(H\) use the [fixed-power construction](one_branch_maps_with_prescribed_wild_completions_off_a_small_divisor.md#fixed-power) with \(q=5\). We prove the assertion without \(H\). All level changes are connected finite étale. We pull up previously chosen bundles and sections.

## A pencil of local primitives

Fix \(\theta^2=K\) and take a line \(L\) of degree \(l=\rho b\), first clearing denominators by covers. Prime-to-five degrees are available by cyclic covers. For factors of five first obtain positive five-rank using an [ordinary Prym](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes), then use étale cyclic covers of degree five. The [exact-square theorem](../../cartier_and_spin/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) gives a section \(w\) of \(\theta L^{-5}\) with simple zeros \(J\) and \(C(w^2)=0\) in local frames. For \(R_q:y^2=x^q-x\), \(q=5^n\), the exact form \(dx/y=-2\,dy\) has order \(q-3\) at infinity and no other zeros or poles, giving \(\delta_X\le2/(q-3)\).

In a frame of \(L\) take a local regular primitive \(r\) of \(w^2\). The two sections
\[
                           w,\quad r w
\]
span a subbundle of \(F_*\theta\) with line factors \(L,L^3\). Indeed frame changes multiply \(w\) by a fifth power and \(r\) by the corresponding tenth power up to addition of a fifth power. After subtracting a local constant from \(r\), the orders are \(0,1\) away from \(J\) and \(1,4\) on \(J\). Generate this bundle by [positive line pullback](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). A general section
\[
                         s=w(c^5+r d^5)
\]
has simple zeros \(D\) containing \(J\). A double zero costs two conditions away from \(J\), and one at each point of \(J\). Also \(s^2\) is exact since \(dr,r\,dr,r^2dr\) are exact. Here \(\deg D=b\), \(\deg J=b-5l\).

## The constant terms

Choose \(z\) at each point of \(D\) with \(s^2=d(z^3)\), by taking a cube root of a primitive of order three. There is a primitive \(f_0\) of \(s^2\) with poles bounded by \(5D\) on a level. Indeed take fifth roots of differences of regular local primitives and kill their class in \(H^1(\mathcal O(D))\) by positive line pullback. We may correct \(f_0\) by \(G^5\) with \(G\in H^0(\mathcal O(D))\). Prescribe the constant terms of \(G\) everywhere on \(D\), and its polar coefficients on \(S\subset D\) with \(|S\setminus J|<6l-b\).

Let \(M\subset F_*\mathcal O(D)\) be the kernel of the homogeneous conditions. Put \(T=L^6\theta^{-1}\). The section \(w^6\) of \(\theta T^{-5}\) gives a nonzero map
\[
                       T(-[S\setminus J])\longrightarrow M
\]
by dividing by \(s\), where brackets mean the reduced divisor. At \(J\) the ratio vanishes to order five. Elsewhere on \(D\) write coefficients in the frame \(\sqrt{dz}\), so \(s\) is a constant times \(z\). The Wronskian
\[
                        w s'-s w'=d^5 w^4
\]
has no linear term on the left. Hence \(w'(0)=0\), since \(w(0)d(0)\ne0\). Thus \(w^6/s\) has zero constant term. At the extra points of \(S\) the twist also kills its polar term.

The line has positive degree. Every proper nonzero quotient \(Q\) of \(M\), of rank \(5-j\), satisfies by the [jet kernel estimate](../../jacobians/interpolating_arbitrary_local_linear_conditions_on_jets_after_etale_pullback.md#interpolation)
\[
      \deg Q-(\operatorname{rk}Q-1)b\ \ge\ jb/5-|S|>0 ,
\]
since \(|S|<l<b/5\). Saturate the line. The quotient satisfies the [strict quotient bound](../../jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) for all its quotients. Thus \(M\) has a [positive line filtration on a level](../../jacobians/positive_line_filtrations_and_cohomology_on_the_etale_tower.md). This gives interpolation of all the stated data and generation of the homogeneous kernel. At points outside \(S\) the polar coefficients can simultaneously avoid the values cancelling the desired poles, since the free polar functional is independent of the constant term. Taking fifth powers proves the prescription.

## Local comparison

For zero constant terms use the [local normal closure calculation](one_branch_maps_with_prescribed_wild_completions_off_a_small_divisor.md#the-normal-closure) with \(n=1,j=2\). Equivalently the only reduced polar coefficient of \(A f^2\) is \((A a_P^2)^{1/5}+2A a_P\) at order two. Its vanishing gives the stated scalar. The classes determine the completed fields over the line.

Distinct classes give an elementary abelian compositum in which every nontrivial character has break two, hence both projections have break two. Equal classes give two étale projections. At \(H\), the pole order eighteen of \(f^2\) gives the claimed break and coprimality gives index nine over Bolza. Any nonsplit local equation implies global connectedness. When all the \(a_P^3\) agree and \(H=0\), scaling \(f\) makes the common class that of \(1\), yielding two étale maps on any component. Conversely pull back the coordinate \(f\) from Bolza on a common étale source. Its local equation gives these expansions by the [break-two calculation](one_branch_maps_of_break_four_or_two_from_exact_powers.md#local-calculation).
