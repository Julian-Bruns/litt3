# Proof by Frobenius descent and an affine coordinate

[Statement](../../Theorems/cartier_and_spin/vanishing_of_the_secondary_class_and_quartic_poles_in_characteristic_two.md). Write \(\tau=\sqrt\omega\) in the canonical \(\theta\), and view it as a section of \(V=F_*\theta\). Its value in a fibre of \(V\) is zero exactly when the order in \(\theta\) is at least two. The determinant identification is
\[
              (u\wedge v)^2=u^2\,d(v/u)
\]
for sections of \(F_*\theta\), with \(u^2\) taken in \(K\) and the ratio inside \(d\) taken in \(\theta\). In the local basis \(\sqrt{dz},z\sqrt{dz}\) the determinant is \(dz\). Equivalently \(u\wedge v\) is the square root of the displayed quadratic differential. This gives the determinant formula including the twisted scalar convention.

## The extension class

Take a rational primitive \(f_0\) of \(\omega\). The rational splitting of \(V\to K\) sends \(\omega\) to \(f_0\tau\), by the determinant formula. Choose local primitives \(w_P\) of order at least \(1+\operatorname{ord}_P\omega\) and write \(h_P^2=f_0+w_P\), as in the [definition of the two classes](a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md). Local splittings send \(\omega\) to \(w_P\tau\). Indeed at \(D\) this has order at least four in \(\theta\), making it divisible in \(V\) by the order-two coefficient of \(\omega\). Thus
\[
                       \gamma_\omega=[h_P/\omega]\in H^1(K^{-1}).
\]
Multiplication by \(\omega\) gives \(\xi_\omega\). Tensor the exact-forms sequence by \(\theta^{-1}\) to obtain
\[
        0\longrightarrow\theta^{-1}\longrightarrow F_*K^{-1}
                       \longrightarrow\mathcal O\longrightarrow0 .
\]
The right arrow sends \(h_P/\omega\) to \(\sqrt{dh_P/\omega}\), by using \(\tau^{-1}\) as a rational frame of \(\theta^{-1}\). This proves both the formula for \(I_\omega\) and the image criterion.

## Existence and the quartic poles

Fix \(Q=2^s\ge4\). Apply [positive descent of the direct image](positive_filtrations_on_frobenius_descents_of_direct_images_over_tango_towers.md) to \(F_*\theta\) with \(s-1\) steps. A nowhere zero section gives \(\tau\) of simple zero divisor \(D\) in \(\theta\). The extension descends at least once with determinant \(\theta\) downstairs, so \(I_\omega=0\) by the criterion for \(\omega=\tau^2\).

In the affine description \(U^Q=\theta\), and in frames with \(dx_i\) the corresponding frame of \(K\) we have
\[
                    \tau_i=h_i^Q+t_i^Q x_i
\]
where \(t\) is a section of \(U^3\) disjoint from \(D\). It is nonzero since \(D\) is simple and nonempty. The function \(f_*=\tau^3/t^Q\) has \(df_*=\omega\) and only \(Q\)-power principal parts, by expanding the numerator at zeros of \(t\). At \(D\) it equals \(z^3\) for a local parameter \(z\). On a further étale level add a \(Q\)-th power cancelling all poles off \(D\), allowing simple poles of its root at \(D\). The obstruction in \(H^1(\mathcal O(D))\) dies under [positive line pullback](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Making this line generated and varying by a general section gives the desired order at every pole.

## Quartic poles for the fixed form

Take \(\alpha\in H^1(\theta^{-1})\) lifting \(\gamma_\omega\). After a further étale step it can be represented by principal parts \(b_P\) bounded by \(2D\), since \(\theta^{-1}(2D)\simeq\theta\) is positive and its [first cohomology can be killed under pullback](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). The boundary identity gives a rational vector field \(v\) such that
\[
                    h_P/\omega+v=b_P^2
                    \pmod{\text{regular vector fields}}
\]
everywhere, taking \(b_P=0\) off \(D\). Put \(f=f_0+(v\omega)^2\). This is regular off \(D\). At \(D\) choose \(w_P=z^3\), possible by extracting a cube root of a unit. If \(b_P=(a z^{-2}+b z^{-1})(\sqrt{dz})^{-1}\), then
\[
                 f=z^3+(h_P+v\omega)^2
                   =a^4 z^{-4}+b^4+z^3+O(z^4).
\]
Finally make \(\mathcal O(D)\) globally generated on an étale level by the same positive-line theorem. Adding a general fourth power of a section, viewed as a function with poles bounded by \(D\), gives exact pole order four at every mark and preserves the expansion. Since \(df=\omega\), there is no ramification off the poles.
