# An ordinary Prym character without a maximal subline hypothesis in characteristic three

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic three.

There are a connected finite étale \(u:Y\to X\) and an [ordinary character](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) \(T\) of order prime to three on \(Y\) such that
\[
            H^0(Y,u^*A\otimes T)\ne0
               \qquad\text{for every line } A\text{ of degree }>
                                   3(g-1)/4 .
\]
In particular **one finite étale cover of \(X\)** makes every rank-two bundle with a degree-zero subline and degree strictly above \(3(g-1)/4\) contain a positive line. If all line quotients are positive, one also obtains global generation and zero pullback on first cohomology, simultaneously.

For the bundle \(B_1\) of locally exact forms, **every saturated subline of degree below \(5(g-1)/8\)** can be strictly improved in normalized degree after finite étale pullback. In terms of the [exact-form spectrum](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md), no value above \(1/8\) can be a minimum. This does not bound an unattained infimum by \(1/8\).

## Subline estimate

On the [multiplication covers](multiplication_covers_with_small_a_number_and_no_low_genus_quotients_of_small_degree.md) \(C\) with \(g_C=4s+1,\ s\ge1000,\ a(C)\le s/100\),
\[
     \dim\{N\in\operatorname{Pic}^s C:\ h^0(B_{1,C} N^{-1})>0\}\le 2s .
\]
This removes the degree restriction on maximal sublines in the [middle-degree Prym argument](a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md) on these covers.

The estimate works for any rank-two bundle \(G\) on \(C\) with \(\det G=K_C,\ h^0(G)\le s/100\) and \(K_C N^{-3}\) effective for each saturated subline \(N\) of degree greater than \(2s\). The proof uses the fixed divisor of the tangent series \(K_C N^{-2}\).

[Proof](../../Proofs/jacobians/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md)
