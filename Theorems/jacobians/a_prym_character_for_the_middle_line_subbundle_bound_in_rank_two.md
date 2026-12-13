# Prym characters for rank-two bundles

Let \(C\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of characteristic different from two. Take a double \(C\to Z\), possibly branched, with Prym \(P\) of even dimension \(2s>0\). Write \(G\) for a rank-two bundle of slope \(b\) on \(C\).

There is one connected abelian étale \(u:D\to C\) of two-power degree and a character \(T\) of order dividing four such that
\[
       H^0(D,u^*A\otimes T)\ne0
                     \quad\text{for every line }A\text{ of degree }> b-s .
\]
For general \(\alpha\in J_C\) one has \(H^0(D,u^*(G\otimes\alpha)\otimes T)=0\) if and only if the norms of lines of degree \(s\) mapping nontrivially to \(G\) do not fill \(\operatorname{Pic}^s Z\).

In **characteristic three** for \(G=B_{1,C}\) this always works when \(s\le b/3\). In this range one can replace \(T\) by an ordinary twist \(T\otimes u^*\alpha\) of finite order prime to three, retaining the line assertion. See the [uniform consequence on the base](an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md).

## Two criteria for other planes

For \(b=4s\), the locus of lines of degree \(s\) mapping nontrivially to \(G\) has dimension at most \(2s\), hence has proper norm image, in either of the following situations.

1. Every subline has degree at most \(2s\), and \(C\) has no degree-two quotient of genus below \(s\).
2. On one of the [multiplication covers](multiplication_covers_with_small_a_number_and_no_low_genus_quotients_of_small_degree.md) with \(s\ge1000\), assume \(\det G=K_C,\ h^0(G)\le s/100\) and \(K_C N^{-3}\) effective for each saturated subline \(N\) of degree greater than \(2s\).

[Proof](../../Proofs/jacobians/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md)
