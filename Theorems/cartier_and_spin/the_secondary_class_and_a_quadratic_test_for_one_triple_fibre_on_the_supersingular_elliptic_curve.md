# The secondary class and a quadratic test for one triple fibre on the supersingular elliptic curve

Let \(X\) be smooth projective connected hyperbolic over an algebraically closed field of characteristic two. Fix a regular exact form \(\omega\ne0\) of divisor \(2D\), \(D\) reduced. Write \(\xi_\omega,I_\omega\) for the [primitive and secondary classes](a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md).

Consider separable maps to \(E:w^2+w=z^3\) with \(dz\) pulling back to \(\omega\), étale away from \(O\) and with **every index over \(O\) equal to three**. The fibre is necessarily \(3D\). On the actual source such a map forces
\[
            I_\omega=\xi_\omega,\qquad
            \langle\xi_\omega,\omega\rangle=\deg D\quad\text{in } k .
\]
In particular even after arbitrary étale pullback and rescaling, **vanishing secondary class excludes the marking**. This applies to every reduced line section of [Fermat five](disjoint_exact_forms_for_fermat_five_and_nine_in_characteristic_two.md).

## Exactly what the two equalities give

Choose parameters with \(\omega=d(t^3)\) at \(D\). The equalities are equivalent to existence of \(f\) on \(X\), regular off \(D\), with \(df=\omega\) and at each mark
\[
         f=t^3+h^2,\qquad h=t^{-3}+a t^{-2}+a^2t^{-1}+b+a^4t+O(t^2).
\]
If they hold, the functions form one affine space over \(\mathbf F_2\) under
\[
              f\longmapsto f+(v/\omega)^2+c,\qquad
         \mathcal C v=v,\quad v\in H^0(K_X),\quad c\in k .
\]
Here \(\mathcal C\) is Cartier. For existence of this space somewhere on the étale tower it suffices and is necessary that \((I_\omega)_{\rm nil}=\xi_\omega\).

## Remaining test

On this space take the local Artin–Schreier classes of \(f^3\) at \(D\). This is a quadratic map over \(\mathbf F_2\) with values in the direct sum of the spaces
\[
                       k t^{-3}+k t^{-1}.
\]
Its polarization on variations \(r,s\) of \(f\) is the class of \(r^2s+rs^2\). Writing \(d=[t^3]h\), the square of the coefficient of \(t^{-3}\) is \(d^2+b^4+b+a^3\). In particular just **one constant modulo \(\mathbf F_4\)** can cancel all cubic coefficients for each \(v\), and the remaining simple coefficients are independent of that choice. For fixed \(\omega\) there are at most \(4\cdot 2^{\gamma_X}\) possible \(z=f\) with zero obstruction, where \(\gamma_X\) is the two-rank.

Vanishing gives the required elliptic map after an étale step of degree at most two. On \(X\) itself one must also require \(w^2+w=f^3\) split globally. Allowing \(X,\omega\) to vary on an étale tower, a zero of the test is **equivalent to membership in the [Klein class](../quotient_geometry/tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md)**.

[Proof](../../Proofs/cartier_and_spin/the_secondary_class_and_a_quadratic_test_for_one_triple_fibre_on_the_supersingular_elliptic_curve.md)
