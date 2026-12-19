# Two Cartier-fixed differentials recognize ordinary genus-two partners

In characteristic two over an algebraically closed field put
\[
 X_{a,b,c}:\quad y^2+y=\frac a x+\frac b{x+1}+c x,\qquad a b c\ne0.
\]
Use the smooth projective model. These give all ordinary genus-two curves, up to permutation of the three coefficients.

On a smooth projective connected curve \(D\) take two independent regular Cartier-fixed forms \(h,g\) with no common zero. For \(l\in\{h,h+g,g\}\) and a zero \(P\) of \(l\), choose either of the other two forms \(m\). In a parameter \(s\) define
\[
 A_P(l,m)=
 \frac{[s^2](l/ds)}{(m/ds)(P)^3}.
\]
This is independent of the choices.

There exists a connected finite étale \(D'\to D\) with a finite étale \(D'\to X_{a,b,c}\) pulling \(x\) back to \(h/g\) exactly when
\[
 A_P(h,g)=a,\qquad A_P(h+g,g)=b,\qquad A_P(g,h)=c
\]
at **all** zeros of the respective first arguments. A degree at most two over \(D\) suffices. In particular the tests enforce double zeros everywhere.

**When is the extra double necessary?** For each zero \(P\) of one of the three forms let \(m_P\) be either of the other two. Define a functional on all regular differentials of \(D\) by
\[
             \ell_{h,g}(\nu)=\sum_P\frac{\nu(P)}{m_P(P)} .
\]
Under the three tests, the prescribed \(x\) lifts already on \(D\) exactly when \(\ell_{h,g}=0\). For any finite list of successful tests on the same \(D\), the least degree of a connected finite étale refinement realizing all prescribed maps is \(2^r\), where \(r\) is the dimension over \(\mathbf F_2\) of the span of these functionals.

For any hyperbolic \(Y\), the existence of such a pair of forms on some finite étale \(D\to Y\) is equivalent to a common finite étale cover with \(X_{a,b,c}\). One can also use a pair in the [union of fixed forms](../../Definitions/cartier_quadrics.md), since the tests are unchanged under étale refinement.

[Proof](../../Proofs/involutions/two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md)
