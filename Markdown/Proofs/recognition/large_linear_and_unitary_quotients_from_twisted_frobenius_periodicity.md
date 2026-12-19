# Proof by forcing a torsion twist on the stable moduli space

[Statement](../../Theorems/recognition/large_linear_and_unitary_quotients_from_twisted_frobenius_periodicity.md). Work on the geometrically irreducible stable moduli of rank \(n\) and trivial determinant. We use \(\Phi_t\) also for raising matrix entries to the \(t\)-th power.

## A finite image with simple projective derived group

Apply [Larsen–Pink, Theorem 0.6](https://people.math.ethz.ch/~pink/ftp/LP5.pdf#page=3) to \(G=\mathrm{PGL}_n\). It supplies one representation such that a finite subgroup \(\Gamma\) preserving only \(G\)-invariant subspaces in this representation satisfies
\[
                            (G^F)'\ \le\ \Gamma\ \le\ G^F
\]
for a Frobenius endomorphism \(F\). Any exception lies in a proper stabilizer of a subspace. These stabilizers form finitely many families of finite type over Grassmannians. The numbers of geometric components have a common bound \(B\), so for \(|\Gamma|\) sufficiently large the reduced stabilizer has positive dimension.

Require [stability and the Galois dichotomy](../../Theorems/recognition/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md#a-dichotomy-on-arbitrary-galois-covers) for \(E\), including stability of its adjoint quotient. If \(\mathbf P(E)\) is trivialized by a connected finite étale Galois cover, its projective image \(\Gamma\) acts irreducibly and primitively. It acts irreducibly also on \(\mathfrak{psl}_n\), since an invariant subspace there gives a degree-zero subbundle. Exclude \(|\Gamma|\) below any chosen bound by requiring stability on every cover up to that degree, a finite list. Indeed the cover given by the projective kernel makes the bundle a sum of copies of one line.

Suppose a proper reduced stabilizer \(H\) as above has positive dimension. Then \(\operatorname{Lie}H\) is a proper nonzero \(\Gamma\)-submodule of \(\mathfrak{pgl}_n\), impossible for \(p\nmid n\). For \(p\mid n,\ n\ge3\), its intersection with \(\mathfrak{psl}_n\) is zero or the whole codimension-one submodule. The latter would make \(G/H\) a curve. Its smooth projective completion has automorphism group of dimension at most three, whereas \(G\) acts with finite kernel by simplicity. In the former case \(H^\circ\) has dimension one. For \(p=n=2\) it has dimension at most two. In either remaining case \(H^\circ\) is solvable. Its connected preimage in \(\mathrm{GL}_n\) has a common eigenvector. The common eigenspaces are permuted by \(\Gamma\), so span by irreducibility and constitute a single space by primitivity. This would make \(H^\circ\) trivial.

Thus Larsen–Pink applies. In type \(A\), up to conjugacy \(F\) is \(\Phi_t\) or \(\Phi_t\) followed by inverse transpose, using the two diagram possibilities and Lang's theorem to remove inner conjugation. This gives the two stated projective groups. The bound on \(|\Gamma|\) lets us take \(t\) arbitrarily large throughout.

The Galois dichotomy shows that any cover witnessing failure of stability has a Galois closure trivializing \(\mathbf P(E)\). Thus its group surjects onto the projective image just described. This proves the assertion on composition factors, without a periodicity hypothesis.

The inverse image of \(S=(G^F)'\) in \(\mathrm{SL}_n(k)\), \(k=\overline{\mathbf F}_p\), is \(\mu_n(k) C\). A subgroup mapping onto \(S\) generates this inverse image with the scalars and hence contains its derived group \(C\), since \(C\) is perfect. The inverse image of \(G^F\) normalizes \(C\). The projective centralizer of \(S\) is trivial by perfectness and absolute irreducibility of \(C\). In particular \(\rho\) has no nontrivial scalar self-twist. For bundles this follows too, since an isomorphism after passage to a connected étale trivialization of both representations is a constant matrix.

## Producing such bundles

Use the [dominance of \(V\)](separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md) and intersect all the preceding open conditions with the requested open. Shrink again so that \(V\) takes stable values and \(E\mapsto V(E)\otimes L^{-1}\) is quasi-finite. Apply the [Hrushovski–Lang–Weil estimate, Theorem 0.3(b)](https://arxiv.org/pdf/2106.10682#page=2) to its graph, restricting both coordinates to a common open. In using the twisted target for \(q^r\), identify the ambient moduli via the model. One can shrink to an open defined over \(\mathbf F_q\) by intersecting the finitely many conjugates of the desired open, then restrict the graph to it in both coordinates. Its first projection remains dominant. The estimate gives a solution of the displayed equation in the statement for every sufficiently large \(r\).

Now \(\Phi_q E\simeq \sigma^{r+1}E\otimes \sigma L\). All bundles here are defined over finite extensions. Iterating first gives \(E\) back up to an \(n\)-torsion line, as \(\Phi_q\) commutes with \(\sigma\). Further iteration removes this line because its order is prime to \(p\) and the resulting affine map on the finite group of twists is a permutation. A periodic bundle has a finite étale frame torsor by the Lang map for the general linear group, applied to the periodicity isomorphism. The determinant character is trivial since the associated line is trivial. We can therefore apply the first part to its representation.

## Reading the character

Let \(\epsilon=1\) for the linear group and \(-1\) for the unitary group, writing \(E^{-1}\) here for \(E^\vee\). Projective \(F\)-invariance says
\[
                  \Phi_t E\simeq E^\epsilon\otimes T
\]
for an \(n\)-torsion line \(T\). In the chosen basis the matrices \(\Phi_t\rho(h)\) equal the corresponding matrices of \(\rho^\epsilon(h)\) times scalars giving this character. Thus \(T=1\) gives image exactly \(C\). Applying \(V\) and using the twisted equation in the two orders gives, by absence of scalar self-twists,
\[
                 V(T)(\sigma^rT)^{-1}=L^{t-\epsilon}.
\]
Indeed the other line factors on the two sides are \(L^\epsilon\) and \(L^t\). This gives the divisibility in \(D_r\). When \(L=1\) it gives \(T^q=\sigma^{r+1}T\), so the coprimality and the prescribed choice of \(r\) kill \(T\).

If \(\sigma\) fixes all \(n\)-torsion and \(q\equiv1\bmod n\), then \(V\) too acts trivially there. The divisibility is now a congruence modulo the actual order of \(L\). For any odd prime \(b>p\), take a prime \(n\) dividing \(1+p+\cdots+p^{b-1}\). It cannot divide \(p-1\), since then it would divide \(b\). Thus \(p\) has order \(b\) modulo \(n\), so \(n>b\) and no power of \(p\) is \(-1\) modulo \(n\). The commutator assertion follows from perfectness of \(C\) and abelianity of the quotient of the image by \(C\), which embeds in the roots of unity via the character defining \(T\).

If \(d\) preserves the projective kernel, it induces an automorphism of \(\Gamma\), determined by its restriction to \(S=\Gamma'\) by the trivial projective centralizer. By [Steinberg's automorphism theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16023F257E0F21D57873B1450E9F15E4/S0008414X00010245a.pdf/automorphisms-of-finite-linear-groups.pdf) that restriction is induced by conjugation, a field power, and possibly inverse transpose. These operations on the ambient projective group then give the automorphism on all of \(\Gamma\), again by the centralizer. Lifting to determinant-one matrices gives
\[
                   d^*E\simeq (\Phi_{p^a}E)^{\pm1}\otimes B
\]
for an \(n\)-torsion \(B\). Applying \(V\) to this isomorphism and using that \(d\) is defined over \(\mathbf F_q\), cancellation gives
\[
              d^*L=L^{\pm p^a} V(B)(\sigma^r B)^{-1}.
\]
This is the asserted restriction on the class, and on \(L\) itself under the stated triviality hypotheses.
