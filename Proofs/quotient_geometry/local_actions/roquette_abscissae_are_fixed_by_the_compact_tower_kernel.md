# Proof of the compact normal subgroup on Roquette towers

## Branch pairs

For one pair use coordinates with \(e=\{0,\infty\}\). In these coordinates the [explicit source](../../../Proofs/quotient_geometry/one_weierstrass_fibre_on_abelian_roquette_covers.md) has
\[
 z^2=x,\qquad 2V^q-V=z^q y,\qquad
 X_e=c^2(x+2\lambda V),\qquad Y_e=c(y+\lambda z^q)
\]
for the chosen \(\lambda\ne0\) and \(c\ne0\). Its field is \(k(R)(z,V)=k(R)(X_e,Y_e)\), Galois of degree \(2q\) over \(R\). In \(F(X_e)=F(V)\) one recovers \(zy\) by dividing \(2V^q-V\) by \(x^{(q-1)/2}\). The square of \(zy\) has parity vector \(S+e\). Over \(F(zy)\) the additive equation has degree precisely \(q\), since it still has degree \(q\) over \(k(R)(z)\). Its translations form \(\mathbf F_q^+\) up to a scalar change of coordinate. Negation of \(V\) lifts the quadratic conjugation and acts by inversion. This description is unchanged by the initial fractional linear change.

Over \(F\) the compositum embeds its group in the product of these generalized dihedral groups. The image on the signs is \(W^\vee\) by Kummer theory. The kernel projects onto each additive factor, since the commutator subgroup in each single factor is the entire additive group. This kernel is an \(\mathbf F_p\)-subspace stable under the signs. The characters \(S+e\) are pairwise distinct, so the usual sign projectors split off the full individual factors. This proves the claimed group, including splitting since the image now contains the entire additive product. The odd kernel does not contribute to any quadratic subextension.

Summing the three vectors on a triangle gives \(S\), while one or two vectors cannot give \(S\) since \(|S|\ge6\). The edge vectors of a spanning tree are a basis of the even subsets, by removing leaves. If both parts have even size, the unique expression for \(S\) uses evenly many edges, as is seen by summing its coordinates on one part. Replacing each basis edge by \(S+e\) then still gives a basis. Such trees exist, for example with part sizes \(2,q-1\).

Joining \(k(R)\) to \(A\) recovers each \(z\) and \(Y_e\) in the respective coordinates. The new quadratic space is \(W+\langle S\rangle=\langle E,S\rangle\), giving the degree formula. Finite joins of the original sources are étale over \(R\) and over every source by finite étale base change and passage to a connected component. Thus the maps to all second curves are also étale. The quadratic part over \(R\) for all pairs has rank \(q-1=2g(R)\), so exhausts the elementary abelian two-cover.

