# Proof by transporting local fields on the graph of points

[Statement](../../Theorems/quotient_geometry/compatible_monodromy_bounds_local_disagreement_along_every_path.md). We first bound the cost of all path components together, then use a reversible walk to test an individual path.

## From large monodromy to a genus bound

Suppose compatible actions have size greater than \((de)^N\). Take a component \(P\) of the normalized path of length \(1\le n\le N\) from \(A\) to \(B\), where \(A,B\) denote the appropriate endpoints. Let \(E\) be its joint normalization over \(A,B\), of degrees \(a,b\), and put \(r=\deg(P/E)\). On \(P\) the two endpoint representations agree up to conjugacy, by composing the identifications on the edges. Thus the image of \(\Pi_P\) in \(\Pi_A\times\Pi_B\) has index greater than \((de)^N\). Indeed even one factor acting on the cosets sees at least its full image order.

We claim
\[
                          b_E\le a b_A+b b_B .
\]
Otherwise lift \(E\) to its maximal intermediate étale targets of degrees \(i,j\) over \(A,B\). The right side is unchanged since \(a,b\) drop to \(a/i,b/j\). In the [self-intersection bound](../../Theorems/quotient_geometry/common_quotients_of_fundamental_groups_and_the_self_intersection_of_a_comparison.md) the integer called \(A\) there is positive. Hence the joint image index on the lifted targets is at most \(\sqrt{(a/i)(b/j)}\). Returning to the original targets and passing to \(P\) multiplies the index by at most \(ijr\), since a finite separable map has image index at most its degree. The result is at most \(rab\le (ra)(rb)\le (de)^n\), a contradiction. For the last inequality the total degrees over the two ends of the full path have product \((de)^n\).

The same proof includes the individual branch colengths \(c(E)\) on the left of the claim. Lifting endpoints étale does not change the completed fields or branch rings at the points of \(E\). If the original maps match at \(q\), every path and joint normalization [inherits this match](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md). Then
\[
 a b_A=b b_B,\qquad
 R=b_E-a b_A=\deg\operatorname{Diff}(E/A)/2,\qquad
 c(E)\ge(q-1)R.
\]
It follows that \(qR\le a b_A\).

## The probability of local disagreement

From a point \(v\) on the starting curve, choose an incident point of \(C\) with probability its local degree divided by the degree on this side. Embed its completed field uniformly over the starting field in a separable closure, and continue from the other endpoint with this embedding. For a fixed path through the points of \(C\), the choices have exactly the law obtained by using all branches of the iterated product. Indeed the completed fields form a tensor product over the successive intermediate fields. This is a finite product of separable fields. Embeddings of a factor occur with multiplicity its degree over the starting field, and the total degree at each step is the degree of that leg. Thus a point of \(P\) is counted with weight its local degree over the start divided by the total starting degree \(M\) of the full path.

On \(E\) write \(\alpha,\beta\) for the local degrees and \(\delta_A,\delta_B\) for the different exponents. The completed field of \(E\) is the compositum of the two completed endpoint fields by density and completeness. On a disagreement \(\alpha+\beta\ge3\), and
\[
                    \alpha\le 2\delta_A+\delta_B .
\]
For \(\alpha\ge2\) use \(\delta_A\ge\alpha-1\), and otherwise \(\beta\ge2\). The sum of this bound on \(E\) is at most \(4b b_B+2a b_A\) by Riemann–Hurwitz and the genus bound. With a match at \(q\) the different exponents agree, so a disagreement has \(\alpha,\beta\ge2\) and \(\alpha\le2\delta_A\). The sum is then at most \(4a b_A/q\).

Let \(p_n(v)\) be the probability of disagreement after \(n\) steps. Summing over the points of \(P\) multiplies the local degree count on \(E\) by \(r\). Summing over components and dividing by \(M\) gives
\[
       \sum_{v\in A}p_n(v)\le 2 b_A+4(M'/M)b_B,\qquad
       \sum_{v\in A}p_n(v)\le 4 b_A/q\quad\text{for a match}.
\]
Here \(M'\) is the total terminal degree. For even \(n\) it equals \(M\). For odd \(n\) from \(X\) the ratio is \(e/d\), and from \(Y\) it is \(d/e\).

## The reversible chain

For each point \(v\) use its completed field \(K_v\) with separable closure \(\Omega_v\). The labels are the copies \(L\) of completed fields in \(\Omega_v\) commensurable with \(K_v\) by finite separable extensions. Use the mark \(K_v\). For an edge from \(v\) to \(w\) through \(z\in C\), extend the two endpoint embeddings to isomorphisms \(\Omega_v,\Omega_w\to\Omega_z\). Choose these extensions independently by Haar probability on the respective absolute Galois groups. The resulting transport from \(\Omega_v\) to \(\Omega_w\) is a bijection on labels and has the inverse law on the reverse edge. Each label has finite orbit under its local Galois group, by finiteness of the compositum. The probability of failing to carry mark to mark is exactly \(p_n(v)\) above, by the uniform embedding law. The possible finite paths of labels capture every completed branch.

With \(d_v=d\) on \(X\) and \(e\) on \(Y\), take the mass
\[
             \mu(v,L)=d_v\,\frac{[K_v L:L]}{[K_v L:K_v]}.
\]
For an edge of local degrees \(i,j\) over \(v,w\), multiply the first field ratio by \(i\) and the transported ratio by \(j\). The results agree, by computing the ratios in a common finite overfield containing \(K_z\). Since the edge probabilities are \(i/d_v,j/d_w\), detailed balance follows. Only finitely many edges can change a mark, in either direction, since both maps are étale away from finitely many points.

## Passing to all paths and a finite bound

For unbounded compatible actions the estimates hold for every \(n\). The [reversible walk bound](../../Theorems/quotient_geometry/a_reversible_walk_bound_for_matching_labels_along_every_path.md) applies with \(B_n=d\sum_X p_n+e\sum_Y p_n\) bounded. The averages of the even and odd bounds give the stated sums for \(t\), and every disagreeing path has the claimed endpoint inequality. A finite list contradicting the bounds already contradicts the finite path estimates for all sufficiently large \(N\), by their explicit error tending to zero.

For a match with \(q>4(b_X+b_Y)\) the finite averages satisfy \(t_N(v)+t_N(w)\le 1-\epsilon\) for every edge. If the joint normalization is not étale on both sides, some edge has unequal completed subfields. Indeed equal subfields everywhere would give local degrees one on the joint normalization. At the disagreeing edge both original indices are at least two by equality of differents. All label transports on this edge change the mark, so the two directions contribute total conductance at least four from marks to nonmarks. The single-step sum in the walk bound gives
\[
          4\epsilon^2\le B_N/N\le 4(d b_X+e b_Y)/(qN),
\]
contrary to the choice of \(N\). This proves the size bound without passing to a limit.
