# A Cartier divisor for fixed forms on étale levels and all hyperelliptic sources

Work on a smooth projective connected curve \(X\) over an algebraically closed field of characteristic \(p\). A nonzero rational differential \(\alpha\) modulo multiplication by \(p\)-th powers specifies
\[
  \operatorname{div}\alpha=pA+R,\qquad 0\le R_P<p.
\]
At fixed \(R\) these classes correspond to \(p\)-th roots of \(\omega_X(-R)\). For \(\mathcal C\alpha\ne0\) define the **Cartier divisor**
\[
  B_\alpha=\operatorname{div}(\mathcal C\alpha)-A,\qquad
  D_\alpha=\frac{B_\alpha-R}{p-1}.
\]
The first is effective. Both depend only on the class and commute with étale pullback.

* A regular nonzero Cartier-fixed form in this class exists on some finite étale level exactly when \(\mathcal C\alpha\ne0\) and \(D_\alpha\) is effective integral.
* In that case the smallest level is any connected component of the normalization in
  \[
                 z^{p-1}=\mathcal C\alpha/\alpha .
  \]
  Every other realizing level factors through it. The form \(z^p\alpha\) has divisor pulled back from \(pD_\alpha+R\) and is unique up to prime-field scaling.

## Hyperelliptic towers

Assume \(p\) odd, \(X\) hyperelliptic of genus at least two, and
\(p\mid 2g_X-2-\deg R\). We now ask for **any class** on **any hyperelliptic connected finite étale source** over \(X\) with remainder the pullback of \(R\).

Unless \(R\) is invariant under the involution there is no such form. Otherwise take the unique invariant class \([\alpha]\) with this remainder. Apply the test above. If it passes, the smallest realizing level has degree one or two. In degree two it comes from a partition of the branch set into two nonempty even parts. There is a hyperelliptic realizing level exactly in degree one or when one part has size two. In particular every positive answer with hyperelliptic source already occurs in degree at most two. The whole zero profile on all such sources is forced.

## Binary test for zero remainder

Let \(p\) be odd, \(X:y^2=f(x)\) with \(f\) a squarefree binary form of degree \(2b+4\), \(b=g_X-1\) divisible by \(p\). Put \(m=(p-1)/2\) and form the binary polynomial
\[
 P=\sum_{j=0}^{(p-1)b/p}\bigl([x^{pj+p-1}]f^m\bigr)^{1/p} x^j
\]
of degree \((p-1)b/p\). Include infinity throughout.

* A nonzero fixed form in the invariant class exists on some étale level exactly when \(P\ne0\) and \(P=c^m U^{p-1}\) with \(c\) squarefree dividing \(f\). The least degree is one for constant \(c\) and two otherwise, with partition \(c,f/c\).
* All zeros have order **exactly \(p\)** iff also \(U\) is reduced and coprime to \(f\). The smallest source is hyperelliptic iff \(\deg c=0\) or \(2\).
* In characteristic three and genus four a single quadratic therefore tests every higher hyperelliptic level. It must either have a double root away from the branch set or two distinct roots in it to attain the [distinct maximum](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md).

Failure rules out the prescribed class on arbitrary étale levels. The exclusion of **all** classes only applies to hyperelliptic sources. On a prime-degree elliptic step in the same characteristic the calculation can be [inverted by trace](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md).

## Genus-two search

The [SageMath search](../../Proofs/cartier_and_spin/genus_two_score_search.py) combines this test with [cyclic cubics and their doubles](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md), the [mixed doubles over hyperelliptic cubics](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md), the [two-and-six family](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md#a-family-over-genus-two) and the [thirteen recognized bridges](../quotient_geometry/primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md). It covers all hyperelliptic sources above a cubic or a double followed by a cubic, and tests the first occurrence of a Tango class on any double of any étale cubic. The mixed count `CD` and the test `cyclic_step` track differences in pairs exchanged by the last involution. They do not optimize over all possible differences between unrelated pairs. The report counts a single Tango class toward the weighted maximum, using a Galois closure if necessary. For any one squarefree branch polynomial use `certificates(f)`. Its `sixths` divided by six is a lower bound for \(\tau\). Four proves the maximum. Only `bridge` here certifies an actual common cover with the reference curve.

Run from the root with `sage -python Proofs/cartier_and_spin/genus_two_score_search.py` and one of the following options.

* `--check` compares to direct enumeration.
* `--out /tmp/zeros.jsonl --degrees 1 2 3` runs or resumes by exact field of moduli, up to absolute Frobenius. Append 4 to include 132,678 more classes. `--ranks` restricts the three-ranks.
* `--add-mixed /tmp/earlier.jsonl --out /tmp/extended.jsonl` adds the mixed and cyclic-cubic double tests to an earlier batch without repeating the other steps. Resume with the same command.
* `--out /tmp/zeros.jsonl --report` summarizes the completed records.

[Proof](../../Proofs/cartier_and_spin/a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) · [Other remainders on a given hyperelliptic curve](hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md)
