# A secondary class of exact forms and the cubic coefficient in characteristic two

Let \(X\) be smooth projective connected over an algebraically closed field of characteristic two. Let \(\omega\ne0\) be exact and regular with divisor \(2D\), \(D\) reduced. For a rational primitive \(f\), choose at each point a local primitive \(w_P\) vanishing to order at least \(1+\operatorname{ord}_P\omega\). Put \(h_P^2=f+w_P\). The two classes
\[
  \xi_\omega=[h_P],\qquad
  I_\omega=\left[\sqrt{dh_P/\omega}\right]\in H^1(X,\mathcal O_X)
\]
use the principal parts of the indicated lists. The first is the [primitive class](pure_power_poles_for_primitives_on_an_etale_tower.md). Both are independent of all choices and commute with étale pullback. Write \({\rm nil}\) for projection to the nilpotent factor of Frobenius.

Suppose that on some connected finite étale level \(f\) can be taken with pole divisor \(2D\), using pullback notation, and the local quadratic extensions above infinity all have equations
\[
                    y^2+y=A f^5+B f^3+C_P f ,
                  \qquad A\ne0,\quad A,B\text{ independent of }P .
\]
Then on \(X\)
\[
                        (I_\omega)_{\rm nil}=B^{1/4}\xi_\omega.
\]
On the level carrying the map the equality holds before projection as well. In particular \(B\) is uniquely determined by the marked differential, even if the leading constants \(A\) of the maps differ. Under \(\omega\mapsto t\omega\), the classes scale by \(t^{1/2}\) and \(t^{-1/4}\), respectively. Thus \(B\omega^3\), when defined by the equality, depends only on \(D\).

## A marked obstruction

Use the smooth genus-two models \(S_{A,B,C}: y^2+y=A x^5+B x^3+C x\), marked at their unique point above infinity. On any common finite étale source with the same inverse image of the marks,
\[
                   B_1 (dx_1)^3=B_2 (dx_2)^3 .
\]
In particular **no such marked span** joins \(B_1=0\) to \(B_2\ne0\), in any degrees or monodromy. If the common degree is odd, after rescaling to \(dx_1=dx_2\) the leading constants agree as well. If the leading constants differ in this normalization, all three possible ratios of local leading square roots occur with even multiplicity, counting absence as zero.

This leaves unmarked spans open. The [small-defect construction](../pencils/uniform_leading_terms_for_one_branch_maps_at_small_p_rank_defect.md) aligns the leading coefficient without controlling \(B\).

[Proof](../../Proofs/primitives/a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md)
