# Dense full Frobenius kernels on a fixed curve via nonperiodic antecedents

For a smooth projective connected curve \(X\) of genus at least two over \(k=\overline{\mathbf F}_p\) put
\[
           \Lambda_X=\ker(\pi^N_X\longrightarrow\pi_1(X)),
               \qquad G_{n,e}=\ker(\mathrm{SL}_n\xrightarrow{F^e}\mathrm{SL}_n^{(e)})
\]
for \(n\ge2,\ e\ge1\). On the tower see the unconditional [independence of translates](independent_translates_of_connected_quotients_under_the_etale_fundamental_group.md).

## A dense set on a fixed curve

Use absolute Frobenius pullback \(\Phi\). Let \(s\) be the separable degree of relative Frobenius pullback on the rank \(n\) moduli of trivial determinant and \(\gamma\) the \(p\)-rank. Suppose
\[
           s>1 \ \text{if }p\nmid n,\qquad
           s>p^\gamma \ \text{if }p\mid n .
\]
Then already on \(X\) the stable bundles \(E\) of trivial determinant with image \(G_{n,e}\) on \(\Lambda_X\) are Zariski dense for every \(e\). For any finite quotient \(\Lambda_X\twoheadrightarrow B\) arising by restriction of finite monodromy on \(X\), they may be required to give a joint surjection onto \(B\times G_{n,e}\). The representation of \(\pi_1(X)\) giving \(\Phi^e E\) may simultaneously be required to contain an arbitrarily large linear or unitary group in the same dimension.

Conversely if the degree condition fails, for every fixed \(e\) the full-kernel locus above is **not dense**. Thus this condition is exact for density.

It holds whenever \(\gamma>0\) and \((n,p)\ne(2,2)\), and for **every** \(n\) at least the first prime above \(g(p-1)\), by the [block degree bounds](../recognition/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md). For \((n,p)=(2,2)\) it always fails by the [exact degree calculation](../pencils/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md#exact-generic-degrees). The fixed-curve assertion allows mixed monodromy. A further étale change removes its étale part.

[Proof](../../Proofs/actions/full_frobenius_kernels_on_the_etale_tower_via_nonperiodic_antecedents.md)
