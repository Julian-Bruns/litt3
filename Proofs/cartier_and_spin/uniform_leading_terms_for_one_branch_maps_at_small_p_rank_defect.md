# Proof by a single orbit of principal parts

[Statement](../../Theorems/cartier_and_spin/uniform_leading_terms_for_one_branch_maps_at_small_p_rank_defect.md)

Use the nilpotent factor \(N\) of \(H^1(\mathcal O)\) under Frobenius, paired perfectly with the nilpotent factor \(U\) of regular forms under Cartier. This follows by adjointness of the two operators. Write \(d=g-\gamma\) for the defect of the \(p\)-rank, the dimension of either space. At a zero \(P\) put \(v_P=[1/z]_{\rm nil}\in N\), evaluating forms of \(U\) at \(P\) in the chosen frame. A parameter as stated exists by integrating the exact form locally, removing all \(p\)-power terms and taking the \((r+1)\)-st root.

It suffices to find on some level an \(\mathbf F_p\)-linear combination of the \(v_P\) proportional by a nonzero scalar to the pulled-back [primitive class](../../Theorems/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md) \(\xi_\omega\). Indeed absorb the inverse scalar into a common multiple of the principal parts \(1/z\) and apply the [finite-choice lemma](../../Theorems/cartier_and_spin/finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) with \(n=r+1\). This fills even the unused sheets by nonzero roots.

## Defect two

The kernel of \(F\) is the line \(k\xi_\omega\), and its image on \(N\) is the same line. By adjointness this is the annihilator of \(\omega\) in \(N\), so every \(v_P\) lies on the required line. Take \(\eta\in U\) independent of \(\omega\). Its Cartier image is proportional to \(\omega\). If \(\eta\) vanishes at every \(P\), then in characteristic two its coefficient of \(z\,dz\) also vanishes there by Cartier. Thus in either case its divisor contains that of \(\omega\), which is impossible by independence. Some \(v_P\) is nonzero.

## Defect one

Now \(U=k\omega\) and all the \(v_P\) vanish. Since \(\gamma=g-1>0\), take a connected cyclic étale cover \(\pi\) of degree \(p\) with generator \(\tau\). Upstairs both nilpotent spaces have dimension \(p\) by Riemann–Hurwitz and Deuring–Shafarevich. Trace on the space of nilpotent forms surjects onto \(k\omega\), by duality with injectivity on \(N\) under [étale pullback](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Choose a nilpotent \(\rho\) of trace \(\omega\). Since
\[
          (\tau-1)^{p-1}\rho=\pi^*\omega ,
\]
the nilpotent forms make one Jordan block, and so does their dual. Put \(\eta=(\tau-1)^{p-2}\rho\). It is independent of the pulled-back \(\omega\), and its Cartier image is invariant since \((\tau-1)\eta=\pi^*\omega\). Thus that image lies in \(k\pi^*\omega\). As in defect two, \(\eta\) is nonzero at some point \(Q\) over the zero set.

The vector \((\tau^{-1}-1)^{p-2}v_Q\) pairs nontrivially with \(\rho\). It is invariant because the sum of the translates of \(v_Q\) is the pullback of \(v_{\pi Q}=0\). The invariant line is spanned by the nonzero pullback of \(\xi_\omega\). This gives the required prime-field combination.

## The local comparison

In odd characteristic use \(t=z/a_P\). The quadratic coefficient of the regular part is \(a_P^2\), unchanged by removing the constant by a shift of \(t^{-1}\). The [formula for \(A\)](../../Theorems/quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md) gives the assertion.

In characteristic two the exact forms are squares of sections of the [canonical theta characteristic](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md#an-alternating-boundary-map) in the differential convention. In genus two its degree is one, so in the nonordinary case it has one section up to scalar and that section has a simple zero.

At a pole write \(f=a_P^2 z^{-2}+b(z)^2+z^3\), with \(b\) regular. Reduce polar parts modulo \(u^2+u\) by replacing \(c z^{-2i}\) by \(c^{1/2}z^{-i}\). The reduction of \(A f^5\) has order at most five, with coefficient \(A^{1/2}a_P^5+A a_P^8\) in order five. Thus \(A=a_P^{-6}\) removes it. The terms \(B f^3\) and \(C f\) remove orders three and one uniquely, since their respective leading reduced coefficients are \(B^{1/2}a_P^3\) and \(C^{1/2}a_P\). This gives the equation by Hensel's lemma and nontriviality of its class downstairs.

Rescaling \(f\) by \(c\) divides \(A\) by \(c^5\). Once the top coefficients agree, the difference of the two equations is trivial or has break one or three over the base. In the latter case the two degree-two fields are distinct. Their compositum has the same smaller break over each field, by the [different sum formula](../quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md#branches-and-differents) for its three characters of breaks \(5,5\) and the smaller break. Away from the poles both projections are étale. Composing with the étale changes of level preserves all these local conclusions. The target in the statement has the indicated map directly, with one pole of index two and different exponent six.
