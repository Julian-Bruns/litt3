# Cofinal section growth and upper bounds for Cartier kernels

Let \(X/\overline{\mathbf F}_p\) be smooth projective connected of genus at least two. Write \(b_Y=g_Y-1\). Take the directed limit over pointed connected finite étale levels, equivalently over shrinking open subgroups of \(\pi_1(X)\). For a real function on levels use
\[
              \limsup_Y c(Y)=\inf_{U\to X}\ \sup_{Y\to U}c(Y).
\]
Thus an upper bound with arbitrary positive slack must work on **every cover of one fixed level**. Large degree alone need not suffice.

For a line bundle \(L\) on any one level \(Z\), put \(t=\deg L/b_Z\), and use its pullbacks on the levels above it. Define
\[
     H_X(t)=\limsup_Y \frac{h^0(Y,L_Y)}{b_Y},\qquad
     A_X=\limsup_Y\frac{a(Y)}{b_Y},\qquad
     a(Y)=\dim\ker(C:H^0(K_Y)\to H^0(K_Y)).
\]
The first quantity depends only on \(t\), and extends continuously to the reals. Both are unchanged under any finite étale change of endpoint. They use the geometry of the tower. Recovery from the abstract profinite group alone is not asserted.

## Quadratic growth

\(H_X\) is convex and nondecreasing. It vanishes on \(t\le0\), satisfies \(H_X(t)-H_X(2-t)=t-1\), and
\[
             \frac{H_X(t)}{t^2}\text{ is nondecreasing on }(0,2],
       \qquad 0\le H_X(t)\le t^2/4\quad (0\le t\le2).
\]
Equality at any one interior argument forces the whole quadratic on \([0,2]\). The corresponding lower limits for lines and Cartier kernels are \(\max(0,t-1)\) and zero.

For a bundle \(E\) with a line filtration on any one level, the upper limit of \(h^0(E_Y)/b_Y\) is bounded by the sum of \(H_X\) on the normalized factor degrees. This gives finite upper certificates even when the filtration is only known on a single curve.

## Cartier kernels

* In characteristic two, \(A_X=H_X(1)\le1/4\).
* In characteristic three, every saturated line in \(B_1\) on any one level with normalized degree \(s\in[0,2/3]\) gives
\[
          A_X\le 1-s+2H_X(s)\le \frac{1+(1-s)^2}{2}.
\]
  One can always use \(s=1/2\) as a lower bound for an available degree, giving \(A_X\le5/8\). A Tango class gives \(A_X\le5/9\). More generally take \(s=(2-\delta_1)/3\) for the [infimal exact-form defect](../cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md#distinct-and-weighted-counts-on-unrestricted-levels).

Consequently a cofinal sequence with \(\limsup a(Y)/b_Y>5/9\) in characteristic three would separate its base from the Fermat quartic. It would also give a positive lower bound on \(\delta_1\). No such sequence is known here. These are upper bounds, not a decision procedure.

[Proof](../../Proofs/jacobians/cofinal_section_growth_and_upper_bounds_for_cartier_kernels.md) · [Finite inequality on a whole tower](a_quadratic_bound_for_sections_above_a_subcanonical_pencil.md)
