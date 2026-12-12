# Vanishing of the secondary class and quartic poles in characteristic two

Let \(X\) be a smooth projective connected hyperbolic curve over any algebraically closed field of characteristic two. On some connected finite étale \(Y\to X\) there exists a nonzero regular exact \(\omega\) with
\[
                \operatorname{div}(\omega)=2D,\qquad
                D\text{ reduced},\qquad I_\omega=0
\]
for the [secondary class](a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md). This is full vanishing in \(H^1(\mathcal O_Y)\). Thus the necessary condition for zero cubic coefficient can always be met when the marked differential is allowed to change.

After a further connected finite étale step there is a function \(f\) with \(df=\omega\), poles exactly \(4D\), and
\[
                  f=A_P z^{-4}+B_P+z^3+O(z^4),\qquad A_P\ne0
\]
at every point of \(D\), in parameters with \(\omega=d(z^3)\). The **quadratic coefficient vanishes at every pole**. This gives a one-branch map. In the [local normal closure formula](../quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md) the coefficient called \(C\) vanishes everywhere. This does not identify the completed fields or give an étale second leg.

More generally, for each fixed \(Q=2^s\ge4\) one can choose the form and primitive with poles \(QD\) and expansions
\[
                     f=z^3+g_P^Q,\qquad
                     \operatorname{ord}_P g_P=-1 .
\]
This allows a change of form with \(Q\). The quartic prescription above also works for **any given** form with reduced half-divisor and vanishing secondary class.

## Intrinsic test at fixed differential

Over any algebraically closed field of characteristic two, use absolute Frobenius, the canonical theta characteristic \(\theta\), and \(V=F_*\theta\). Such differentials with reduced half-divisor, before imposing vanishing, correspond to nowhere zero sections of \(V\) by taking the square root in \(\theta\). If \(\gamma_\omega\) is the extension class of that section in
\[
                    0\to\mathcal O\to V\to K\to0 ,
\]
then
\[
       \omega\,\gamma_\omega=\xi_\omega,\qquad
       I_\omega=\partial_{\rm ex}(\gamma_\omega),\qquad
       I_\omega=0\ \Longleftrightarrow\
          \gamma_\omega\in F^*H^1(\theta^{-1}) .
\]
Here \(\xi_\omega\) is the primitive class and \(\partial_{\rm ex}:H^1(K^{-1})\to H^1(\mathcal O)\) is induced by \(F_* K^{-1}\to\mathcal O\) from the exact-forms sequence. Use the natural determinant identification of \(V\) with determinant \(K\).

[Proof](../../Proofs/cartier_and_spin/vanishing_of_the_secondary_class_and_quartic_poles_in_characteristic_two.md)
