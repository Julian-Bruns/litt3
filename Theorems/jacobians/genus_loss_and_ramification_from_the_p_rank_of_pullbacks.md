# Genus loss and ramification from the \(p\)-rank of pullbacks

Let \(C,X\) be smooth projective connected curves over an algebraically closed field \(k\) of characteristic \(p>0\), with \(g_C\ge2,\ g=g_X\ge1\). Write \(\Pi_T=\pi_1(T)\), \(\gamma_T=\dim H^1(\Pi_T,\mathbf F_p)\). Take **any** continuous surjection
\[
             \alpha:\Pi_C\twoheadrightarrow\Pi_X,\qquad K=\ker\alpha .
\]
For a connected finite étale cover \(Y\to X\) write \(C_Y\to C\) for the connected cover obtained via \(\alpha\) and put \(\Delta(Y)=\gamma_{C_Y}-\gamma_Y\). Then
\[
 \Delta(Y)=\dim H^1(K,\mathbf F_p)^{\Pi_Y}.
\]
All tests apply starting on every cover, replacing \(\Pi_C,\Pi_X\) by the new groups and taking the image as target.

## Arbitrary surjections

One has \(g_C\ge g\). Fix a finite nonempty prime set \(S\) away from \(p\). For \(N\) supported on \(S\), let \(Y_N\) be the maximal abelian cover of \(X\) of exponent dividing \(N\), of degree \(N^{2g}\). Uniformly in \(\alpha\),
\[
 \frac{\Delta(Y_N)}{N^{2g}}
 \begin{cases}
    \le O_{X,S}(N^{-4}) & g_C=g,\\
    \ge 1-O_{C,S}(N^{-2}) & g_C>g .
 \end{cases}
\]
For powers of one prime the limit exists and is an integer. In particular a drop in genus forces \(H^1(K,\mathbf F_p)\) to be infinite dimensional. Zero limit alone does not assert injectivity.

## Maps of curves

For a finite separable map from \(C\) to a curve of positive genus, first replace the target by the **largest étale intermediate curve** \(X\). This makes \(\alpha\) surjective and preserves all ramification. If the original map is étale, \(\Delta\) vanishes identically. Otherwise for every connected étale abelian \(Y/X\) of group \(G\) with prime-to-\(p\) part supported on \(S\),
\[
   1-\frac{A_{C,S}}{|G_{p'}|}\ \le\ \frac{\Delta(Y)}{|G|}\ \le\ g_C-g .
\]
One constant works for **all** such ramified maps from \(C\). In particular, growing any one cyclic direction away from \(p\) detects ramification. The intermediate target must be taken before choosing the direction.

More precisely, let \(V\ne0\) be a finite-dimensional continuous discrete \(k\)-representation of \(\Pi_X\), of composition length \(m\). Set
\[
 D(V)=\dim (H^1(K,k)\otimes V)^{\Pi_X}.
\]
On a ramified map, \(0\le D(V)\le(g_C-g)\dim V\). For \(1\le t\le g\), the characters \(\chi\) supported on \(S\) for which \(D(V\otimes\chi)<mt\) lie on finitely many abelian translates of dimension \(<t\) in \(J_X\). Along each \(\mathbf Z_\ell^h\)-tower on \(X\), \(\ell\ne p\), let \(B\) be the Zariski closure of its characters. Then
\[
 \lim_{j\to\infty}
 \frac{\dim (H^1(K,k)\otimes V)^{\Pi_{Y_j}}}{[Y_j:X]}
     \ \ge\ m\dim B\ \ge\ m\lceil h/2\rceil .
\]

## The kernel as a module

For arbitrary \(\alpha\), \(H^1(K,k)\) is injective as a smooth \(\Pi_X\)-module. In the [additive presentation](../cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md) let \(N_T\) be the limit of first coherent cohomology and \(R_X\) the locally constant functions on \(\Pi_X\). Up to isomorphism,
\[
   H^1(K,k)\oplus N_C^K \simeq N_X\oplus R_X^{\,g_C-g}.
\]
For maps of curves, pullback embeds \(N_X\) in \(N_C^K\) and \(H^1(K,k)\) is a direct summand of \(R_X^{g_C-g}\).

[Proof](../../Proofs/jacobians/genus_loss_and_ramification_from_the_p_rank_of_pullbacks.md) · [Character cohomology](cohomology_of_all_finite_character_twists_at_finitely_many_primes.md) · [Tower growth](p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md)
