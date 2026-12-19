# Ordering a pair on a hyperelliptic curve

Write \(j:X\to JX\) for the Abel embedding and \(\iota\) for hyperelliptic inversion. Let \(H\) be the incidence class \(P+X\) on \(S\).

## The two divisor identities

On \(X^2\) the addition map is \(j(P)-j(\iota Q)\). Hence the ideal of zero pulls back to the graph of \(\iota\), which is precisely the pullback of \(E\). Faithful flatness gives the ideal assertion downstairs. In genus two Riemann–Roch gives unique effective representatives away from the canonical pencil. The induced map to the blow-up is an isomorphism since \(E^2=-1\) by pulling back to the graph, so \(E\) maps to the exceptional line with degree one.

The theta class pulls back on \(S\) to \((g-1)H+E\). To see this, first use the difference \(j(P)-j(Q)\) on \(X^2\). Translate theta to the condition that \(D+P-Q\) be effective up to linear equivalence, for \(D\) general effective of degree \(g-1\). Both \(D\) and its residual canonical divisor \(D'\) are reduced and unique in their systems. For \(P\) outside \(D'\), the unique divisor of \(D+P\) gives the locus \(Q=P\) or \(Q\in D\). Interchanging \(P,Q\) and using \(D'\) gives the other fibres \(P\in D'\). These components occur once, since on either general fibre the theta equation is evaluation of the unique section of the nonspecial degree-\(g\) line at the varying point, by the restriction exact sequence. Replace \(Q\) by \(\iota Q\) to get the claimed numerical class.

Let \(q:X^2\to S\) forget the order of the factors, and \(\Delta\subset S\) be the diagonal. The equation that the two hyperelliptic coordinates agree cuts out the ordinary diagonal plus the graph of \(\iota\), each once. Its class is twice the sum of the two fibre classes, that is, \(2q^*H\). Thus
\[
 q^*(\Delta+2E)\equiv4q^*H,\qquad
 \Delta\equiv4H-2E .
\]
Here \(q\) ramifies simply on the diagonal, and finite pullback detects numerical equivalence.

## Orders and degrees

The ordering adjoins a square root of the diagonal equation. Normalization therefore branches exactly at odd contact. At contact \(c\) odd, take a parameter \(u\) upstairs negated by the involution. In a parameter on \(X\) the two evaluations are \(a(u),a(-u)\), and \(a(u)-a(-u)\) has order \(c\) since its square defines the diagonal downstairs. This proves the unramified test.

On a connected ordering the two evaluations have equal degree by the involution. Their sum of degrees is twice the incidence degree \(d\), also for an inseparable parametrization. Hurwitz for the ordering gives \(2g(W)-2=4g(R)-4+b\). Subtract \((2g-2)d=2(L-m)\) for either separating evaluation.
