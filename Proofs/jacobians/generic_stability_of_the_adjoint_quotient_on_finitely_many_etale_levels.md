# Proof by deforming a sum of lines

[Statement](../../Theorems/jacobians/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md). Choose degree-zero lines \(L_j\) with product trivial. Require all distinct weights in each representation to give distinct lines on every \(Y_i\), and all roots to give nontrivial lines even on a common Galois closure. These are finitely many open conditions on \((\operatorname{Pic}^0 X)^{n-1}\). Each excluded character is nonzero on the determinant-one torus, and pullback on Jacobians has finite kernel by the norm. This works over a countable algebraic closure.

Deform \(D=\bigoplus L_j\) with fixed determinant, using a first derivative with a nonzero component
\[
                 c_{ab}\in H^1(X,L_aL_b^{-1})
                  \quad (a\ne b)
\]
for every root. These spaces have dimension \(g_X-1>0\). A deformation over \(k[[t]]\) exists by vanishing of the second obstruction group and formal existence. Each component stays nonzero on every \(Y_i\). A splitting of the extension on the Galois closure would be unique because the root line has no sections, hence would descend.

On a chosen \(Y_i\) the special associated bundle is a sum of distinct lines \(M_\lambda\) tensored with weight spaces \(V_\lambda\). If its geometric generic fibre is not stable, specialize a destabilizing subbundle after finite extension of the valuation ring, using properness of Quot. The special fibre is semistable of slope zero, so the limiting subsheaf is saturated of degree zero. It has the form
\[
                       \bigoplus M_\lambda\otimes U_\lambda,
                       \qquad U_\lambda\subset V_\lambda,
\]
by polystability. Put \(U=\bigoplus U_\lambda\).

Let \(s\) be a uniformizer upstairs with \(t=u s^e\), \(u\) a unit. Modulo \(s^e\) the ambient bundle is constant. Every deformation of the limiting subbundle there is a motion of the \(U_\lambda\) in their Grassmannians. Indeed the product of Grassmannians gives all tangent vectors, since the only maps to the quotient occur in equal weights. Induct over small extensions, using smoothness of that product and the tangent space to Quot for the difference between two lifts.

These Grassmannian motions also lift through order \(s^e\) in the constant family. For the actual family the additional obstruction is the first derivative, projected from the subbundle to the quotient, times \(u(0)\). This follows by reducing transition matrices modulo \(s^{e+1}\), since the new term is already divisible by \(s^e\). Its block from weight \(\lambda\) to \(\lambda+(a-b)\), writing \(a-b\) for the corresponding root, is the pullback of \(c_{ab}\) times
\[
                  U_\lambda \xrightarrow{dR(e_{ab})}
                  V_{\lambda+(a-b)}
                  \longrightarrow V_{\lambda+(a-b)}/U_{\lambda+(a-b)} .
\]
Distinct roots give distinct blocks for a fixed source weight. Thus every root differential preserves \(U\), impossible for a proper nonzero torus-stable \(U\) under the stated hypothesis. Stability is open, and the moduli of bundles of trivial determinant is irreducible.

The standard module satisfies the hypothesis. For the adjoint quotient a noncentral diagonal gives a root vector by bracketing. From \(e_{ab}\), bracketing with \(e_{ba}\) gives the diagonal difference. If \(n\ge3\), a third index gives all root spaces by bracketing first with that diagonal and then with matrix units. For \(n=2,\ p\ne2\) the diagonal gives both roots. In all these cases the roots and their brackets span the quotient. For \(n=p=2\) the two-dimensional quotient is the Frobenius twist of the standard module, by direct conjugation on the off-diagonal entries.

## Frobenius pullback

For the additional twists use dominance of relative Frobenius pullback on rank \(n\) bundles of trivial determinant, iterated on the successive scalar twists. A general bundle therefore lands in each prescribed open set. The result in arbitrary degree is in [Cao–Su, Theorem 3.15 and Lemma 3.19](https://arxiv.org/pdf/2509.00444#page=9). Here is a direct degree-zero argument.

On \(X^{(1)}\) choose a sum of degree-zero lines \(D\) with pairwise ratios nontrivial, still nontrivial after pullback by \(F:X\to X^{(1)}\), and outside the theta divisor of \(F_*\mathcal O_X/\mathcal O_{X^{(1)}}\) by [Raynaud's theorem](https://www.numdam.org/item/BSMF_1982__110__103_0/). Thus pullback on every off-diagonal \(H^1\) is injective. In the fibre of pullback on the stack of bundles over \(F^*D\), a deformation comes with an identification of its pullback with the constant bundle. Over any local Artin base it splits as a sum of line deformations. Induct over small extensions. Lift the lines separately and compare with the given lift in first cohomology. The comparison after pullback is diagonal since the lower-order identification is diagonal by vanishing of off-diagonal homomorphisms. Hence the off-diagonal comparison downstairs vanishes by injectivity. This proves the splitting and the pulled-back identification is again diagonal.

Each line varies in a finite fibre of the isogeny on Picard varieties. Scalar choices of the identification are absorbed by the identical scalars downstairs. The framed fibre is therefore zero-dimensional at this point. Pullback on bundle stacks is representable since automorphisms inject under faithfully flat pullback. Both stacks are smooth irreducible of the same dimension, so this gives dominance, as is also seen after taking a smooth atlas of the target. Restrict over the stable locus, where a stable pullback forces stability downstairs. To fix the determinant, write any degree-zero bundle as a determinant-trivial one tensored by a degree-zero line. The tensor map from fixed-determinant moduli times the Jacobian has finite fibres by taking determinants. A proper image closure on fixed-determinant moduli would therefore contradict dominance on the full moduli.
