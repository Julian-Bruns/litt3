# Hyperelliptic étale covers recover their Roquette endpoint

Let \(p\ge5,\ q=p^a,\ a\ge2\), and write \(R_q:y^2=x^q-x\) over an algebraically closed field of characteristic \(p\). If a hyperelliptic curve \(C\) maps finite étale to \(R_q\) and to another \(R_s\) in the same characteristic, then **\(q=s\), and the two maps differ by an automorphism of \(R_q\)**. Both degrees are unrestricted. In particular the genus-62 Roquette curve and Bolza have no hyperelliptic common source of any degree.

More generally, let \(C\to R_q\) be finite étale of degree \(n\) and suppose \(C\) has an involution \(\tau\) whose quotient has genus \(h\) with
\[
 2h-2<\frac{q/p-3}{2}\,n.
\]
Every degree-\(n\) étale map to \(R_q\) intertwines \(\tau\) with the hyperelliptic involution and defines **the same embedded field**. Thus every automorphism of \(C\) preserves that field. No étale map to any different \(R_s\) can intertwine this \(\tau\) with its hyperelliptic involution. The underlying coefficient bound in the proof applies also to a differential descending through an intermediate field of arbitrary degree.

The recovery holds over any algebraically closed field of characteristic \(p\ge5\) for a larger family. Take a squarefree binary branch form of degree \(pv+1\) of the shape \(X A(X,Y)^p+Y B(X,Y)^p\), with \(v\) odd and \(v\ge3\). If a hyperelliptic étale cover of its double also covers étale a double from another such form (allow \(v'=1\) there), the two branch sets are projectively equivalent and the two embedded fields agree. The same low-involution criterion holds with \(v\) in place of \(q/p\). In particular distinct projective classes of separable additive branch polynomials can never acquire a common hyperelliptic étale source in this range.

## Small pencils and Galois legs

Put \(b=(q-3)/2\). On **any** étale level of \(R_q\), a separating rational pencil of degree \(d\) with \(2(d-1)\le b\) has even degree and, for \(d>2\), factors nontrivially.

In characteristic five, no bielliptic curve covers both \(R_q\) and Bolza étale. On any common étale source \(C\) of degree \(n\) over \(R_q\) which is Galois over **any genus-two endpoint**, one has
\[
               \operatorname{gon}(C)>1+b/2,\qquad
               4g(C/\tau)\ge bn
\]
for every involution \(\tau\). In particular \(\tau\) fixes at most \(bn+4\) geometric points.

For \(R_{125}\) and Bolza every common source has gonality at least four and no primitive pencil of degree below 32. If the Bolza leg is Galois, **gonality is at least 32**.

[Proof](../../Proofs/partners/hyperelliptic_etale_covers_recover_their_roquette_endpoint.md).
