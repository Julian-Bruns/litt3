# The Dickson invariant and a quadratic Cartier test for smooth Roquette atlases

Let \(q=5^a\ge5\) and \(Y\) be smooth projective connected over \(\overline{\mathbf F}_5\), with \(g(Y)-1=(q-3)h/2\) for a positive integer \(h\). Put \(E=2q(q-1)\), \(L=q+1\). A representable finite étale map from \(Y\) to \([R_q/\operatorname{Aut}(R_q)]\) exists exactly when the following data exist on \(Y\).

* A rational function \(J\) has pole divisor \(ED\) and zero divisor \(LZ\), for disjoint reduced divisors with \(\deg D=Lh\), \(\deg Z=Eh\).
* At each pole, in a uniformizer \(t\), the principal part of \(J^{1/(q-1)}\) equals that of \(P^q-P\) for \(P=b/t^2+c/t\), \(b\ne0\). One may use any branch of the root. This tests only the leading coefficient and the next \(2q-1\) coefficients after factoring out the pole of \(J\).

There is a smaller necessary test involving only holomorphic sections. Some line bundle \(A\) with \(A^{q-3}\simeq\omega_Y^{q+1}\) has a section \(s\) with simple divisor \(D\) such that
\[
 C(s^2)=0,\qquad s^2\in H^0(Y,\omega_Y\otimes V^5),\qquad
 V=\omega_Y^{q/5}\otimes A^{-(q-5)/5}.
\]
Here \(C\) is the absolute Cartier operator with the fifth-power twist stripped off. For each fixed root \(A\) this amounts to homogeneous quadratic equations after Frobenius on the output. For each root \(A\), the input and target dimensions are \((q+5)h/2\) and \((7q-5)h/10\).

**The Cartier condition alone is automatic somewhere on every hyperbolic tower.** In fact every specified root \(A\) works after finite étale pullback. To get an actual common cover with \(R_q\) one can apply the full pole test on a level of the other endpoint and take a connected component of the normalized fibre product. Any common cover is itself such a level.

[Proof](../../Proofs/quotient_geometry/dickson_invariant_and_cartier_test_for_roquette_atlases.md)
