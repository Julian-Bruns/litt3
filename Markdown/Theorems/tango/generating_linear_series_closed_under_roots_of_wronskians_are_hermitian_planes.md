# Linear series closed under roots of Wronskians

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic \(p>0\). Let \(q>2\) be a power of \(p\), and take a line \(L\) with \(L^{q-2}=K_X\). Write
\[
         W(a,b)=a\,db-b\,da\in H^0(K_X L^2)=H^0(L^q)
\]
using local frames. Let \(U\subset H^0(L)\) be a linear subspace of **any dimension**. Suppose at least one Wronskian is nonzero and each \(W(a,b)\) for \(a,b\in U\) is the \(q\)-th power of a member of \(U\). Write \(U'\) for the span of their roots. There are exactly two alternatives.

* **Full span.** If \(U'=U\), then \(\dim U=3\). Removing the fixed divisor \(D\) gives a finite separable map onto a plane Hermitian curve, projectively equivalent to the Fermat curve of degree \(q+1\). Its different is exactly \((q-2)D\). Conversely every separable map to this curve with different divisible by \(q-2\) supplies such \(L,U\).
* **Proper span.** Then \(U'\) is a hyperplane and all general tangent lines pass through one point. Iterating the operation gives a flag of closed spaces, losing one dimension at each step down to zero.

The proper case has just **two explicit forms**. Write \(n=\dim U\). There is a nonzero \(a\in U\) and a separating function \(t\) with \(dt=a^{q-2}\) such that
\[
 \begin{aligned}
 U/a&=\langle 1,t,t^q,\ldots,t^{q^{n-2}}\rangle,\quad\text{or}\\
 U/a&=\langle t^{(q^j-1)/(q-1)}:0\le j<n\rangle .
 \end{aligned}
\]
Conversely either list gives a proper closed series whenever its multiples by \(a\) are regular sections of \(L\). The successive flag terms simply delete the highest power. The image is rational and the fixed divisor equals \(\operatorname{div}(a)-d(t)_\infty\), where \(d\) is the highest exponent. In particular \(q^{n-2}\operatorname{gon}(X)\le\deg L\) in this case.

The Wronskians have no common zero exactly in the first case with \(D=0\). Existence with this generation condition on some finite étale level over a given curve is equivalent to a common finite étale cover with the Fermat target. Two specializations are useful.

* In characteristic three with \(q=3\) one uses canonical forms. The operation is the [cube root of the bracket determinant](../equations/two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md).
* In characteristic two with \(q=4\) one can fix \(L=\theta\), the canonical theta characteristic. The test is \(C(ab)\in U^{[2]}\) for every \(a,b\in U\), with these products after Cartier generating \(K_X\). This detects the class of \(y^2+y=x^5\).

## Generic orders

In both cases the generic vanishing orders are
\[
                       0,1,q,q^2,\ldots,q^{\dim U-2}.
\]
In particular multiplication \(\operatorname{Sym}^2 U\to H^0(L^2)\) is injective.

[Proof](../../Proofs/tango/generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md)
