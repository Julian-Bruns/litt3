# The core degree from ranks of compatible jets at any point

Let \(f_i:C\to X_i\) be any finite list of finite étale maps of smooth projective connected curves over an algebraically closed field \(k\). Put \(K=k(C)\), \(H=\bigcap_i f_i^*k(X_i)\), \(n=[K:H]\) with \(n=\infty\) if \(H=k\). The source is the one given, without joint normalization.

Starting at **any** \(P\in C(k)\), move between points of the same \(f_i\)-fibre. Take the ball \(S_s\) of points reachable in at most \(s\) moves. Give each point a function modulo the \(N\)-th power of its maximal ideal. Whenever two points in the ball share a fibre, require that the functions agree via the two étale identifications with the endpoint disc. Write \(a_{s,N}(P)\) for the dimension of this solution space. Then
\[
             \lim_{s,N\to\infty}\frac{a_{s,N}(P)}{N\,|S_s|}
                        =\frac{1}{n}
\]
**uniformly in \(P\)**, with no restriction on the relative growth of the two cutoffs. In particular this recovers the degree to the [core](../../Definitions/correspondences.md) and detects its absence even at a finite orbit.

## Vector bundles and finite cutoffs

Use instead a bundle \(E\) of rank \(r\) on \(C\) with specified isomorphisms from pullbacks of \(E_i\) on the endpoints. Require agreement of jets of sections through these isomorphisms. Denote the endpoint spaces of rational sections in the generic fibre by \(W_i\). For finite \(n\) the limit is \(\dim_H(\bigcap W_i)/n\). For infinite \(n\) the limit is zero.

Write \(d=\max_i\deg f_i\). For \(1\le m\le n\), \(s\ge m-1\), one has
\[
   \frac{a_{s,N}(P)}{N\,|S_s|}
        \ \le\ \frac{r}{m}
            + \frac{2r(m-1)(2g_C+1)d^{m-1}}{N}.
\]
In the coreless case this bound allows **the bundles and identifications to vary** with the cutoffs. An upper bound for the normalized dimension is \(O_C(r/\min(s+1,\log(N+1)))\) for fixed maps.

[Proof](../../Proofs/quotient_geometry/the_core_degree_from_ranks_of_compatible_jets_at_any_point.md)
