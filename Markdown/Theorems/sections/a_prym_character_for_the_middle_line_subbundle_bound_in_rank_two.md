# Prym characters for rank-two bundles

Let \(C\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of characteristic different from two. Take a double \(C\to Z\), possibly branched, with Prym \(P\) of even dimension \(2s>0\). Write \(G\) for a rank-two bundle of slope \(b\) on \(C\).

There is one connected abelian étale \(u:D\to C\) of two-power degree and a character \(T\) of order dividing four such that
\[
       H^0(D,u^*A\otimes T)\ne0
                     \quad\text{for every line }A\text{ of degree }> b-s .
\]
For general \(\alpha\in J_C\) one has \(H^0(D,u^*(G\otimes\alpha)\otimes T)=0\) if and only if the norms of lines of degree \(s\) mapping nontrivially to \(G\) do not fill \(\operatorname{Pic}^s Z\).

## Deciding the norm condition

Let \(T_G\) be the largest subline degree of \(G\) and \(\nu_G\in\{0,1\}\) the dimension of their locus in the Picard variety.

* If \(T_G+\nu_G\le b-s\), the norm image is proper.
* If \(T_G>b-s\), it is full. The image is also full at \(T_G=b-s\) if the norms of the maximal lines vary in positive dimension.

More precisely, let \(S_t\) be the norms of **saturated** sublines of degree \(t\), and put \(h=g_Z\). The dimension of the norm image in degree \(s\) is
\[
  \min\left\{h,\ \max_{s\le t\le T_G}(\dim S_t+t-s)\right\}
\]
with empty sets contributing \(-\infty\). Thus in the remaining case \(T_G=b-s,\ \nu_G=1\) with finitely many maximal norms, fullness requires and suffices that \(\dim S_t=T_G-t+1\) at some \(s\le t<T_G\). In particular the image is proper then if \(h\le1\).

In **characteristic three** use the plane \(B_C=F_*\mathcal O_C/\mathcal O_C\) for absolute Frobenius. Whenever the norm image is proper for \(G=B_C\), one can replace \(T\) by an [ordinary character](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) \(T\otimes u^*\alpha\) of order dividing \(4\ell\) for any sufficiently large prime \(\ell\), retaining the line assertion. This always works when \(s\le b/3\). See the [uniform consequence on the base](an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md).

[Proof](../../Proofs/sections/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md)
