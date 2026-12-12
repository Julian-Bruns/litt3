# Prescribing the inverse image of a finite projective line by two reciprocal principal parts

Let \(X\) be a smooth projective connected curve over an algebraically closed field of characteristic \(p>0\), \(F\) absolute Frobenius and \(q=p^a>1\). Fix a positive line \(L\), \(0\ne J\in H^0(L^{q+1})\), and \(Z=\operatorname{div}J\). Choose a generator \(h\) of \(L^{1-q}|_Z\). Use local lifts of \(h\) to form the principal-part classes
\[
 A(h)=[h/J]\in H^1(L^{-2q}),\qquad
 B(h)=[1/(Jh)]\in H^1(L^{-2}).
\]
In the first formula \(A\) extends to an **injective linear map** on the whole space of jets \(H^0(Z,L^{1-q}|_Z)\).

The following test for \(h\) has only finitely many solutions up to scalar:
\[
                  A(h)\ \in\ k^\times F^{a*}B(h).
\]

* A solution gives a connected finite étale \(v:V\to X\) of degree dividing \(q(q^2-1)\) and a map \(x:V\to\mathbf P^1\) with \(x^*\mathcal O(1)\simeq v^*L\) and \(x^*\mathbf P^1(\mathbf F_q)=v^*Z\) as divisors.
* Conversely such a map on \(X\) itself gives a solution. For a specified \(h\) the test is preserved and reflected by finite étale pullback.

No ramification assumption is needed for these assertions. For \(K=\omega_X\) write \(j\) for the coefficient of \(J\) in a local frame of \(L\), and use the same letter \(h\) for the local coefficient of the jet. If the pencil is separable, the expressions
\[
                      j\,dh-h\,dj\bmod j^2
\]
are the jets of its Wronskian in \(K L^2\), up to a single nonzero scalar and pullback. In particular if the ramification divisor is prescribed and the Wronskian exists on \(X\), these are linear conditions up to scaling.

## A fixed target in every characteristic

Take \(m>1\) prime to \(p\), with \((q-1)(m-1)>2\), and let
\[
 H_{q,m}:\quad y^m=x^q-x
\]
denote the smooth projective model. For a hyperbolic curve \(Y\), a common finite étale cover with \(H_{q,m}\) exists **if and only if** on some connected finite étale \(X\to Y\) there are data passing the test with
\[
 Z=mD,\qquad D\ \text{reduced},\qquad
 2g_X-2+2\deg L=(m-1)\deg D .
\]
One can require \(K L^2\simeq\mathcal O((m-1)D)\). The last step from \(X\) needs degree at most \(m q(q^2-1)\), and just \(q(q^2-1)\) if one imposes \(\mathcal O(D)\simeq L^{(q+1)/m}\) when \(m\mid q+1\). Imposing this extra condition preserves the equivalence.

In odd characteristic one may take \(m=2,\ q\ge5\), including \(q=9\) in characteristic three. The jets are then uniquely determined up to scale by the Wronskian. See the [single cubic differential test for Bolza](one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md). In characteristic two one can take \((q,m)=(4,3)\), with last degree at most 180. In all cases the first étale level is unrestricted.

[Proof](../../Proofs/cartier_and_spin/prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md)
