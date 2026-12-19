# Line flags with bounded degrees on finite étale covers

Let \(X/k\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of positive characteristic. Normalize degrees on a connected finite étale \(Y\to X\) by dividing by its degree. A line flag is a full filtration by subbundles, listed from the subline to the last quotient.

**Semistable case.** Fix a rank bound \(r\ge2\) and \(\epsilon>0\). Put
\[
 c_r=
 \begin{cases}
 1/(r-1),&2\le r\le5,\\
 2/((r-2)(r-3)),&r\ge6,
 \end{cases}
 \qquad \beta_r=\frac1{r(r-1)},\qquad \alpha_r=c_r-\beta_r .
\]
On **one** cover every semistable \(E\) of rank at most \(r\) has a line flag whose factors have degrees in
\[
          \mu(E)+b[\alpha_r-1-\epsilon,\ 1-\beta_r+\epsilon].
\]
The width in units of \(b\), up to arbitrarily small error, is \(w_r=2-c_r\). In ranks two through five this gives \(1,3/2,5/3,7/4\). Concatenating flags in Harder–Narasimhan order bounds every later minus earlier degree by the same width when each semistable factor has rank at most \(r\).

For rank \(s\ge2\) the first line can have degree arbitrarily close to \(\mu(E)-(1-1/s)b\) from below. At any finite set of points of the pointed inverse limit one can prescribe arbitrary finite jets of this line in \(E\). Here the chosen level may depend on the jets' locations and lengths.

**General criterion.** Fix a rational centre \(t\). If the Harder–Narasimhan slopes \(\mu_i\), repeated with multiplicity, satisfy
\[
         \sum_i(\mu_i-t)_+<b,\qquad \sum_i(t-\mu_i)_+<b,
\]
one can give \(E\) a line flag on a finite étale level with every degree strictly between \(t-b\) and \(t+b\). Again the level can be uniform for bounded ranks and bounded denominators of \(t\).

All assertions hold simultaneously on finitely many intermediate curves in a finite étale Galois diagram by [changing the base and preserving the sheet actions](changing_the_base_while_preserving_a_finite_etale_action.md). For this version prescribe jets at points already separated on an allowed level.

[Proof](../../Proofs/sections/line_flags_with_bounded_degrees_on_finite_etale_covers.md) · [Frobenius descent](frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)
