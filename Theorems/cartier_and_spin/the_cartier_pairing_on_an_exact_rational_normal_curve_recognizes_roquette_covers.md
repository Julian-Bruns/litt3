# The Cartier pairing on an exact rational normal curve recognizes Roquette covers

Let \(Z\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p\ge5\). Put \(m=(p-1)/2,\ h=m+1\). Take a generating system \(U\subset H^0(K_Z)\) of regular exact forms whose image in \(\mathbf P(U^\vee)\) is a rational normal curve of degree \(p-3\). Equivalently take a basepoint-free pencil \(x=b/a\) in a line \(H\) with \(H^{p-3}=K_Z\), with all \(a^{p-3-i}b^i\) exact. Write
\[
           V=\operatorname{span}_k\langle U,U\rangle
\]
using the [Cartier pairing](pairing_of_regular_exact_differentials.md). For a nonzero system \(W\) write \(k(W)\) for its field of ratios.

**There is a finite étale map from \(Z\) itself to \(Y:v^h=t^p-t\) if and only if one can take \(U\) with**
\[
                          k\subsetneq k(V)\subseteq k(U).
\]
In this case both fields are equal. The target [covers \(R_p\) étale](reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) in degree \(h\), so over a tower this tests its common-cover class.

In characteristic five \(U\) consists of the three products of a theta pencil. The criterion is \(V=U\). Equivalently require that \(V\) generate the canonical line and \(\dim(U\cap V)\ge2\). Thus **one new generator is impossible** for a generating output. The target is the genus-four triple over Bolza.

## The degree and branch tests

Assume \(x\) separating. Then \(V\) has dimension one or three. In dimension three it gives a conic after removing its fixed divisor. The resulting pencil \(y\) has
\[
                   \deg y\le \deg x=n=\frac{2g-2}{p-3}.
\]
In coordinates determined by \(x\), at every point the different exponent \(\delta\) of \(x\), the multiplicity \(k\) of \([x=y^p]\) and the fixed order \(r\) of \(V\) satisfy
\[
               \delta+k\equiv0\bmod p,\qquad
               p r=(p-2)\delta-2k,\qquad \delta\ge (m/h)k .
\]

Equality of degrees holds exactly when every ramification index of \(x\) is less than \(p\). Then all ramification has index \(h\), and for its reduced set \(D\),
\[
 [x=y^p]=hD,\quad \operatorname{Diff}(x)=mD,\quad
 \operatorname{Fix}(V)=(m-2)D,\quad
 H\otimes y^*\mathcal O(1)=\mathcal O(D).
\]
The two pencil lines become equal on a connected étale step of degree dividing \(m\).

Under equality of degrees, **exactly \(p+1\) branch values of \(x\)** is another equivalent test for the displayed field condition. It gives the map to \(Y\) on the original level. This uses index \(h\), distinct from the [double ramification test](../quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md).

[Proof](../../Proofs/cartier_and_spin/the_cartier_pairing_on_an_exact_rational_normal_curve_recognizes_roquette_covers.md)
