# Proof by the energy of the averaged return probabilities

[Statement](../../Theorems/quotient_geometry/a_reversible_walk_bound_for_matching_labels_along_every_path.md).

Let \(F=N^{-1}\sum_{n<N}P^n\mathbf1_O\). At each vertex its values sum to one over the labels, since every step transports labels bijectively and its law is independent of the label. In particular \(F(v,o_v)=1-t_N(v)\), and \(F(v,i)\le t_N(v)\) for \(i\ne o_v\).

Write \(c(a,b)=\mu(a)P(a,b)\) for states \(a,b\). Reversibility gives
\[
 \frac12\sum_{a,b}c(a,b)(F(a)-F(b))^2
  =\frac1N\sum_a\mu(a) F(a)(\mathbf1_O-P^N\mathbf1_O)(a)
  \le \frac{B_N}{N}.
\]
Even for infinite \(O\), all sums have finite support. Only a finite neighbourhood of the crossing edges can enter. The inequality discards nonpositive terms outside \(O\) and uses \(F\le1\) on \(O\).

Erase loops of the **labelled** path, so each remaining undirected edge occurs only once. The endpoint difference is at least \(1-t_N(v)-t_N(w)\). Cauchy–Schwarz with the conductances proves the path bound. Keeping all crossing edges at once gives the single-step sum, since each undirected edge is counted with its full conductance in the energy. Finally take a cluster limit in the compact product \([0,1]^{\{\text{vertices}\}}\), testing any sum bound on its finite subsums.
