# Recovering moving sheets from an old trace

## Comparing two divisor families

Two families \(A_P,B_P\) on the same parameter curve induce the same Jacobian homomorphism exactly when their Abel maps differ by a constant, using fixed origins in the relevant Picard varieties. Equivalently, for general independent parameters \(P,Q\),
\[
A_P+B_Q\sim B_P+A_Q .
\]
Equality of these cross-sums makes \(A_P-B_P\) independent of \(P\). More generally, equality after applying \(1-\iota\) for a fixed target involution makes the signed difference \((1-\iota)(A_P-B_P)\) independent of \(P\). In both cases the difference at \(P\) equals the difference at the independent \(Q\), so its support and multiplicities are fixed. If all generic sheets move, the difference has no fixed support and is zero. Comparing against a constant family in the same way shows that a moving family with constant Abel map has zero signed divisor whenever the cross-sums have equal signed divisors. In either comparison one may cancel the common part of the two cross-sums first.

## Descent of an invariant incidence

Let \(b:C\to X\) be finite étale, and let a reduced generic packet on a target \(Y\) come from a connected incidence over \(C\) with both legs finite étale. On a finite étale Galois closure of \(b\), compare the families under all embeddings of \(C\) over \(X\). If they agree, the reduced generic cycle descends to \(k(X)\) by finite separable descent. Normalize its incidence over \(X\). This recovers the given incidence after base change to \(C\) because normalization commutes with étale base change and the generic incidences agree. Hence the descended incidence is connected and has the original packet degree over \(X\). Étaleness of that leg descends under the surjective étale base change. The target leg is finite since it is a nonconstant map of projective curves, and it is étale since ramification indices multiply and the original target leg was étale.

If the packet homomorphism \(t:J_C\to J_Y\) factors rationally through \(b_*\), its conjugates on the closure have the same integral Jacobian homomorphism, by torsion-freeness of \(\operatorname{Hom}\) of abelian varieties. Thus one can test their equality by the cross-sum comparison. Rational factorization is equivalent to vanishing on the connected reduced norm kernel, since the quotient by this kernel maps to \(J_X\) by an isogeny. An actual descended packet induces an integral factorization through \(b_*\).

## The hyperelliptic comparison

Every rational function of degree at most \(h\) on the hyperelliptic \(Y\) lies in its quadratic quotient field \(k(x)\). Otherwise it and \(x\) give a birational image on \(\mathbf P^1\times\mathbf P^1\) of arithmetic genus at most \(h-1\). This works after scalar extension and includes inseparable functions. Consequently two linearly equivalent effective divisors of degree at most \(h\) have the same image under \(1-\iota\); the same holds if their degree after cancellation is at most \(h\). Apply this to the cross-sums. A packet without conjugate pairs is the positive part of its signed divisor, so two such moving families with the same Abel homomorphism agree. In a connected reduced packet the sheets are transitive, so either none or all of the sheets have their conjugate present. In the unpaired case comparison against a constant family rules out a constant Abel trace. In the paired case every pair has Abel sum zero.

For the differential criterion in odd characteristic, write the canonical basis as \(x^j dx/y,\ 0\le j<h\). On a splitting curve subtract the sums for two conjugate packets. Cancel identical sheet maps and group the rest by their \(r\) distinct abscissas \(u_i\). After dividing by one rational differential the first \(r\) equations are \(\sum_i b_i u_i^j=0\) for \(0\le j<r\). If \(r\le h\), testing the polynomial \(\prod_{k\ne i}(x-u_k)\) isolates \(b_i\). Each coefficient is a nonzero separating differential value times the difference of the two signed multiplicities. For reduced unpaired packets that difference belongs to \(\{0,\pm1,\pm2\}\), so its vanishing in odd characteristic gives equality over the integers. The packets agree and incidence descends. The Abel-divisor proof also works in characteristic two. Differential evaluations alone cannot distinguish a map and its hyperelliptic conjugate there, since inversion acts trivially on regular differentials.

Specializing \(X=B,Y=R\), Hurwitz would force \(d=61\deg(V_0/R)\). This excludes every descended packet in the stated range.

The geometric inequality on arbitrary short divisors is sharp even in genus three. On \(y^2=x^8-1\) in characteristic five the unit \(x^4+y\) has divisor four times the difference of the two points at infinity. They are exchanged by inversion. Thus there are equivalent degree-four divisors with different signed divisors one degree beyond the genus. This example concerns the divisor argument; it does not assert an étale span at that boundary.
