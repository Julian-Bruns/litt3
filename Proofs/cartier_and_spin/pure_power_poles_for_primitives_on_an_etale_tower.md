# Proof by lifting a principal-parts class under Frobenius

[Statement](../../Theorems/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md)

The polar part of a rational primitive \(f_0\) is a \(p\)-th power since \(df_0\) is regular. Changing the primitive adds a rational \(p\)-th power, so the boundary \(\xi_\omega\) is well defined. It is killed by \(F\). If it vanishes, subtracting a rational \(p\)-th power leaves a global regular function, so \(\omega=0\). This construction commutes with étale pullback.

On any one level a list \(Q^p\) is exactly the polar part of a primitive of \(\omega\) if and only if \([Q]=\xi_\omega\). Indeed the difference of the two lists of \(p\)-th roots must come from a single rational function, which is exactly the boundary condition. For \(Q=P^{p^{a-1}}\), the [degree-zero pullback criterion](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) gives the fixed-pole assertion. A class killed on an étale level is precisely one in the stable factor. Since \(F\xi_\omega=0\), after any successful exponent the nilpotent projection on the left vanishes for all larger exponents. Scaling the data does not affect that vanishing.

For free poles, [surjectivity on the étale tower](../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) gives one finite étale level on which every class from \(X\) has a preimage under \(F^{a-1}\). Take a common refinement for a basis and use perfectness. Choose such a preimage \(v\) of \(\xi_\omega\).

On this level apply the [uniform positive-line theorem](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) once. On the resulting cover the image of \(v-[P]\) in \(H^1(\mathcal O(R))\) vanishes. The principal-parts sequence therefore represents \(v-[P]\) by \([T]\) with \(T\) bounded by \(R\). Add the principal parts of a general section of \(\mathcal O(R)\) upstairs. Global generation allows the stated finite avoidance at every point simultaneously. Now \(F^{a-1}[P+T]=\xi_\omega\), as required.

Finally take a [nonzero exact form with zeros of order \(r\)](../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) on an initial level. Use \(P=0\) and the reduced zero divisor for \(R\). The formula \(D_f=\operatorname{div}(df)+2(f)_\infty\) gives the assertion about the different. Only the changes of level are asserted to be étale.
