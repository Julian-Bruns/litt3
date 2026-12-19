# Proof by the first unmatched Cartier value

[Statement](../../Theorems/tango/cartier_moments_and_a_ramification_gap_for_tame_cyclic_targets.md). The exponents together with \(m\) have gcd one by the definition of the lcm, so the Kummer extension has degree \(m\). The index at \(a\) is \(e_a\), and infinity is unramified. The differential \(\omega=dx/y\) has order zero at every finite point, since \(y\) has order \(e_a-1\) at a point over \(a\). Hence \(\operatorname{div}\omega=s(x)_\infty\).

## The local comparison

For a uniformizer \(u\), iterated Cartier extracts the coefficients in degrees \(qj+q-1\), taking \(q\)-th roots and placing them in degrees \(j\). In particular
\[
 \operatorname{ord}\mathcal C^r(\alpha)
           \ \ge\ \lfloor\operatorname{ord}(\alpha)/q\rfloor
\]
for rational differentials, with equality when the order is \(-1\) modulo \(q\). Since \(\omega=y^{-q}F(x)^{(q-1)/m}dx\), the \(B_i\) are exactly \(\mathcal C^r(x^i\omega)/\omega\).

Fix a mark \(a\). Replace the powers \(t^i\) and \(x^i\) by powers of \(t-a\) and \(x-a\). In every initial segment this is a triangular change, using \(q\)-th roots on coefficients under Cartier. The first failing difference is unchanged. Set \(j_a=(q-1)/e_a\), inside the required initial segment since \(j_a\le(q-1)/2\). The shifted target moment of order \(j_a\) is nonzero at \(a\) because the differential upstairs has order \(q-1\). Thus at any point above \(a\) the index cannot exceed \(e_a\).

For separation, let \(j=\min j_a\) and choose \(a\) attaining it. If \(t-a=v^p\), the shifted moments \(q/p\) steps apart differ by multiplication by \(v\). In the matched segment their ratios, when defined, are rational in \(t\), whereas \(v\notin k(t)\). The nonzero moment at \(j\) has such a partner at \(j-q/p\) if \(j\ge q/p\). If \(j<q/p\) and \(p\ge3\), then \(2j+q/p\le q-1\), so use \(j+q/p\). The latter inequality also holds for \(p=2\) if some index is at least five, since \(j\le(q-1)/5\) and \(q\ge8\). The remaining case need not be decided here. If all moments match then \(j\) and \(j+q/p\) are available even in this case, forcing separation.

## The gap

Suppose \(i\) is the first failing index. At a point above \(a\) of index \(r_P\le e_a\), the order of the shifted source moment is at least \(\lfloor i r_P/q\rfloor\). If this is positive then the shifted target moment also vanishes above \(a\), since \(\lfloor i e_a/q\rfloor\ge1\). Its polynomial factor therefore vanishes at \(a\), contributing order at least \(r_P\) upon substitution. Consequently
\[
       E_i=\mathcal C^r(t^i h)-B_i(t)h
\]
vanishes to order at least \(e_a-1\) there. At infinity the Cartier estimate gives \(\operatorname{div}\mathcal C^r(t^i h)\ge\lfloor(s-i)/q\rfloor D\). This also holds for \(B_i(t)h\) since
\[
        \deg B_i\le \lfloor ((q-1)s+i)/q\rfloor
                     =s-\lfloor (s-i)/q\rfloor .
\]
Thus \(E_i/h\) has poles bounded by this degree bound times \(D\). It is nonzero, proving the count. The left side increases weakly with \(i\) and the right side can jump only once for \(0\le i<q\). Under the longer matching hypothesis, \(q-i\le(q-1)/e_a\) at every mark, so \(\lfloor i r_P/q\rfloor=r_P-1\). Taking the right side at \(i=q-1\) gives the uniform bound. On hyperelliptic \(Y\) in odd characteristic, \(t=(th)/h\) is invariant under the involution and \(E_i/h\) is invariant by functoriality. Hence its orders at Weierstrass points are even.

## Reconstructing the other leg

Write \(z=dt/h\). Over the subfield of \(q\)-th powers, \(1,t,\ldots,t^{q-1}\) form a basis, and
\[
             z^{q-1}=\sum_{i=0}^{q-1}t^{q-1-i}
                      \left(\frac{\mathcal C^r(t^i h)}h\right)^q .
\]
Indeed \(t^i h=z^{-q}t^i z^{q-1}dt\) and just one exponent contributes under iterated Cartier. Therefore all identities are equivalent to \(z^{q-1}=F(t)^{(q-1)/m}\). Some \(\xi\in\mathbf F_q^\times\) gives \((\xi z)^m=F(t)\). The resulting map \(x=t,\ y=\xi z\) is separable, and its pullback of \(\omega\) is \(h/\xi\). The divisor of this pullback agrees with the pullback of the divisor, so the map is étale. The converse follows by functoriality. All ramification of \(t\) then has the prescribed indices, with total different degree \(2g_Y-2+2d=Nd\).

Under a finite étale pullback both the weighted count and the degree multiply by the covering degree. Composition in one direction and a connected component of a fibre product in the other give equality of suprema. A supremum above the bound gives a single successful level.

Finally in characteristic five substitute \(u=\lambda+1/(x-1)\) with \(\lambda^5-\lambda=1\) into \(v^2=u^5-u\) and multiply by \((x-1)^6\). The resulting monic sextic has square
\[
                x^{12}+(x^2+2x)^5x+(-x^2+x+1)^5 .
\]
Thus \(B_0=B_1=0,\ B_2=x^2\), as stated.
