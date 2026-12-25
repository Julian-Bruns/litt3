# Rational division and lifting through cyclic approximate covers

Let \(f:X\to Y\) be finite separable between smooth projective geometrically connected curves over a finite field \(k\). Take \(m\ge2\) invertible in \(k\), and a rational degree-zero divisor \(T\) on \(Y\) with
\[
             f^*T=mD,\qquad [D]\in mJX(k).
\]
Put \(n=\operatorname{ord}[T]\).

* If \((m,n)=1\) and \(JX(k)[m]\cap mJX(k)=0\), take a rational divisor \(U\) representing the class in \(\langle[T]\rangle\) with \(m[U]=[T]\). Then \(f\) lifts geometrically to the cyclic approximate cover (not unramified) \(z^m=g\), \(\operatorname{div}g=T-mU\). In fact \(f^*g\) is an \(m\)-th power up to a constant.
* If a prime \(\ell\) divides \((m,n)\) and \(JX(k)[\ell]\cap m^2JX(k)=0\), then \(f\) factors geometrically through the cyclic cover of \(Y\) for the order-\(\ell\) subgroup of \(\langle[T]\rangle\). If a fibre of \(f\) is divisible by \(m\), then \(m\ell\mid\deg f\).

In the first case, when a coefficient of \(T\) is prime to \(m\) the cyclic approximate cover (not unramified) is connected. If \(f\) has exactly the indices of this approximate cover (not unramified, tame) on every sheet and no other ramification, the lift is finite étale. No restriction on other ramification is needed for the lifting itself.

## Two rational branch fibres

For \(T=B-A\) with \(A,B\in Y(k)\) and \(f^*A=mD_A,\ f^*B=mD_B\), the class to divide by \(m\) is that of \(D_B-D_A\). Equivalently divide \((m-1)D_A+D_B\) in \(\operatorname{Pic}(X)(k)\).

When \(m=2\), \(Y\) is elliptic, every index over \(A,B\) is two and \(f\) is unramified elsewhere, this asks for a rational half of \(K_X\). For odd \(n\), absence of rational points of order four gives a direct étale map to the genus-two double of \(Y\) branched at \(A,B\) using the midpoint \(M\) with \(A-M\) of odd order. For even \(n\), absence of points of order eight forces factorization over an étale two-isogeny and \(4\mid\deg f\), impossible for even \(g(X)\).

## Genus-62 Roquette in characteristic five

The genus-62 Roquette curve \(R_{125}\) has **no degree-122 elliptic map with its only ramification uniform of index two over the two nonzero points of a cyclic order-three subgroup**, even allowing a geometric translation of the target. More generally it has no such uniform map over any two individually rational branch values on a maximal elliptic target over \(\mathbf F_{125^2}\) when the map is defined over that field. For \(q=5^n>5\), the construction with the standard flex pair on \(v^2=u^3-1\) fails on \(R_q:y^2=x^q-x\) in every exponent.

On a degree 2 cover of \(R_{125}\), any étale Bolza map must therefore have its **embedded Bolza field moved by the free involution**. This leaves doubles with two distinct conjugate Bolza fields and unrestricted higher covers open.

For **any** geometric elliptic map on \(R_{125}\) uniformly doubly ramified above exactly two branch values and unramified elsewhere, their difference must have **exact order 31**. After centering the map at a Weierstrass point, the two values are exchanged by Frobenius on the maximal model. Any degree-244 elliptic map on \(R_{125}\) uniformly doubly ramified over just one point must be primitive with respect to all isogenies. Its 126 Weierstrass points use all three allowed two-torsion values after translating its single branch point to the origin.

[Half-fibres, maximal descent and the free involution](../../Proofs/partners/rational_division_and_lifting_through_cyclic_covers.md).
