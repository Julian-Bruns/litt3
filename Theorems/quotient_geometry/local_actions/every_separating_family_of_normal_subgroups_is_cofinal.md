# Every separating family of normal subgroups is cofinal

Let \(C/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field and \(\Pi=\pi_1(C)\). This applies anew on every connected finite étale level.

**Cofinality.** A nonempty family of continuous homomorphisms out of \(\Pi\) separates its elements if and only if every finite quotient of \(\Pi\) factors through the image of **one** member. No closure of the family under products is required. In particular any family of connected Galois covers with trivial intersection of the defining subgroups dominates every finite étale cover.

More generally, let \(L_i\) be closed subgroups, each subnormal by a finite chain in some open subgroup of \(\Pi\) of index at most a fixed \(h\). Then
\[
       \bigcap_i L_i=1
       \quad\Longleftrightarrow\quad
       \text{every open neighborhood of \(1\) contains some \(L_i\)}.
\]
If cofinality fails, the intersection contains a nontrivial closed characteristic subgroup of \(\Pi\).

**A single test for ramification.** For any nontrivial finite quotient \(D\) of \(\Pi\), there is a nontrivial closed characteristic subgroup \(K\) killed by **every** map of \(\Pi\) through whose image \(D\) does not factor. Take \(D=H_1(C,\mathbf F_\ell)\) for any prime \(\ell\ne\operatorname{char} k\). For any \(1\ne u\in K\) and every finite separable map \(f:C\to X\) to a smooth projective connected curve,
\[
                     f\text{ is étale}\quad\Longleftrightarrow\quad f_*(u)\ne1 .
\]
Thus all ramified maps with this source kill the same subgroup. The test depends on \(C\) and does not produce a map or bound the genus of a possible source.

[Proof](../../../Proofs/quotient_geometry/local_actions/every_separating_family_of_normal_subgroups_is_cofinal.md)
