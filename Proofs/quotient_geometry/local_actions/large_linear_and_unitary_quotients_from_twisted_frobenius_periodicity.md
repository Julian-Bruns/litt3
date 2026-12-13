# Proof by forcing a torsion twist on the stable moduli space

[Statement](../../../Theorems/quotient_geometry/local_actions/large_linear_and_unitary_quotients_from_twisted_frobenius_periodicity.md). Work on the geometrically irreducible stable moduli of rank \(n\) and trivial determinant. We use \(\Phi_t\) also for raising matrix entries to the \(t\)-th power.

## A finite image with simple projective derived group

Apply [Larsen–Pink, Theorem 0.6](https://people.math.ethz.ch/~pink/ftp/LP5.pdf#page=3) to \(G=\mathrm{PGL}_n\). It supplies one representation such that a finite subgroup \(\Gamma\) preserving only \(G\)-invariant subspaces in this representation satisfies
\[
                            (G^F)'\ \le\ \Gamma\ \le\ G^F
\]
for a Frobenius endomorphism \(F\). Any exception lies in a proper stabilizer of a subspace. These stabilizers form finitely many families of finite type over Grassmannians. The numbers of geometric components have a common bound \(B\), so for \(|\Gamma|\) sufficiently large the reduced stabilizer has positive dimension.

We exclude this on an open set. Require [stability of the bundle and its adjoint quotient](../../jacobians/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md) on all connected finite étale covers of degree at most \(B\), including the identity. There are finitely many by finite generation of \(\Pi\). For an étale trivializable bundle, stability implies irreducibility of the corresponding representation, since any invariant subspace gives a degree-zero subbundle. If \(H\subset G\) is the reduced stabilizer, then \(\operatorname{Lie}H\) is a proper nonzero \(\Gamma\)-submodule of \(\mathfrak{pgl}_n\). For \(p\nmid n\) this contradicts the adjoint condition. For \(p\mid n,\ n\ge3\), its intersection with the codimension-one submodule \(\mathfrak{psl}_n\) is zero or that entire submodule.

In the second case \(G/H\) has dimension one. The nontrivial action of \(G\) extends to the smooth projective completion of this curve, impossible since the kernel is finite by simplicity and an automorphism group of a smooth projective curve has dimension at most three. In the first case the identity component \(H^\circ\) has dimension one, hence is solvable. For \(n=p=2\) it is likewise solvable since every proper connected subgroup has dimension at most two. The preimage of \(H^\circ\) in \(\mathrm{GL}_n\) is connected solvable, so fixes a line. The subgroup \(\Gamma\cap H^\circ\) has index at most \(B\), contradicting stability on the corresponding cover.

Thus for large projective image the conclusion of Larsen–Pink holds. In type \(A\), up to conjugacy \(F\) is \(\Phi_t\) or \(\Phi_t\) followed by inverse transpose, using the two diagram possibilities and Lang's theorem to remove inner conjugation. This gives the two stated projective groups. We can prescribe an arbitrarily large lower bound on \(|\Gamma|\) by shrinking our open further. Indeed the scalar kernel has order at most \(n\), there are only finitely many quotient maps of bounded order up to isomorphism, and each finite group has only finitely many simple modules. In particular we may take \(t\) large throughout.

The inverse image of \(S=(G^F)'\) in \(\mathrm{SL}_n(k)\), \(k=\overline{\mathbf F}_p\), is \(\mu_n(k) C\). A subgroup mapping onto \(S\) generates this inverse image with the scalars and hence contains its derived group \(C\), since \(C\) is perfect. The inverse image of \(G^F\) normalizes \(C\). The projective centralizer of \(S\) is trivial by perfectness and absolute irreducibility of \(C\). In particular \(\rho\) has no nontrivial scalar self-twist. For bundles this follows too, since an isomorphism after passage to a connected étale trivialization of both representations is a constant matrix.

## Producing such bundles

Use the [dominance of \(V\)](../../jacobians/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md#frobenius-pullback) and intersect all the preceding open conditions with the requested open. Shrink again so that \(V\) takes stable values and \(E\mapsto V(E)\otimes L^{-1}\) is quasi-finite. Apply the [Hrushovski–Lang–Weil estimate, Theorem 0.3(b)](https://arxiv.org/pdf/2106.10682#page=2) to its graph, restricting both coordinates to a common open. In using the twisted target for \(q^r\), identify the ambient moduli via the model. One can shrink to an open defined over \(\mathbf F_q\) by intersecting the finitely many conjugates of the desired open, then restrict the graph to it in both coordinates. Its first projection remains dominant. The estimate gives a solution of the displayed equation in the statement for every sufficiently large \(r\).

Now \(\Phi_q E\simeq \sigma^{r+1}E\otimes \sigma L\). All bundles here are defined over finite extensions. Iterating first gives \(E\) back up to an \(n\)-torsion line, as \(\Phi_q\) commutes with \(\sigma\). Further iteration removes this line because its order is prime to \(p\) and the resulting affine map on the finite group of twists is a permutation. A periodic bundle has a finite étale frame torsor by the Lang map for the general linear group, applied to the periodicity isomorphism. The determinant character is trivial since the associated line is trivial. We can therefore apply the first part to its representation.

## Reading the character

Let \(\epsilon=1\) for the linear group and \(-1\) for the unitary group, writing \(E^{-1}\) here for \(E^\vee\). Projective \(F\)-invariance says
\[
                  \Phi_t E\simeq E^\epsilon\otimes T
\]
for an \(n\)-torsion line \(T\). In the chosen basis the matrices \(\Phi_t\rho(h)\) equal the corresponding matrices of \(\rho^\epsilon(h)\) times scalars giving this character. Thus \(T=1\) gives image exactly \(C\). For \(L=1\), applying \(V\) to this relation and comparing with \(\sigma^r\) gives \(V(T)=\sigma^r T\), by absence of scalar self-twists. Hence \(T^q=\sigma^{r+1}T\), proving the first assertion.

If \(d\) preserves the projective kernel, it induces an automorphism of \(\Gamma\), determined by its restriction to \(S=\Gamma'\) by the trivial projective centralizer. By [Steinberg's automorphism theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16023F257E0F21D57873B1450E9F15E4/S0008414X00010245a.pdf/automorphisms-of-finite-linear-groups.pdf) that restriction is induced by conjugation, a field power, and possibly inverse transpose. These operations on the ambient projective group then give the automorphism on all of \(\Gamma\), again by the centralizer. Lifting to determinant-one matrices gives
\[
                   d^*E\simeq (\Phi_{p^a}E)^{\pm1}\otimes B
\]
for an \(n\)-torsion \(B\). Under the second set of hypotheses \(V(B)=B=\sigma^r B\). Apply \(V\) to this isomorphism, using that \(d\) is defined over \(\mathbf F_q\). Cancelling via absence of scalar self-twists gives \(d^*L=L^{\pm p^a}\), as claimed.
