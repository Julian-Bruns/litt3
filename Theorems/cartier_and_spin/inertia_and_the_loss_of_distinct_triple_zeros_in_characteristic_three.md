# Inertia and the loss of distinct triple zeros in characteristic three

Use smooth projective connected curves over an algebraically closed field of characteristic three. Let \(C\to U\) be finite Galois with group \(G\). Write \(b=g_C-1\). Let \(G\) act on any finite stable set of distinct [rational exact classes](tango_pairs_and_five_term_relations_in_characteristic_three.md) \(\alpha_i\) on \(C\), with reduced remainders \(R_i\) of degrees \(r_i\). Put \(h_{ij}=\alpha_i-\alpha_j=d\log(\alpha_i/\alpha_j)\) for \(i\ne j\).

## A bound for each orbit of pairs

At a point \(P\) above \(x\) let \(I\) be the inertia, \(e_x=|I|\), \(s_i=R_i(P)\). For \(H\subset I\) let \(\Delta_H\) be the different exponent for \(C\to C/H\) at \(P\).

* For \(H_i\) fixing \(i\) in \(I\), one must have \(s_i\equiv\Delta_{H_i}\) or \(\Delta_{H_i}+|H_i|\pmod3\).
* Bound \(\nu=\operatorname{ord}_P h_{ij}\) as follows. If \(s_i\ne s_j\) then \(\nu=-1\). Otherwise \(\nu\ge0\), \(\nu\equiv s_i\bmod3\). For \(H=H_i\cap H_j\) require
  \[
               \nu=\Delta_H+|H|a,\qquad a\ge-1 .
  \]
  If an element of \(I\) exchanges \(i,j\), require \(a\) even and nonnegative.
* For every wild inertia element taking \(i\) to \(j\) with \(\operatorname{ord}_P(gz-z)=m+1\) in a uniformizer, require \(\nu\ge m-1\), with equality exactly if \(m(m+1+s_i)\ne0\bmod3\).

Use the smallest allowed \(\nu\) to define \(w_x(i,j)=(\nu+s_i+s_j)/3\). An empty set of orders excludes the configuration. For every orbit \(\Pi\) of ordered pairs of distinct indices,
\[
 \sum_{x\ {\rm branched}}\frac{1}{e_x}
      \operatorname{avg}_{(i,j)\in\Pi} w_x(i,j)
                 \ \le\ \frac{2b+r_i+r_j}{3|G|}.
\]
The right hand side is constant on the orbit. If both classes are Tango and \(b>0\), the [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) of **each** difference in the orbit is at most
\[
 \frac23-\frac{|G|}{b}\sum_{x\ {\rm branched}}\frac1{e_x}
                 \operatorname{avg}_\Pi (w_x-1)_+ .
\]
In particular a wild element of jump at least five cannot take one member of a maximizing pair to the other at any point.

## Stabilizers at equality

Suppose a nonzero regular Cartier-fixed form on \(C\) has every zero of order three. For every subgroup \(H\subset I\) fixing the form, one of the following holds.

* \(H\) is tame of order \(1,2\) or \(4\).
* Its wild part has order three, lower jump two, and \(|H|\) is \(3,6\) or \(12\). The descended form has a simple pole.

For the full ordered-pair stabilizer in inertia, if the pair can be exchanged there, only orders \(1,4\) are possible.

[Proof](../../Proofs/cartier_and_spin/inertia_and_the_loss_of_distinct_triple_zeros_in_characteristic_three.md)
