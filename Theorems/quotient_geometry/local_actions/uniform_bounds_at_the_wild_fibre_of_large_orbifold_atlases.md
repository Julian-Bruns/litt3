# Uniform bounds at the wild fibre of large orbifold atlases

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). There is an explicit \(C=C(g,p)\) with the following property for **every** [effective orbifold atlas](../../../Definitions/orbifolds.md) of degree \(d>C\) from \(X\).

The coarse target is the projective line, with one wild value \(\infty\) and at most one other branch value, tame of order \(m\) at zero. Put \(m=1\) if absent. At the wild value write
\[
 e=Tq,\qquad q=p^k>1,\quad p\nmid T,\qquad a=d/e .
\]
Let \(b\) be the first positive lower break of the wild group \(P\), and \(Q=|P/P_{b+1}|\). Then
\[
                   a,\ T,\ m,\ b,\ Q\ \le C .
\]
Thus the prime-to-\(p\) part of **every** atlas degree is at most \(C^2\). More precisely, at **each** positive lower break \(h\) write \([P:P_{h+1}]=p^{s_h}\). Then
\[
           p^{\lceil s_h/2\rceil}\mid a(h+1)+2g-2 .
\]
This bounds the size of every fixed jet image independently of \(d\). It leaves the last break and total wild order open.

For the coarse map \(f\) the differential \((df)^m/f^{m-1}\) is regular with zero divisor
\[
        \frac{m(2g-2)}{a}\sum_{x\mid\infty} x .
\]
The assertions also apply to any finite separable map having uniform indices, Galois completions and the same different exponent on all sheets at each branch value.

[Proof](../../../Proofs/quotient_geometry/local_actions/uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md) · [Bounding the full degree by the prime divisors of the monodromy](bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md)
