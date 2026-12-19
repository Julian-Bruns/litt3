# Proof by deforming a sum of lines

[Statement](../../Theorems/recognition/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md). Choose degree-zero lines \(L_j\) with product trivial. Require all distinct weights in each representation to give distinct lines on every \(Y_i\), and all roots to give nontrivial lines even on a common Galois closure. These are finitely many open conditions on \((\operatorname{Pic}^0 X)^{n-1}\). Each excluded character is nonzero on the determinant-one torus, and pullback on Jacobians has finite kernel by the norm. This works over a countable algebraic closure.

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

For the additional twists use [dominance of relative Frobenius pullback](separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md) on rank \(n\) bundles of trivial determinant, iterated on the successive scalar twists. A general bundle therefore lands in each prescribed open set.

## Galois pullback

There are finitely many étale doubles by finite generation of the geometric fundamental group. Let \(G\) be the deck group of \(f\). The pullback \(f^*E\) is semistable by descent of the maximal destabilizing subbundle, then polystable by descent of its socle, the maximal polystable subbundle of slope zero. Indeed each is canonical and any proper socle would contradict stability on \(X\). Write
\[
             f^*E=\bigoplus_{j=1}^s F_j^{\oplus m_j}
\]
with distinct stable factors of degree zero. The isotypic summands are permuted transitively, again by descent.

If \(s>1\), the \(s\) projections span a trivial subbundle of the endomorphism bundle. Its trace-zero part modulo scalars descends to a degree-zero subbundle of \(\mathfrak{psl}(E)\), necessarily proper since it misses off-diagonal blocks. Thus its rank must be zero. The blocks have common rank \(n/s\), so this happens only for two blocks of odd rank in characteristic two. In that case the block stabilizer defines a connected étale double on which a block descends, again impossible. This same argument excludes any permuted decomposition into constant subspaces when the pulled-back projective bundle is trivial. An invariant proper subspace likewise contradicts stability by descent.

Hence \(f^*E=F^{\oplus m}\). The global endomorphisms form the constant matrix algebra of size \(m\). If \(1<m<n\), its trace-zero part modulo scalars again has nonzero proper image of degree zero in the pulled-back adjoint quotient, stable under \(G\). This contradicts stability downstairs. The two remaining multiplicities give the assertion by determinants. Projective descent uses constant matrices since \(Y\) is proper connected and the projective linear group is affine. Finally instability persists under further pullback.
