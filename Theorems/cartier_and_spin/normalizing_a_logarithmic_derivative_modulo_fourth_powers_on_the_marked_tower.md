# Normalizing a logarithmic derivative modulo fourth powers

Let \(D\) be smooth projective connected of genus at least two in characteristic two over an algebraically closed field. Let \(h\) be regular Cartier-fixed with divisor \(2A\), \(A\) reduced. Use parameters with \(h=(z^2+O(z^4))dz\) at \(A\).

Call \(x\) normalized for \(h\) if
\[
       d\log x=h,\qquad \operatorname{div}x=4N,\qquad
       x=z^{4n}d_P(1+z^3+O(z^4))\quad(P\in A,\ d_P\ne0).
\]
This is independent of the parameters. Throughout the connected finite étale tower, modulo fourth powers, there are **either no such classes or exactly two**, exchanged by inversion. Both appear already on \(D\) or on one canonical étale double. The order-four lines \(\mathcal O(N)\) are inverse and square to \(\mathcal O(A)\theta^{-1}\) for the canonical theta characteristic \(\theta\).

Here is an exact test on \(D\). Start with \(x_0\) satisfying the first two requirements and write its unit at \(A\) as
\[
                 d_P(1+\beta_P z^2+z^3+O(z^4)).
\]
Existence anywhere on the tower is equivalent to
\[
             (\sqrt{\beta_P})_{P\in A}\in V_h(D)
\]
for the [translation space of fixed forms](orthogonal_subspaces_over_four_elements_for_a_marked_cartier_fixed_form.md). The character of this element modulo \(h\) specifies the double, or is zero if the classes occur on \(D\).

For the [ordinary genus-two curve](a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md)
\[
           y^2+y=a t+b/t+c/(t+1),\qquad h=dt/(t^2+t)
\]
the test succeeds **exactly when \(a=1\)**. Then the double is \(s^2+s=t\).
Thus in the coefficient-one case with equal marked sets, on the actual common étale source the two pulled-back quadratic characters are equal. In particular \(t+t'\) is an Artin–Schreier difference there.

[Proof](../../Proofs/cartier_and_spin/normalizing_a_logarithmic_derivative_modulo_fourth_powers_on_the_marked_tower.md)