[Statement](../../../Theorems/quotient_geometry/local_actions/roquette_abscissae_are_fixed_by_the_compact_tower_kernel.md#branch-pairs)

## Roquette kernel

The [terminal orbifold theorem](full_roquette_orbifolds_are_terminal.md) makes \(K\) maximal compact. Thus \(D=\bigcap_{j\in J}jKj^{-1}\) is the largest compact normal subgroup, since the product of \(K\) with any compact normal subgroup of \(J\) is compact. It preserves both \(k(R)\) and \(s(k(R))\) setwise.

By the [explicit self-span](../one_weierstrass_fibre_on_abelian_roquette_covers.md) their compositum has Galois group \(\mathbf F_q^+\rtimes\{\pm1\}\) over the first copy. Its unique quadratic subextension is given in adapted coordinates by \(z^2=x\). Hence the image of \(D\) on \(R\) preserves the corresponding class in \(J(R)[2]\). This class determines the unordered pair of Weierstrass points. Indeed the even branch subsets modulo complements identify with \(J(R)[2]\), by Kummer pullback as in the [branch-pair calculation](#branch-pairs), and a pair is shorter than its complement.

The image of \(D\) is normal under \(K/U=\operatorname{Aut}(R)\). It therefore fixes every pair of branch points by double transitivity of \(\operatorname{PGL}_2(\mathbf F_q)\). It fixes each point and acts trivially on the abscissa line, so \(D\subset N\).

Normality now implies that \(D\) fixes all \(g(x)\) for \(g\in J\). Taking translates by \(K\) of the given second abscissa gives an edge for every branch pair. By the triangle calculation these functions and \(x\) already recover \(y\). Thus \(D\subset U\). The reverse inclusions of cores follow from \(U\subset N\subset K\). Galois correspondence inside \(M/k(x)\) gives the field equalities, since the quadratic cover is normal and its maximal étale extension is preserved under conjugation.

For the representation the [kernel formula and fixed-space calculation](../../jacobians/roquette_jacobians_define_irreducible_unitary_representations.md) give the linear kernel \(\operatorname{core}_J U\) and identify \(U\) as the pointwise stabilizer of the starting space. Any scalar operator preserves that space, hence normalizes \(U\). The projective kernel is therefore normal and contained in \(K\), so equals \(D\).

On a common tower the largest compact normal subgroup of the same \(J\) is intrinsic. Applying the formula at both endpoints proves the last assertion by finite generation of their function fields. Every finite join of curve fields used here is an actual smooth connected level étale over all its constituent curves. This follows by taking the component prescribed by the embeddings in the finite étale fibre products on a common refinement.

[Statement](../../../Theorems/quotient_geometry/local_actions/roquette_abscissae_are_fixed_by_the_compact_tower_kernel.md#roquette-kernel)

## Hermitian and Klein levels

All subgroups below use the indicated embeddings. In particular \(U_S\triangleleft U_B\), with quotient the [freely acting subgroup of order nine](../../examples/hermitian_genus_two_test.md) \(A=C_3^2\).

### Detecting the kernel

The inverse image \(P\) of \(\operatorname{PGU}_3(5)\) in \(K_S\) contains \(U_B\) with index \(378000/9=42000\). Every compact overgroup of \(P\) gives a representable finite étale orbifold atlas from \(B\) of degree the index of \(U_B\). Indeed, take the core of the open subgroup \(U_B\) in that compact group, then use the quotient stacks on the resulting finite Galois level. The [genus-two bound](genus_two_orbifold_bound_characteristic_five.md) makes \(P=K_S\) maximal compact. The group \(K_B\) is [maximal compact](full_roquette_orbifolds_are_terminal.md) as well.

Every compact normal subgroup of \(J\) lies in both, by multiplying it with each. Thus the two normal cores agree and equal the largest compact normal subgroup \(D\). In \(K_S/U_S\) its image is normal and preserves \(k(B)=k(S)^A\), hence normalizes \(A\). The simple subgroup \(\operatorname{PSU}_3(5)\) contains \(A\) and cannot normalize it. The image therefore intersects this simple subgroup trivially and centralizes it. Here one may use the standard simplicity theorem for projective special unitary groups ([ATLAS entry](https://brauer.maths.qmul.ac.uk/Atlas/v3/clas/U35/)).

In fact the centralizer of \(A\) in \(\operatorname{PGL}_3(k)\) is \(A\). Projective commutation with the diagonal clock matrix permits only a cyclic permutation of its eigenlines, so after composing with a power of the shift one has a diagonal matrix. Projective commutation with the shift makes successive diagonal entries have a common cube-root ratio. This proves the centralizer assertion. Since \(A\) lies in the simple subgroup, the image of \(D\) is trivial. Hence \(D\subset U_S\subset U_B\), proving all core equalities and the field assertion by Galois correspondence inside \(M/k(B)\).

By the [unitary theorem](../../jacobians/roquette_jacobians_define_irreducible_unitary_representations.md) the action kernel on the Bolza space is \(\operatorname{core}_J U_B\). A scalar operator preserves the Bolza fixed space, whose pointwise stabilizer in \(J\) is \(U_B\). Thus the projective kernel lies in \(K_B\), and by normality in \(D\). A nonzero translated mixed norm identifies the Roquette and Bolza representations, giving \(D=\operatorname{core}_J U_{R_q}\).

### Passing along a double cover

Suppose \(K_C\subset J\). Since \(D\subset U_S\) and \([U_S:U_W]=2\), the subgroup \(D\cap U_C\) has index at most two in \(D\). As \(U_C\) normalizes \(D\), the index of \(U_C\) in \(D U_C\) is at most two. Thus \(U_C\) is normal there. The image of \(D\) on \(C\) has order at most two and is normalized by the Klein quartic group \(\operatorname{PSL}_2(7)\), so centralizes it. A commuting automorphism descends to the quotient line and fixes each of its three marks of distinct orders \(2,3,7\). It is therefore a deck transformation and belongs to the trivial center. This gives \(D\subset U_C\). Since the degrees \(2,9\) of the [genus-nineteen span](../tame_covers/one_triple_elliptic_fibre_on_an_etale_bolza_level.md) are coprime, \(k(W)=k(S)k(C)\), so \(D\subset U_W\).

### Generating all characters

If \(D\subset U_X\) and \(K_X\subset J\), the space of characters in \(H^1(X,\mathbf F_\ell)\) killing \(D\) is invariant under \(\operatorname{Aut}(X)\). One nonzero character suffices when this module is irreducible.

For \(R_q\) this irreducibility holds for every \(\ell\ne5\). Extend scalars to \(\overline{\mathbf F}_\ell\). The translation group of order \(q\) has rational quotient, hence no invariants by finite pushforward and averaging. Its nontrivial characters are transitive under scalings and the space has dimension \(q-1\), so each occurs once. Apply this at \(B\) with \(\ell=3\) using \(S\to B\). For the [positive span](../etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md), the mixed norm is nonzero and the compositum is the specified double of \(R_{25}\) by the unitary theorem. Use that double with \(\ell=2\). Normality under \(U_B\) puts its entire [alternating closure](../tame_covers/alternating_monodromy_of_the_roquette_bolza_control.md) in \(M^D\).

For \(S\) use the affine model \(y^5+y=x^6\) and the automorphisms
\[
 (x,y)\mapsto(x+a,y+a^5x+b),\qquad a,b\in\mathbf F_{25},\quad b^5+b=a^6 .
\]
They form a group of order \(125\) with central translations \(Z\) at \(a=0\). Its commutator pairing on the \(a\)-coordinates is \(a^5c-c^5a\), nondegenerate over \(\mathbf F_5\). The quotient by \(Z\) is rational. On \(H^1(S,\overline{\mathbf F}_2)\) each of the four nontrivial central characters has dimension five, since \((x,y)\mapsto(u x,u^6y)\) for \(u\in\mathbf F_{25}^\times\) permutes them transitively. Each such space is irreducible under the group of order \(125\). Indeed the inverse image of an additive line in \(\mathbf F_{25}\) is abelian of order \(25\), and conjugation permutes the five extensions of the central character transitively by nondegeneracy. Their weight spaces must be lines. The scalings give irreducibility on the full space. The double \(W\to S\) now gives all characters at two. Restricting every character of \(U_B\) at two to \(U_S\) shows that each kills \(D\) as well.

[Statement](../../../Theorems/quotient_geometry/local_actions/roquette_abscissae_are_fixed_by_the_compact_tower_kernel.md#hermitian-and-klein-levels)
