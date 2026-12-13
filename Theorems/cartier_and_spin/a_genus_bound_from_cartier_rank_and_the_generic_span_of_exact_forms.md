# A genus bound from Cartier rank and the generic span of exact forms

Let \(X\) be a smooth projective connected curve of genus \(g\) over an algebraically closed field \(k\) of characteristic \(p>0\). Write \(K=k(X)\), let \(C\) be Cartier on regular differentials and put
\[
 r=\operatorname{rank}C,\qquad
 u=\dim_{K^p}\langle\ker C\rangle_{K^p}\ \le p-1 .
\]
Then
\[
 \boxed{\quad g\le pr+\binom{u+1}{2}.\quad}
\]
In particular \(a(X)=g-r\le (1-1/p)g+(p-1)/2\), the bound in [van der Geer, Conjecture 14.3](https://arxiv.org/pdf/2112.08704#page=25).

More precisely, for a general reduced divisor \(D\) of degree \(r+j\), \(0\le j\le u\),
\[
 \dim_{K^p}\langle H^0(X,\omega_X(-pD))\rangle_{K^p}\le u-j,
 \qquad h^0(X,\omega_X(-pD))\le\binom{u-j+1}{2}.
\]
The initial divisor of degree \(r\) may be **any** reduced divisor on which evaluation of \(\operatorname{im} C\) is injective, followed by \(j\) general points.

On every connected finite étale cover \(Y\to X\) of degree \(n\),
\[
 \operatorname{rank}C_Y\ \ge\
 \left\lceil\frac{1+n(g-1)-\binom{u_Y+1}{2}}{p}\right\rceil .
\]
The span \(u_Y\) is taken on \(Y\). The unconditional version uses \(p-1\) in its place. These inequalities bound the first Cartier rank, not the stable rank.

[Proof](../../Proofs/cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md)
