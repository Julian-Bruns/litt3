# Zero mixed norm reconstructs étale spans over a pencil

Let \(r:C\to X\) and \(h:C\to Y\) be finite étale maps of smooth projective connected curves over an algebraically closed field, with \(g(Y)\ge2\). Suppose \(h_*r^*:JX\to JY\) vanishes. The divisors \(h_*r^*[x]\) lie in one basepoint-free complete linear system \(|L|\) on \(Y\). Suppose these divisors span a pencil in \(|L|\) and \(k(C)=k(X)k(Y)\) inside \(k(C)\). Write \(\lambda:Y\to\mathbf P^1\) for the pencil and \(D\to\mathbf P^1\) for its Galois closure with group \(G\).

Then \(D\to Y\) is finite étale. The curve \(C\) is the pullback of \(X\to[D/G]\) and \(Y\to[D/G]\), with both maps to the quotient stack representable finite étale. In particular every inertia group of \(\lambda\) acts freely on its generic sheets. Within each geometric fibre of \(\lambda\), all points have the same ramification index. The pencil and field hypotheses hold automatically when \(\deg r\) equals the gonality of \(Y\).

If \(\deg r=2\) or \(3\), the pencil and compositum hypotheses also hold automatically. Then \(\lambda\) and \(r\) are cyclic Galois of degree \(\deg r\). If \(X\) is hyperelliptic these prime degrees force \(g(Y)\le\deg r\) by the [mixed-norm degree bound](hom_disjoint_correspondence_gonality.md#prime-degree-over-a-hyperelliptic-endpoint). For \(\deg r=3\) the induced order-three action on \(Y\) has rational quotient. This gives an exact criterion for a cubic first leg when \(\operatorname{Hom}(JX,JY)=0\): there must be an order-three subgroup \(A\le\operatorname{Aut}(Y)\) with rational quotient and a representable finite étale map \(X\to[Y/A]\). Such a map gives the two actual legs by pulling back \(Y\to[Y/A]\).

For degrees two and three in characteristic greater than the degree, the [trace on regular forms](../tango/zero_trace_in_degree_three_and_the_flexes_of_a_plane_quartic.md) alone suffices to deduce vanishing of the mixed norm except for bounded families over smooth plane quartics.

In particular, for any ordinary \(X/\overline{\mathbf F}_5\), every degree-three first leg of a common span with \(B:y^2=x^5-x\) is cyclic. Its deck action on the source induces an order-three action on \(B\), with no hypothesis on the source's Cartier kernel. The criterion applies to \(X=O_{63}\).

[Proof](../../Proofs/towers/zero_mixed_norm_reconstructs_etale_spans_over_pencils.md)
