# Theta pencils with a common pole fibre and one Bolza solution

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic five. Suppose the [residual infimum for exact squares](../primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) satisfies \(\delta_X<1/6\). This includes **every \(R_{5^n}\) for \(n\ge2\)**.

On a connected finite étale level \(Z\to X\), with \(g=g_Z\), there are functions \(f,x,y\) and a reduced divisor \(D_0\) of degree \((g-1)/3\) satisfying
\[
  (f)_\infty=5D_0,\qquad \operatorname{div}(df)=6D_0,\qquad
  f^3=y^5-x,\qquad (x)_\infty=(y)_\infty=3D_0 .
\]
One may prescribe \(\mathcal O(3D_0)\) as the pullback of any theta characteristic. With \(D=D_0+(f)_0\), the differential \(\omega=f\,df\) is regular exact with simple zeros \(D\). The functions \(x,y\) give its two [theta pencils](split_symplectic_quotients_and_theta_pencils_in_characteristic_five.md) up to scalars. The ramification of \(x\) has index three precisely on \(D\), and \([x=y^5]=3D\).

**One [additive solution](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) is guaranteed**, namely \(u=\lambda/f\) with \(\lambda^4=4\). It has zero discriminant and zero divisor \(6D_0\) as a section of \(\mathcal O(D)\).

## The remaining test

For these data the following are equivalent.

* A second independent solution occurs, even allowing further connected étale levels with this input.
* \(y\) is an affine function of \(x\), equivalently their principal parts on \(3D_0\) are proportional by one nonzero scalar.
* At every point of \(D_0\) choose a parameter \(z\) with \(df=d(z^7)\) and write
  \[
               f=A^5z^{-5}+B^5+C^5z^5+z^7+O(z^{10}).
  \]
  Then \(B=C=0\) at every pole and \(A^7\) is the same at all poles.

In this case \(Z\) itself maps finite étale to \(Y:v^3=t^5-t\), hence to Bolza. Asking that the displayed functions exist **with** the remaining test on some level is equivalent to sharing a cover with Bolza. Existence above only gives the functions. In fact one can also arrange that the solution space for this particular input has dimension exactly one over \(\mathbf F_5\) on its entire tower.

[Proof](../../Proofs/equations/theta_pencils_with_a_common_pole_fibre_and_one_bolza_solution.md)
