# One cubic differential and two principal parts recognize Bolza covers

Let \(X\) be a smooth projective connected curve of genus at least two over an algebraically closed field of characteristic five. Write \(K=\omega_X\), \(F\) for absolute Frobenius, and \(B:y^2=x^5-x\).

Take any cubic differential \(0\ne w\in H^0(K^3)\) with simple zero divisor \(D\). At each \(P\in D\) take a parameter \(z\), write \(w=r(dz)^3\), and choose the unique unit \(h\) modulo \(z^2\) satisfying
\[
 r h'-2r'h\equiv 1\pmod{z^2}.
\]
For \(r=c z+d z^2+\cdots\) this is \(h=1/(3c)-d z/(2c^2)\bmod z^2\). Form two classes by taking the indicated principal parts at \(D\), zero elsewhere:
\[
 A_w=\left[\frac{h}{r^2}(dz)^{-10}\right]\in H^1(K^{-10}),
 \qquad
 B_w=\left[\frac{1}{h r^2}(dz)^{-2}\right]\in H^1(K^{-2}).
\]

**The test is that \(A_w\) and \(F^* B_w\) are proportional by a nonzero constant.** The classes are intrinsic, \(A_w\ne0\), and the test depends only on \(D\). For fixed \(w\) this is linear algebra. Equivalently the two principal parts \(h/r^2\) and \(1/(h^5 r^{10})\) in the frame \((dz)^{-10}\) agree up to a nonzero scalar and the principal parts of a section of \(K^{-10}(10D)\).

* If the test holds, a connected finite étale cover of \(X\) of degree dividing **120** admits a finite étale map to \(B\), with pullback of the six Weierstrass points equal to the inverse image of \(D\). The [least degree for this marking](prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md#the-degree-for-the-given-marking) divides every realizing degree.
* Conversely, a finite étale map \(X\to B\) gives a solution by taking the Wronskian of its canonical pencil. For a fixed \(w\) the test is unchanged in both directions by finite étale pullback.

Thus the unrestricted question for \(Y,B\) is equivalent to finding **one** such \(w\) on some finite étale level \(X\to Y\). The bound 120 applies only to the last step. The test itself does not require choosing a pencil, exact forms or a bundle on that level.

[Proof](../../Proofs/equations/one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md)
