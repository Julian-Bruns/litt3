# Full Frobenius kernels on the étale tower via nonperiodic antecedents

For a smooth projective connected curve \(X\) of genus at least two over \(k=\overline{\mathbf F}_p\) put
\[
           \Lambda_X=\ker(\pi^N_X\longrightarrow\pi_1(X)),
\]
using Nori's fundamental group scheme and viewing the étale group as a proconstant group scheme. This connected kernel is unchanged by pointed connected finite étale pullback. A finite connected quotient of it is realized by a saturated torsor on some such level.

For \(n\ge2,\ e\ge1\) set \(G_{n,e}=\ker(\mathrm{SL}_n\xrightarrow{F^e}\mathrm{SL}_n^{(e)})\). Suppose \((n,p)\ne(2,2)\). **Every** finite quotient \(\Lambda_X\twoheadrightarrow B\) extends to a surjection
\[
                        \Lambda_X\twoheadrightarrow B\times G_{n,e}.
\]
Thus arbitrary finite products occur on a single étale level. One obtains a stable bundle of rank \(n\) and trivial determinant there, still stable on every further étale level, trivialized by \(e\) Frobenius pullbacks and by no smaller number. Its connected monodromy is the full \(G_{n,e}\).

## A dense set on a fixed curve

Use absolute Frobenius pullback \(\Phi\). Let \(s\) be the separable degree of relative Frobenius pullback on the rank \(n\) moduli of trivial determinant and \(\gamma\) the \(p\)-rank. Suppose
\[
           s>1 \ \text{if }p\nmid n,\qquad
           s>p^\gamma \ \text{if }p\mid n .
\]
Then already on \(X\) the stable bundles \(E\) of trivial determinant with image \(G_{n,e}\) on \(\Lambda_X\) are Zariski dense for every \(e\). They may be required to give the displayed joint surjection for any \(B\) arising by restriction of finite monodromy on \(X\). The representation of \(\pi_1(X)\) giving \(\Phi^e E\) may simultaneously be required to contain an arbitrarily large linear or unitary group in the same dimension.

The [degree bound](../../jacobians/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md) gives the hypothesis whenever \(\gamma>0\) in the indicated ranks or \(n\) is a sufficiently large prime. The fixed-curve assertion allows mixed monodromy. A further étale change removes its étale part.

[Proof](../../../Proofs/quotient_geometry/local_actions/full_frobenius_kernels_on_the_etale_tower_via_nonperiodic_antecedents.md)
