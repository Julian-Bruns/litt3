# Complementation of the cyclic Dieudonné words

By [complementation of the Dieudonné words](../partners/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md#complementation-of-the-dieudonné-words), every dimension is \(2^{1+v_2(j)}\) times a divisor of the odd part of \(j\). This gives both assertions on dimensions.

For a finite separating map \(X\to D\) of degree prime to \(p\), norm after pullback on Jacobians is multiplication by the degree. Hence \(JD[p]\) is a direct summand of \(JX[p]\). Distinct valuations give disjoint lists of indecomposable types, so a common such \(D\) has genus zero. For an actual cored common cover take the [common effective orbicurve](../../Theorems/towers/cored_orbifold_bridge.md) and its coarse curve \(D\). In the tame case its canonical degree is \(p\)-integral, since all its inertia orders are prime to \(p\). For \(p\ge5\) the canonical degree \(p^j-3\) of each endpoint is a unit at \(p\). The atlas degree formula then forces both degrees over \(D\) to be prime to \(p\).

## Mixed norms over a prime-to-characteristic Galois refinement

Let \(G=\langle A,B\rangle\) be the finite group acting on \(W\), where \(A,B\) are the deck groups of the two legs. The normalized averaging idempotents \(e_A,e_B\) project onto the pullbacks of the endpoint Jacobians on \(p\)-torsion. Let \(M\) be the Dieudonné module of \(JW[p]\). It is acted on by \(\mathbf F_p[G]\) commuting with the two operators.

By semisimplicity, each simple algebra block of \(\mathbf F_p[G]\) is a matrix algebra over a finite field. In a block supporting a nonzero part of \(M\), matrix units split that part into isomorphic Dieudonné summands. The image of any nonzero idempotent of the block is a nonempty sum of copies of that summand, by conjugating the idempotent to a diagonal one in the matrix algebra. Thus \(e_A,e_B\) cannot both be nonzero in a block supporting \(M\), since their images have disjoint indecomposable types.

One can pass directly to Jacobians. Put \(R=\mathbf Z_{(p)}[G]\), \(U=e_A R e_B\). Then
\[
                            U=U R U.
\]
Indeed this holds modulo \(p\) by the matrix blocks, since a nonzero rectangular block is spanned by products through itself. Reduction of \(U\) is exact since \(x\mapsto e_A x e_B\) is a projection. Apply Nakayama to \(U/URU\).

The image of \(U\) in \(\operatorname{End}(JW)_{(p)}\) kills \(JW[p]\), hence is divisible by \(p\) there by factoring through \([p]\). The product identity doubles this divisibility exponent at each step. The endomorphism group is finitely generated, so the image is zero. Undo the two averages by the norm and pullback identities to get zero mixed norm for every translate. On passing down from \(W\) one cancels the refinement degree by torsion-freeness.

Apply the [free lift from the mixed norm](../../Theorems/towers/hom_disjoint_correspondence_gonality.md) for the parities and its prime-degree consequence for the genus bound.

[Statement](../../Theorems/monodromy/roquette_p_torsion_periods_separate_tame_common_quotients.md)
