# Slopes and subbundles of Frobenius algebra representations are universal

Fix \(q=p^e>1\) over an algebraically closed field of characteristic \(p\). Let \(G\) be the full group scheme of algebra automorphisms of \(k[t]/t^q\). It includes nilpotent translations. For a finite-dimensional representation \(V\) put
\[
 \lambda(V)=\frac{\sum_j j\dim V_j}{q\dim V},
\]
using the weights of \(t\mapsto zt\). Use only nonzero representations in slope comparisons. On a smooth projective connected curve \(X\) of genus at least two, let \(V_X\) be the associated bundle on \(X^{(e)}\) for the torsor of algebra frames of \((F_X^e)_*\mathcal O_X\). The tautological representation gives the algebra itself.

* The slope of \(V_X\) is \((2g_X-2)\lambda(V)\). Its Harder–Narasimhan filtration is obtained by taking the same filtration on \(V\) using **only \(G\)-subrepresentations** and \(\lambda\).
* Stability and semistability are equivalent to the corresponding strict and weak inequalities on proper nonzero subrepresentations.
* For semistable \(V\), **every subbundle of the same slope** comes from a unique subrepresentation. For semistable \(V,W\) of equal \(\lambda\) the natural map
\[
 \operatorname{Hom}_G(V,W)\ \longrightarrow\ \operatorname{Hom}(V_X,W_X)
\]
is an isomorphism.

These conclusions persist on **every finite separable pullback**, multiplying slopes by the degree. They concern actual subbundles over the field, without an assertion about infinitesimal deformations of subbundles. The positive-genus bound is essential to the slope argument.

Thus even the full arrangements of equal-slope subbundles of these semistable bundles cannot distinguish common-cover classes. The proof uses [ramified matches](matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md) through two prescribed points in the isomorphism space.

[Proof](../../Proofs/quotient_geometry/slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md)
