# Proof of iterated alternating monodromy by switching branch points

## Two level test

Identify the fibres of each step by étale paths, so the monodromy \(P\) of the tower is a subgroup of \(W_m\). The stabilizer of each vertex induces the full monodromy of the subtower above that vertex, by the subgroup description of connected covers.

### The two-level alternative

For height two the kernel \(K\) of \(P\to T\) lies in \(T^n\). The projection of \(K\) to each factor is normal in \(T\) by the vertex stabilizer property. It is nontrivial since otherwise the action there would factor through a point stabilizer in \(T\), of order less than \(|T|\). Hence \(K\) is subdirect. A subdirect product of copies of a nonabelian simple group is a product of diagonals on disjoint blocks, allowing automorphisms on the coordinates. This follows by adding one factor at a time by Goursat's lemma, since a simple quotient of a direct product factors through one coordinate. The blocks form an invariant partition, so either \(K=T^n\) or it is one diagonal.

In the latter case identify \(K\) with \(T\) by projection at a selected vertex. Conjugation on \(K\) maps \(P\) to \(\operatorname{Aut}(T)\). Its image is inner, since \(P/K=T\) and [Schreier's theorem](https://publications.rwth-aachen.de/record/853660/files/853660.pdf) gives solvable outer group. This supplies a surjection \(P\to T\) whose restriction to the vertex stabilizer agrees with its local action, by conjugation on the selected coordinate and triviality of the center. Composing with the given degree-\(n\) action produces a connected cover downstairs with exactly the required pullback.

### Induction

Suppose \(m\ge3\) and \(P\to W_{m-1}\) is onto by induction. A leaf stabilizer of \(W_r\) has no quotient \(T\). Indeed, at the root it is a semidirect product with top group \(T_1\), a point stabilizer, and kernel the product of a leaf stabilizer of \(W_{r-1}\) with \(n-1\) copies of \(W_{r-1}\). In a surjection to \(T\) the image of the kernel would be all of \(T\). Only one factor could supply it, impossible by induction for the distinguished factor and by transitivity of \(T_1\) on the other factors. The assertion starts at \(r=1\).

Thus \(K=\ker(P\to W_{m-1})\) again projects onto each bottom factor. Its diagonal blocks are invariant under \(W_{m-1}\). Any nonsingleton block would contain two siblings, since if it contains leaves with distinct parents one may move the first leaf within its siblings while fixing the second. Yet the stabilizer of a parent of those leaves acts on the last two levels below it as \(W_2\). The image of \(K\) there is normal in \(W_2\), contained in \(T^n\) and surjective in every coordinate. Normality under \(T^n\) makes it the whole product. This excludes every sibling identification, and proves \(P=W_m\).

For differing groups, write \(S\) for the group at the first level of a consecutive pair and \(T\) for that at the second. In the two-level argument the kernel now lies in \(T^{\deg(S)}\), the point stabilizer in \(S\) has order less than \(|T|\), and the top quotient \(S\) is still perfect. In the induction the leaf stabilizer argument excludes a quotient isomorphic to the next group by the same strict order inequality at each ancestor. All off-path factors at each fixed parent are still permuted transitively. The argument with siblings uses only the full group of the last two levels.

### Index bound

The bottom product \(T^{n^{m-1}}\) is a minimal normal subgroup of \(W_m\) by transitivity and simplicity. Its centralizer is trivial, as centralizing it forces each coordinate fixed and then each component central. Every nontrivial normal subgroup contains it. Induction on the quotient proves the normal subgroup assertion.

The coset action of a subgroup of index \(e\) therefore has faithful image \(W_j\) for some \(j\). For \(j>0\) its bottom product needs at least \(n\cdot n^{j-1}\) letters by additivity of minimum permutation degree on products of nonabelian simple groups. For the direct argument, see the [permutation bound](simultaneous_index_weights_for_alternating_groups.md#permutation-bound) on a transitive orbit, applied to the factors active there. Sum over orbits, noting that each factor acts nontrivially somewhere. Thus \(n^j\le e\).

[Statement](../../../Theorems/quotient_geometry/local_actions/switching_branch_points_gives_full_wreath_monodromy.md#two-level-test)

## Switched chains

Use [alternating monodromy](alternating_reverse_monodromy_of_roquette_self_covers.md#alternating-monodromy) or the [degree-ten calculation](alternating_reverse_monodromy_of_roquette_self_covers.md#degree-ten). Both actions are doubly transitive. The [chain result](alternating_reverse_monodromy_of_roquette_self_covers.md#iteration) gives joint minimality, connectedness and solvability on the left. The automorphisms induce \(\operatorname{PGL}_2(\mathbf F_q)\) on the Weierstrass points, permitting the stated choice.

### The lift on one step

In the standard coordinates for \(R\leftarrow C\to R'\) we have
\[
 z^2=x,\qquad w=y/z,\qquad 2V^q-V=z^q y,\qquad
 X=c^2(x+2\lambda V),\qquad Y=c(y+\lambda z^q).
\]
The involution \(\sigma\) negating \(z,y\) and fixing \(w,V\) lifts hyperelliptic inversion on both ends.

* It fixes every point above right infinity. On the double \(w^2=z^{2q-2}-1\) the two infinities are fixed, since \(w/z^{q-1}\) is unchanged. Above each, the additive étale degree-\(q\) cover acts regularly by translations of \(V\). The involution commutes with these, so acts as a translation of order dividing two and hence trivially. The infinity fibres agree.
* Above **each** finite right Weierstrass point there is a fixed point lying over left zero. At \(z=0\) the two choices of \(w\) satisfy \(w^2=-1\), and the \(q\) choices for \(V\) give the \(q\) distinct values \(X=2c^2\lambda V\) with \(Y=0\). All these points are fixed.

### Two steps cannot descend

Write the adjacent returns as \(R_0\leftarrow C_1\to R_1\leftarrow C_2\to R_2\) and put \(D=C_1\times_{R_1} C_2\). The pair of involutions acts on \(D\) since hyperelliptic inversion is central. On a fibre of \(D\to C_2\) over a fixed point as in the second bullet, every sheet is fixed by the first bullet and the choice at the junction.

If \(D\to C_2\) descended from a degree-\(n\) cover \(E\to R_2\), its lift of the involution would descend as well. Indeed the sheet monodromy over \(C_2\) contains the full \(T\), by disjointness of the first simple closure and the second solvable leg over \(R_1\).

Let \(G=\pi_1(R_2)\) and \(H=\pi_1(C_2)\) at a fixed point as in the second bullet, so both groups carry the involution compatibly. For the representation \(\rho:G\to S_n\) of \(E\), the restriction to \(H\) has image \(T\). The core \(N\) of \(H\) in \(G\) has quotient \(T\), with \(H/N=T_1\) smaller than \(T\). Thus \(\rho(N)=T\) by simplicity. The intertwining permutation between \(\rho\) and its transform on \(H\) therefore intertwines them on all of \(G\). For any element of \(G\), the two candidate actions induce the same conjugation on \(\rho(N)\) and the centralizer of a doubly transitive nonregular group is trivial. The permutation gives a lift on \(E\) with the specified pullback. Its square is the identity by surjectivity of the base change.

The descended involution fixes all \(n\) sheets above each of the \(q\) finite Weierstrass points of \(R_2\). But \(E\) is connected and \(g(E)=1+q(q-3)\). The involution is nontrivial, and Hurwitz gives at most \(2g(E)+2<2q^2\) fixed points, a contradiction.

### All heights

Read the product from the right, adjoining one edge at a time. Any consecutive two steps are a base change of the two-step cover just treated along the product already on the right. That base change has solvable monodromy over the junction. The two-step group is \(W_2(T)\) by the [two-level alternative](#two-level-test), and is perfect. Its Galois closure therefore stays disjoint from the solvable closure. Every two-step group remains full, giving \(W_m(T)\) by the same theorem.

[Statement](../../../Theorems/quotient_geometry/local_actions/switching_branch_points_gives_full_wreath_monodromy.md#switched-chains)
