# Cubic character support forces Bolza descent

Let \(Z/\overline{\mathbf F}_5\) be a smooth projective connected curve. Write \(\operatorname{Fr}(\gamma)=\gamma^5\) for the fifth tensor power, and use the natural trilinear operator \(T\) in the [cubic equations for a Bolza map](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Start with \(E_0=\ker\mathcal C\) on regular differentials and set
\[
E_{i+1}=E_i\cap\operatorname{Fr}^{-1}\!\big(T(\textstyle\bigwedge^2 E_i\otimes E_i)\big).
\]
The stable space \(E_\infty(Z)\) contains all canonical pullbacks from separating maps \(Z\to B\). It is invariant under automorphisms and functorial for finite étale pullback. In a coreless alternating Galois tower for an actual étale span with one endpoint \(B\), its dimension increases strictly at every closure step after the first. Starting the closures over the endpoint opposite \(B\), the \(i\)-th level contains at least \(i+2\) independent differentials pulled back by actual étale maps to \(B\).

## Tame characters

Let a finite abelian group \(G\) of order prime to five act on a smooth projective connected curve \(Z/\overline{\mathbf F}_5\). Write the character group additively. Take any subset \(S_0\subseteq G^\vee\) containing the characters in the Cartier kernel on \(H^0(Z,\omega_Z)\). Iterate
\[
S_{i+1}=\{\chi\in S_i:5\chi\in S_i+S_i+S_i\}
\]
to its stable value \(S_\infty\).

For every separating map \(h:Z\to B\), where \(B:y^2=x^5-x\), the pullback of the canonical plane is supported on \(S_\infty\). The map itself descends to \(Z/N\), where \(N=\bigcap_{\chi\in S_\infty}\ker\chi\). In particular an empty stable set excludes a separating map. If \(N\) contains a nonidentity element with a fixed point on \(Z\), there is no étale \(h\). When \(Z\) already has an étale first leg and \(N\) acts over that endpoint, its quotient preserves both finite étale legs.

The test can use any subgroup of \(G\), including one on which a known enclosure for the Cartier support has a small image. It also applies when \(Z\) carries a commuting wild action. Only the support for the prime-to-five group is used.

For an arithmetic test of a projected support, let \(F\) be five-power Frobenius on an elliptic curve over \(\mathbf F_5\) of trace \(3\) or \(-3\). Take a point \(P\) of order \(n\) prime to five and put \(d=\min\{j>0:F^jP=\pm P\}\). If
\[
n>64\cdot 5^{d-\lceil d/4\rceil},
\]
then five times its signed Frobenius orbit misses the triple sum of that orbit with zero adjoined. This also applies when the orbit and zero enclose the support after projecting to a Frobenius-equivariant prime-to-five factor.

## Local jet supports

Fix a source point and a uniformizer, and transport the uniformizer along a tame abelian group orbit. Let \(A_j\) be the two-vector of order-\(j\) coefficients of the normalized canonical pair, viewed as functions on the group. In terms of these coefficient vectors,
\[
A_k^{[5]}=
\sum_{\substack{i<j\\i+j+s=5k+2}}
(j-i)\big(s-2(i+j-1)\big)\det(A_i,A_j)A_s .
\]
In particular, if \(S_0,S_1,S_2\) enclose the first three character supports, one can retain in \(S_0\) only the \(\chi\) satisfying
\[
5\chi\in (S_0+S_1+S_1)\ \cup\ (S_0+S_0+S_2).
\]
The test can be iterated. If it empties \(S_0\), there is no étale Bolza map. One can further restrict the first summand by bounding the support of \(w=\det(A_0,A_1)\). If \(J\) encloses its support, \(2\chi\) has no representation in \(J+J\) other than \(\chi+\chi\), and \(2\chi\notin S_0+5S_0\), then \(\chi\) is absent from \(w\). Use the resulting enclosure for \(w\) in place of \(S_0+S_1\) in the first summand.

## Composition factors for arbitrary finite groups

For any finite group \(G\) acting on \(Z\), start with an enclosure \(\mathscr S_0\) for the simple \(k[G]\)-composition factors of \(E_0\), where \(k=\overline{\mathbf F}_5\). From \(\mathscr S_i\), keep \(V\) only when its Frobenius twist \(V^{(5)}\) occurs as a composition factor of \(V_1\otimes V_2\otimes V_3\) for some \(V_j\in\mathscr S_i\). All factors of \(E_\infty(Z)\) belong to the stable list. If the stable list is empty, there is no separating Bolza map. If all its factors are trivial on a prime-to-five subgroup \(N\le G\), every separating Bolza map descends to \(Z/N\), with the same étaleness consequences as above.

[Proof](../../Proofs/equations/cubic_character_support_forces_bolza_descent.md)
