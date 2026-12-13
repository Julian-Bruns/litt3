# Proof by descending one extension at a time

[Statement](../../Theorems/jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md). The exact sequence
\[
          0\to N\to F_*N^p\to B_1\otimes N\to0
\]
commutes with finite étale pullback. On passing to direct limits the cokernel on first cohomology is \(H^1_\infty(B_1\otimes N)\), with the Frobenius scalar convention. By the [positive filtration criterion](../../Theorems/jacobians/positive_line_filtrations_and_cohomology_on_the_etale_tower.md) and [the one jump](../../Theorems/jacobians/etale_line_slopes_under_frobenius_and_tensor_products.md), it vanishes precisely when \(\eta(B_1)+\deg N>0\) and otherwise has infinite dimension.

For one descent step choose roots \(M_i^p=L_i\). Suppose the first \(j-1\) steps have been descended to a filtered bundle \(W\). The next extension class belongs to \(H^1(F^*(W M_j^{-1}))\). The same sequence with \(N=W M_j^{-1}\) has quotient filtered by the \(B_1 M_i M_j^{-1}\), \(i<j\). Their limiting first cohomologies all vanish by the degree test. Hence the extension class is a Frobenius pullback on some further level, with the specified identifications on both ends. This proves descent by induction. At each subsequent Frobenius step the differences of degrees have been divided by \(p\), so the strict tests persist. Prescribed \(q\)-th roots give the intermediate roots by powering.

For rank two, normalize the determinant by a line twist, arranging even degree first. Any required divisibility of degrees can be arranged by finite étale pullback. For primes other than \(p\) use cyclic covers. For \(p\), first get positive \(p\)-rank by an [ordinary Prym](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes), then use the abelian \(p\)-tower. Divisibility of the Jacobian supplies the roots. A normalizing twist can be undone by descending that line as well.

For \(E\) of trivial determinant, \(E\otimes A^q\) is semistable of slope \(q\deg A>b/2\). The [strict quotient bound](../../Theorems/jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) generates it on a finite étale level. A general section is nowhere zero since the rank is two. Thus \(E\) has a filtration with factors \(A^{-q},A^q\). Their difference in degree is less than \(\lambda_X\), giving the asserted descent.
