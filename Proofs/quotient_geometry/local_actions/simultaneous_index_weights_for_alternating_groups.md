# Proof of simultaneous index bounds and additivity in the positive cone

## Index weight

Give \(T\) weight one. For each other finite simple group \(S\) put
\[
 w_T(S)=\max_{L<S} w_T(L).
\]
Here the maximum is over proper subgroups including the trivial group. On a general finite group sum the weights of its composition factors. The recursion is well founded by group order and the sum is well defined and additive by Jordan–Hölder. The vanishing assertions follow by induction, including vanishing on cyclic simple groups for nonabelian \(T\). Every other admissible weight dominates this one by the same recursion.

Prove \(0\le w_T(G)-w_T(H)\le\log_n[G:H]\) by induction on \(|G|\), assuming \(H<G\). For a nontrivial proper normal subgroup \(N\) add the inequalities for \(H\cap N\le N\) and \(HN/N\le G/N\), using multiplicativity of their indices. For \(G=T\) this is the defining property of \(n\).

For every other simple \(G\) choose a proper subgroup \(L\) attaining the maximum. Monotonicity for \(H\le G\) follows from the definition. By induction inside \(H\) and \(L\),
\[
 w_T(G)-w_T(H)
 \le w_T(L)-w_T(L\cap H)
 \le\log_n[L:L\cap H]
 \le\log_n[G:H].
\]
This completes the proof. A proper subgroup of \(A_n\) has index at least \(n\) by simplicity and the order bound \((n-1)!<n!/2\). Its point stabilizer attains the minimum.

