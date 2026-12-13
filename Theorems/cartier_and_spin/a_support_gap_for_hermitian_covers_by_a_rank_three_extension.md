# A support gap for Hermitian covers by a rank-three extension

Work on a smooth connected projective curve \(X\) of genus \(g=b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Write \(F\) for absolute \(q\)-Frobenius with \(q=p^r>2\) and \(K=\omega_X\). Fix
\[
 L^{q-2}=K,\qquad d=\deg L,\qquad
 \operatorname{rk} E=2,\quad \det E=L,\quad
 u:F^*E\twoheadrightarrow L .
\]
Require the second fundamental map \(\ker u\to L K\) for the canonical connection on \(F^*E\) to be an isomorphism. The kernel is \(T=L^{q-1}\). These are normalized [Frobenius-projective data](../quotient_geometry/tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels).

Use dual spaces \(A=H^0(E^\vee L^q)\), \(A^\vee=H^1(E^\vee L^{-1})\) of dimension \((q+1)d\). Take nonzero \(a\in A,\ c\in A^\vee\). Require
\[
             a\otimes F^*c+c\otimes u=0
             \quad\text{in }H^1(E^\vee\otimes F^*E^\vee).          \tag{1}
\]
The target has dimension \((4q-2)d\). Define
\[
 \beta=(F^*c)|_T\in H^1(L^{1-2q}),\qquad h=(q-\tfrac12)d .
\]
The support length of \(\beta\) is the smallest degree of an effective divisor \(D\) with \(\beta=0\) in \(H^1(L^{1-2q}(D))\). Multiplicities count.

## Dichotomy

For a solution of (1), \(\beta\ne0\) and exactly one of the following holds.

* \(a\) has zeros and the support length is **at most** \(h-b/q\).
* \(a\) is nowhere zero and the support length is **at least** \(h+b/q\). A connected finite étale cover of \(X\) then has a finite étale map to
  \[
                 H_q:\quad z_0^{q+1}+z_1^{q+1}+z_2^{q+1}=0 .
  \]

Thus a given curve shares a finite étale cover with \(H_q\) **if and only if** the second case occurs on some connected finite étale level, allowing the normalized data to vary. For fixed data the solutions in the second case modulo
\((a,c)\mapsto(t^{1-q}a,tc)\) form a finite reduced scheme, possibly empty. No coprimality with \(b\) is required.

## Linear test for the second case

Put \(n=\lfloor h\rfloor\). For \(M\in\operatorname{Pic}^{b+n}X\) consider the cup matrix
\[
         H^0(M)\xrightarrow{\ \beta\ } H^1(M L^{1-2q}),
             \qquad n\ \longrightarrow\ \lceil h\rceil .
\]
In the second case this matrix is injective off a set of codimension at least \(1\) for even \(d\) and at least \(2\) for odd \(d\). Conversely, on (1) these conditions suffice. Except when \(d=1\), **one** injective matrix suffices. For even \(d\) the target is square and every solution in the first case has rank loss at least \(b/q\) for every \(M\).

The two requirements are independent in the following sense. After pullback to sufficiently large étale levels there are always solutions of (1) in the first case. On suitable further levels there are also \(c\) with perfect cup matrix for general \(M\) and support length exactly \(h\). For these no \(a\) can solve (1).

[Proof](../../Proofs/cartier_and_spin/a_support_gap_for_hermitian_covers_by_a_rank_three_extension.md) · [Wronskian criterion](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md) · [One differential and an additive equation](one_differential_and_an_additive_test_for_hermitian_etale_covers.md)
