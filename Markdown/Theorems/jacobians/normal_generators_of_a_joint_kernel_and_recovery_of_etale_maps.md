# Normal generators of a joint kernel and recovery of étale maps

Let \(f:C\to X,\ g:C\to Y\) be finite separable maps of smooth projective connected curves over an algebraically closed field of characteristic \(p\ge0\), with both targets hyperbolic. Keep the **original source** \(C\) and lift each target to its largest étale intermediate curve. Use \(X,Y,f,g\) for the resulting targets and maps, so both fundamental group maps are surjective. Put \(b_T=g_T-1\), \(P=\pi_1(C)\), \(P_T=\pi_1(T)\), and
\[
  K_f=\ker f_*,\quad K_g=\ker g_*,\quad K=K_f\cap K_g,\quad
  H=P/K\ \le P_X\times P_Y,\quad q=[P_X\times P_Y:H].
\]
Write \(\nu(J)\) for the least number of generators of \(J\) **as a closed normal subgroup of \(P\)**, with infinity allowed. This counts the relations one must add to pass from \(P\) to \(P/J\).

## A threshold on every source

For an individual map, even with target of genus one,
\[
 \nu(K_f)=2(g_C-g_X)+\epsilon_f,\qquad
 \epsilon_f=\mathbf 1_{\{\deg f\text{ has a prime divisor invertible in the field}\}} .
\]
For the pair there are three possibilities. Write \(D\) for the normalization of the joint image.

| Kernels | Maps out of \(D\) | Number of normal generators of \(K\) |
| --- | --- | --- |
| Equal | Both étale | \(\nu(K_f)=\nu(K_g)<2b_C\) |
| Strictly nested | Exactly one étale | The smaller of two distinct counts, below \(2b_C\) |
| Incomparable | Neither étale | Strictly above \(2b_C\) |

In the last row \(\nu(K)=\infty\) exactly when \(q=\infty\). For finite \(q\),
\[
  2g_X+2g_Y-1
    \ \le\ \nu(K)-2b_C-4q b_X b_Y
    \ \le\ 2g_C .
\]
In particular when the maps have the same different degree, \(\nu(K)<2b_C\) is **equivalent** to recovering a genuine common étale cover by normalizing the joint image. All these statements are unchanged in meaning for the initial targets, since the maps from the lifted targets are étale. Use the lifted genera and degrees in the formulas.

## A limit independent of the choice of refinements

For every open \(P'\le P\) let \(C'\to C\) be the corresponding cover, \(H'\) its joint image, \(t=[H:H']\), and \(d_X,d_Y\) the indices of its projections in the lifted target groups. Then as both \(d_X,d_Y\) tend to infinity,
\[
 \frac{\nu_{P'}(K\cap P')-2b_{C'}}{t}
 \longrightarrow
 \begin{cases}
 -2\max(b_X,b_Y) & K_f,K_g\text{ comparable},\\
  4q b_X b_Y & K_f,K_g\text{ incomparable}.
 \end{cases}
\]
The limit is infinite in the second row for \(q=\infty\). The normalization uses the index of the joint image, which can be smaller than the degree of \(C'/C\). In particular the formula applies on the full directed system of all pointed covers.

## Abstract surjections

For any two surjections of such curve groups in the same characteristic, \(\nu(K)\le2b_C\) exactly when the kernels are comparable. The bounds and limit for incomparable kernels still hold. More precisely, for finite \(q\) and incomparable kernels the correction to \(2b_C+4q b_X b_Y\) is
\[
 \left\lceil\sup_{\ell\ne p,V}
       \frac{h^1(H,V)-\rho_\ell\,\mathbf 1_{V=\mathbf1}}{\dim V}
       \right\rceil,\qquad
 \rho_\ell=\operatorname{rank}\big[H^2(H,\mathbf F_\ell)\to H^2(P,\mathbf F_\ell)\big].
\]
Take simple finite-dimensional continuous discrete modules over \(\overline{\mathbf F}_\ell\). It suffices to take those factoring through \(P/(K_f K_g)\), a finite group of order \(q\).

These are identities for the given maps or surjections. They neither bound the least degree of an unknown common cover nor give an algorithm for finding generators of an unknown kernel.

[Proof](../../Proofs/jacobians/normal_generators_of_a_joint_kernel_and_recovery_of_etale_maps.md) · [Recovery by first cohomology](../recognition/recovering_etale_maps_from_the_common_part_of_first_cohomology.md) · [The shared quotient](../recognition/common_quotients_of_fundamental_groups_and_the_self_intersection_of_a_comparison.md)
