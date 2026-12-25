# Bounded-degree domination preserves connected target covers

Let \(k=\overline{\mathbf F}_p\) for **any** prime \(p\ge2\), and fix \(\ell\in\{2,3\}\) with \(\ell\ne p\). Suppose a smooth projective connected curve \(X/k\) (necessarily of genus at least two) has a connected finite étale cover \(X_1\to X\) and a separating map \(b:X_1\to E\) to an elliptic curve \(E/k\) (ordinary or supersingular) such that every ramification index in one fibre \(b^{-1}(e)\) is divisible by \(\ell\).

## Bounded-degree domination with point avoidance

For any connected finite étale \(X_0\to X\), any smooth projective connected curve \(Y/k\), and any prescribed finite sets \(T\subset X_0(k)\) and \(S_Y\subset Y(k)\), there exist connected finite étale covers \(u:Z\to X_0\) of **arbitrarily large genus** (equivalently arbitrarily large degree over \(X_0\)) equipped with a separating map \(h:Z\to Y\) of uniformly bounded degree
\[
  \deg(h)\;\le\;2\deg(b)\deg(X_0/X)
\]
satisfying all of the following simultaneously:

* **Genuine ramification (\(\pi_1\)-surjectivity):** Every connected finite étale cover of \(Y\) pulls back connected to \(Z\). Equivalently, \(h_*:\pi_1(Z)\twoheadrightarrow\pi_1(Y)\) is surjective, so pullbacks along \(h\) preserve degrees and deck groups throughout the entire étale tower of \(Y\).
* **Finite point and ramification avoidance:** \(h\) is **unramified over \(S_Y\)**, and \(h\bigl(u^{-1}(T)\bigr)\cap S_Y=\varnothing\).

## Curve classes satisfying the \(\ell\)-elliptic-fibre criterion

The \(\ell\)-elliptic-fibre criterion is inherited upward along arbitrary separable maps from étale covers: if some connected finite étale cover \(X_1\to X\) admits a separating map \(f:X_1\to C\) to a curve \(C/k\) satisfying the \(\ell\)-elliptic-fibre criterion with \(b_C:C_1\to E\), then \(X\) also satisfies it with \(\deg(b)\le\deg(f)\deg(b_C)\). In particular:

* **Odd characteristic (\(p\ge3\)):** Every hyperelliptic curve \(X/k\) of genus at least two satisfies the \(\ell=2\) criterion with \(\deg(b)=2\) (and every ramification index of \(h\) divides \(4\)). More generally, **every** smooth projective connected curve \(X/k\) of genus at least two admitting a cyclic Galois cover \(X\to\mathbf P^1\) of **any** degree \(m\ge2\) prime to \(p\) (as well as every curve with a finite étale cover mapping separably to such a curve) satisfies the \(\ell\)-elliptic-fibre criterion for \(\ell=2\) or (when \(p\ge5\)) \(\ell=3\).
* **Characteristic \(p\ne3\) (including \(p=2\)):** Every cyclic trigonal curve \(X/k\) of genus at least two satisfies the \(\ell=3\) criterion with \(\deg(b)=3\) (and every ramification index of \(h\) divides \(6\)). More generally, every cyclic \(3^a\)-cover of \(\mathbf P^1\) of genus at least two (\(a\ge1\)), including the ordinary genus-two curve \(y^2+y=x+1/x+1/(x+1)\) in characteristic two, as well as every curve with a finite étale cover mapping separably to one, satisfies the \(\ell=3\) criterion.

In particular, any two curves over \(\overline{\mathbf F}_p\) satisfying the \(\ell\)-elliptic-fibre criterion (for possibly different primes \(\ell\in\{2,3\}\setminus\{p\}\)) have mutually surjective maps of étale fundamental groups after replacing each source group by an open subgroup. Thus every quotient-monotone invariant unchanged by passing to open subgroups takes the same value on all such curves.

## Fundamental group schemes and adjoint trace fields

The same comparisons induce faithfully flat maps on the essentially finite, \(F\)-divided, and \(S\)-fundamental group schemes. In particular the corresponding monodromy of a target bundle in any of these categories is preserved by pullback. Virtual spectra of such monodromy groups, without conditions involving the degree of the canonical bundle, are universal across all curves satisfying the \(\ell\)-elliptic-fibre criterion.

For any \(X\) satisfying the \(\ell\)-elliptic-fibre hypothesis, every adjoint trace field that occurs for a rank-two cyclotomic compatible system with dense geometric projective monodromy on a smooth projective curve occurs on some finite étale cover in every tail of \(X\). This holds also for the fields arising from constituents of abelian schemes, with no restriction on the normalized Hodge degree.

[Proof](../../Proofs/pencils/primitive_bounded_degree_domination_of_etale_tails.md)
