# Proof by improving the translations

[Statement](../../Theorems/primitives/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md)

For the equivalence in the definition use a rational frame, or take the line associated to the divisor divided by \(p\). Exactness is preserved by multiplication by \(p\)-th powers. A regular exact differential locally has regular primitives, by removing \(p\)-th powers from polar parts. In characteristic two a local generator of the canonical theta line squares to the differential of a local parameter.

For roots, increase the degree of the line by a multiple of the requested order and use divisibility of the Jacobian. Cyclic étale covers of any prime-to-\(p\) degree exist by Kummer theory. To allow factors of \(p\) first arrange positive \(p\)-rank by an [ordinary Prym](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) and take successive étale degree-\(p\) covers. Positive \(p\)-rank persists by Deuring–Shafarevich.

## The obstruction at one step

Identify twists using absolute Frobenius. Put \(b=g-1\) and \(B=F_*\mathcal O/\mathcal O\). We recall why \(B\) is semistable of slope \(b\). In \(F^*B\) use the filtration by powers of the diagonal ideal modulo the \(p\)-th power, with grades \(K^j\) for \(1\le j<p\). The canonical connection takes grade \(j\) into grade \(j-1\) tensored with \(K\), by multiplication by \(\pm j\) for \(j\ge2\), as seen by differentiating powers of the difference of two parameters. The pullback of a rank-\(r\) subbundle is preserved by this connection. Its nonzero generic grades must therefore be the first \(r\), so its degree is at most \(\sum_{j=1}^r 2jb=r(r+1)b\). Dividing by \(p\) gives the bound, and the full degree follows by taking all the grades. More precisely, subtracting the bound for the kernel gives every rank-\(r\) quotient \(Q\) of \(B\) the estimate
\[
                    \deg Q\ge r(2p-1-r)b/p .
\]

Take regular primitives \(x_i\) of \(a_i^q\). On overlaps \(x_i-c_{ij}^q x_j\) is a \(p\)-th power. Suppose inductively it equals \(h_{ij}^{p^s}\) with \(1\le s<e\). Modulo \(p\)-th powers the \(h_{ij}\) give a cocycle in
\[
                          B\otimes A^{-q/p^{s+1}}.
\]
Indeed \(h_{ik}=h_{ij}+c_{ij}^{q/p^s}h_{jk}\), and scalars act on \(B\) by their \(p\)-th powers. The displayed bundle is semistable of slope \(b(1-2/p^{s+1})\) and rank \(p-1\). Its degree is strictly greater than \((p-2)b\), since \(2(p-1)<p^{s+1}\). The [strict quotient bound](../../Theorems/sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) kills the class after étale pullback.

Represent a trivializing cochain locally by regular functions \(h_i\), refining the cover as needed. Subtract \(h_i^{p^s}\) from \(x_i\) with the sign giving the indicated coboundary. This leaves the derivatives unchanged and improves the translations to \(p^{s+1}\)-th powers. Induction proves the claim. Each step may use a solvable Galois cover by the same strict quotient theorem. Taking the Galois closure of their composite still gives solvable group, since each successive normal kernel embeds in a product of conjugates.

## Sections

The local spans form the stated bundle, with quotient given by the \(q\)-th root of the differential in these frames. Tensor by \(U\). Use [one uniform cover](../../Theorems/sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) killing \(H^1(U)\) and separating jets of length \(n+1\) for all positive \(U\). Use its preliminary-cover assertion to make the level Galois over the original curve. Then \(t\) lifts, and the projection formula gives \(w\).

Adding a \(q\)-th power of a section of the pulled-back \(U\) adjusts the free coefficients by that section. After the prescribed jets, the extra unit of length permits independent evaluation at any one further point. Avoid the finitely many remaining common zeros by avoiding finitely many proper affine hyperplanes. Now \(dw_i=t_i^q dx_i\) gives simplicity.
