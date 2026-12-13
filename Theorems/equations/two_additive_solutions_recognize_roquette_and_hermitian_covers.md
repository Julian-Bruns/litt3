# Two additive solutions recognize Roquette and Hermitian covers

Use \(q=p^e\ge4,\ d\mid\gcd(2,q-1),\ m=(q-1)/d,\ \tau=2/d,\ h=m+\tau\). Work over an algebraically closed field of characteristic \(p\). Write
\[
                        Y_d:\ x^h=t^q-t .
\]
For \(d=1\) this is Hermitian. For \(d=2\) it covers \(R_q:v^2=u^q-u\) étale in degree \(h\).

On a smooth projective connected \(X\) of genus at least two take the input of the [reciprocal primitive test](../primitives/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md). Thus \(D\) is reduced, \((m-1)\deg D=2g_X-2\). The local regular functions \(w_i\) vanish to order \(m\) at the marks, their differences are \(q\)-th powers, and \(dw_i=\omega\ne0\).

## A linear test over the finite field

Take the \(\mathbf F_q\)-space of \(u\in H^0(\mathcal O(\tau D))\) satisfying locally
\[
               u=A_i^q+B_i^q w_i+u^q w_i^2,
         \qquad A_i\in\mathcal O(-\tau D),\quad B_i\in\mathcal O .
\]
The coefficients are unique. This space, denoted \(T_w\), has dimension at most three.

**Two independent solutions suffice.** There is then an actual finite étale map to \(Y_d\) on \(X\) or on a connected étale double of \(X\). For \(d=2\) it is on \(X\) itself. Conversely every étale map to \(Y_d\) supplies input with dimension three. Thus the existence of two solutions on some connected finite étale level over a given curve is equivalent to sharing a finite étale cover with \(Y_d\).

In odd characteristic dimension two is impossible. With two independent solutions one gets **all** the solutions on all further connected étale levels. Up to common scaling these are
\[
             \frac{P(t)}{x^\tau},\qquad P\in\mathbf F_q[t],\quad \deg P\le2
\]
on the resulting \(Y_d\) level. In characteristic two one may need a double to order the roots of a nonsingular quadratic. If every solution has \(B_i=0\), two solutions already give a map on \(X\).

## First appearance on a tower

Hold this input fixed and let \(T_\infty\) be the union over pointed connected finite étale levels.

* Dimension three is equivalent to passing the reciprocal test up to scaling on the original \(X\). On the normalized \(Y_d\) fibre product for the test, the solutions are the three binary quadratics above. The projective monodromy is a subgroup of \(\operatorname{PSL}_2(\mathbf F_q)\) acting on them. At each level take the corresponding invariants.
* In dimension one the solution appears on a cyclic étale level of degree dividing \(q-1\), of degree at most two for nonzero discriminant.
* Dimension two is possible only in characteristic two with \(q\ge8\). The action then factors through \(\operatorname{SL}_2(\mathbf F_q)\) on the plane. On a level carrying the plane, the input differs from one passing the reciprocal test by \(t_i^{q/2}\) with \(t_i\) regular, vanishing to order at least four on \(D\), and \(dt_i\) a global **nonzero** exact form. Conversely every such change, with differences \(t_j-t_i\) squares, gives this case.

In particular, off the reciprocal locus in odd characteristic one need only look for solutions on cyclic étale levels of degree dividing \(q-1\).

## What one solution decides

The discriminant \(B_i^2-4A_i u\) is a global constant. Suppose it is nonzero. Regard \(u\) as a section of \(\mathcal O(\tau D)\). Its zeros have order \(h\) on \(D\) and are simple elsewhere.

* If the zeros are **all on** \(D\) or **all off** \(D\), the dimension reaches three on an étale level of degree dividing \((q-1)/\gcd(2,q-1)\) or \((q+1)/\gcd(2,q-1)\), respectively. In characteristic two allow a preliminary étale double.
* If the zeros are mixed, on **every** connected finite étale level the space stays one-dimensional and the original marked input fails the reciprocal test even up to scaling.

For odd \(p\), write \(\partial f=df/\omega\). Then
\[
              (\partial u)^2=4u^{q+1}+(B_i^2-4A_i u)^q .
\]
This gives a separating map to a model of \(R_q\). Along \(D\) its indices are \(\tau\) at poles and \(m\) at the remaining marks. It is étale elsewhere.

For a **nonzero solution of zero discriminant**, dimension three on the tower is equivalent to the following three conditions.

1. Write \(A_i=u c_i^2,\ B_i=2u c_i\) with rational \(c_i\). This is automatic for odd \(p\).
2. The section \(u\) has zero divisor \(2hD_0\) for a subset \(D_0\subset D\). Equivalently its rational divisor is \(q\tau D_0-\tau(D-D_0)\).
3. There is one nonzero scalar \(\lambda\) with \(c_i w_i=\lambda\bmod\mathcal O(-hD_0)\) at all these zeros.

Then a Galois étale step of degree dividing \(q\) gives the three solutions. For Bolza the last test uses just the constant, linear and quadratic coefficients at each point of \(D_0\).

## Prime characteristic input

For \(q=p\) the test can start with \(\omega\) only. If it is exact with the indicated zero orders, solve
\[
                  \partial^2u=2u^p,\qquad (u)_\infty\le\tau D.
\]
At each mark in a parameter with \(w_i=z^m\), require the constant term of \(u\) to vanish. For \(d=1\) require in addition that the coefficients at \(-1,p\) vanish. These conditions are linear over \(\mathbf F_p\).

[Proof](../../Proofs/equations/two_additive_solutions_recognize_roquette_and_hermitian_covers.md)
