# Proof by exact forms and the cyclic Cartier formula

The ramified degree-\(p\) cover is linearly disjoint from the étale tower. On \(E_n\), write \(D\) for the reduced pole divisor of degree \(M\). At each pole, \(v\) has order \(-2\) upstairs. If \(s\) is a uniformizer downstairs, then \(s v^{(p-1)/2}\) is a uniformizer upstairs. Subtracting its translate by \(v\mapsto v+c\), \(c\in\mathbf F_p^\times\), gives order three, so the different exponent is \(3(p-1)\). Riemann–Hurwitz and Deuring–Shafarevich yield the genus and \(p\)-rank. In particular with \(b=(p-1)/2\) one has \(a(C_n)\le bM\).

For \(0\le j<b\), take \(g\in H^0(E_n,\mathcal O(D))\), and seek a function upstairs of the form
\[
 v^j g+v^{j-1}h_{j-1}+\cdots+h_0
\]
whose differential is regular. Put \(h_j=g\). For \(i<j\), choose \(h_i\) with poles of order at most \(1+2(j-i)\) along \(D\). The coefficient of \(v^i\) in the differential is \(dh_i-(i+1)h_{i+1}\,df\), since \(dv=-df\). Starting at \(i=j-1\) and moving down, integrate and cancel the polar terms of order at least three in \((i+1)h_{i+1}\,df\). Their antiderivatives have pole orders at most \(1+2(j-i)\le p-2\), so there is no division by \(p\). To realize the resulting principal parts by \(h_i\) imposes at most one linear condition at each step. This follows from Riemann–Roch on the elliptic curve, since the image of functions with bounded poles in their principal-part space has codimension one. At each step choose the lift linearly on that image.

The coefficient of each \(v^i\) now has poles of order at most two. The pullback of such a coefficient, times \(v^i\), has order at least \(3(p-1)-2p-2i\ge0\) upstairs, so the differential is regular. The allowed \(g\) have dimension at least \(M-j\). Their differentials modulo constants give at least \(M-j-1\) independent top coefficients of \(v^j\), since a \(p\)-th power in \(H^0(E_n,\mathcal O(D))\) is constant. Distinct powers \(v^j\), for \(j<b\), are independent over the base field. Summing the contributions yields
\[
 bM-\frac{b(b+1)}2\ \le a(C_n)\le bM .
\]

In the [cyclic Cartier block formula](../../Theorems/cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md), the limiting ratio \(a(C_n)/p^n\) counts the infinite Smith orders. By the bounds it equals \(bh\). At level zero the \(a\)-number is at most \(bh\), so every other Smith order is zero. This proves both the exact \(a\)-number and freeness of the Cartier kernel.

The local–local Dieudonné module \(\mathscr M\) has height \(2bM\). Modulo \(p\) each of \(F,V\) has image of dimension \(bM\), and their sum also has dimension \(bM\) by the \(a\)-number formula. Their images coincide integrally as both contain \(p\mathscr M\). Hence \(F^2\mathscr M=FV\mathscr M=p\mathscr M\). This gives slope \(1/2\) on the local–local part, with slope zero and one on the remaining parts.