[Statement](../../../Theorems/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#index-weight)

## Stable degree

Two legs of a self-span have equal degree by Hurwitz. A minimum exists by well ordering, and joint normalization preserves the vector and can only reduce the degree. Reversal gives \(d_X(-v)=d_X(v)\), while the diagonal gives \(d_X(0)=1\). Taking any component of the fibre product gives
\[
 d_X(v+v')\le d_X(v)d_X(v')
\]
by [componentwise additivity](composition_factors_give_an_etale_commensurability_invariant.md). Subadditivity gives the limit and the infimum. It also gives the triangle inequality for the limit, and taking subsequences gives integral homogeneity.

Each leg \(f\) of degree \(d\) satisfies \(0\le w_T(c(f))\le\log_{n_T}d\) by the [index inequality](#index-weight) for its sheet stabilizer. The difference of two numbers in this interval has absolute value at most its length. Applying this to \(mv\) and dividing by \(m\) proves the bound. For any nonzero vector take a simple \(T\) of largest order in its support. Every other simple in that support has weight zero, including any nonisomorphic simple of the same order, by the subgroup recursion. Thus the bound detects the coefficient of \(T\).

Extend to rational combinations by homogeneity. On each finite-dimensional rational span the triangle inequality bounds the norm above by a weighted sum of absolute coordinates in a rational basis. This gives a unique continuous extension to its real span. The extensions agree on overlaps by working in the sum of any two spans. The weight inequalities persist by continuity and still separate all nonzero real vectors, which have finite support.

Composing a self-span on one endpoint with a fixed connecting span and its reverse adds zero to the vector and costs a factor at most \(de\) in the degree. The same holds in the reverse direction, so the stable norms agree.

For \(T=A_{2q}\), one has \(w_T(v_q)=1\). The [explicit return](alternating_reverse_monodromy_of_roquette_self_covers.md#alternating-monodromy) realizes \(v_q\) in degree \(2q\). Submultiplicativity and the matching lower bound prove the exact formula. The same transport gives the stated two-sided estimates.

[Statement](../../../Theorems/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#stable-degree)

## Simultaneous weights

Give \(A_d\) the prescribed weight for \(d\ge5\). For any other simple \(S\) put \(W(S)=\max_{L<S}W(L)\) over proper subgroups, and sum over composition factors on general groups. This is well defined by recursion on order and vanishes on solvable groups.

### Arithmetic of the target function

For positive integers \(u,v\) we have
\[
 0\le F(u+v)-F(u)-F(v)\le\log(u+v),\qquad
 F(uv)\ge vF(u)+F(v).
\]
Indeed \(F(d)=\lfloor d/m\rfloor\log m+\sum_{j\ge1}\lfloor d/(mp^j)\rfloor\log p\). Each floor contributes at most one carry, giving the first assertion. For the second, \(u<m\) is immediate. Otherwise put \(h=\lfloor u/m\rfloor\). Then \(F(uv)\ge F(mhv)\) and \((h!)^v v!\mid(hv)!\) by counting partitions into equal blocks. Thus \(F(uv)-vF(u)\ge v_p(v!)\log p\ge F(v)\). For the last step use \(\lfloor v/p\rfloor\ge(m/p)\lfloor v/m\rfloor\) and \((m/p)\log p\ge\log m+(\log p)/(p-1)\). Also
\[
 F(d)\le (d/m)(\log m+(\log p)/(p-1))<d/10
\]
since \(m\ge50\) and \((\log p)/(p-1)\le(\log 5)/4\).

### Permutation bound

We claim \(W(P)\le F(d)\) for every \(P\le S_d\). Induct lexicographically on \((|P|,d)\). For simple alternating groups use their minimum permutation degree, and for other simple groups use a maximizing proper subgroup. Intransitive actions reduce to an orbit and the kernel acting on its complement. For blocks of size \(u\) and number \(v\), the action on the blocks has weight at most \(F(v)\), and filtering the kernel by fixing successive blocks pointwise gives weight at most \(vF(u)\). The inequalities above handle both cases.

Suppose \(P\) is primitive and nonsimple. A minimal normal subgroup \(N=T^k\) is transitive. If \(T\) is abelian, \(P/N\) is a quotient of a point stabilizer, so the induction at degree \(d-1\) suffices. Otherwise put \(t\) equal to the minimum faithful degree of \(T\). The centralizer \(C=C_P(N)\) is either trivial or regular. Indeed it acts freely, and is transitive if nontrivial by primitivity. In the latter case \(N\) also acts regularly and \(C\simeq N\) by the left and right regular actions.

If \(C=1\) then \(d\ge kt\), by additivity of minimum degree on direct products of nonabelian simple groups. Here is a direct argument. Project a point stabilizer in \(N\) onto the coordinates on which it is surjective, say \(s\) of them. This projection is a product of diagonals on disjoint blocks, by successive applications of Goursat's lemma. It has no common nontrivial quotient with the projection onto the other coordinates, which is a subgroup of a product of groups smaller than \(T\). Hence the stabilizer splits across these two projections. No diagonal block is a singleton by faithfulness. A block of size \(j\ge2\) costs index \(|T|^{j-1}\ge jt\), since \(|T|\ge2t\). Each remaining coordinate costs at least \(t\) in the product index. Multiplying gives at least \(kt\). If \(C\ne1\) the stronger \(d=|T|^k\ge2kt\) follows directly.

Conjugation embeds \(P/(NC)\) in \(\operatorname{Out}(T)^k\rtimes S_k\). By [Schreier's theorem](https://publications.rwth-aachen.de/record/853660/files/853660.pdf) the outer groups are solvable. Thus \(W(P)\le kW(T)+F(k)\) for trivial \(C\) and at most \(2kW(T)+F(k)\) otherwise. Use \(W(T)\le F(t)\) by induction and the product inequality. This proves the claim.

### Subgroup indices

Induct on \(|G|\). For nonsimple \(G\) use the normal subgroup and quotient argument of the [single-group bound](#index-weight). For other simple groups than the prescribed alternating groups use the same maximizing subgroup and its intersection with \(H\). For \(G=A_d\), monotonicity follows from the permutation bound. It suffices to check the upper bound for maximal proper \(H\) since all further inclusions use smaller groups. We may assume \(d\ge m\).

* If \(H\) is intransitive it is a subset stabilizer by maximality, of index \(\binom d j\). It contains \(A_j\times A_{d-j}\) with solvable quotient, interpreting the small degrees as weight zero. The first arithmetic inequality gives \(F(d)-W(H)\le\log d\le\log\binom d j\).
* If \(H\) preserves a partition into \(v\) blocks of size \(u\), \(u,v\ge2\), its index is at least the number of such partitions, since their symmetric stabilizer contains an odd permutation. Independently repartitioning disjoint pairs of blocks gives at least \((\binom{2u}u/2)^{\lfloor v/2\rfloor}\ge2^{d/6}\) partitions. The logarithm exceeds \(d/10\).
* For primitive \(H\) the [Bochert bound](https://www.renyi.hu/~maroti/primitive.pdf) gives \([A_d:H]\ge\lfloor(d+1)/2\rfloor!/2\), again more than \(\exp(d/10)\).

At \(d=mp^j\) the floor sum jumps by \(\log m+j\log p=\log d\), as required.

[Statement](../../../Theorems/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#simultaneous-weights)

## Additivity

Every additive weight \(W\) satisfying \(0\le W(G)-W(H)\le\log[G:H]\) on subgroup inclusions gives \(|W(v)|\le \log d_X(v)\). Apply the interval bound to each leg and subtract. It passes to the [stable norm](#stable-degree) by homogeneity.

The [simultaneous weights](#simultaneous-weights) with threshold \(2p^b\) evaluate to \(\log(2p^a)\) on \(v_{p^a}\) for \(a\ge b\), and zero for \(2\le a<b\). This proves the tail estimates. With \(b=2\) and nonnegative coefficients we obtain the product lower bound. For the upper bound repeat each return on its own endpoint before transporting by the chosen span and its reverse, then take any component of the composition on \(X\). These fixed transport costs disappear on taking stable norms. Continuity on finite-dimensional spans gives the real formulas.

### The exceptional degree-ten action

Give \(A_5\) weight \(\log(5/3)\) and \(A_6\) weight \(\log10\). Extend to all other simple groups by the maximum over proper subgroups and to arbitrary finite groups by adding over composition factors, as in the [index proof](#index-weight). This extension has the required interval property once it is checked on proper subgroups of the two prescribed groups.

For \(A_5\) this follows from minimum index five. In \(A_6\) only subgroups of index less than ten need checking for the upper bound. Index seven does not divide the order. At indices eight and nine the orders \(45,40\) force a normal Sylow five-subgroup, whose normalizer in \(A_6\) has order ten. Index six gives \(A_5\) by the faithful coset action, and \(\log10-\log(5/3)=\log6\). For monotonicity every proper subgroup of \(A_6\) has order at most sixty, hence weight at most \(\log(5/3)\).

This weight vanishes on solvable groups and takes value \(\log10\) on the Bolza vector. The actual degree-ten return attains the bound.

[Statement](../../../Theorems/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#additivity)
