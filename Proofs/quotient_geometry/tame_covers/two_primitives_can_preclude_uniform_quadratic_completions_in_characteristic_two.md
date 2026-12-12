# Proof by comparing the first two polar coefficients

[Statement](../../../Theorems/quotient_geometry/tame_covers/two_primitives_can_preclude_uniform_quadratic_completions_in_characteristic_two.md). We have \(dz=df\), and wherever \(f\) is regular and \(z\) does not vanish, \(h^Q=(f+z)/z^2\) is regular.

## Local equation

At \(P\in D\) take \(z=u^{Q-1}\), possible since \(Q-1\) is odd. Then
\[
 h=\alpha u^{-2}+\beta u^{-1}+O(1),\qquad
 f=a u^{-2}+\beta^Q u^{Q-2}+u^{Q-1}+O(u^{2Q-2}),\qquad a=\alpha^Q .
\]
In \(f^{Q+1}\) the terms of pole order greater than two are exactly
\[
       a^{Q+1}u^{-2Q-2}+a^Q\beta^Q u^{-Q-2}+a^Q u^{-Q-1}.
\]
Indeed use \(f^Q f\) and \(Q\ge4\). For \(f^b\) only the leading term \(a^b u^{-2b}\) contributes above order two. Reduce even orders by successive square roots modulo Artin–Schreier differences. The terms of orders \(Q+1,b\) in \(A_P f^{Q+1}+B_P f^b\) cancel precisely for
\[
                 A_P=a^{1-Q},\qquad B_P=\beta^Q a^{-Q/2}.
\]
One unique multiple of \(f\) removes the remaining simple pole. Regular series split by Hensel's lemma. The equation gives the completion since the class over the completed line is nontrivial by its leading odd degree, and \(f\) has pole order two. Two different reduced polynomials in \(f\) cannot represent the same quadratic extension since their sum has odd pole order over the base.

## Global comparison

For constant \(A,B\), put \(\lambda=A^{1/Q}\). Then \(h+\lambda f\) has at most simple poles, with coefficients \(\beta=B^{1/Q}\sqrt a\). If \(B\ne0\), the function
\[
                    (h+\lambda f)^2+B^{2/Q} f
\]
is regular everywhere with nonzero differential, impossible. Hence \(B=0\) and \(h+\lambda f=c\) is constant.

Now \(y=h^Q z\) satisfies \(y^2+y=(\lambda f+c)^Q f\). The right side equals \(\lambda^Q f^{Q+1}+c^Q f\). Scaling \(f\), then translating it and changing \(y\), gives the monomial target since \(d\mapsto d^Q+d^{1/Q}\) is surjective. Thus the completed classes agree. The map to the smooth target is separable, of degree \(\deg D\) by the pole orders. The target differential has divisor \((Q-2)\infty\) by the single Artin–Schreier break \(Q+1\), so the map is étale.

On the target in coordinates \(f,y\), \(z=y/(\lambda f+c)^Q\) has just one finite zero, at \(f=y=0\). Indeed where the denominator vanishes, on the branch with \(y=0\) one has \(z=f/(y+1)\), and on the other branch there is a pole. The zero is simple. Pullback proves the count. Conversely take \(\lambda=1,\ c=0,\ z=y/f^Q\) on the monomial target. The order of \(z\) at infinity is \(2Q-(Q+1)=Q-1\), and all assertions persist on an étale cover.

Finally in the [higher affine construction](one_branch_maps_with_monomial_local_equations_on_tango_towers.md#interpolating-values-at-level-qs) use its notation \(d=2s\). The two functions are
\[
                   z=w^{Q-1}/t_0^d,\qquad
                   h=(B t_0)^{d/Q}/w^2 .
\]
They satisfy the required identity and \(z\) has no other zeros.
