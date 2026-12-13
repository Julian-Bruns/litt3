# The genus-two theta divisor and its degree-four incidence curve

On a smooth projective genus-two curve \(X\) in odd characteristic, take a [first-jet Frobenius pencil](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) of level \(q=p^e\). Normalize by a line twist so that \(G\) on \(X^{(e)}\) has determinant \(K_{X^{(e)}}\). Let \(Z\) normalize the determinant divisor of degree-zero sublines of \(G\). On \(X\times Z\) let \(R\) consist of the adjoint zeros.

* The divisor is integral of arithmetic genus five with \(s\le3\) ordinary nodes, exactly its two-torsion points. Thus \(g_Z=5-s\).
* \(R\to Z\) is finite étale of degree \(q-1\). The map \(R\to X\) has degree four. The map \(J_Z\to J_X\) induced by \(R\) is surjective. The trace to \(X\) of every regular form from \(Z\) is zero.
* For \(p\ge5\) the total different over \(X\) has degree \(2((q-1)(4-s)-4)\). In particular one gets two finite étale projections exactly at \(q=5,\ s=3\). Any connected component then gives a common cover of the two genus-two curves in degree at most four.

## The plane of exact forms in characteristic three

Take \(G=B_{1,X}\) on \(X^{(1)}\). Its [Raynaud divisor](../../Definitions/theta_cartier.md) has a node at zero exactly for nonordinary \(X\). The other nodes correspond to four-element subsets of the six branch points projectively equivalent to \(\mathbf P^1(\mathbf F_3)\). Their presence implies ordinariness.

There are exactly two nodes precisely for
\[
          X_r:\quad y^2=x(x^4-x^2+r^2),\qquad r\notin\mathbf F_3 .
\]
Then \(R\) is connected of genus five, with an étale double to \(Z\) of genus three and an étale degree-four map to \(X_r\) with geometric monodromy \(S_4\). It is the normalization of the fibre product
\[
 X_r\xrightarrow{\ x^2+r^2/x^2\ }\mathbf P^1
 \xleftarrow{\ z^4+z^2+(r-r^3)z+r^2+1\ }\mathbf P^1 .
\]
Thus the [quartic move](../quotient_geometry/quartic_maps_join_genus_two_classes_in_characteristic_three.md) can be recovered from the plane of exact differentials alone.

At three nodes \(X\simeq H_{-1}\), and \(R\) consists of two graphs to \(X\), one isomorphic and the other purely inseparable of degree three. At fewer than two nodes the projection to \(X\) is never étale.

[Proof](../../Proofs/jacobians/the_genus_two_theta_divisor_and_its_degree_four_incidence_curve.md)
