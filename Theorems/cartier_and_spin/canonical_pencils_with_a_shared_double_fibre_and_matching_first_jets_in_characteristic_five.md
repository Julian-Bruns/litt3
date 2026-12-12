# Canonical pencils with a shared double fibre and matching first jets in characteristic five

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic five. Suppose the [residual infimum for exact squares](the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) satisfies
\[
                         \delta_X<2/27 .
\]
This holds for **every \(R_{5^n}\) with \(n\ge3\)**. On a connected finite étale level \(Z\to X\) there exist functions \(f,x,y\) and a reduced divisor \(D\) in any prescribed pulled-back theta characteristic such that
\[
 \operatorname{div}(df)=2D,\qquad (f)_\infty=5D,\qquad
             f^2=y^5-x,\qquad (x)_\infty=(y)_\infty=2D .
\]
At every pole, in parameters satisfying \(df=d(z^3)\), one has
\[
 f=a_P z^{-5}+z^3+O(z^5),\qquad
 x=-2a_P z^{-2}+O(1),\qquad y=a_P^{2/5} z^{-2}+O(1).
\]
In particular **both simple polar coefficients vanish**.

The [canonical pencils](etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md) given by \((df,x\,df)\) and \((df,y\,df)\) now share the whole double pole fibre. Their first jets agree projectively in the sense that all three forms have first jets on the same line at every point of \(D\). The first pair is exact and isotropic. Its ramification is simple, with
\[
                    [x=y^5]=2\operatorname{Diff}(x)=2D+2(f)_0 .
\]

## What remains

The following conditions are equivalent for these data, also after further étale pullback.

* All \(a_P^3\) agree.
* \(y\) is affine in \(x\).
* \(dy/dx\) is a fifth power in the function field.

They give an actual étale map from \(Z\) to Bolza. Conversely every common cover with Bolza gives data satisfying them, allowing \(D\) to vary. Thus the scalar choice in the [quintic comparison](../quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md) is now the only difference between the two systems of principal parts.

One can prescribe some nonzero \(a_P\) even with both pencils. For rational \(5/27<\rho<(1-\delta_X)/5\), write \(b=g_Z-1\) on the current level. The construction singles out \(J\subset D\) of size \((1-5\rho)b\). Any assignments on \(J\) and on fewer than \((27\rho/5-1)b\) further points can be made on a further level, repeated above the chosen points. This includes assignments preventing equality for that input.

[Proof](../../Proofs/cartier_and_spin/canonical_pencils_with_a_shared_double_fibre_and_matching_first_jets_in_characteristic_five.md)
