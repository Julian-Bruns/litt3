# Étale line slopes under Frobenius and tensor products

Use the [filtration \(P_{>t}\) by degrees of lines on the étale tower](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) on a curve of genus \(b+1\ge2\) in characteristic \(p>0\). Write \(\eta_i\) for its jumps, \(\mu_i\) for the Harder–Narasimhan slopes, both decreasing with rank multiplicities. Use absolute Frobenius and \(q=p^a\).

## The number of jumps

If \(E\) has rank \(r>0\) and \(d\) distinct jumps, then
\[
           0\le \deg E-\sum_{i=1}^r\eta_i(E)\le(r-d)b.
\]
Both extremes occur. In particular if \(\eta_1(E)\le T\) and
\[
                     r(b+T)-\deg E<2b ,
\]
all jumps agree. Every nonzero proper bundle quotient has **all** its jumps strictly above \(T\). These conclusions persist on the tower with degrees normalized as above.

For instance let \(B_a=\ker(C^a:F_*^a K_X\to K_X)\), \(a\ge1\). Its single jump is
\[
 \eta(B_a)=
 \sup_{u,\omega}\frac{2b-\deg R_q(\omega)/\deg u}{q},
 \qquad
 \frac{p b}{p-1}\le p\eta(B_1)\le q\eta(B_a)\le2b.
\]
Here \(u:Y\to X\) ranges over connected finite étale levels and \(\omega\ne0\) over rational differentials killed by \(C^a\) there. The coefficients of \(R_q\) are the orders reduced to \(0,\ldots,q-1\). Thus a single line above a threshold in \(B_a\) on one level suffices for a full filtration above it on a further level. See also the [calculation for algebra representations](etale_line_filtrations_of_frobenius_algebra_representations.md).

For comparison put \(D_a=F_*^a\mathcal O/\mathcal O\). At \(a=1\) differentiation identifies \(D_1=B_1\). At every height the jumps of \(D_a\) are exactly
\[
              \frac{\eta(B_1)}{p^i}
    \quad\text{with multiplicity }(p-1)p^i,\qquad 0\le i<a .
\]
Thus only the first Cartier kernel is needed for the [extension threshold at any height](frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md).

## Exact direct image and bounded pullback error

For all vector bundles \(E\) and all real \(t\),
\[
 \begin{aligned}
 P_{>t}(F_*^a E)&=F_*^a(P_{>qt}E),\\
 P_{>qt+2(q-1)b}(F^{a*}E)&\subseteq F^{a*}P_{>t}E
                                 \subseteq P_{>qt}(F^{a*}E).
 \end{aligned}
\]
In particular direct image divides the jumps by \(q\) and repeats them \(q\) times. For each \(i\),
\[
 \mu_i(E)-(1-1/r)b\le \eta_i(E)\le\mu_i(E),\qquad
 0\le \frac{\eta_i(F^{a*}E)}q-\eta_i(E)
                    \le 2b(1-1/q).
\]
Here \(r=\operatorname{rk}E\), and in the first lower bound one may use just the rank of the Harder–Narasimhan part of slopes at least \(\mu_i(E)\). The full sequence \(\eta_i(F^{a*}E)/q\) increases weakly to the limiting Frobenius slope \(\bar\mu_i(E)=\lim_a\mu_i(F^{a*}E)/q\).

## Tensor products

Write \(x\boxplus y\) for all pairwise sums with multiplicities in decreasing order. Entrywise,
\[
 \eta(E\otimes V)\ \ge\ \eta(E)\boxplus\eta(V),\qquad
 \bar\mu(E\otimes V)=\bar\mu(E)\boxplus\bar\mu(V).
\]
For **any number of factors**, with \(s=\bar\mu(E_1)\boxplus\cdots\boxplus\bar\mu(E_n)\),
\[
                s_i-2b\ \le\ \eta_i(E_1\otimes\cdots\otimes E_n)\ \le\ s_i.
\]
Thus the supremal normalized degree of an actual line subbundle of \(E^{\otimes n}\) on the étale tower lies between \(n\bar\mu_1(E)-2b\) and \(n\bar\mu_1(E)\). The analogous statement for generation after twisting uses the last slope. The errors do not grow with rank or tensor degree.

The constants are sharp uniformly in rank. For \(F_*^a\mathcal O\) all jumps are zero while all ordinary slopes are \((1-1/q)b\) and the top limiting Frobenius slope is \(2(1-1/q)b\). Thus the tensor inequality for \(\eta\) can be strict.

[Proof](../../Proofs/sections/etale_line_slopes_under_frobenius_and_tensor_products.md)
