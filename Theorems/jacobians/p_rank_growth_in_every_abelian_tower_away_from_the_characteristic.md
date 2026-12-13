# Exact \(p\)-rank growth in every abelian tower away from the characteristic

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Put \(\Pi=\pi_1(X)\), \(b=g-1\). Take a nonzero finite-dimensional continuous discrete \(k\)-representation \(V\) of \(\Pi\). Write
\[
 e_U(V)=\dim H^1_{\rm cont}(U,V)-\dim V^U
\]
for an open subgroup \(U\). For trivial rank-one coefficients this is the \(p\)-rank of the corresponding curve minus one.

**Finite levels.** If \(\Pi/U=G\) is finite abelian and \(G_p\) its \(p\)-part, then
\[
 e_U(V)=|G_p|\sum_{\chi\in G^\vee}e_\Pi(V\otimes\chi),\qquad G^\vee=\operatorname{Hom}(G,k^\times).
\]
For any fixed finite prime support the [character formula](cohomology_of_all_finite_character_twists_at_finitely_many_primes.md) evaluates this using just the orders of intersections of \(G^\vee\) with a fixed finite collection of cosets in \(J=\operatorname{Pic}^0(X)\). For every \(1\le t\le b\dim V\) and integer \(N\ge1\),
\[
 \frac{e_U(V)}{|G|}\ \ge\ t-\frac{C N^{2(t-1)}}{|G^\vee[N]|}.
\]
The constant depends only on \(X,V\) and the prime support.

**Towers.** Fix any continuous surjection \(\psi:\Pi\to\mathbf Z_\ell^h\), with \(\ell\ne p\), \(h\ge1\), and write \(U_m\) for its kernel modulo \(\ell^m\). Then for all sufficiently large \(m\),
\[
 e_{U_m}(V)=P(\ell^m),\qquad P\in\mathbf Z[z],\qquad \deg P=h.
\]
Let \(B\subset J\) be the Zariski closure of the union of the character groups of the levels. The leading coefficient is the [generic rank](cohomology_of_all_finite_character_twists_at_finitely_many_primes.md) \(r_V(B)\), between \(\min(\dim B,b\dim V)\) and \(b\dim V\), with \(2\dim B\ge h\). For all primes at once the leading coefficient is determined by containment of the character group in a fixed finite list of abelian subvarieties. This is a finite list of tests for exact directions. It does not bound the precision needed for an arbitrary \(\ell\)-adic input or the onset of the polynomial.

In particular, writing \(\gamma_m\) for the \(p\)-rank at level \(m\), in every one-dimensional tower
\[
 \gamma_m=r\ell^m+c\quad(m\gg0),\qquad 1\le r\le g-1,\qquad r,c\in\mathbf Z .
\]
In every rank \(h\ge 2g-3\) the leading coefficient for \(\gamma_m\) is \(g-1\).

**Varying primes.** For any fixed positive-dimensional \(B\subseteq J\), on the levels with character group \(B[N]\) and degree \(N^{2\dim B}\) the normalized value \(e_U(V)/[\Pi:U]\) is \(r_V(B)+O_{X,V,B}(1/N)\) as \(N\to\infty\) through all integers prime to \(p\).

**Comparison with Cartier.** For a \(\mathbf Z_p^j\)-tower with levels \(Y_m\), let \(B\) be the Zariski closure of its [formal character group](../cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md), transported to \(J\). Then
\[
 \lim_{m\to\infty}\frac{\operatorname{rank} C^a_{Y_m}}{[Y_m:X]}=r_{\mathbf 1}(B)
 \qquad(a\ge b).
\]
Here \(a\) is fixed before \(m\) grows. The \(p\)-rank on this \(p\)-tower itself is instead \(1+(\gamma_X-1)[Y_m:X]\).

All statements apply anew after every finite étale change of \(X\).

[Proof](../../Proofs/jacobians/p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md)
