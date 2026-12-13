# Proof by a degree estimate on every proper subbundle

[Statement](../../Theorems/primitives/interpolating_arbitrary_local_linear_conditions_on_jets_after_etale_pullback.md). Use absolute Frobenius, incorporating the inverse scalar twist on the prescribed values. Since \(\mathfrak m^q\) is the pullback of the ideal of the point, the conditions give a quotient of \(F^a_*L\) of length \(l\), a sum of vector spaces at points. The entire construction commutes with étale pullback.

## The missing graded pieces

For a proper rank-\(r\) subbundle \(G\subset F^a_*L\), we claim
\[
                 \deg G\le rb+\frac r q(d-2b).
\]
Use the diagonal filtration of \(F^{a*}F^a_*L\) with graded lines \(L K^i,\ 0\le i<q\), where \(K\) is canonical. A local generator of the diagonal ideal is the difference of the two parameter coordinates and its first graded piece has transition of \(K\). As in the [strict quotient bound](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md), the indices \(I\) occurring in \(F^{a*}G\) form a lower set for digitwise order in base \(p\). Indeed Hasse derivatives of order \(j<q\) in the first factor preserve the pulled-back generic space. On an element of order \(i\) they give order \(i-j\) whenever the digits of \(j\) are bounded by those of \(i\), by the leading binomial coefficient.

For every proper lower set \(I\subset\{0,\ldots,q-1\}\),
\[
                       \sum_{i\in I}(q-1-2i)\ge |I|.
\]
For one digit the left side is \(r(p-r)\). Otherwise put \(h=q/p\) and slice by the highest digit \(j\), obtaining nested lower sets \(I_j\) of sizes \(r_j\). The sum is
\[
   \sum_j\sum_{i\in I_j}(h-1-2i)
                   +h\sum_{j<k}(r_j-r_k).
\]
By induction the first term is at least the total size of the nonfull slices. Every full slice contributes at least \(h\) to the second term by comparison with the last slice, which is nonfull. Thus \(2\sum_{i\in I}i\le r(q-2)\). Summing the degrees of the corresponding graded lines gives the claim.

## Interpolation

Write \(E\) for the kernel. Its degree is \((q-1)b+d-l\). For any quotient \(Q\) of rank \(q-r\) bound its kernel by the estimate above, saturating in the full pushforward. This gives
\[
        \deg Q-(q-r-1)b\ \ge\ d-l-\frac rq(d-2b).
\]
The minimum on \(0\le r\le q-1\) is positive in the stated strict range. Thus the strict quotient bound kills the obstruction in \(H^1(E)\) and generates \(E\) after étale pullback, uniformly in rank \(q\). Lift the prescribed values and vary by the generated kernel. At a marked point its image on fibres is the linear kernel of the functionals by right exactness. A finite union of proper affine hyperplanes can be avoided.

At \(l=d<2b\) the same argument works for every proper quotient. The Mukai–Sakai line bound used in the strict quotient theorem gives a line of degree at least \(-(q-1)/q\), hence at least zero. Given a positive subline after pullback, the quotient by it satisfies the strict bound on all quotients by the same calculation upstairs. Generate it and the subline, then lift generators and kill cohomology using [positive line pullback](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Conversely if generated, a bundle of positive degree has more sections than its rank. A nonzero section vanishing at a chosen point saturates to a positive line.

## Sharpness

Use a curve of \(p\)-rank zero, for instance a hyperbolic Artin–Schreier curve with one pole of order prime to \(p\) by Deuring–Shafarevich. For \(d\le2b\) take \(L=\mathcal O(D)\) for a reduced divisor of degree \(d\), and prescribe values at \(D\) corresponding to the principal part of a single simple pole at one of its points and zero elsewhere. The boundary in \(H^1(\mathcal O)\) is nonzero since a degree-one map to the line is impossible. By the [degree-zero criterion](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets) it survives every étale pullback.

For \(d>2b\), take \(d=2b+qt\) with \(t>0\), and \(D\) reduced of degree \(2b+t\). Put \(M=\mathcal O(D)\), \(L=K(M/K)^q\). Iterated Cartier gives \(F^a_*L\to M\), surjective on fibres. At each point of \(D\) use that fibre functional. The same assignments for the values in \(M\) are impossible on every étale level.
