# Recognizing Bolza maps by two differentials

Version 3.

For a smooth projective curve \(T/\overline{\mathbf F}_5\), define the Wronskian on regular differentials by \(W(a\,dt,b\,dt)=(ab'-ba')(dt)^3\). There is a separating map from \(T\) to \(B:y^2=x^5-x\) precisely when two independent regular differentials \(\alpha,\beta\) satisfy
\[
 W(\alpha,\beta)^2=\alpha\beta^5-\alpha^5\beta .
\]
They are then exact. Their common zero divisor is the different of the map, so it is étale exactly when they have no common zero. In particular, writing \(E=\ker(\operatorname{Car}:H^0(T,\omega_T)\to H^0(T,\omega_T))\), a necessary condition is a nonzero decomposable \(v\in\bigwedge^2 E\) such that \(W(v)^2\) belongs to the linear span of \(E^{[5]}E\). This weak condition can be decided by linear algebra and projective quadrics.

There is also a cubic test on the same source. For \(\alpha=A\,dt,\ \beta=B\,dt,\ \gamma=G\,dt\), put \(w=AB'-BA'\) and
\[
 T(\alpha,\beta;\gamma)=(G'w-2Gw')(dt)^5 .
\]
A two-plane \(P=\langle\alpha,\beta\rangle\) is the pullback of the canonical pencil of a separating Bolza map exactly when \(T(\alpha,\beta;P)=P^{[5]}\), the plane of fifth powers of its forms. In a suitable basis this is the pair of equations \(T(\alpha,\beta;\alpha)=\alpha^5,\ T(\alpha,\beta;\beta)=\beta^5\). Nonzero solutions give the actual map. With \(\alpha\) fixed the first equation is linear in \(\beta\). For exact forms, \(T(\alpha,\beta;\alpha)\) is a fifth power precisely when their Raynaud pairing vanishes, provided \(\alpha\ne0\). If \(e=\dim E\), projection onto the fifth powers of \(E\) gives a finite polynomial test with at most \(5^{2e}\) geometric ordered candidates, including zero.

[Proof and finite candidate equations](../../Proofs/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md).

## The Wronskian equation from bounded jets at fixed points

Suppose \(\alpha,\beta\) are odd for an involution of \(T\), and choose a set of \(r>0\) of its geometric fixed points. At each take an odd local parameter \(t\), put \(u=t^2\), and write \(\alpha=a(u)\,dt,\ \beta=b(u)\,dt\). For any \(m\) with \(2mr>12(g(T)-1)\), the global Wronskian equation holds exactly when at every chosen point
\[
4u(ab'-a'b)^2=ab^5-a^5b\pmod{u^m},
\]
with derivatives in \(u\). Only the first \(m\) coefficients of each series are needed. For an actual étale map the two forms must have no common zero on the whole source.

## Descent below the translation degree threshold

Suppose \(k(T)=K(x)\), with \(K\) the function field of a smooth projective curve, \(x^q-x\in K\), and \([k(T):K]=q\) a power of five. Choose a separating parameter \(t\) in \(K\). For a normalized Bolza pair, write \(\alpha=A(x)\,dt,\ \beta=B(x)\,dt\) with \(A,B\in K[x]\) of degrees less than \(q\). If \(6\max(\deg A,\deg B)<q\), the map descends to \(K\). More precisely, when the two degrees are \(c<d\), necessarily \(5d+c\ge q\). If the base curve of \(K\) is ordinary, a separating Bolza map must therefore use a coefficient of degree at least \(\lceil q/6\rceil\) in every normalized pair.
