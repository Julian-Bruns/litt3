# Line flags with bounded degrees on finite étale covers

Let \(X/k\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of positive characteristic. Normalize degrees on a connected finite étale \(Y\to X\) by dividing by its degree. A line flag is a full filtration by subbundles, listed from the subline to the last quotient.

**Semistable case.** For any rank bound and \(\epsilon>0\), one such cover gives every semistable \(E\) of rank \(r\) within the bound a line flag whose factors have degrees in
\[
           \mu(E)+b[-c_r-\epsilon,c_r+\epsilon],
      \qquad c_1=0,\qquad c_r=1-\frac1{r(r-1)}\quad(r\ge2).
\]
For \(r=3\) one may replace the lower endpoint in the brackets by \(-2/3-\epsilon\). These flags can be concatenated for the Harder–Narasimhan factors of an arbitrary bundle, using each factor's own slope as centre.

For \(r\ge2\) the first line can have degree arbitrarily close to \(\mu(E)-(1-1/r)b\) from below. At any finite set of points of the pointed inverse limit one can prescribe arbitrary finite jets of this line in \(E\). Here the chosen level may depend on the jets' locations and lengths.

**General criterion.** Fix a rational centre \(t\). If the Harder–Narasimhan slopes \(\mu_i\), repeated with multiplicity, satisfy
\[
         \sum_i(\mu_i-t)_+<b,\qquad \sum_i(t-\mu_i)_+<b,
\]
one can give \(E\) a line flag on a finite étale level with every degree strictly between \(t-b\) and \(t+b\). Again the level can be uniform for bounded ranks and bounded denominators of \(t\).

All assertions hold simultaneously on finitely many intermediate curves in a finite étale Galois diagram by [changing the base and preserving the sheet actions](changing_the_base_while_preserving_a_finite_etale_action.md). For this version prescribe jets at points already separated on an allowed level.

[Proof](../../Proofs/jacobians/line_flags_with_bounded_degrees_on_finite_etale_covers.md) · [Frobenius descent](frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)
