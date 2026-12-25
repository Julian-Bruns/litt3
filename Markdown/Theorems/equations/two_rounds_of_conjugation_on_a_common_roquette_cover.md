# Two rounds of conjugation on a common Roquette cover

Let \(p=2m+1\ge5\), and let \(q=ps>r=pt\) be powers of \(p\). Suppose there are finite étale maps on one smooth projective connected curve
\[
             R_q\xleftarrow{\ n\ } Z\xrightarrow{\ n'\ } R_r,
             \qquad n(q-3)=n'(r-3).
\]
Write \(W_q,W_r\) for the pulled-back reduced Weierstrass sets and \(\mathcal L_i(q),\mathcal L_i(r)\) for the two [flags of primitive powers](the_flag_generated_by_conjugates_of_exact_forms_on_roquette_levels.md). A round over one endpoint takes a finite étale Galois refinement there and includes all conjugates under the deck group and lifts of its rational projectivities.

**From any one nonzero regular exact form on \(Z\), a round over \(R_q\) followed by a round over \(R_r\) generates the entire rank-\((p-1)\) bundle of locally exact forms, in every fibre.** The final differentials are all pulled back along finite étale maps from a single new level to \(Z\). No common quotient or shared marking is assumed.

## One round from the other endpoint

* Over \(R_r\), the conjugates of the regular exact forms from \(R_q\) already generate everywhere.
* Over \(R_q\), start with the regular exact forms from \(R_r\). The rank over \(p\)-th powers is \(p-1\) or \(p-2\). The latter occurs exactly when
  \[
                 \mathcal L_1(q)\subset\mathcal L_m(r)
  \]
  on \(Z\). It forces \(W_q\subset W_r\) and
  \[
   (q+1)n\le ((p-4)s+1)n+((p-2)t-1)n'.
  \]
  If even one point of \(W_q\) misses \(W_r\), generation is everywhere.

## Bolza and \(R_{125}\)

In characteristic five the exceptional rank three requires \(r=5\). For \(r=5\) write \(u\) for the Bolza abscissa and \(\mathcal O(i)\) for the line from the \(R_q\) abscissa. Rank three is equivalent to existence of a pencil \(\phi\) on the given \(Z\) with
\[
           \phi^*\mathcal O_{\mathbf P^1}(1)=\mathcal O((s+1)/2),
           \qquad [u=\phi^5]=2W_q.
\]
It is unique, separating, and unramified at all but at most \((s-3)n\) points of \(W_q\). At \(q=125\) its degree is \(26n\), with \(\phi=u\) at all \(126n\) points of \(W_q\).

For **any** such common cover with Bolza one can also arrange everywhere generation in the \(R_q\) round by changing the Bolza leg after an étale refinement of degree at most three over \(Z\). Thus the exceptional case constrains an individual span. Excluding just this case would leave the unrestricted common-cover question open.

[Proof](../../Proofs/equations/two_rounds_of_conjugation_on_a_common_roquette_cover.md)
