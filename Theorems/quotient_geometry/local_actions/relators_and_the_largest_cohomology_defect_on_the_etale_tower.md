# Relators and the largest cohomology defect on the étale tower

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Write \(P=\pi_1(X)\), \(b=g-1\), \(\gamma=\dim H^1(P,\mathbf F_p)\). For nonzero continuous finite-dimensional discrete \(k\)-representations put
\[
 d_P(V)=b\dim V+h^0(P,V)-h^1(P,V), \qquad
 B_X=\sup_V\frac{d_P(V)}{\dim V}.
\]
It suffices to take simple modules. In the [additive presentation](../../cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md) with \(R=\operatorname{LC}(P,k)\), let \(N\) be the limit of first coherent cohomology under pullback.

* \(g-\gamma\le B_X\le\max(b,g-\gamma)\). For every \(a\ge1\) the least \(j\) admitting a \(P\)-equivariant embedding \(N^{\oplus a}\hookrightarrow R^j\) equals \(\lceil a B_X\rceil\).
* \(P\) needs \(2g\) generators. For **any** \(u\)-element topological generating list the minimum number of profinite relators is
\[
                    u-g+\lceil B_X\rceil .
\]
Write \(r_X=g+\lceil B_X\rceil\) for the value on \(2g\) generators. Thus the deficiency is \(g-\lceil B_X\rceil\).
* For any epimorphism from the profinite completion of the genus-\(g\) surface group to \(P\), including specialization from a smooth lift, the minimum number of normal generators of its kernel is
\[
                 \max\{2g-\gamma,\ r_X-1\}.
\]

## A bound that persists on every further cover

For **every** connected finite étale \(Y\to X\),
\[
 \frac{g_Y-\gamma_Y}{g_Y-1}\ \le\
 \frac{B_Y}{g_Y-1}\ \le\ \frac{B_X}{g-1}.
\]
The right inequality is equality for covers with \(p\)-group monodromy. The common value of the two limits
\[
  \mathcal B(X)=
  \lim_{Y/X}\frac{B_Y}{g_Y-1}
  =\lim_{Y/X}\frac{r_Y-g_Y}{g_Y-1}
  \quad\in[0,1]
\]
is unchanged by passing to any connected finite étale cover. The limits are over the directed system of all pointed covers. The first is an infimum, unchanged if computed only at degrees prime to \(p\).

One presentation at any one level with at least two more generators than relators would therefore certify \(\mathcal B(X)<1\) and a positive linear lower bound on \(p\)-rank throughout its refinements. Conversely \(\mathcal B(X)<1\) forces such a presentation. The formula gives neither a general algorithm to construct minimal presentations nor a pair with different values.

[Proof](../../../Proofs/quotient_geometry/local_actions/relators_and_the_largest_cohomology_defect_on_the_etale_tower.md) · [Normal generators](normal_generators_and_equivariant_first_cohomology.md)
