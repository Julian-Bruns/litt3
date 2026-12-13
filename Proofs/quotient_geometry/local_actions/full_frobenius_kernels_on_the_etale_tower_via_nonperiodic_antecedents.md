# Proof by choosing a second Frobenius antecedent

[Statement](../../../Theorems/quotient_geometry/local_actions/full_frobenius_kernels_on_the_etale_tower_via_nonperiodic_antecedents.md). For the description of \(\Lambda_X\) and its invariance see the [connected-kernel argument](lifting_finite_torsors_with_solvable_connected_kernel_on_the_etale_tower.md).

## The last step before finite étale monodromy

Under the degree hypothesis choose
\[
                  E_e=\Phi E_{e-1}=\cdots=\Phi^e E_0
\]
on \(X\) as follows. By [twisted periodicity](large_linear_and_unitary_quotients_from_twisted_frobenius_periodicity.md) we may choose \(E_e\) in any nonempty open of the stable moduli with étale image containing \(C=\mathrm{SL}_n(t)\) or \(\mathrm{SU}_n(t)\), for a power \(t\) of \(p\) as large as needed. On geometric points \(\Phi\) is relative pullback composed with a field twist. By [generic finiteness and dominance](../../jacobians/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md) we may require all steps to have \(s\) distinct choices, with all resulting \(E_0\) in a prescribed dense open. Shrink the target successively to exclude the images of the bad loci. All terms have determinant one.

One antecedent \(P\) of \(E_e\) is étale trivializable, obtained by taking entrywise \(p\)-th roots in its representation. An antecedent whose connected monodromy is scalar must be \(P\otimes T\) with \(T^p=T^n=1\). Indeed its projectivization factors through the étale group and is determined by the projectivized \(E_e\) by inverse field Frobenius. After conjugation the two representations then differ by a character. The determinant gives \(T^n=1\) and the absence of scalar self-twists of \(E_e\) gives \(T^p=1\). Here all antecedents have finite monodromy, since a reduction after \(\Phi^i\) to a finite group pulls back to a reduction to its finite inverse image under matrix Frobenius, by taking the inverse image of the reduction in the frame bundle. On representations \(\Phi\) raises matrix entries to the \(p\)-th power.

There are at most \(1\) or \(p^\gamma\) such lines according as \(p\nmid n\) or \(p\mid n\). Choose \(E_{e-1}\) outside this list.

## The connected image

Write \(H_i\) for the image of \(\Lambda_X\) on \(E_i\). Then \(H_e=1\) and \(H_{i+1}\) is the scheme image under matrix Frobenius. Each \(H_i\) is normalized by \(C\) in compatible bases, since on reduced groups the Frobenius images give exactly the group for \(E_e\), and the standard groups \(C\) are preserved by entrywise \(p\)-th powers.

The height-one group \(H_{e-1}\) is noncentral, so its restricted Lie algebra is noncentral in \(\mathfrak{sl}_n\) by the height-one correspondence. Any such \(C\)-invariant Lie subalgebra is the whole algebra for large \(t\). The determinant-one diagonal subgroup has distinct nontrivial root characters, using entries of order dividing \(t-1\) or \(t+1\). Hence an off-diagonal entry gives a matrix unit by projection. A nonscalar diagonal yields an off-diagonal entry by conjugation in two coordinates. In the unitary case use the block with rows \((v,w),(-w^t,v^t)\) where both norms are nonzero and sum to one. Determinant-one monomial matrices permute all the root spaces. Brackets supply the traceless diagonal.

Thus \(H_{e-1}=G_{n,1}\). The embedding dimension of a finite local algebra over \(k\) cannot increase on passing to the subalgebra of \(p\)-th powers, since powers of algebra generators generate. It follows that \(\dim\operatorname{Lie}H_i=n^2-1\) for each \(i<e\). Each Frobenius kernel of \(H_i\) is therefore the whole \(G_{n,1}\). Multiplying lengths gives \(H_0=G_{n,e}\).

## Independence

Let \(\pi^N_X\twoheadrightarrow D\) have connected part \(B\). Choose \(t\) with \(|C/Z(C)|>|D(k)|\). In the reduced image on \(E_0\) the elements acting trivially on \(D\) still contain \(C\). Indeed the quotient by their image has order at most \(|D(k)|\), and \(C\) is perfect with simple central quotient. Conjugation by these lifts acts trivially on \(B\). Consequently the image of \(\ker(\Lambda_X\to B)\) on \(E_0\) contains all commutators of \(C\) with \(G_{n,e}\), scheme-theoretically. A diagonal matrix with two unequal diagonal entries shows that these include each root subgroup of height \(e\). Together they generate \(G_{n,e}\). Their tangent vectors and brackets give the first kernel, and their Frobenius images give all lower heights by induction. This proves joint surjectivity.

For arbitrary \(B\) first pass to a level realizing it, and obtain positive \(p\)-rank if needed by taking a prime cyclic étale cover with [ordinary Prym](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). This suffices for the stated degree hypothesis when \((n,p)\ne(2,2)\). Kill the étale monodromy of \(E_e\) on a connected finite étale level. For \(n=p=2\) one can instead adjoin \(G_{2,e}\) directly by [solvable connected lifting](lifting_finite_torsors_with_solvable_connected_kernel_on_the_etale_tower.md). Indeed the first kernel has Lie algebra spanned by the two off-diagonal matrix units and their central bracket. Modulo the central multiplicative kernel it is abelian, and the higher kernels are built by successive Frobenius extensions. The connected image remains full there and on all further étale levels. On these levels the \(e\)-fold Frobenius pullback of a degree-zero subbundle is a degree-zero subbundle of a trivial bundle, hence trivial. Thus it too is a finite bundle and a subrepresentation. The standard module is irreducible already on the first Frobenius kernel, proving stability.
