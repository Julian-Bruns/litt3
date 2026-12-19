# Hyperelliptic curves with three totally ramified fibres at the minimal degree

Let \(k\) be algebraically closed, and let \(d=2g+1\ge5\) be invertible in \(k\). Consider **all** degree-\(d\) maps \(a:X\to\mathbf P^1\) from smooth connected hyperelliptic curves of genus \(g\), totally ramified over \(0,1,\infty\). This is the minimal possible degree for a scheme atlas of the line with these three marks of order \(d\). Riemann–Hurwitz leaves no other ramification.

Up to permuting the marks there is the cyclic example
\[
                        C_d:\quad t^d=a(1-a).
\]
Every other example has primitive monodromy and is the smooth model of
\[
         a^2-\big(1+A t^d-B(1-t)^d\big)a+A t^d=0 .
\]
Here \(t\) is the hyperelliptic coordinate normalized by the three ramification points in their given order. The complete list of parameters follows. In positive characteristic \(p\), \(q\) denotes a positive power of \(p\).

| Degree | Parameters | Characteristic |
|---|---|---|
| \(5\) | \(A=B=-1\) | Characteristic different from two |
| \((q+3)/2,\ q\equiv3\bmod4\) | \(A=B=-1\) | \(p>3\) |
| \(q+2\) | \(A=1/r,\ B=1/(1-r),\ r\in\mathbf F_q\setminus\{0,1\}\) | \(p>2\) |

In characteristic two only the cyclic example occurs. The rows can overlap. Each entry really occurs. In particular for \(d>5\) there are noncyclic examples in positive characteristic that cannot lift together with their hyperelliptic pencils and the marked triangle map to characteristic zero.

## One branch configuration for each elliptic curve

For odd \(q\), let \(E/\mathbf F_q\) be **any elliptic curve with rational two-torsion**, meaning that all four points are rational. Write \(\pi:E\to E/\{\pm1\}\), let \(\Phi\) be \(q\)-Frobenius and put
\[
 D(E,q)=\pi\left(\big(\ker(\Phi-[2])\ \cup\ \ker(\Phi+[2])\big)
                          \setminus\{0_E\}\right).
\]
There are \(q+3\) distinct points. The hyperelliptic doubles branched there give precisely the last row as unmarked curves. In particular **all of these curves for a fixed \(q\)** have common finite étale covers, with no isogeny hypothesis on the elliptic curves.

For \(q\ge7\) two of these hyperelliptic curves are isomorphic **exactly when the elliptic curves have the same \(j\)-invariant**. The number of these isomorphism classes is exactly
\[
             \frac{q+1+2c}{6},\qquad
             c=\#\{r\in\mathbf F_q:r^2-r+1=0\}.
\]
All are different from \(C_{q+2}\). The invariant distinguishing the isomorphism classes is recovered from the binary branch form.

## Actual common covers

For any \(s\) of the listed triangle maps of the same degree, one smooth projective connected source covers all \(s\) curves étale with equal degrees at most \(d^{s-1}\).

For every noncyclic entry the normalization of \(X\times_{\mathbf P^1}C_d\) is connected and finite étale of degree \(d\) over **each** endpoint. The map to \(X\) is cyclic. The same construction over the Fermat curve \(u^d+v^d=1\) gives degrees \(d^2\) over \(X\) and \(d\) over Fermat.

This determines the minimal hyperelliptic presentations, without restricting common covers to them. Compare the [four-mark case](ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md).

[Proof](../../Proofs/partners/hyperelliptic_curves_with_three_totally_ramified_fibres_at_the_minimal_degree.md)
