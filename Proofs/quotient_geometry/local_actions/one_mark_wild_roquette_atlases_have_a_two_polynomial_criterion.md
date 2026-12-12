# Reconstructing the wild map from its exact differential

The [local model](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md) says that any proposed coarse map \(f\) has at each pole the form \(T+T^{-5}\), with \(T\) of order two. Its derivative is regular and has simple zeros precisely at the poles. The hyperelliptic involution \(\iota\) negates \(df\). At a pole \(P\), the local primitives \(T_P\) and \(\iota^*T_{\iota P}\) therefore sum to a fifth power of order at least five. Their inverses sum to a function vanishing at \(P\), by their orders two. Hence \(f+\iota^*f\) has no poles and vanishes at each pole of \(f\). It is identically zero.

The regular exact forms have coefficients \(L=A^5+xB^5\) in \(df=L\,dx/y\), with \(\deg A,\deg B\le r\), by the [Cartier formula](../../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md). Their orders at Weierstrass points are even, so \(df\) is nonzero at all such points. Nonvanishing at infinity gives \(\deg L=a\), which is equivalent to \(\deg B=r\). The finite zeros are simple and lie off the branch set, equivalent to \(\gcd(L,BG)=1\) since \(L'=B^5\).

A polynomial primitive is
\[
F=y\big(-2A^5+(2x^Q+x)B^5\big).
\]
As \(f\) and \(F\) are odd, \((f-F)^{1/5}=yH_0(x)\) for a rational \(H_0\). Its only possible finite poles are double poles at the roots of \(L\).

## Local jets at a root

Let \(u\) be a root of \(L\), put \(z=x-u,\ \beta=G(u),\ l=L'(u)\), and let \(T_0=F-F(P)\) at either point above \(u\). Here \(L=lz+O(z^5)\) and \(y=y(P)(1-z/\beta)^{1/2}\bmod z^5\). Integration of \(L\,dx/y\) through degree four gives
\[
\frac{1}{y T_0}=\frac2l\left(z^{-2}+\beta^{-1}z^{-1}+\beta^{-2}\right)+O(z).
\]
These coefficients are independent of any change of the primitive by a local fifth power of positive order. The polar part requires
\[
H_0=\frac{2L'+LE}{L^2},\qquad GE\equiv2\bmod L.
\]
Indeed write \(H_0=N/L^2\); the coefficients of \(z^{-2},z^{-1}\) give \(N(u)=2L'(u)\) and \(N'(u)=2L'(u)/G(u)\). Also \(H_0\) vanishes at infinity, since \(f\) is finite there and the pole order of \(F\) is at most \(4Q-5<5Q\) before taking the fifth root and dividing by \(y\). Thus \(\deg N<2a\), so \(\deg E<a\).

At this pole \(f-T_0-T_0^{-5}\) is a fifth power. Its constant term is
\[
F(P)+\left(\frac{y(P)}{l}\left(E'(u)-2/\beta^2\right)\right)^5 .
\]
Using \(F(P)=2y(P)\beta l\) and \(GE-2=LZ\), its vanishing is equivalent to
\[
Z(u)^5=-2l\beta^4.
\]
At \(u\) we have \((A+XB)^5=GB^5\). Taking fifth roots therefore gives \(B(u)^3Z(u)=-2(A(u)+X(u)B(u))^4\), the second test.

## Infinity and sufficiency

Writing \(f=yS\), decompose
\[
S=C^5+xD^5+x^2H_0^5,\qquad
C=-2A+2XB+X^2H_0,\quad D=B-2XH_0 .
\]
Finiteness at Weierstrass infinity requires \(\operatorname{ord}_\infty S\ge(Q+1)/2=5r+3\) on the \(x\)-line. The orders of the three summands are distinct modulo five. Thus \(C,D,H_0\) must vanish to order at least \(r+1\). This is equivalent to that bound for \(2X^2H_0-XB+A\): in characteristic five this expression is \(2C\), and it is also \(A-XD\). The latter identity and \(\deg X=2r+1\) give the bound for \(D\) and then for \(H_0\). Clearing \(L^2\) gives the first test.

Conversely the formula defines \(f\) with \(df=L\,dx/y\), finite at infinity and with order-ten poles exactly at the two points above each root of \(L\). It is unramified away from the poles because \(df\) has no other zeros. At a pole the tests make \(f-T_0-T_0^{-5}=J^5\) with \(J\in z k[[z]]\). To find the required local primitive set \(T=T_0+W^5\) and solve
\[
W+(T_0+W^5)^{-1}-T_0^{-1}=J .
\]
In degree one the coefficient equation is \(w_1-w_1^5/t_2^2=j_1\) where \(T_0=t_2 z^2+\cdots\), solvable over \(k\). Once \(w_1\) is chosen, a correction of order \(j\ge2\) changes the inverse term only in order at least \(5j-4>j\). The remaining coefficients are therefore determined recursively. The resulting \(T\) gives the exact completion of the prescribed atlas over the coarse coordinate, since \(T\) has order two and \(k((z))/k((T))\) is the tame quadratic extension. These completions and the unramified complement give the representable finite étale atlas of \(\mathcal D\).

[Statement](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_roquette_atlases_have_a_two_polynomial_criterion.md)
