# Proof by the two triples at a multiple zero

[Statement](../../Theorems/cartier_and_spin/the_eight_simple_zeros_of_a_tango_sextic_in_three_rank_zero_genus_two.md). A Tango degree is divisible by three by the canonical degree, and [cubic descent](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#cubic-descent) rules out three. Thus any class on degree six has degree six, and a separable degree-six polynomial giving Tango classes on all its étale factors is irreducible. The trace is regular since the frame change subtracts the same term six times. It is logarithmic, hence zero by three-rank zero.

Use the [quartic and discriminant notation](a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md). The stated \(P\) gives integral cubic coefficients in every parameter. Indeed \(dy=-dx/y\) is a unit at finite points. At infinity use \(z=1/x\), so
\[
          \beta=1/y-y/x,\qquad dy/dz=x^2/y .
\]
The only required polar terms of \(P\) above order three are those of \(\beta^3\), supplied by \(-a x^3 y\). All variations are the coefficients of regular cubic differentials, with basis \(1,x,x^2,x^3,y\) times \((dy)^3\). Differentiating gives the stated \(Q\). Integrality of the local constant term gives
\[
           H=a x^4+a^{2/3}\alpha x^3+b y+l_2 x^2+l_1 x+l_0 .
\]
Indeed \(H\) is regular off infinity, of pole orders at most four there. Compare terms of orders twelve and nine in
\(\beta^6+P\beta^3+q\beta^2+r\beta+H^3\) at both infinities.

It remains to show that \(Q\) is reduced. Then the residue test applies in both directions. Trivial \(T\) requires the sum of the residues to vanish and excludes a singleton sign set by the canonical spanning condition. Hence the signs split four and four.

## Local equations

In the chosen frame define
\[
 \rho^3=r,\qquad \lambda^3=y r-q,\qquad
 \mu^3=P+yq+y^2r .
\]
These are cubes by differentiation. With \(\xi=a^{1/3}x^2+\kappa^{1/3}\) one gets
\[
 \rho=c\xi+d,\quad \lambda=-a^{1/3}x+\alpha+c y,\qquad
 \mu=b x+e+c\xi^2-d\xi.
\]
Write \(N=n(dy)^{10}\). Then
\[
                 n=\rho^6+q\rho^2(\mu\rho-\lambda^2)+q^2 H .
\]
Its divisor is even, so its norm to the \(x\)-line is a square.

Now work at a multiple zero, in a **local parameter** \(z\), with all coefficients recomputed in that frame. Suppress the frame subscript, and use numerical subscripts for series coefficients. The order of \(q\) is at least six and the roots split into two residual triples since \(\deg Q=8\). Thus \(\rho,\lambda\) vanish to order at least two. Write
\[
             \mu_0=m^3,\quad H_0=h^3,\quad m^2\ne h.
\]
Then
\[
\begin{aligned}
 \mu_1&=h^3+m^6, & H_1&=m^3 h^3,\\
 \rho_2+\lambda_2 m&=(m^9-\mu_2)(m^2-h),&
 H_2&=h^3(m^6-h^3)-\lambda_2 h+(m^9-\mu_2)m h. \tag{1}
\end{aligned}
\]

To see this, put \(u=z-V^3\). The binary sextic
\[
                 1+u(\rho V^2+\lambda V+\mu)+u^2 H
\]
is the cube root of \(u^6 A(1/u)\). Each conjugate \(U\) satisfies \(d(1/U)=dz\), so the binary sextic splits locally, allowing infinity. Its reduction has two distinct triple roots with reciprocal coordinates \(t\) satisfying \(t^2-mt+h=0\). At each constant root the value vanishes modulo \(z^3\) by the three vanishing linear factors. For the coefficient of \(z\) this gives
\[
          \mu_0 t^6-(\mu_1-H_0)t^3+H_1=0.
\]
For \(z^2\) it gives, after using the first two equations of (1),
\[
 \rho_2 t+\lambda_2 t^2=(m^9-\mu_2)t^3+H_2-h^3(m^6-h^3).
\]
Reduction modulo \(t^2-mt+h\) gives (1).

## A Weierstrass point

Scale to \(a=1\) and take \(z=y\) at \(x=\alpha_0\). Since \(\lambda\) vanishes twice, \(c=0,\ \alpha=\alpha_0\), then \(d=0\). Thus \(q=(x-\alpha)^3,\ n=q^2 H\). Here \(x=\alpha+z^2+O(z^6)\). With \(\rho_2=0,\lambda_2=-1,\mu_1=0,\mu_2=b\), equations (1) give
\[
 h=-m^2,\quad b=-m^9,\quad m^{10}=-1,\quad H_2=0 .
\]

Since \(H(dy)^4\) has even divisor, it is the square of a quadratic differential twisted by a line of order dividing two. The trivial twist would force \(b=0\), since ordinary quadratic differentials here are polynomials of degree at most two times \((dy)^2\). For a nontrivial twist factor \(x^6+x+\kappa=A B\) with \(A,B\) monic of degrees two and four. On the double the square root has coefficient \(L(x)\sqrt A+c_0\sqrt B\), \(\deg L\le1\). These sections are regular and already span by Riemann–Roch. Every nontrivial twist occurs since the fifteen pairs of branch points give distinct doubles. Comparing the \(y\)-coefficient and leading term now gives
\[
              H=b^2 A+B+b y,\qquad A=x^2-\alpha x+v .
\]
Reducing \(x^6+x+\kappa\) modulo \(A\), using \(\alpha^6+\alpha+\kappa=0\), gives \(\alpha^3 v=\alpha^5+1,\ \alpha^{10}=1\).

If \(\alpha^5=1\), then \(v=-\alpha^2,\ B(\alpha)=0\), so \(B'(\alpha)=-1/\alpha^2\). If \(\alpha^5=-1\), then \(v=0,\ B(\alpha)=1/\alpha\) and the quadratic coefficient of \(A B\) at \(\alpha\) gives the same derivative. Thus \(H_2=0\) implies \(b^2=\alpha^{-3}\). In the first case this contradicts \(b^{10}=-1\). In the second, \(H_0=1/\alpha=-m^6\) gives \(b^2=-\alpha^{-3}\), again impossible.

## Over infinity

Use \(a=1\) and, by changing the sign of \(y\), the point with \(y/x^3\to1\). An order of at least six for \(Q\) forces \(c=0,\ d=-1,\ \alpha=0\) by the terms of \(q\) of orders four, three and zero. Write \(\delta^3=\kappa\). In \(z=1/x\) the coefficients needed in (1) are
\[
 \rho_2=\delta,\quad\lambda_2=-1,\quad
 (\mu_0,\mu_1,\mu_2)=(b,\delta+e,0),\quad
 (H_0,H_1,H_2)=(l_2-\delta-e,l_1,l_0+\delta^2).
\]
For example use \(q_z=(x^3-y)(x^2/y)^4=z^6+\kappa z^7+O(z^8)\) and \(H_z^3=A(\beta)(x^2/y)^6\). Put \(D=m^2-h\ne0\) in this calculation. Then
\[
 \begin{aligned}
 b&=m^3,\quad\delta=m+m^9D,\quad e=h^3+m^6-\delta,\\
 l_2&=D^3,\quad l_1=m^3 h^3,\quad l_0=h^3(m^6-h^3)+h+m^{10}h-\delta^2.
 \end{aligned}
\]
The norm of \(n\) is a polynomial of degree at most eight. The [square check below](#square-check) forces \(D=0\).

## A remaining finite point

At a finite point with \(y\ne0\) use \(z=y-y_0\). In this frame \(\rho\) stays unchanged and \(\lambda\) becomes \(\lambda-y_0^{1/3}\rho\). If \(c=0\), vanishing twice for both is impossible since \(dx/dy=-y\). With \(c\ne0\), the double vanishing of \(\rho\) forces \(x=0\). Thus \(\kappa\ne0\). Rescale \(x,y\) so \(\kappa=y_0=1\), allowing arbitrary \(a\ne0\). Put \(p^3=a\). Now \(x=-z+z^2+O(z^6)\), and \(c=-p,\ \alpha=d=p\). The coefficients are
\[
       \rho_2=-p^2,\quad \lambda_2=p^2-p,\qquad
       (\mu_0,\mu_1,\mu_2)=(e+p,-b,b-p-p^2)
\]
since the new \(\mu\) is \(\mu+\lambda+\rho\). Set \(R=m^3,\ S=h^3,\ K=H_2\). Thus
\[
\begin{gathered}
 b=-S-R^2,\qquad J=R^9-b^3+a+a^2,\qquad a(R^2-S)\ne0,\\
 J(R^2-S)=a((a-1)R-a),\qquad
 K^3=S^3(R^2-S)^3-a(a-1)S+J R S,\\
 l_1=b-RS,\qquad l_2=K-l_1,\qquad l_0=S-b.
\end{gathered}
\]
Here the two middle identities are the cubes of the last row of (1). In the original \(dy\) frame use
\[
 \rho=-p^2x^2,\qquad \lambda=p(1-x-y),\qquad \mu=R+b x-a x^4 .
\]
After dividing \(n\) by \(a\) and its resulting norm by \(x^{12}\), the latter is again a polynomial of degree at most eight. The square check forces \(a(R^2-S)=0\).

## Square check

This last step in the two unbranched cases uses [exact polynomial arithmetic in SageMath](tango_sextic_collisions.py). For an octic \(M\), allowing leading zeros, write
\[
     M(x)=X(x^3)+xY(x^3)+x^2 Z(x^3),\qquad
                 C=Y^2-XZ .
\]
If \(M=f^2\) for \(f=L(x^3)+x B(x^3)+c x^2\), then \(C=c f^{(3)}\), where the twist cubes coefficients only. This follows by expanding the three components. Consequently \(C M^{(3)}\) has zero coefficients at all powers not divisible by three, even when \(c=0\).

The script checks that these necessary equations are incompatible with the displayed conditions. It uses Gröbner bases over \(\mathbf F_3\) and quotients by the nonvanishing factors, ending with the unit ideal. In the last case the constant and linear coefficients of \(M\) are
\[
 R^2 V,\quad \big(R^2+(1-R)(R^2-S)\big)V,\qquad
 V=-S(a-1)^2-Ra(a-1)-a^2 .
\]
The script splits off \(V=0\) before cancelling factors. For \(V\ne0\), a zero constant term would give a nonzero linear term, impossible for a square. This proves the exclusions over the algebraic closure.
