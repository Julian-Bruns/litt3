# The unique Cartier defect for a simple Roquette Wronskian

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of odd characteristic \(p\). Let \(q=p^e\ge5,\ L^{(q-3)/2}=K_X=K\). Fix \(w\in H^0(KL^2)\) with simple divisor \(D\).

## A hyperplane test

Inside \(H^0(KL^2)\) consider
\[
 \mathcal V=C^e H^0(KL^{2q}),\qquad
 \mathcal V_w=C^e\big(w^2 H^0(KL^{q-1})\big).
\]
Use iterated Cartier in the pulled-back frames. Then \(\mathcal V_w\) has **codimension at most one** in \(\mathcal V\).

At \(P\in D\), write \(w=r\) in a frame of \(L^{(q+1)/2}\) induced by a frame of \(L\), and differentiate relative to the corresponding frame of \(K\). Use the unique unit jet \(h\) solving
\[
                     r h'-2r'h=1\pmod{\mathfrak m_P^2}.
\]
Define \(B_w\in H^1(L^{-2})=H^0(KL^2)^\vee\) by the principal parts \(1/(h r^2)\) there, in the induced frames.

The condition for the Roquette test is exactly
\[
           B_w|_{\mathcal V_w}=0,\qquad B_w|_{\mathcal V}\ne0.
\]
Equivalently \(w^2\) kills \(F^{e*}B_w\) but \(F^{e*}B_w\ne0\). Success gives a connected finite étale cover of \(X\) of degree dividing \(q(q^2-1)\) mapping étale to \(R_q:y^2=x^q-x\), with Weierstrass set over \(D\). For \(q\equiv3\bmod4\) the degree divides \(q(q^2-1)/2\). The [least degree for this marking](prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md#the-degree-for-the-given-marking) is the projective orbit degree times a divisor-class order of one or two. Conversely every étale map to \(R_q\) supplies such \(L,w\). For fixed data the test is preserved and reflected by étale pullback.

## Prime \(q=p\)

Here \(\mathcal V=H^0(KL^2)\), and the defect is one **if and only if**
\[
                    C(w^{p-3})=0\qquad (w^{p-3}\in H^0(K^{p+1})).
\]
In this case the unique annihilator line is the extension class of a canonical plane \(E_w\subset F_*L\) with determinant trivial, described in the proof. The test asks whether \(B_w\) is a nonzero vector on this line.

For Bolza, \(L=K,\ p=5\), this means that the [single cubic differential](one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md) must first have Cartier-killed square. The resulting plane consists of locally exact forms. At such \(w\), vanishing of \(B_w\) forces a Tango structure on \(X\).

[Proof](../../Proofs/equations/the_unique_cartier_defect_for_a_simple_roquette_wronskian.md)
