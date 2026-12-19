# Proof by projecting a translation orbit

[Statement](../../Theorems/tango/cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). Write \(K=\ker\pi\), cyclic of order \(q\) since the curves are ordinary. Use \(O\) for the origin on each elliptic curve. On \(E'\)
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

The map of lines induced by the isogeny is unramified away from the four elliptic marks. Over them its index is two except at the four upper marks, where it is one. Base change by \(X\) therefore gives an étale map after normalization, connected by coprimality of \(p\) and two. The ratio \(y_E/y'\) is even on \(E'\), so cancelling its square and homogenizing \(G\) gives the equation for \(Y\).

In the [binary test](../../Theorems/tango/a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#binary-test-for-zero-remainder) on \(Y\), the coefficient extraction is precisely the one above before normalization. Invertibility for \(p\nmid 2bm\) excludes zero. Realization on \(Y\) itself requires and suffices that the squarefree factor in that test be constant.
