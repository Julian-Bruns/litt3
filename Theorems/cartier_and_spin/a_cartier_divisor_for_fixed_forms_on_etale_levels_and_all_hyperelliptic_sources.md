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

## Characteristic three, zero remainder

Let \(X:y^2=f(x)\), with \(f\) a squarefree binary form of degree \(2b+4\), \(b=g_X-1\) divisible by three. Put
\[
 P=\sum_{j=0}^{2b/3} f_{3j+2}^{1/3} x^j
\]
as a binary form of degree \(2b/3\), and include infinity throughout.

* For a nonzero fixed form with all zero orders divisible by three, require \(P\ne0\). Write \(P=cU^2\) with \(c\) squarefree. The invariant class works on some étale level iff \(c\mid f\). The least degree is one for constant \(c\) and two otherwise, with partition \(c,f/c\).
* All zeros have order **exactly three** iff also \(P\) has simple roots at its branch roots and double roots elsewhere in its support. The smallest source is hyperelliptic iff \(\deg c=0\) or \(2\).
* Thus for genus four a single quadratic tests every higher hyperelliptic level. It must either have a double root away from the branch set or two distinct roots in it to attain the [distinct maximum](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md).

Failure rules out the prescribed class on arbitrary étale levels. The exclusion of **all** classes only applies to hyperelliptic sources.

## Genus-two search

The [SageMath search](../../Proofs/cartier_and_spin/genus_two_score_search.py) combines this test with [cyclic cubics](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#cyclic-cubics-over-genus-two) and the [thirteen recognized bridges](../quotient_geometry/primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md). It covers all hyperelliptic sources above a cubic or a double followed by a cubic, and also the indicated nonhyperelliptic doubles. For any one squarefree branch polynomial use `certificates(f)`. Its `sixths` divided by six is a lower bound for \(\tau\). Four proves the maximum. Only `bridge` here certifies an actual common cover with the reference curve.

Run from the root with `sage -python Proofs/cartier_and_spin/genus_two_score_search.py` and one of the following options.

* `--check` compares to direct enumeration.
* `--out /tmp/zeros.jsonl --degrees 1 2 3` runs or resumes by exact field of moduli, up to absolute Frobenius. Append 4 to include 132,678 more classes. `--ranks` restricts the three-ranks.
* `--out /tmp/zeros.jsonl --report` summarizes the completed records.

[Proof](../../Proofs/cartier_and_spin/a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) · [Other remainders on a given hyperelliptic curve](hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md)
