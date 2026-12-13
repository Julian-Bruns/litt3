# Power maps between Roquette curves and the equation for maps to Bolza

Let \(q=p^n\) with \(p\ge5\), \(n\ge1\), and write \(R_q:y^2=x^q-x\) over an algebraically closed field of characteristic \(p\). Put \(d=(q-1)/(p-1)\).

**A tame map.** For odd \(n\) the map to \(R_p\) given by
\[
             (u,v)=(x^d,x^{(d-1)/2}y)
\]
has degree \(d\). For even \(n\) the same formula makes sense on the connected étale double \(Z\to R_q\) obtained by adjoining \(t^2=x\), with \(v=t^{d-1}y\). It then has degree \(2d\). In both cases the ramification index is \(d\) at the points over zero and infinity, and one elsewhere. For either map \(f:Y\to R_p\),
\[
 \frac{\deg f\,(g(R_p)-1)}{g(Y)-1}=\frac{(p-3)(q-1)}{(p-1)(q-3)}.
\]

**All separating maps to Bolza when \(p=5\).** Regular exact differentials on \(R_q\) have the form \(A\,dx/y\) with
\[
 A=a_0^5+x a_1^5,\qquad \deg a_i\le(q-5)/10.
\]
Write \(B=b_0^5+x b_1^5\) with the same bounds and put \(D=a_0b_1-a_1b_0\). The two forms with numerators \(A,B\) are the pullbacks of \(du/v,u\,du/v\) along a separating map \(R_q\to R_5\) exactly when
\[
 D\ne0,\qquad
 \binom{A}{B}=D\left(\binom{a_0}{b_0}+x^{q/5}\binom{a_1}{b_1}\right).
\]
Its first coordinate is \(B/A\).

[Proof](../../Proofs/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md)
