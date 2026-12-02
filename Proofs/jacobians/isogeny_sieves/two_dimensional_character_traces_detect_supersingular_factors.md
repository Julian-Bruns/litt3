# Proof of the one-trace test and cubic exclusion

## The two-dimensional test

Write \(K=\mathbf Q(\zeta_m)\). Character projections and the trace formula give Frobenius characteristic polynomials in \(K\), with the coefficient Galois action carrying the polynomial of \(\chi\) to that of the conjugate character. Poincaré duality pairs the roots for \(\chi^{-1}\) with \(q/\alpha\) for the roots \(\alpha\) for \(\chi\). The cyclotomic Galois automorphism \(\zeta_m\mapsto\zeta_m^{p^b}\) sends \(\chi\) to \(\chi^{-1}\) and preserves every \(p\)-adic prime of \(K\). Indeed the primes over \(p\) are unramified and cyclotomic Frobenius at each is \(\zeta_m\mapsto\zeta_m^p\). Hence for each such prime the two slopes in the summand, with \(v(q)=1\), are symmetric under \(\lambda\mapsto1-\lambda\).

If one root is \(p^b\) times a root of unity, this symmetry gives slope \(1/2\) for both roots at every prime over \(p\). Thus the trace is divisible by \(p^b\) in \(\mathbf Z[\zeta_m]\). Conversely, if the trace is divisible there, at any prime where the two slopes differ the smaller would be strictly below \(1/2\) and equal the slope of their sum. The divisibility excludes this, so both roots have slope \(1/2\) at every prime over \(p\). Dividing them by \(p^b\) then yields algebraic integers with all conjugates of absolute value one, by the Weil bounds and integrality of curve Frobenius eigenvalues. Kronecker's theorem makes them roots of unity. The geometric supersingular-factor claim follows since a supersingular abelian variety has such eigenvalues after any finite field of definition, and enlarging that field raises eigenvalues to the extension degree.

## The specified cubic cover

Take \(u=t^3\). Eliminating \(y\) from the Kummer equation for \(Z_0\) gives the two equations over the \(u\)-line
\[
 x^{63}=f(u)=\frac{(2u-1)(u-1)}u,\qquad t^3=u .
\]
The two Kummer extensions are disjoint, since the unique cubic subextension of the first ramifies at \(u=1\) and the second is unramified there. The product deck group \(C_{63}\times C_3\) is constant over \(\mathbf F_{5^6}\). The original map \(Z_0\to O_{63}\) is étale because \(y-x^{63}-3\) is a unit away from the two points at infinity, with divisor \(63(P_\infty^+-P_\infty^-)\). The latter follows from \((y-x^{63}-3)(y+x^{63}+3)=2\) and the pole of order 63 on one sheet. The ramified quotient \(Z_0\to Z_9\) fixes \(t,x^7\). Its group is the subgroup \(\mu_7\subset\mu_{63}\), which acts with fixed points above \(u=1\).

Index the characters by \((k,j)\in(\mathbf Z/63)\times(\mathbf Z/3)\). The new part for \(Z_0\to Z_9\) is exactly the sum of those with \(7\nmid k\). Their inertia exponents modulo 63 at the four branch points \(1,1/2,0,\infty\) are \(k,k,-k+21j,-k-21j\), all nonzero. The tame rank-one Euler characteristic on this four-punctured line is \(-2\). The degree-zero and degree-two compactly supported cohomology vanish since the character is nontrivial, so each \(V_{k,j}\) has dimension two. If \(\rho\) takes a multiplicative generator of \(\mathbf F_{5^6}\) to \(\zeta_{63}\), its trace, up to simultaneous character inversion, is
\[
 s_{k,j}=-\sum_{u\in\mathbf F_{5^6}\setminus\{0,1,1/2\}}\rho(f(u))^k\rho(u)^{21j}.
\]
No missing-point terms occur because every inertia character is nontrivial.

The following finite calculation computes the largest exponent \(e\) such that \(s_{k,j}\) belongs to \(5^e\mathbf Z[\zeta_{63}]\) by using the integral power basis of the cyclotomic ring. For \(e=0,1,2\), the respective counts are \(54,96,12\), exhausting the \(162\) new characters.

```sage
from collections import Counter

q = 5^6
F = GF(q, 'a')
generator = F.multiplicative_generator()
logs = {}
u = F(1)
for exponent in range(q-1):
    logs[u] = exponent % 63
    u *= generator
assert u == 1 and len(logs) == q-1

histogram = Counter()
for u, log_u in logs.items():
    f = (2*u-1)*(u-1)/u
    if f:
        histogram[(logs[f], log_u % 3)] += 1
assert sum(histogram.values()) == q-3

R.<z> = PolynomialRing(ZZ)
cyclotomic = R(cyclotomic_polynomial(63))
powers = [z^exponent % cyclotomic for exponent in range(63)]
counts = Counter()
for k in range(63):
    if k % 7 == 0:
        continue
    for j in range(3):
        trace = -sum(count * powers[(k*log_f+21*j*log_u) % 63]
                     for (log_f, log_u), count in histogram.items())
        valuation = min(c.valuation(5) for c in trace.list() if c)
        counts[valuation] += 1
assert counts == {0: 54, 1: 96, 2: 12}
```

Since \(5^3\equiv-1\bmod63\), the one-trace test excludes a geometric supersingular factor in every new summand. Consequently the supersingular isogeny factors of \(JZ_0\) all come from \(JZ_9\). As \(JB\) is supersingular, [isogeny multiplicity descent](../../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md) sends every separating map \(Z_0\to B\) through \(Z_9\). This forces ramification over the fixed points of \(\mu_7\). Thus the given étale first leg \(Z_0\to O_{63}\) cannot have a finite étale Bolza leg.
