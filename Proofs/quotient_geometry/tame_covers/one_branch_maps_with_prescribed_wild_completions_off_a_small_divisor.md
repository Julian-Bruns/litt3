# Proof by adding two different powers to a primitive

[Statement](../../../Theorems/quotient_geometry/tame_covers/one_branch_maps_with_prescribed_wild_completions_off_a_small_divisor.md). Use [simple zeros of twisted exact squares](../../cartier_and_spin/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md). For \(Q=p\) in the first case or \(Q=q\) in the second, take \(P=\mathcal O(-(Q/p)H)\). This gives an exact differential \(\omega\) of divisor \(2D-2QH\) with \(\deg D=b+Qh\), as asserted. Local primitives may be chosen regular away from \(H\) and of pole order \(2Q-1\) along \(H\) by removing polar \(p\)-th powers. Kill the cocycle of \(p\)-th roots of their differences in \(H^1(\mathcal O(H))\) by [positive line pullback](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Corrections by \(p\)-th powers now give a primitive \(f_0\) with only the indicated poles of order \(2Q-1\).

At every point of \(D\) choose a parameter \(z\) with \(\omega=d(z^3)\) by extracting the cube root of a local primitive starting at order three. We will arrange
\[
                        f=a z^{-q}+z^3+O(z^5)
\]
with \(a\ne0\), taking \(a=1\) in the first case.

## Large powers

Take \(Q=p\). Choose \(G\in H^0(\mathcal O(D+H))\) with polar coefficient one in \(z\) at \(D\), and simple poles throughout \(H\). This is possible after finite étale pullback by interpolation and generation of \(\mathcal O(H)\). Fix \(M\) as in the statement, so \(Mh>\deg D\). Take a single further cover on which arbitrary values on the current \(D\) lift to functions \(J\) with poles bounded by \(MH\), pulling the values up on all sheets.

For every \(q>pM\) set
\[
                          f_q=f_0+G^q+J^p
\]
using the values of \(J\) to kill the constant terms at \(D\). No adjustment changes the leading poles at \(H\). At \(D\) all regular terms besides \(z^3\) before the adjustment are \(p\)-th powers. This proves the expansion. Both different exponents follow from \(d(1/f_q)=-df_q/f_q^2\).

## Fixed power

Here \(Q=q\). Use \(f=f_0+G^q\), with \(G\) having at most simple poles on \(D+H\). The constant term of \(G\) is prescribed at \(D\) to cancel that of \(f_0\) after taking powers. The polar coefficient must be nonzero, and may also be specified on fewer than \(h\) points of \(D\). These are independent local jet conditions of total length strictly below
\[
                       \deg(D+H)=b+(q+1)h\le2b
\]
when inequalities are omitted. Apply [linear jet interpolation](../../jacobians/interpolating_arbitrary_local_linear_conditions_on_jets_after_etale_pullback.md) with finite avoidance for the inequalities. This can be repeated for new prescriptions on a higher level. At \(H\) the original tame pole orders are unchanged.

## The normal closure

Scale the parameter to make the first coefficient one, obtaining \(f=t^{-q}+c t^3+O(t^5)\) with \(c=a^{3/q}\). Put \(t=x^n\). Choose \(W=x^{-q}(1+c t^{q+3}+O(t^{q+5}))^{1/n}\). In \(k((x))\), the only polar terms of \(A W^j\) are
\[
                       A x^{-qj}-3c A x^{-j}.
\]
Indeed \((q-1)j=n(q+3)\), \(j/n=-3\) in the field, and \(2n\ge j\). Modulo \(v^q-v\) these terms cancel precisely for \(A^{1/q}=3cA\). All regular series are in the image. Over the tame field of \(W\), the equation has full degree \(q\) since \(j\) is prime to \(p\). It therefore gives the whole field of \(x\).

As in the [affine normal closure calculation](normal_closures_and_fibre_products_at_pure_power_poles.md), \(W\mapsto\zeta W,\ u\mapsto\zeta^j u\) acts faithfully on translations since \(\gcd(n,j)=1\) and \(n\mid q-1\). Point stabilizers are conjugate and core-free. Over the field of \(W\), the Artin–Schreier characters have leading coefficients \(A\mathbf F_q\), determining the scalar class and unaffected as a set by changing \(W\). Conversely that class determines the closure and hence the degree-\(q\) extension up to isomorphism. Varying \(a\) gives all classes since \(A^{q-1}=3^{-q}a^{-3}\).
