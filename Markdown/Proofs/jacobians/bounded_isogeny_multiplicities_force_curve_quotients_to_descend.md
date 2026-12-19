# Stabilize the actual subvariety on a common refinement

Let \(I=k(X)\cap k(Y)\), with \(JI=0\) for the constant field. Pass to the normalization of the joint image, with field \(k(X)k(Y)\). Its Jacobian has the same weight as \(JX\), since each Jacobian pullback has finite kernel by the norm identity. Its relative Prym over \(X\) therefore has weight zero. By the [relative Prym formula](../towers/field_intersection_and_the_relative_prym.md#the-relative-prym), this Prym contains \(JY/JI\) up to isogeny. Hence **all** the positive-weight factors of \(JY\), with their multiplicities, already occur in \(JI\).

For \(a\ge2\) this gives \(g(I)\ge a\), so
\[
 n=[k(X)k(Y):k(X)]\le[k(Y):I]\le(h-1)/(a-1)
\]
by separable Hurwitz. For \(a=1\) and both legs étale the joint normalization is also étale over both endpoints, and the same Prym formula gives \(n\le4(h-1)\). Taking \(a=h\) gives descent to the embedded field \(k(X)\) itself. The descended map stays separating, and étale when the second map was étale, by transitivity of the different. In the Galois case the stabilizer fixes precisely the compositum, so has index \(n\). For abelian \(G\) it contains \(nG\).

On a directed tower choose a stage attaining the largest weight. Compare any proposed map on a common refinement with that stage. For \(a=h\) the preceding argument gives descent immediately. Each new such field on a chain thus costs at least one unit of weight. In the bounded-degree cases on an étale tower, there are only finitely many intermediate fields of the indicated bounded degree over the maximizing stage inside the tower, by finite generation of its geometric fundamental group. Choose one further stage containing all those that occur. This proves simultaneous descent. The listed weights are additive by isogeny invariance and direct sums.
