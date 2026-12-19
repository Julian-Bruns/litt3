# Frobenius rank on abelian translates and the components of Raynaud theta

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) in characteristic \(p>0\), with \(k\) algebraically closed. Write \(q=p^e>1\), \(D=X^{(q)}\), \(F:X\to D\) for relative Frobenius, and \(J=\operatorname{Pic}^0(D)\).

Let \(B\subset J\) be an abelian subvariety of dimension \(d>0\), and \(E\) a numerically flat bundle of rank \(n>0\) on \(D\). This means its pullback to every smooth projective curve is semistable of degree zero. Examples include bundles trivialized on a finite étale cover and all degree-zero lines. For general \(L\) on **any translate** of \(B\), the rank of
\[
  F^*:H^1(D,E\otimes L)\longrightarrow H^1(X,F^*(E\otimes L))
\]
is at least
\[
  \min\{d,n(g-1)\}.
\]
The lower bounds for the factors of any filtration by numerically flat bundles with numerically flat quotients can be added.

**A map with arbitrary coefficients.** More generally let \(g\ge1\) and take any bundles \(M\) on \(D\), \(N\) on \(X\) and nonzero \(\phi:F^*M\to N\). On a fixed translate of \(B\), let \(c\) be the codimension of the locus \(H^0(X,N\otimes F^*L)\ne0\), taking \(c=\infty\) for the empty locus. For general \(L\) on this translate the composite
\[
 H^1(D,M\otimes L)\longrightarrow H^1(X,N\otimes F^*L)
\]
has rank at least \(\min(d,c-1)\). In particular the bound is \(d\) when the target twists never have sections.

For **numerically flat \(N\)** the bound improves to \(d\) whenever \(d<g\), or when \(d=g\ge2\) and \(\phi\) has generic rank at least two. There is no flatness hypothesis on \(M\).

**The rank-loss loci.** Put \(\mathcal B_e=F_*\mathcal O_X/\mathcal O_D\). For \(m>0\), every positive-dimensional abelian translate contained in
\[
 \{L\in J:h^0(D,\mathcal B_e\otimes L)\ge m\}
\]
has dimension at most \(g-1-m\). In particular **no component of the Raynaud theta divisor is a translate of an abelian subvariety**. This gives condition (C1) of [Tong, Remark 5.10](https://arxiv.org/pdf/0712.2046#page=43). It does not assert the separate saturation condition (C2) or rule out smaller translates in the divisor.

[Proof](../../Proofs/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md)
