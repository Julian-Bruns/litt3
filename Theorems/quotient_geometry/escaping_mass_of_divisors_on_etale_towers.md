# Escaping mass of divisors on étale towers

Let \(k\) be an algebraic closure of a finite field. Use smooth projective geometrically connected curves of genus at least two and write \(b_Y=g_Y-1\). Fix the following data.

* A nonempty class \(\mathcal G\) of finite groups closed under subgroups, quotients and extensions.
* For every curve \(Y\) over a finite subfield \(F\) of \(k\), a collection \(\mathcal D(Y/F)\) of effective \(F\)-divisors, preserved by finite extension of constants and finite étale pullback. Suppose \(\deg D/b_Y\) is uniformly bounded.

For \(X/k\) define
\[
 e_{\mathcal G}(\mathcal D;X)=
 \sup_{B\to X,\,F}\ \lim_{R\to\infty}\
 \sup_{\pi:Y\to B,\,D\in\mathcal D(Y/F)}
 \frac{1}{b_Y}
 \sum_{\substack{P\in Y(k)\\ [F(\pi P):F]>R}}\operatorname{mult}_P D .
\]
The outer choice is **one arbitrary finite étale cover** and a finite field of definition of that cover and its endpoints. Inside the limit the maps are finite étale over \(F\) with geometric monodromy in \(\mathcal G\). Empty suprema have value zero. The limit exists by monotonicity. It deletes every fixed finite set on \(B\), in the sense that the degree cutoffs are cofinal among such sets.

**Invariance.** Curves with a common finite étale cover have the same value.

**Lower bound from correspondences.** Suppose a finite connected collection of finite étale spans satisfies the [spreading theorem](uniformly_small_fibre_intersections_from_one_infinite_return.md), with all leg monodromies in \(\mathcal G\). For any vertex \(X\) of this collection and any \(D\in\mathcal D(W/F_0)\), one has
\[
                    e_{\mathcal G}(\mathcal D;X)\ge \deg D/b_W
\]
provided \(W\) has a common finite étale cover with a vertex by legs of monodromy in \(\mathcal G\). Only this lower bound requires the correspondences. The invariance applies to **unrestricted** finite étale spans.

[Proof](../../Proofs/quotient_geometry/escaping_mass_of_divisors_on_etale_towers.md)
