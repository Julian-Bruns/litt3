# First Frobenius instability bounds deformations of coreless common covers

Let \(X\xleftarrow{f}C\xrightarrow{h}Y\) be finite étale maps of smooth projective connected hyperbolic curves over \(k=\overline{\mathbf F}_p\) with \(k(X)\cap k(Y)=k\) in \(k(C)\). Put \(a=g(X)-1\). For \(b\ge1\) let \(W_b\) be the space of pairs of classes in \(H^1(X,T_X^b)\) and \(H^1(Y,T_Y^b)\) with equal pullbacks on \(C\). In particular \(W_1\) is the space of marked first-order deformations of the whole diagram.

If \(W_b\ne0\), there is a unique nonempty finite matched set \(S_C=f^{-1}S_X=h^{-1}S_Y\). Write \(s=|S_X|\). Thus **clumplessness forces vanishing in all weights and characteristics**.

For the usual tangent space \(W_1\) in characteristic \(p\ge5\) there are just two possibilities when it is nonzero.

* \(s<a\). Then \(W_1\) is exactly the space of matched polar parts of vector fields on the endpoint sets of order at most \(\lfloor(a-1)/s\rfloor\). Its dimension is at most that bound.
* \(s=(p^e-1)a\), \(e\ge1\). Then \(\dim W_1=1\). The maximal destabilizing line at the first unstable Frobenius pullback \(e\) projects to \(\mathcal O_X(-S_X)\), and a matched rational section of \(\omega_X^{1-p^e}\) has divisor \(-2S_X\). The same holds on \(Y\).

In every characteristic a genus-two endpoint gives \(\dim W_1\le1\). For Bolza and \(R_{125}\) a nonzero tangent on a coreless common cover forces the two sizes \(5^e-1\) and \(61(5^e-1)\) on that very diagram.

## All weights and small characteristics

Let \(W_b^0\subset W_b\) be the boundaries of matched principal parts of \(T^b\) supported on the clump, of order at most \(m=\lfloor(ba-1)/s\rfloor\). The boundary is injective and \(\dim W_b^0\le m\). These are exactly zero and the classes whose extension of \(\mathcal O\) by \(T^b\) is already unstable.

The quotient \(W_b/W_b^0\) has dimension at most one. For every class outside \(W_b^0\), let \(e\ge1\) be the first unstable Frobenius pullback and \(q=bp^e\). On both endpoints the destabilizing line projects to \(\mathcal O(-nS)\), and the canonical connection gives a matched rational section of \(\omega^{1-q}\) with divisor \(-(n+1)S\). Necessarily
\[
  (n+1)s=2(q-1)a,\qquad
  \begin{cases}
     n=1 & q\ge4,\\
     n=1\text{ or }2 & q=3,\\
     n\text{ odd} & q=2 .
  \end{cases}
\]
For \(q\ge3\) this forces \(W_b^0=0\). For \(q=2\), writing \(n=2j-1\), one has \(s=a/j\) and \(\dim W_1\le j\).

[Proof](../../Proofs/actions/first_frobenius_instability_bounds_deformations_of_coreless_spans.md)
