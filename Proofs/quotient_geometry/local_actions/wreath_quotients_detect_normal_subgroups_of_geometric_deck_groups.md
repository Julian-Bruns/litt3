# Proof by separating the translates of one projective representation

[Statement](../../../Theorems/quotient_geometry/local_actions/wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md).

First reduce the assertion about the **specified quotient** to a finite field closure. Spread the smooth projective curve and its connected étale \(D\)-torsor over an integral base of finite type over the prime ring. Shrink so both families are smooth proper with geometrically connected fibres and the torsor is finite étale. In characteristic zero the image of the base contains an open of \(\operatorname{Spec}\mathbf Z\). Thus in either case take a closed point of the indicated characteristic \(p\). The [specialization surjection](https://stacks.math.columbia.edu/tag/0C0R) from the geometric generic group to the geometric closed-fibre group respects the given quotient, after choosing compatible points. Extending an algebraically closed ground field does not change the fundamental group of a proper scheme. Pulling back the desired surjection preserves the entire image, including the image of the commutator of the kernel over \(D\). For the construction we may therefore work over \(\overline{\mathbf F}_p\).

Let \(K\) be the kernel of the given quotient \(\Pi\to D\) and let \(Y\to X\) be its finite étale Galois cover. Take a prime \(n>\max(p,|D|)\). With the action of \(D\) by deck transformations, \(H^1(Y,\mathbf F_n)\) has a copy of the regular \(\mathbf F_n[D]\)-module. One way to see the module formula is to lift \(X\) and then the finite étale cover to characteristic zero. Smooth proper curves lift by unobstructedness and algebraization. The cover lifts by invariance of finite étale covers under nilpotent thickening and proper algebraization. The cohomology and its deck action are preserved by smooth proper base change. On the characteristic-zero topological surface the lifted covering cellular chain complex has one copy of the regular module in degrees zero and two, and \(2g(X)\) in degree one. The degree zero and degree two homology each have trivial \(D\)-action. Semisimplicity since \(n\nmid |D|\) gives

\[
 H^1(Y,\mathbf F_n)\ \simeq\
 \mathbf F_n^{\,2}\ \oplus\
 \mathbf F_n[D]^{\,2g(X)-2}.
\]

Choose \(\chi\colon K\to\mathbf F_n\) as one basis element of a regular summand. Its \(D\)-conjugates \(\chi_d\) then have linearly independent coordinates.

## Arbitrarily high ranks

Identify \(\chi\) with an \(n\)-torsion line \(L\) on \(Y\) by choosing a primitive root of unity. Enlarge the finite field of definition of \(Y\) so that all deck transformations, all \(n\)-torsion lines and the \(n\)-th roots of unity are defined over it. Apply [twisted Frobenius periodicity](large_linear_and_unitary_quotients_from_twisted_frobenius_periodicity.md) on \(Y\). It gives a projective representation
\[
                      \phi:K\to A,\qquad S\le\phi(K)
\]
of one of the two indicated types. No nonidentity \(d\in D\) preserves the kernel, since that would make \(d^*L\) a power of \(L\). The group \(A/S\) is cyclic of order dividing \(n\), by the determinant in the linear or unitary group.

## An alternative base of order prime to the characteristic

Here assume \(p\ge5\). Put \(S=\operatorname{PSL}_2(\mathbf F_{2^n})\) and \(A=\operatorname{Aut}(S)=S\rtimes C_n\), the generator \(\sigma\) of \(C_n\) acting by squaring matrix entries. The order of \(A\) is prime to \(p\). Indeed the order of \(2\bmod p\) is greater than two and at most \(p-1\). It cannot divide \(2n\), so \(p\nmid 2^{2n}-1\). Also \(p\nmid n\). The maximal prime-to-\(p\) quotient of \(K\) is the corresponding quotient of the surface group of genus \(g(Y)\). This follows from smooth proper specialization. [Specialization theorem](https://stacks.math.columbia.edu/tag/0C0R)

The integral symplectic action of the mapping class group, followed by reduction modulo \(n\), is transitive on nonzero linear forms on the surface homology over \(\mathbf F_n\). We can thus take surface generators \(a_i,b_i\) for which \(\chi(a_1)=1\) and all the other values vanish. Map \(a_1\) to \(\sigma\) and \(b_1\) to the matrix interchanging the two coordinate axes over \(\mathbf F_2\). These commute. Map \(a_2\) to the upper unipotent matrix with off-diagonal entry a normal-basis generator of \(\mathbf F_{2^n}/\mathbf F_2\), and send all other generators to the identity. This respects the surface relation. Conjugation by \(\sigma\) supplies upper unipotents for every field entry by addition. The axis interchange supplies lower unipotents, which together generate \(S\). We obtain a surjective \(\phi\colon K\to A\) whose outer character is \(\chi\). [Symplectic action](https://academic.oup.com/princeton-scholarship-online/book/41605/chapter-abstract/353392685) · [Automorphisms of \(S\)](https://www.math.kent.edu/~white/papers/oddsqfree.pdf#page=10)

In this construction too all the translates of the kernel are distinct. Equality would give an automorphism of \(A\) relating the two representations. It restricts to an automorphism of the characteristic subgroup \(S\), hence acts by inner conjugation on \(A=\operatorname{Aut}(S)\), since \(S\) has trivial centralizer. This preserves the outer character.

## Assemble the quotient

Choose representatives \(u_d\) in \(\Pi\) with \(u_1=1\). If \(\gamma\) maps to \(a\in D\), let it permute coordinates by \(d\mapsto ad\) with label
\[
                            \phi(u_{ad}^{-1}\gamma u_d)
\]
on this arrow. Composition gives a homomorphism to \(A\wr D\) with image \(J\). On \(K\) the labels are the conjugate representations. Their restrictions to the closed commutator \(K'\) map onto \(S\) and still have pairwise distinct kernels. Indeed a kernel on \(K\) is exactly the subgroup acting trivially on the corresponding quotient \(S\) of \(K'\), by the trivial centralizer in \(A\). A subdirect product of simple nonabelian groups is a product of diagonals by Goursat's lemma. Thus \(K'\) maps onto \(S^D\).

In the prime-to-\(p\) construction the independent characters give the full outer product as well. In general pass modulo \(S^D\) and put \(M=(A/S)^D\). The image over \(D\) modulo its intersection \(U\) with \(M\) is the graph of a cocycle with values in \(M/U\). Since \(n>|D|\), averaging makes it a coboundary. Conjugate by a lift from \(M\) to obtain the asserted inclusion of \(S\wr D\).

## Consequences for normal subgroups

The centralizer of \(S^D\) in the wreath product is trivial. The socle \(S^D\) of this quotient lies in every nontrivial normal subgroup \(L\). Indeed the intersection with \(S^D\) is a product of factors and is invariant under the transitive \(D\)-action, so is trivial or all of \(S^D\). A trivial intersection would give \([L,S^D]=1\) and hence \(L=1\). For any nontrivial closed normal \(N\) in \(\Pi\), choose \(D\) separating one element of \(N\) from the identity. Its image in the wreath quotient contains \(S^D\), a normal subgroup of that image. To increase \(|D|\), refine the original quotient by taking its joint image with the abelian quotients modulo arbitrarily large powers of a prime different from \(p\). These quotients exist by the prime-to-\(p\) surface presentation. Every refinement still detects \(N\).

Now let \(N\) be a nontrivial compact normal subgroup of a clumpless open group \(H\) on the universal étale tower. By [freeness of compact normal subgroups](prime_power_groups_fix_one_point_on_etale_towers.md), choose an \(N\)-stable level \(Z\) on which \(N/(N\cap U_Z)\) acts freely. The compact group \(NU_Z\) is the geometric deck group of \(Z/N\), because \(Z\to Z/N\) is finite étale and \(M\) is the maximal étale field of both levels. Apply the result to \(N\triangleleft NU_Z\).

If \(N\) were virtually prosolvable, an open normal prosolvable subgroup would make every nonabelian composition factor of every finite quotient of \(N\) come from one fixed finite quotient. This contradicts the unbounded orders of the forced simple factors.
