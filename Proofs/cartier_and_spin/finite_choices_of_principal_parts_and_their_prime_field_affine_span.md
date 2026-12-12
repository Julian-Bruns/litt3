# Proof by distributing the choices on an ordinary Prym cover

[Statement](../../Theorems/cartier_and_spin/finite_choices_of_principal_parts_and_their_prime_field_affine_span.md)

Start at any level where the affine choices work modulo the Frobenius-stable part. Take a cyclic étale cover \(\pi\) of sufficiently large prime degree \(\ell\ne p\) with ordinary Prym, as in the [positive-line argument](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). Trace on \(H^1(\mathcal O)\) is split by \(\pi^*/\ell\). Its kernel is the tangent space of the Prym and Frobenius is bijective there. Thus projection to the nilpotent factor is identified on the two levels by normalized trace.

For an affine combination \(\sum_{i=1}^s b_i T_i\), with \(b_i\in\mathbf F_p\) summing to one, choose nonnegative integers \(m_i\equiv\ell b_i\bmod p\) summing to \(\ell\). Use least residues and add the remaining multiple of \(p\) to one entry. It suffices that \(\ell\ge (p-1)s\). Put \(T_i\) on \(m_i\) sheets. Normalized trace gives exactly the chosen combination, since the maps are étale. Do this independently at every point. The resulting error is Frobenius-stable and is killed by one elementary abelian étale \(p\)-cover by [Artin–Schreier theory](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets). Repeat the labels on the final cover.

Conversely the original choices are among the enlarged ones. To descend the nilpotent test in the restricted assertion, apply normalized trace to the choices before killing the stable error. Trace commutes with Frobenius and averages the lists with weights in \(\mathbf F_p\).

The affine span of \(\mu_n\) contains zero by averaging all its elements. Its linear span is a finite subring of \(k\) containing one, hence is the field \(k_n\). Apply the result to the lists \((a T_P)^{p^{e-1}}\). The criterion for a primitive with the resulting \(p\)-th powers as polar parts is exactly the [boundary calculation](pure_power_poles_for_primitives_on_an_etale_tower.md).
