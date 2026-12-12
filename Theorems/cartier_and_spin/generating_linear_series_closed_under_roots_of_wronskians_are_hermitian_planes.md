# Generating linear series closed under roots of Wronskians are Hermitian planes

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic \(p>0\). Let \(q>2\) be a power of \(p\), and take a line \(L\) with \(L^{q-2}=K_X\). Write
\[
         W(a,b)=a\,db-b\,da\in H^0(K_X L^2)=H^0(L^q)
\]
using local frames. Let \(U\subset H^0(L)\) be a linear subspace of **any dimension**. Assume

* every \(W(a,b)\) for \(a,b\in U\) is the \(q\)-th power of a member of \(U\),
* these Wronskians have no common zero.

Then \(\dim U=3\), the Wronskians span \(U^{[q]}\), and the map given by \(U\) is a finite étale map onto a plane Hermitian curve, projectively equivalent to the Fermat curve of degree \(q+1\). Conversely every finite étale map to this curve supplies such \(L,U\).

Thus existence on some finite étale level over a given curve is equivalent to a common finite étale cover with this target. Two specializations are useful.

* In characteristic three with \(q=3\) one uses canonical forms. The operation is the [cube root of the bracket determinant](two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md).
* In characteristic two with \(q=4\) one can fix \(L=\theta\), the canonical theta characteristic. The test is \(C(ab)\in U^{[2]}\) for every \(a,b\in U\), with these products after Cartier generating \(K_X\). This detects the class of \(y^2+y=x^5\).

## Generic orders

Even if the Wronskians have common zeros, provided at least one is nonzero, the closure condition forces generic vanishing orders
\[
                       0,1,q,q^2,\ldots,q^{\dim U-2}.
\]
In particular multiplication \(\operatorname{Sym}^2 U\to H^0(L^2)\) is injective.

[Proof](../../Proofs/cartier_and_spin/generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md)
