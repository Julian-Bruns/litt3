# A reversible walk bound for matching labels along every path

At each vertex \(v\) of a graph fix a set \(L_v\) of labels and one mark \(o_v\in L_v\). A step chooses a neighbouring vertex \(w\) and a bijection \(L_v\to L_w\) with law depending on \(v\), independent of the current label. Let \(P\) be the resulting chain on labelled vertices. Assume it has finite transition supports and is reversible for positive masses \(\mu(v,i)\). Put \(O=\{(v,o_v)\}\) and assume only finitely many transitions cross between \(O\) and its complement.

Write \(p_n(v)\) for the probability of missing the terminal mark after \(n\) steps from \((v,o_v)\). For \(N\ge1\) set
\[
 t_N(v)=\frac1N\sum_{n<N}p_n(v),\qquad
 B_N=\sum_v\mu(v,o_v)p_N(v).
\]
For a transition from \((v,i)\) to \((w,j)\) its conductance is \(\mu(v,i)P((v,i),(w,j))\).

* On any path of positive conductances \(c_1,\ldots,c_r\) carrying the initial mark at \(v\) to a **different** label from the mark at \(w\),
  \[
             t_N(v)+t_N(w)\ge 1-\sqrt{(B_N/N)\sum_{j=1}^r c_j^{-1}} .
  \]
* If \(B_N=o(N)\) along a subsequence, any pointwise cluster limit \(t\) of the corresponding averages satisfies \(t(v)+t(w)\ge1\) on **every** such path. The path can start and end at the same vertex. Upper bounds on sums of \(t_N\) over any set of vertices pass to \(t\).
* At a single step the total conductance from marked to unmarked states, weighted for each edge by \((1-t_N(v)-t_N(w))_+^2\), is at most \(B_N/N\).

Thus all paths between vertices with \(t<1/2\) must respect the marks, including paths through other vertices.

[Proof](../../Proofs/quotient_geometry/a_reversible_walk_bound_for_matching_labels_along_every_path.md) · [Application to completed local fields](compatible_monodromy_bounds_local_disagreement_along_every_path.md)
