# Simple compatible bundles on jet-dense étale spans

Over \(k=\overline{\mathbf F}_p\) with \(p\) odd, let \(X\leftarrow C\to Y\) be a clumpless finite étale span of hyperbolic curves with **one dense orbit of third jets on one endpoint**. Equivalently all orbits of parametrized jets are dense at every order, by [jet density](jet_density_for_clumpless_etale_correspondences.md). For \(p\ge5\) this means there is no clump and no common rational projective connection. Examples exist [in every odd characteristic](jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) and [throughout the Bolza class](../partners/clumpless_correspondences_throughout_the_bolza_common_cover_class.md).

A compatible bundle consists of bundles on the two endpoints with a **specified** isomorphism on \(C\). It is simple if there are no nonzero proper subbundles identified on \(C\). Simplicity here concerns all compatible subbundles, regardless of their degree. Semistability and strong semistability below refer to the underlying bundles, equivalently on either endpoint. Write \(F\) for absolute Frobenius, identifying twists as abstract schemes, and put \(B_1=F_*\mathcal O/\mathcal O\).

* Every strongly semistable compatible bundle becomes a direct sum of copies of a line \(L\) on finite étale levels of the endpoints, where \(L^N=\omega^b\) with \(p\nmid N\). No Frobenius change is needed in the conclusion. In degree zero one can trivialize by finite étale covers.
* **Every semistable compatible bundle of rank below \(p-1\) is strongly semistable.** At rank \(p-1\) the only other possibility on each endpoint is \(B_1\) twisted by a line, with the two twisting lines compatible.
* In all ranks every simple compatible bundle becomes a direct sum of copies of one of the following bundles after finite étale changes of endpoints. The type, the exponent \(d\), the normalized line degree \(\deg L/\deg\omega\), and the multiplicity are the same on both sides.

| Bundle | Restrictions |
| --- | --- |
| \(L\) | \(L^N=\omega^b,\ p\nmid N\) |
| \(F_*^d L\) | \(d\ge1,\ L^N=\omega^b,\ b/N\not\equiv0,1\bmod p\) |
| \(F_*^{d-1}(B_1\otimes L)\) | \(d\ge1,\ L^N=\omega^b,\ p\nmid N\) |

In the middle row too \(N\) is prime to \(p\). Here a change of endpoints means pulling the two bundles up separately. The proof uses **all components** of the corresponding pullback of the span. The statements give necessary types and do not classify the gluing isomorphisms.

In particular any common-cover class containing Bolza imposes these restrictions on bundles functorial for finite étale pullback throughout the class. A bundle on just one endpoint need not admit any compatible transport.

[Proof](../../Proofs/actions/simple_compatible_bundles_on_jet_dense_etale_spans.md)
