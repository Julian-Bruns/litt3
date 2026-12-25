# Ramification and marked fibres recover a separating pencil

Let \(f_i:C\to\mathbf P^1\) be two nonconstant separating maps on one smooth connected projective curve over an algebraically closed field of characteristic \(p>0\). Mark the target of \(f_i\) by the divisor of a nonzero binary form of degree \(N=mp+1\) of the shape
\[
P_i(U,V)=U A_i(U,V)^p+V B_i(U,V)^p,\qquad \deg A_i=\deg B_i=m
\]
(allow zero summands). Suppose the two pullbacks of the marked divisors are equal as divisors \(D\), and the different divisors of the two maps on \(C\) are equal. Let \(R\) denote this common different. If at each point **at least one** of the two multiplicities in \(D,R\) is less than \(p\), then \(f_2=M\circ f_1\) for a unique \(M\in\mathrm{PGL}_2(k)\). It carries the first marked divisor onto the second. Ramification away from the marks may be wild.

More precisely set
\[
 L_i=f_i^*\mathcal O(1),\qquad \epsilon=L_2 L_1^{-1},\qquad
 E=\left\lfloor\frac{\min(D,R)}p\right\rfloor .
\]
Then \(\epsilon^{\gcd(2,N)}\simeq\mathcal O_C\). Genuinely different pencils require
\[
                     h^0(C,\epsilon(E))\ge2,\qquad
                     \deg E\ge\operatorname{gon}(C).
\]
Thus the test takes place on the original source. On the cover \(T\) trivializing \(\epsilon\), it also implies \(h^0(T,\mathcal O_T(E_T))\ge2\).

**Hyperelliptic curves.** In odd characteristic take two hyperelliptic degree 2 approximate covers (not unramified) of the line whose reduced branch divisors have the indicated binary forms of the same degree. On any common smooth source, two finite étale maps to these curves with equal reduced inverse images of their Weierstrass divisors differ by a unique isomorphism of the targets. In particular this holds in every degree for every Roquette curve \(B_q:y^2=x^q-x\), \(q=p^a\ge5\). Its \(q+1\) Weierstrass fibres determine the actual field of the map, with at most \(2q(q^2-1)\) maps for a given divisor. This includes both Bolza and its genus-62 Roquette counterpart.

[Proof](../../Proofs/partners/ramification_and_marked_fibres_recover_a_separating_pencil.md).
