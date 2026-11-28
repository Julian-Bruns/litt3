# The smallest affine-equivariant étale Roquette cover

Version 6. In characteristic five let \(q=5^a\) with \(a\ge3\) odd, \(R_q:y^2=x^q-x\), and \(m=2(q-1)\). Let \(H\) be the order-\(qm\) affine stabilizer of infinity. Consider a connected finite étale \(D\to R_q\) carrying a lift of the entire \(H\)-action and a common \(H\)-fixed point above infinity. Its degree is either one or at least \(4q+1\).

There is exactly one such cover of degree \(4q+1\), up to \(H\)-equivariant isomorphism over \(R_q\). Its function field and map are
\[
 Y^m=3(s-1)^4(s-3)/s,\qquad w^q-w=3Y^2/s,\qquad
 x=w+2Y^2,\quad y=(s^2-s+1)Y .
\]
Equivalently it is the connected pullback from \(R_q/H\) with coordinate \(y^m\) along
\[
 j(s)=3(s^2-s+1)^m(s-1)^4(s-3)/s.
\]

The explicit minimal level admits no finite étale map to Bolza. More generally, for any odd prime power \(q\), an equivariant étale cover of \(R_q\) with a full translation fixed point, with ordinary quotient by the translations, and with only one ramified point for the translation action, acquires no new separating map to a zero-\(p\)-rank curve of genus at least two. Every such map descends to \(R_q\).

There is also an affine-equivariant étale level of degree \(5q-4\), pulled back along
\[
 j(s)=2^{-(q-1)/4}(s^2-s+1)^m(s-1)^{q-1}(s-3)/s.
\]
Its quotient by the central involution is ordinary. Every separating map from this level to Bolza intertwines the central and hyperelliptic involutions.

If this explicit degree-\((5q-4)\) level has an étale Bolza map, its Weierstrass fibre through the full affine fixed point has stabilizer in \(H\) of order dividing \(40\). Its orbit consists of at least \(q(q-1)/20\) **distinct reduced Weierstrass fibres on the same curve**. The other five Weierstrass fibres have stabilizers of order dividing eight and orbits of size at least \(q(q-1)/4\). The orbits containing the fixed point and missing it are disjoint. Thus there are at least \(3q(q-1)/10\) distinct fibres in total, giving \(4650\) at \(q=125\). More generally every reduced divisor of degree \((5q-4)(q-3)/2\) has stabilizer of order prime to every odd prime dividing \(q-1\).

The fibre-stabilizer bounds hold on any full affine refinement with an étale Bolza leg of degree prime to five. For this statement a Weierstrass fibre containing the affine point has stabilizer order dividing \(40\), and every fibre missing it has stabilizer order dividing eight.

At \(q=125\), the degrees through \(621\) are exactly \(1,501,621\). The degree-\(621\) level is unique and is the model displayed above. Any Roquette–Bolza common cover admits a finite étale refinement carrying the full affine action and retaining both legs. The [subsequent spectral exclusion](../../jacobians/hyperplane_quotients_detect_isogeny_factors_in_affine_actions.md) excludes an étale Bolza leg on degree \(621\), so this refinement would have degree strictly greater than \(621\) over Roquette.

[Proof](../../../Proofs/quotient_geometry/local_actions/minimal_affine_equivariant_roquette_covers.md).
