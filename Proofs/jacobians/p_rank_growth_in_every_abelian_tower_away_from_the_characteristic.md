# Summing characters along a tower

[Statement](../../Theorems/jacobians/p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md)

Use [finite character supports and generic rank](../../Theorems/jacobians/cohomology_of_all_finite_character_twists_at_finitely_many_primes.md). Shapiro identifies \(e_U(V)\) with \(e_\Pi(V\otimes k[G])\). The composition factors of the regular module of the finite abelian group \(G\) are the characters of \(G^\vee\), each repeated \(|G_p|\) times. This gives the formula by additivity, including the asserted \(p\)-rank formula when \(G\) is a \(p\)-group.

For the lower bound partition \(G^\vee\) into translates of \(G^\vee[N]\). The exceptional set \(e_\Pi(V\otimes\chi)<t\) is covered on this support by finitely many abelian translates of dimension at most \(t-1\). Each meets each part in at most \(N^{2(t-1)}\) points by taking differences. Use \(e_\Pi(V\otimes\chi)\ge-\dim V\) there and take the largest constant over the finite range of \(t\).

## Exact polynomial on a fixed tower

Let \(D\) be the union of the level character groups. It is isomorphic to \((\mathbf Q_\ell/\mathbf Z_\ell)^h\), with \(D[\ell^m]\) exactly the group at level \(m\). The closure \(B\) is connected by divisibility and has \(2\dim B\ge h\) by counting torsion. Off finitely many proper abelian translates in \(B\) the value is \(r_V(B)\), and on all of \(D\) we have the finite indicator formula.

Intersecting one translate with \(D\) gives the empty set or a coset of a subgroup \(H\) of \(D\). By duality, \(H^\vee\) as a compact group is a quotient of \(\mathbf Z_\ell^h\), hence a free module of rank \(j\le h\) plus a finite group of order \(c\). Thus the number of points of that coset killed by \(\ell^m\) is \(c\ell^{jm}\) for large \(m\), once \(m\) also kills one representative. If \(j=h\) the quotient map has zero kernel and \(H=D\). This cannot happen for a proper translate in \(B\). Summing gives the polynomial and its leading coefficient. The finite list for all primes follows by testing \(r_V(B)<t\) for the finitely many possible thresholds, since containing \(D\) is equivalent to containing \(B\).

This counting argument is related to [Kionke, §7 on abelian towers](https://arxiv.org/pdf/1811.00356). Here the character group lies in an abelian variety and the ranks being counted come from iterated Frobenius.

## Varying the exponent and comparing the two characteristics of towers

For \(B[N]\) it suffices by additivity to take \(V\) defined over a finite field. The fixed open in the generic rank proof has complement \(Z\) of dimension at most \(\dim B-1\). On \(B[N]\), multiplication by the coefficient field size permutes the points in orbits of length at most \(\varphi(N)\le N\). At most \(N\cdot |Z\cap B[N]|\) points have an orbit hitting \(Z\). This is \(O(N^{2\dim B-1})\) by the [torsion point count](torsion/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). Everywhere else the value equals the maximum. All values are bounded for fixed \(V\), proving the estimate. For trivial coefficients and the full Jacobian compare [Yang, Lemma 3.1](https://www.kurims.kyoto-u.ac.jp/~yuyang/papersandpreprints/PAGC.pdf).

On the \(p\)-tower use the [formal character calculation](../../Theorems/cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md). Transport under the ground-field Frobenius carries the formal character to its analogue on each twist, since its transition series have prime-field coefficients. Thus the kernel dimension per sheet tends to \(b\) less the generic rank of the \(a\)-fold pullback on \(B\). The genus per sheet tends to \(b\). For \(a\ge b\) this generic rank has stabilized at \(r_{\mathbf1}(B)\), as claimed.
