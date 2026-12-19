# Lifting an ordinary character section makes a degree-zero subline positive

Let \(X\) be a smooth projective connected curve of genus at least two over an algebraically closed field of characteristic \(p>0\). Suppose \(u:Y\to X\) is connected finite étale and \(T\) a line of order \(m\) prime to \(p\) on \(Y\). Call the character **ordinary** if \(F^a\) on \(H^1(Y,T)\) is bijective for some \(a>0\) with \(p^a\equiv1\bmod m\), using \(T^{p^a}\simeq T\).

There is one connected finite étale Galois cover \(W\to Y\) that works for all extensions
\[
  0\to N\to E\to N A\to 0,
   \qquad \deg N=0,\quad \deg A>0,\quad H^0(Y,u^*A\otimes T)\ne0
\]
of lines on \(X\). On \(W\), \(E\) contains a line of strictly positive degree. If every line quotient of \(E\) is positive, \(E\) there has a filtration by positive lines. The degree over \(Y\) can be taken at most \(m p^{a h^1(Y,T)}\). If \(Y/X\) is Galois and its deck group preserves the class of \(T\), the same \(W\) is Galois over \(X\).

**In genus two and characteristic three**, a fixed Galois cover of degree at most \(32\cdot 3^{16}\) over \(X\) gives a filtration by positive lines for *every* rank-two bundle of degree one with all line quotients positive.

Consequently, in this genus and characteristic one connected solvable Galois étale cover simultaneously generates and kills pullback on first cohomology for **every rank-two bundle of positive degree with all line quotients positive**. This includes equality in the [strict quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). On the same cover one can lift all jets on any finite subscheme \(Z\subset X\) whenever \(E(-Z)\) satisfies these positivity conditions. One may also require independent interpolation on all subschemes of any fixed bounded length on the final cover.

[Proof](../../Proofs/sections/lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md)
