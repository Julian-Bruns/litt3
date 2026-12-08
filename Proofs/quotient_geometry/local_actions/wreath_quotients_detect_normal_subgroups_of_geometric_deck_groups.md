# Proof by surface quotients and outer field automorphisms

Let \(K\) be the kernel of the given quotient \(\Pi\to D\) and let \(Y\to X\) be its finite étale Galois cover. Take a prime \(\lambda>\max(p,|D|)\). With the action of \(D\) by deck transformations, \(H^1(Y,\mathbf F_\lambda)\) has a copy of the regular \(\mathbf F_\lambda[D]\)-module. One way to see the module formula is to lift \(X\) and then the finite étale cover to characteristic zero. Smooth proper curves lift by unobstructedness and algebraization. The cover lifts by invariance of finite étale covers under nilpotent thickening and proper algebraization. The cohomology and its deck action are preserved by smooth proper base change. On the characteristic-zero topological surface the lifted covering cellular chain complex has one copy of the regular module in degrees zero and two, and \(2g(X)\) in degree one. The degree zero and degree two homology each have trivial \(D\)-action. Semisimplicity since \(\lambda\nmid |D|\) gives

\[
 H^1(Y,\mathbf F_\lambda)\ \simeq\
 \mathbf F_\lambda^{\,2}\ \oplus\
 \mathbf F_\lambda[D]^{\,2g(X)-2}.
\]

Choose \(\chi\colon K\to\mathbf F_\lambda\) as one basis element of a regular summand. Its \(D\)-conjugates \(\chi_d\) then have linearly independent coordinates. Use \(W=\bigcap_{d\in D}\ker\chi_d\). It is normal in \(\Pi\), and \(K/W\) is the elementary abelian group of rank \(|D|\) on which \(D\) permutes coordinates regularly.

## Extend one character to an almost simple quotient

Put \(S=\operatorname{PSL}_2(\mathbf F_{2^\lambda})\) and \(A=\operatorname{Aut}(S)=S\rtimes C_\lambda\), the generator \(\sigma\) of \(C_\lambda\) acting by squaring matrix entries. The order of \(A\) is prime to \(p\). Indeed the order of \(2\bmod p\) is greater than two and at most \(p-1\). It cannot divide \(2\lambda\), so \(p\nmid 2^{2\lambda}-1\). Also \(p\nmid\lambda\). The maximal prime-to-\(p\) quotient of \(K\) is the corresponding quotient of the surface group of genus \(g(Y)\). This follows from smooth proper specialization. [Specialization theorem](https://stacks.math.columbia.edu/tag/0C0R)

The integral symplectic action of the mapping class group, followed by reduction modulo \(\lambda\), is transitive on nonzero linear forms on the surface homology over \(\mathbf F_\lambda\). We can thus take surface generators \(a_i,b_i\) for which \(\chi(a_1)=1\) and all the other values vanish. Map \(a_1\) to \(\sigma\) and \(b_1\) to the matrix interchanging the two coordinate axes over \(\mathbf F_2\). These commute. Map \(a_2\) to the upper unipotent matrix with off-diagonal entry a normal-basis generator of \(\mathbf F_{2^\lambda}/\mathbf F_2\), and send all other generators to the identity. This respects the surface relation. Conjugation by \(\sigma\) supplies upper unipotents for every field entry by addition. The axis interchange supplies lower unipotents, which together generate \(S\). We obtain a surjective \(\phi\colon K\to A\) whose outer character is \(\chi\). [Symplectic action](https://academic.oup.com/princeton-scholarship-online/book/41605/chapter-abstract/353392685) · [Automorphisms of \(S\)](https://www.math.kent.edu/~white/papers/oddsqfree.pdf#page=10)

## Assemble the regular wreath product

For each \(d\in D\) conjugate \(\phi\) by a lift of \(d\) to obtain \(\phi_d\) with outer character \(\chi_d\). The image of \(W\) under \(\phi_d\) lies in \(S\), is normal in \(A\), and is all of \(S\). If it were trivial then \(A\) would be a quotient of the abelian \(K/W\).

The kernels of \(\phi_d|_W\) are pairwise distinct. An equality would give an isomorphism between the two copies of \(S\) intertwining the conjugation actions of \(K\) on their quotients of \(W\). The corresponding two maps \(K\to\operatorname{Out}(S)\) would be conjugate by that isomorphism. The outer group is cyclic, so they would be equal. They are the distinct characters \(\chi_d\).

The image of \(W\) in the product of the copies of \(S\) is therefore the whole product. For clarity, a subdirect product of copies of a nonabelian simple group is a product of diagonals on disjoint coordinate blocks. This follows by induction from Goursat's lemma, using that every normal subgroup of a direct product of nonabelian simple groups is a product of factors. Any block with two indices gives equal coordinate kernels.

Let \(T\) be the intersection of the kernels of the restrictions \(\phi_d|_W\). It is also the intersection of the kernels of the \(\phi_d\) on \(K\), since a simultaneous kernel has zero outer characters. Conjugation by \(\Pi\) permutes these kernels, so \(T\) is normal in \(\Pi\). We have \(W/T\simeq S^{D}\), and \(K/T\simeq A^{D}\) since it contains the full product of inner groups and surjects to the full product of outer groups. Conjugation of \(\Pi/T\) on \(W/T\) acts on its factors through the regular permutation group \(D\). The centralizer is trivial. An element in the centralizer must act trivially on the factors and hence belong to \(K/T\simeq A^D\), where the centralizer of \(S^D\) is trivial. The conjugation map embeds \(\Pi/T\) in the inverse image of the regular \(D\) in \(\operatorname{Aut}(S^{D})\). Both groups have order \(|A|^{|D|}|D|\), giving the asserted wreath quotient and its projection to \(D\).

## Consequences for normal subgroups

The socle \(S^D\) of this quotient lies in every nontrivial normal subgroup \(L\). The intersection with \(S^D\) is a product of factors and is invariant under the transitive \(D\)-action, so is trivial or all of \(S^D\). A trivial intersection would give \([L,S^D]=1\) and hence \(L=1\). For any nontrivial closed normal \(N\) in \(\Pi\), choose \(D\) separating one element of \(N\) from the identity. Its image in the wreath quotient contains \(S^D\), a normal subgroup of that image. To increase \(|D|\), refine the original quotient by taking its joint image with the abelian quotients modulo arbitrarily large powers of a prime different from \(p\). These quotients exist by the prime-to-\(p\) surface presentation. Every refinement still detects \(N\).

Now let \(N\) be a nontrivial compact normal subgroup of a clumpless open group \(H\) on the universal étale tower. By [freeness of compact normal subgroups](prime_power_groups_fix_one_point_on_etale_towers.md), choose an \(N\)-stable level \(Z\) on which \(N/(N\cap U_Z)\) acts freely. The compact group \(NU_Z\) is the geometric deck group of \(Z/N\), because \(Z\to Z/N\) is finite étale and \(M\) is the maximal étale field of both levels. Apply the result to \(N\triangleleft NU_Z\).

If \(N\) were virtually prosolvable, an open normal prosolvable subgroup would make every nonabelian composition factor of every finite quotient of \(N\) come from one fixed finite quotient. This contradicts the unbounded orders of the forced simple factors.
