# Proof of transport and growth of iterated wreath sections

## Transport

The zero-height right assertion is immediate. Suppose \(m>l+r\). Realize all four successive endpoint fields on the chosen component in the common maximal étale field. Denote the deck groups in the order from right to left by \(U,V,V',U'\). Thus \(U,U'\) are the two groups of \(Y\), and \(V,V'\) those of \(X\). The actual connecting legs give
\[
 [U:U\cap V]\le d,\qquad [V:U\cap V]\le e,\qquad
 [U':U'\cap V']\le d .
\]
The right action after joint normalization has kernel \(N=\operatorname{core}_U(U\cap U')\). The given tree action of \(V\) has image \(W_m\) with distinguished leaf stabilizer \(V\cap V'\). These identifications use the compositum of the two relevant fields in each case.

### The right end

Put \(Q=U\cap V\). Its image in \(W_m\) has index at most \(e\), hence contains the kernel of truncation at depth \(l\) by the [index bound](switching_branch_points_gives_full_wreath_monodromy.md#index-bound). The stabilizer \(Q_0\) in \(Q\) of the depth-\(l\) ancestor of the distinguished leaf has index at most \(I\) in \(U\). Its induced action on the subtree below this ancestor is all \(W_{m-l}\).

The subgroup \(N\cap Q_0\) is normal in \(Q_0\) and lies in \(U'\). Its orbit of the distinguished leaf has size at most \(d\) by the third index above. Its image in \(W_{m-l}\) is a truncation kernel, whose leaf orbits have size \(n^s\) for the number \(s\) of levels below the truncation. Thus \(s\le r\). The action through depth \(h\) factors through \(Q_0/(N\cap Q_0)\), a subgroup of index at most \(I\) in \(P_R=U/N\).

The normal core of this last subgroup in \(P_R\) costs index at most \(I!\). Its image in \(W_h\) loses at most \(\log_{|T|}(I!)\) simple factors. Every remaining factor occurs in \(P_R\) by normality.

### The left end

Before joint normalization, read the component as a tower over the leftmost \(Y\). It has a first step of degree \(d\), a step with solvable monodromy by base change, and a last step of degree at most \(e\). Hence its monodromy has a normal series with factors, from the top quotient down, a subgroup of \(S_d\), a solvable group and a subgroup of a direct product of copies of \(S_e\). Indeed the kernels fixing an earlier stage pointwise act on the separate fibres by subgroups of the corresponding step groups. Passing to the joint image is a quotient on monodromy. Every further section inherits such a series with sections as factors, all normal in the corresponding whole group after intersection and projection.

Apply this to a section \(W_j\). Its normal subgroups are truncation kernels. Each interval of length \(i\) in the truncation chain has quotient a direct product of copies of \(W_i\), forcing the solvable interval to be empty. Any \(W_i,\ i>0\), that is a section of a finite product of groups is a section of one factor. Indeed for a subgroup of a two-factor product the two projection kernels commute. Their images under a surjection to \(W_i\) cannot both be nontrivial, since both would then contain the same nonabelian minimal normal subgroup. Factor through one projection and induct. Thus the two remaining interval lengths are bounded by \(b(d)\) and \(b(e)\). This proves the claimed bound on every section, including \(W_1=T\).

[Statement](../../../Theorems/quotient_geometry/local_actions/iterated_wreath_sections_bound_directional_tower_growth.md#transport)

## Directional growth

Write \(a_T(P)\) for the Jordan–Hölder multiplicity. We first prove \(a_T(P)\le(d-1)/(n-1)\) by induction on the number of letters.

For two invariant parts use the first image and the kernel acting on the second. For \(v\) blocks of size \(u\) use the block action and filter its kernel by fixing successive blocks. Here \(v(u-1)+(v-1)=d-1\). These arguments include all intransitive and imprimitive cases.

In a primitive action a minimal normal subgroup \(N=S^k\) is transitive, with \(S\) simple. For abelian \(S\), the quotient is an image of a point stabilizer acting on \(d-1\) letters. Otherwise let \(c=1\) for trivial centralizer of \(N\) in \(P\), and \(c=2\) otherwise. In the latter case the centralizer is another regular copy of \(N\). The quotient by their product embeds in \(\operatorname{Out}(S)^k\rtimes S_k\). Hence by solvability of outer groups and induction
\[
 a_T(P)\le ck\,\mathbf1_{S\simeq T}+(k-1)/(n-1).
\]
Here \(d\ge ck\,\mu(S)\), with \(\mu(S)\) the least proper subgroup index, by the [direct product argument](simultaneous_index_weights_for_alternating_groups.md#permutation-bound). This gives \(k<d\) and the desired bound, since \(ck(n-1)+k\le ckn\).

If \(W_j\) is a quotient of a subgroup, apply the multiplicity bound to that subgroup, which still acts faithfully on the same \(d\) letters. The quotient has \((n^j-1)/(n-1)\) copies of \(T\), proving \(n^j\le d\). Conversely \(S_d\) contains \(W_j\) whenever \(d\ge n^j\). In fact \(A_d\) does too, since \(W_j\) is perfect.

### Sections and products

The function \(b_T\) is monotone on sections, satisfies \(b_T(P)\le b_T(N)+b_T(P/N)\) for \(N\) normal, and takes the maximum on direct products. For subadditivity intersect a subgroup mapping onto \(W_j\) with \(N\). Its image is a [truncation kernel](switching_branch_points_gives_full_wreath_monodromy.md#index-bound), a product of copies of \(W_{j-i}\) with quotient \(W_i\). For products use that a surjection from a subgroup of a two-factor product to \(W_j\), \(j>0\), must kill at least one of the commuting projection kernels. Every nontrivial normal subgroup of \(W_j\) contains its nonabelian bottom product.

In a composition of two spans, the projection from a component to the first source is a component of a base change of the second left leg. Its monodromy is a section of that of the second left leg. The kernel fixing the first stage pointwise acts through a subgroup of a product of copies of this second monodromy. Joint normalization passes to a quotient of the composite action. These facts give the stated inequality on the left. Reverse for the right.

The endpoint bound follows by realizing all fields in one maximal étale field and traversing the connecting spans back along the same embeddings. The two old fields then give the old joint image. More explicitly, on fields \(F_0,F_1,F_2\) the left number obeys the directed triangle inequality, and the reverse number interchanges the fields. Thus changing a field costs at most the maximum of the two connecting numbers in either direction.

### Stable values

Apply subadditivity to the fields \(F,s^i F,s^{i+j}F\). The limit exists by Fekete's lemma and is homogeneous by subsequences. Replacing \(F\) by any other endpoint costs a bounded amount even as \(m\) varies, because the other connecting pair is translated by \(s^m\). This proves independence and conjugacy invariance. A compact subgroup has finite orbit on \(F\), whose stabilizer is open.

Take one switched [Roquette return](switching_branch_points_gives_full_wreath_monodromy.md#switched-chains), identifying its right endpoint with the left so that the right infinity becomes the next left zero. Choose \(s\) taking the right field to the left by this identification, extended to the maximal étale field. The successive translates then give the required switched chain, read from the right. Its two monodromies for \(s^m\) are \(W_m(A_{2q})\) and a solvable group. Set \(j=\lfloor\log_t(2q)\rfloor\). The group \(A_{2q}\) contains \(W_j(A_t)\) on a subset of its letters, so the iterated action contains \(W_{mj}(A_t)\) by using this subset at every vertex, grouping the \(t\)-ary levels into blocks of \(j\). The opposite inequality follows from subadditivity across the \(m\) levels and the sharp bound for \(S_{2q}\). This proves both formulas.

[Statement](../../../Theorems/quotient_geometry/local_actions/iterated_wreath_sections_bound_directional_tower_growth.md#directional-growth)
