# Simultaneous index bounds and additivity in the positive cone

## Index weight

Fix any finite simple group \(T\), and let \(n\) be the smallest index of a proper subgroup of \(T\). There is a least nonnegative integer weight \(w_T\) on finite groups, additive on short exact sequences, monotone under subgroups, with \(w_T(T)=1\). It satisfies, for **every** \(H\le G\),
\[
 n^{w_T(G)-w_T(H)}\le [G:H].
\]
The weight is zero on all groups of order less than \(|T|\), and on all solvable groups when \(T\) is nonabelian. No classification of finite simple groups is needed.

In particular for \(T=A_n,\ n\ge5\), the action on \(n\) letters attains the inequality. The coefficient of \([T]\) in a Jordan–Hölder vector alone need not be monotone under subgroups, as \(A_n\subset A_{n+1}\) shows.

[Proof](../../../Proofs/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#index-weight)

## Stable degree

For a smooth projective connected hyperbolic curve \(X\) over an algebraically closed field, let \(\Lambda(X)\) be its [group of signed composition factors](composition_factors_give_an_etale_commensurability_invariant.md). For \(v\in\Lambda(X)\), write \(d_X(v)\) for the least degree on either side of a self-span realizing \(v\). Then
\[
 \|v\|_X=\lim_{m\to\infty}\frac{\log d_X(mv)}m
        =\inf_{m\ge1}\frac{\log d_X(mv)}m
\]
is a norm, extending to \(\Lambda(X)\otimes_{\mathbf Z}\mathbf R\). Actual common finite étale legs identify both the groups and their norms.

For each simple \(T\) of minimum proper subgroup index \(n_T\), use the [additive weight](#index-weight) as a linear functional on signed vectors. Then
\[
 \log d_X(v)\ \ge\ \|v\|_X\ \ge\ |w_T(v)|\log n_T.
\]
Every nonzero integral vector has norm at least \(\log 2\).

In particular, for \(q=p^a,\ p\ge5,\ a\ge2\), the [Roquette vector](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) has norm exactly \(\log(2q)\) on every common partner \(X\). If a given connecting span has degrees \(d,e\), then for every \(m\ge1\)
\[
 (2q)^m\le d_X(mv_q)\le de\,(2q)^m,\qquad
 d_{R_q}(mv_q)=(2q)^m.
\]
The lower bound applies to any realization, with no restriction on the two monodromy groups.

[Proof](../../../Proofs/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#stable-degree)

## Simultaneous weights

Fix a prime \(p\ge5\), an integer \(b\ge2\), and \(m=2p^b\). There is a real weight \(W\) on finite groups, additive on short exact sequences and zero on solvable groups, with
\[
 0\le W(G)-W(H)\le\log[G:H]\qquad(H\le G).
\]
For \(d\ge5\) it satisfies
\[
 W(A_d)=F(d),\qquad
 F(d)=h\log m+v_p(h!)\log p,\qquad h=\lfloor d/m\rfloor .
\]
In particular the upper bound is attained for **all** point stabilizers \(A_{2p^a-1}<A_{2p^a}\) with \(a\ge b\). For \(5<d<m\) the corresponding difference is zero.

The proof uses the classification of finite simple groups only via solvability of outer automorphism groups. The [single-group bound](#index-weight) needs no classification.

[Proof](../../../Proofs/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#simultaneous-weights)

## Additivity

Let \(X/\overline{\mathbf F}_p\) be a smooth projective connected hyperbolic curve, \(p\ge5\). For any finite set \(I\) of exponents \(a\ge2\) take actual common finite étale legs between \(X\) and each \(R_{p^a}\), with degrees \(d_a,e_a\) respectively. Use the [signed vectors](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) \(v_{p^a}\) and [stable degree norm](#stable-degree).

For nonnegative integers \(k_a\) put \(v=\sum_{a\in I}k_av_{p^a}\). Then
\[
 \prod_{a\in I}(2p^a)^{k_a}
 \ \le\ d_X(v)\ \le\
 \prod_{a\in I}(2p^a)^{k_a}
 \prod_{k_a>0}d_a e_a .
\]
Consequently \(\|v\|_X=\sum k_a\log(2p^a)\), also for nonnegative real coefficients. For arbitrary signs there is the unconditional lower estimate on this span
\[
 \|v\|_X\ge\sup_{b\ge2}
 \left|\sum_{a\in I,\ a\ge b} k_a\log(2p^a)\right|.
\]

For example, if Bolza and \(R_{125}\) share a cover, their common norm satisfies \(\|i v_{25}+j v_{125}\|=i\log50+j\log250\) for \(i,j\ge0\). The unconditional [degree-ten Bolza vector](alternating_reverse_monodromy_of_roquette_self_covers.md#degree-ten) separately has norm \(\log10\).

[Proof](../../../Proofs/quotient_geometry/local_actions/simultaneous_index_weights_for_alternating_groups.md#additivity)
