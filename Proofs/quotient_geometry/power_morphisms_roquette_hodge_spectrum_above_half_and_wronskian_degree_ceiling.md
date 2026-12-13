# Proof

[Statement](../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md)

Since \(d(p-1)=q-1\), we have \(x^{d-1}y^2=x^{pd}-x^d\). For odd \(d\) the map is the quotient by \((x,y)\mapsto(\zeta^2x,\zeta y)\) for \(\zeta\in\mu_d\), as is seen by recovering \(x\) from \(x^d\) and then \(y\). For even \(d\), \(x\) has even divisor but cannot be a square, since its square root would have a single simple pole. On the double, \(w=y/t\) satisfies \(w^2=t^{2(q-1)}-1\). The quotient by
\[
             (t,w)\longmapsto(\zeta t,\zeta^{-d}w),\qquad \zeta\in\mu_{2d}
\]
has coordinates \((t^{2d},t^d w)\). In both models the stabilizers have the stated orders. The ratio follows from \(g(R_q)=(q-1)/2\) and étaleness of the double.

For \(p=5\), write a regular form as \(A\,dx/y\) with \(\deg A\le(q-3)/2\). Cartier kills it just when \(A(x)(x^q-x)^2\) has no powers congruent to \(4\bmod 5\). The three shifted copies of \(A\) have disjoint supports, excluding precisely residues \(2,3,4\) from \(A\). In particular both indicated forms on \(R_5\) are exact.

Set \(u=B/A\). Then \(AB'-A'B=D^5\), so separability requires \(D\ne0\). The forced value \(v=yu'/A\) satisfies \(v^2=u^5-u\) if and only if
\[
                (x^q-x)D^{10}=AB^5-A^5B.
\]
Compare residues zero and one modulo five and take fifth roots. The resulting equations
\[
 a_0B-b_0A=x^{q/5}D^2,\qquad a_1B-b_1A=-D^2
\]
give the claimed system by inversion. All steps reverse, and the map extends by properness.
