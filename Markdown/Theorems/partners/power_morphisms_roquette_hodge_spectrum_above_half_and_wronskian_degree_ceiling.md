# When one Roquette curve maps to another

Write \(R_q:y^2=x^q-x\) over an algebraically closed field of odd characteristic \(p\). Let \(Q=p^n,\ q=p^m\) with \(Q\ge q\ge5\).

**A separating map \(R_Q\to R_q\) exists exactly when \(m\mid n\).** With \(n=am\) the trace
\[
        (x,y)\longmapsto(x+x^q+\cdots+x^{q^{a-1}},y)
\]
has degree \(Q/q\). For \(Q=q^2\) it gives **every** separating map up to automorphisms of the two curves. For any separating map of degree \(e\), its abscissa belongs to \(\mathbf F_Q(x)\), the map is defined over \(\mathbf F_{Q^2}\), and
\[
                 \frac{Q+1}{q+1}\le e\le\frac{Q-3}{q-3}.
\]
See the [Frobenius matrix test](separating_maps_between_nearby_roquette_exponents.md) for a sharper ceiling in characteristic at least five.

## A tame alternative

For \(m\mid n\) put \(d=(Q-1)/(q-1)\). For odd \(a\) the map to \(R_q\)
\[
             (u,v)=(x^d,x^{(d-1)/2}y)
\]
has degree \(d\). For even \(a\) use the connected étale double \(Z\to R_Q\) obtained by adjoining \(t^2=x\), with \(v=t^{d-1}y\). It then has degree \(2d\). In both cases the ramification index is \(d\) at the points over zero and infinity, and one elsewhere. For either map \(f:Y\to R_q\),
\[
 \frac{\deg f\,(g(R_q)-1)}{g(Y)-1}=\frac{(q-3)(Q-1)}{(q-1)(Q-3)}.
\]

## A differential test in characteristic five

On \(R_Q\), the regular exact differentials are \(A\,dx/y\) with
\[
 A=a_0^5+x a_1^5,\qquad \deg a_i\le(Q-5)/10.
\]
A polynomial primitive is \(y(-2a_0^5+(2x^Q+x)a_1^5)\). Write \(B=b_0^5+x b_1^5\) with the same bounds and put \(D=a_0b_1-a_1b_0\). The two forms with numerators \(A,B\) are the pullbacks of \(du/v,u\,du/v\) along a separating map \(R_Q\to R_5\) exactly when
\[
 D\ne0,\qquad
 \binom{A}{B}=D\left(\binom{a_0}{b_0}+x^{Q/5}\binom{a_1}{b_1}\right).
\]
Its first coordinate is \(B/A\).

[Proof](../../Proofs/partners/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md)
