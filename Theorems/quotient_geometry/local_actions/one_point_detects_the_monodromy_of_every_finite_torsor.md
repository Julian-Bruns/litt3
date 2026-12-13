# One point detects the monodromy of every finite torsor

Let \((X,x)\) be a smooth projective connected pointed curve of genus \(g\ge1\) over an algebraically closed field \(k\) of characteristic \(p>0\). Let \(T\to X\) be a pointed torsor under a finite \(k\)-group scheme \(G\). Choose \(a\ge1\) such that \(F_G^a\) kills \(G^\circ\). Write \(mx\) for the subscheme defined by \(\mathfrak m_x^m\) and put
\[
                        m=1+p^{a-1}(2g-1).
\]

For **every** subgroup scheme \(H\subset G\), a pointed reduction to \(H\) exists precisely when both of the following hold.

1. The pointed étale monodromy in \(\pi_0G\) lies in \(\pi_0H\).
2. The restriction \(T|_{mx}\) admits a pointed reduction to \(H\).

The smallest such \(H\) is the image of Nori's fundamental group scheme. Thus the pointed étale action and this one jet determine the image. They even determine the pointed torsor up to isomorphism, by testing the diagonal on a product. For connected \(G\) only the jet is needed.

One may instead test the jet condition on a divisor \(\sum m_i x_i\) with distinct points and
\[
                  \sum_i\left\lfloor\frac{m_i-1}{p^{a-1}}\right\rfloor>2g-2,
\]
using at every point the component prescribed by the global pointed étale reduction. The formulas use the genus of the curve on which the torsor is given. They apply anew on every finite étale cover.

In particular, two homomorphisms from the [connected Nori kernel](lifting_finite_torsors_with_solvable_connected_kernel_on_the_etale_tower.md) into a finite connected group agree if the corresponding torsors on étale levels agree on the formal disc at **one** compatible lift of a point. Passing to a common level gives a finite truncation length.

[Proof](../../../Proofs/quotient_geometry/local_actions/one_point_detects_the_monodromy_of_every_finite_torsor.md)
