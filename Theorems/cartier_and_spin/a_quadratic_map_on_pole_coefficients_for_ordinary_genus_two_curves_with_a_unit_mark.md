# A quadratic map on pole coefficients for ordinary genus-two curves with a unit mark

Let \(D,h,A\) be as in the [normalization test](normalizing_a_logarithmic_derivative_modulo_fourth_powers_on_the_marked_tower.md) in characteristic two, with \(\operatorname{div}h=2A\) reduced after halving. Assume the test succeeds. On any connected finite étale level \(Z\) use the pulled-back notation and set
\[
     W=\{s\in H^0(Z,\mathcal O(A)):ds=(s^4+s)h\}/\mathbf F_4 .
\]
The simple pole coefficients in parameters \(h=(z^2+\cdots)dz\) identify \(W\) with a Hermitian self-orthogonal subspace of \(\mathbf F_4^A\).

There is a canonical quadratic map \(q:W\to H^0(Z,K)\) over \(\mathbf F_4\), commuting with étale pullback. Its polarization is
\[
           q(s+r)+q(s)+q(r)=(1+\mathcal C^2)(h s r)
\]
with \(\mathcal C\) Cartier. To compute \(q\), take either normalized class \(x\) on the level or its canonical double and put
\[
 s^4+s=x f^4+x^{-1}g^4,\qquad q(s)=h f g .
\]
The decomposition is unique for the chosen \(x\). If \(\operatorname{div}x=4N\) then \(f,g\) are sections of \(\mathcal O(A+N),\mathcal O(A-N)\) respectively.

## Simultaneous test for every pair of coefficients

For a class with **full support**, let \(t=s^2+s\) for a representative. On the canonical double of \(Z\) (on \(Z\) itself if split) there is a finite étale map to
\[
          X(1;b,c):\quad y^2+y=t+b/t+c/(t+1),\qquad bc\ne0
\]
with this \(t\) exactly when
\[
                      q(s)=h\big(\sqrt b+\sqrt{b+c}\ t\big).
\]
A map with this \(t\) on \(Z\) itself requires the double to split. Changing representative can interchange the two coefficients. Every étale map pulling the marked differential back to \(h\) occurs after at most the canonical double. For \(b=c\) the test is simply \(q(s)=\sqrt b\,h\), with \(b=1\) detecting the [Klein class](../quotient_geometry/tame_covers/a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md) on the tower when the marking may vary.

When \(x\) is already defined on \(Z\), the repeated-coefficient test is equivalently a search for complementary halves of \(A\). The sections \(f,g\) must have divisors \(2A_+,2A_-\) as sections of their lines, where \(A=A_++A_-\), and satisfy \(f g=\sqrt b\) as functions. In this formulation one still requires \(x f^4+x^{-1}g^4=s^4+s\). For existence up to étale pullback it suffices to solve this last equation **locally at the marks**, and a final step of degree dividing four suffices.

[Proof](../../Proofs/cartier_and_spin/a_quadratic_map_on_pole_coefficients_for_ordinary_genus_two_curves_with_a_unit_mark.md)
