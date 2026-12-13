# Proof by projecting a translation orbit

[Statement](../../Theorems/cartier_and_spin/cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). Write \(K=\ker\pi\), cyclic of order \(q\) since the curves are ordinary. Use \(O\) for the origin on each elliptic curve. On \(E'\)
\[
      \operatorname{div} V=2\Big(\sum_{\tau\in K}[\tau]-q[O]\Big).
\]
Indeed \(t\) has double poles at the kernel and \(w\) has its only pole, double, at the origin. Points other than the origin in \(K\) come in pairs interchanged by negation. The coefficient expression in the statement follows by writing \(\omega=(H')^{(q-1)/2}dw/(y')^q\) and applying Cartier. Its denominator is nonzero by ordinariness. The degree bound follows since \(\deg G(U,V)\le qd\).

## The vanishing calculation

For translation by \(\tau\in K\) put \(R_\tau=(V/\tau^*V)^d\). Its divisor is
\[
                   2dq\big([-\tau]-[O]\big).
\]
Suppose the order of \(\tau\) is \(p^j\) and \(v=v_p(d)<j\). The largest power of \(p\) of which \(R_\tau\) is a power is \(p^{a+v-j}\). Indeed division of its divisor by that exponent gives a principal divisor by the group law, and one further division would fail in \(\operatorname{Pic}^0\). Write \(R_\tau=r^{p^{a+v-j}}\). The differential \(d\log r\) is nonzero, regular since every order of \(r\) is divisible by \(p\), and hence proportional to \(\omega\). Thus \(r\omega\) is exact. Applying \(a+v-j\) Cartier steps first yields
\[
                         \mathcal C^a(R_\tau\omega)=0 .
\]
This is the reason a trace can invert Cartier even in degree divisible by the characteristic.

## Image and inverse

Let \(K_e\subset K\) have order \(e\), and use \(s=w,\ V_e=1\) when \(e=1\). Factor the denominator as
\[
                 V=V_e^{q/e} V_*(s)
\]
up to a nonzero constant, by composing the two quotient maps on the lines. For \(P=\mathcal L_d(G)\), the function \(P/V_e^{d/e}\) is \(K_e\)-invariant. Indeed divide the input of Cartier by \(V_e^{qd/e}\). The remaining coefficient is a constant times \(V_*(s)^d G(t,1)\), and \(\omega\) is translation invariant. The result is even and descends to the \(s\)-line. Its only possible pole there is infinity and its order is at most \(d/e\), by the degrees at \(w=\infty\).

Conversely for such a \(P\), the function \(P(w)^q/V(w)^d\) is invariant by \(K_e\). Trace it from \(E'/K_e\) to \(E\). This gives an even function with poles only at \(O\) of order at most \(2d\), hence a polynomial \(G(t,1)\) of degree at most \(d\). Multiplying back by \(V^d\) gives
\[
       G(U,V)=\sum_{\tau\in K/K_e} R_\tau(\tau^*P)^q
\]
using representatives including zero. Every nonidentity term disappears by the vanishing calculation. The identity gives \(P\) after normalization.

## Pullback of a branch polynomial

For \(q=p\), the [four-branch construction](../quotient_geometry/solvable_etale_maps_between_hyperelliptic_curves_by_prime_quartic_nine_and_sixteen_steps.md#primes-and-quartics) pulls the map on lines back to \(X\) and leaves exactly the indicated branch set on \(Y\). The equation comes from \(y_E/y'\) being rational on the \(w\)-line, cancelling its square and homogenizing \(G\). Now the formula is the binary test, with a nonzero normalization by the elliptic Cartier coefficient. Since \(p\nmid 2bm\), invertibility excludes zero. For realization on \(Y\) itself the squarefree branch factor in that test must be constant.

In the cubic coordinates,
\[
   H(U/V)=H'(w)\bigl(d(U/V)/dw\bigr)^2 .
\]
Thus the elliptic map given by \(t=U/V\) and \(y_E=y'\,dt/dw\) is a separable isogeny. It has degree three and \(\mathcal C\omega=\omega\). The second coordinate of the map is \(x=y(dt/dw)/V^b\). Every ordinary four-point configuration admits this normalization by moving a mark to infinity, scaling the nonzero quadratic coefficient and translating away the linear coefficient.

The invariant class of \(dw/y\) on \(Y\) has Cartier ratio \(\mathcal L_{2b}(G)\). This never vanishes since \(3\nmid 2b\). Thus a Tango class cannot be invariant under the hyperelliptic involution, by uniqueness of the [invariant root](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#hyperelliptic-towers). A class and its image give a [pair](tango_pairs_and_five_term_relations_in_characteristic_three.md). The binary test on \(Y\) is exactly \(\mathcal L_{2b}(G)=Q^2\), with the stated form and zero orders. Inverting gives the trace formula.

On the Galois closure adjoin both \(y'\) and \(z\) with \(z^2=G(t,1)\), so \(y=y'z V^b\). This is connected by the disjoint branch sets. The translations by \(K\) fixing \(z\) and the simultaneous negation of \(y',z\) give the six automorphisms over \(X\). The three conjugates of \(h\) are the translates of \((Q(w)^3/w^{2b})\omega/z\). The trace formula proves the quadratic identity.

## Reconstruction from the trace

Put \(\phi=Q(w)^3/w^{2b}\), \(W=\operatorname{Tr}\phi\) and \(Z=y'/w\). The inverse formula in degree \(b\) says \(Q=\mathcal L_b(W)\), and \(W\,dt/x\) is the trace of \(h\) by the displayed coordinates. The three translates of \(Z\) are the roots of
\[
                        Z^3-Z=y_E .
\]
Indeed \(y'(H'(w)-w^2)/w^3=y_E\) by differentiation of \(U/V\), and \(Z\) has simple poles over the origin but is not pulled back from a function with a single simple pole there.

For \(D=d/\omega\), the identities \(Dw=y'\), \(Dt=y_E\) give
\[
           DZ=-t,\qquad D\phi=b Z\phi .
\]
Consequently \(M_j=\operatorname{Tr}(Z^j\phi)\) satisfies
\(M_0=W,\ bM_1=DW,\ M_2=D^2W+btW\), using \(b^2=1\) in the field. The trace pairing on \(1,Z,Z^2\) has matrix
\[
 \begin{pmatrix}0&0&-1\\0&-1&0\\-1&0&-1\end{pmatrix}.
\]
Inverting gives \(\operatorname{Tr}(\phi^2)=W^2-M_1^2+WM_2\). Since \(D^2W=H W''+tW'\), this proves the formula. Conversely every \(W\) arises from \(Q=\mathcal L_b(W)\), so the calculation is reversible.

## Testing upper branch roots

Write \(F_Y=H'(w)G(U,V)=F(t)V^{2b}/(dt/dw)^2\) in the cubic coordinates of the statement. Every upper branch point above a finite root \(t_0\) is unramified on the line. There \(F_Y''/F_Y'=R\,dt/dw-b/w\), by logarithmic differentiation of the simple zero. The terms involving the second derivative of \(t\) cancel in characteristic three. The Cartier polynomial vanishes precisely when \(F_Y''=0\), since its cube is \(-F_Y''\).

Over a zero of \(G\), the equation is \(Z=y_E R/b\) in the Artin–Schreier coordinate above, using \(w\,dt/dw=y_E/Z\). It selects one of the three points over a chosen elliptic point precisely when \(H R^3-R=b\). Negating the elliptic point preserves the selected \(w\). Above a finite zero of \(H\) the unique unramified inverse is \(w=-t_0^2\), with \(w\,dt/dw=-1\), giving the same test. For a squarefree quartic all four roots must be branch points by the invariant root criterion. Only three finite ones can come from the selected elliptic marks.

## Nonempty open

After cubing coefficients \(\mathcal L_{2b}\) is an invertible linear map. The projective squares have dimension \(b\) since squaring is injective on projective points, and span the ambient projective space by polarization. Thus for general \(Q\) the resulting \(G\) misses each of the four fixed branch points, including infinity. Likewise \(Q\) is reduced and misses the fixed four points upstairs.

For \(b\ge2\) fix \(t\) away from the four points. Its three lifts \(w_i\) are distinct, finite and nonzero. The three evaluations of \(Q\) are independent. In terms of \(z_i=Q(w_i)^3/w_i^{2b}\),
\[
 G(t,1)=\sum_i z_i^2,\qquad
 \frac{dG(t,1)}{dt}=\sum_i\frac{-4b}{w_i (dt/dw)(w_i)}z_i^2 .
\]
The three denominators \(t-c/w_i\) are distinct. These equations for a repeated root impose two conditions, since the first quadric has rank three and the second is not proportional to it. Taking cubes of evaluation coordinates preserves dimensions. A common root of \(Q\) and the moving branch set likewise costs two conditions, namely \(z_i=0\) and \(\sum_j z_j^2=0\). Varying \(t\) costs only one parameter.

For \(b=1\), \(Q=w\) gives \(G=t^2-c\) by direct extraction. This proves separately that the discriminant of \(G\) and the resultant of \(Q\) with the upper branch polynomial are not identically zero, since \(c\ne0\) and \(w=0\) is unbranched in the hyperelliptic double. Intersect the open conditions.

Finally the excluded conditions have bounded degree in the coefficients for fixed \(b\). They remove \(O_b(N^{b-1})\) choices from the projective \(Q\)'s. Every rational projective square comes from a rational projective square root by uniqueness, and Frobenius permutes these points. Compare with \(N^{2b}+O_b(N^{2b-1})\) admissible projective \(G\)'s.
