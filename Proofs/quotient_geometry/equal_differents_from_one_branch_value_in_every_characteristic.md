# Proof by descending normalized different exponents

[Statement](../../Theorems/quotient_geometry/equal_differents_from_one_branch_value_in_every_characteristic.md). Let \(f_i:Y_i\to B\) be finite separable maps. Write \(b_i:C\to Y_i\) for the projections on one normalized component and \(h=f_i b_i\). All projections are separable. By transitivity of the different, at \(P\in C\)
\[
 \delta_{b_i}(P)=\delta_h(P)-e_h(P)
               \frac{\delta_{f_i}(b_i P)}{e_{f_i}(b_i P)} .
\]
Thus equality is exactly constancy of the displayed fractions across the tuple of images. Every tuple over a point of \(B\) occurs on some component, since the maps are finite flat and the normalization is surjective. With at least two factors we can fix one entry and vary another. This proves the criterion. Composing \(b_i\) with an étale map \(Y_i\to X_i\) preserves the different, and Riemann–Hurwitz gives the balance.

Choose a nonzero exact regular differential \(\omega\) of the stated zero orders on an [étale level](../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) of each endpoint, or use the given form. Put \(D=\operatorname{div}\omega\). Apply [free poles for primitives](../../Theorems/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md) with \(q=p,\ P=0,\ R=mD\). After pulling back to the resulting étale level, the function has
\[
             df=\omega,\quad (f)_\infty=mpD,\quad
             D_f=\operatorname{div}(df)+2(f)_\infty=(2mp+1)D.
\]
Thus \(D_f=f^*((2+1/(mp))[\infty])\) on each side, as required.

For simultaneous connectedness apply [independence of affine pencils](../../Theorems/quotient_geometry/independence_of_affine_pencils_after_all_pullbacks_of_bounded_ramification.md) with bound zero on the complements of the poles. Scaling preserves every displayed different exponent and pole order. This step can scale each prescribed differential by a nonzero constant. The projective pullbacks are étale over the smooth completion, so connectedness on the dense open suffices.
