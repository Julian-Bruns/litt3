# The Cartier kernel from inverse Frobenius at hyperelliptic branch points

Let \(p=2m+1\) be an odd prime. Over an algebraically closed field of characteristic \(p\) let \(H:y^2=f(t)\) be the double of the line branched at a set \(B\) of \(2g+2\) points. Write \(a(H)\) for the dimension of its regular Cartier kernel.

Choose **any** rational function \(\phi\) of degree \(s\) on the line. Compare \(B\) with the \(ps+1\) distinct points of
\[
 S=\{t=\phi(t)^p\},\qquad A=S\setminus B,\quad D=B\setminus S,\qquad
 r=g-ms-|D| .
\]
Use the same letters for squarefree binary forms cutting out finite sets. Choose coordinates avoiding infinity in \(B\cup S\), changing the \(\phi\)-coordinate by the \(p\)-th root of the same projectivity.

## The full kernel when \(r\ge-1\)

Equivalently, \(\phi(t)=t^{1/p}\) at **more than \(g+ms\)** branch points. The exact forms are precisely
\[
 A(t)^m D(t)^{m+1}
       \left(\sum_{i=0}^{m-1} c_i(t)^p t^i\right)\frac{dt}{y},
 \qquad \deg c_i\le r .
\]
In particular \(a(H)=m(r+1)\), including ordinarity at \(r=-1\). The formula for the numerator is homogeneous of degree \(g-1\) using binary forms of degree \(r\) for the \(c_i\) and the monomial basis of degree \(m-1\) for the last factor. It therefore applies with branch points at infinity as well.

When \(r\ge0\), the fixed divisor of the kernel is the pullback of \(mA+(m+1)D\) from the line. After subtracting it, the possible orders at a point of local degree \(e\in\{1,2\}\) over the line are exactly
\[
              e(pj+i),\qquad 0\le j\le r,\quad 0\le i<m .
\]
In particular the [branch recognition test](cartier_zero_orders_recognize_roquette_branch_points.md) works even with missing and extra marks.

For \(q=p^j,\ s=q/p,\ \phi=t^s\), the comparison set is \(\mathbf P^1(\mathbf F_q)\). Removing any nonempty even subset of at most \(s+1\) points gives the indicated range, and every exact differential on the remaining double vanishes to order at least \(m\) over every removed point. This applies independently of whether the removed points define an ordinary double.

## Higher powers for a polynomial

If \(y^2=P(t)^p-t\) with \(p\deg P=p^a\), then for \(1\le h\le a\)
\[
                 \dim\ker C^h\ \ge\
                 \frac{p-1}{4}\sum_{i=1}^{h}(p^{a-i}+1).
\]
There is equality for \(h=1\). This counts the exponents \(0\le j<g\) for which the first digit different from \(m\), reading the \(h\) lowest base-\(p\) digits from right to left, is smaller than \(m\). At \(p=5,a=3\) one gets \(a(H)=26\), \(\operatorname{rank} C^2\le30\) and \(p\)-rank at most \(28\).

## An exact test for any overlap

Put \(V=k[T]_{\le p-2}\), viewed as binary forms, and \(L_z\subset V\) the \(m\)-plane with a zero of order at least \(m\) at \(z\). On the \(t\)-line take
\[
 \mathcal E_B=\ker\left(V\otimes\mathcal O(g)\longrightarrow
        \bigoplus_{b\in B}(V/L_{b^{1/p}})\otimes\mathcal O(g)|_b\right).
\]
Its sections identify semilinearly with the regular Cartier kernel. The planes \(L_{\phi(t)}\) give an extension
\[
 0\longrightarrow\mathcal O(r)^m\longrightarrow\mathcal E_B
       \longrightarrow\mathcal O(-r-2)^m\longrightarrow0.
\]
Thus for \(r\le-2\) use the kernel of a **symmetric** connecting matrix of size \(m(-r-1)\) on polynomials of degree at most \(-r-2\). This describes the kernel even when no good rational approximation is available. The [pencil test on hyperelliptic levels](../equations/hyperelliptic_levels_and_the_two_pencil_test_in_characteristic_five.md) uses both the dimension and the forced zeros.

[Proof](../../Proofs/partners/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md)
