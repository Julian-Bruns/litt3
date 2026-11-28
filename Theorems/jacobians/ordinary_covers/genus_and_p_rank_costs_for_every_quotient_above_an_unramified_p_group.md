# Genus and p-rank costs for every quotient above an unramified p-group

Version 2. Write \(\delta(X)=g(X)-f_p(X)\). Let a finite \(G=P\rtimes H\) act faithfully on a smooth projective connected curve \(U\) over an algebraically closed field of characteristic \(p\). Assume \(P\) is a \(p\)-group acting freely and \(|H|\) is prime to \(p\). Put \(D=U/P\). For **every** subgroup \(J\le G\),
\[
 \boxed{\displaystyle\delta(U/J)=
   \sum_{s\in J\backslash G/H}
   \delta\bigl(D/(s^{-1}Js\cap H)\bigr).}
\]
The residual cover \(D\to D/H\) may be ramified. In particular the complete list of defects of the tame quotients of \(D\), together with the subgroup actions, fixes the defect of every intermediate curve of this one Galois closure. For a common span the formula applies independently on each leg satisfying these hypotheses.

More generally let \(P\) be **any** normal \(p\)-subgroup acting freely, \(D=U/P\), and assume only that \(J\) acts tamely on \(U\). No complement in \(G\) is required. Write \(\bar T\) for the image of \(T\) in \(G/P\). The complete defect is determined by the centralizers and defects of prime-to-\(p\) cyclic quotients downstairs:
\[
 \delta(U/J)=\frac1{|J|}\sum_{\substack{C\le J\ {\rm cyclic}\\p\nmid |C|}}
 |C_P(C)|\sum_{T\le C}\mu([C:T])\,|T|\,\delta(D/\bar T).
\]
Include the trivial subgroup in both sums. This applies to every intermediate of a tame closure, even when \(G/P\) has order divisible by \(p\).

In odd characteristic let \(D\to C\) be a double branched at \(b>0\) points and let \(U\to D\) be an étale \(p\)-group cover Galois over \(C\). Put \(d=|P|\), choose the inertia involution \(\tau\) above one branch value, and put \(c=|C_P(\tau)|\). Its reflection quotient \(V=U/\langle\tau\rangle\) satisfies
\[
 g(V)-1=d(g(C)-1)+b(d-c)/4,\qquad
 \delta(V)=c\delta(C)+(d-c)\delta(D)/2.
\]
Every branch fibre of \(V/C\) has exactly \(c\) simple sheets and \((d-c)/2\) sheets of index two. The number of distinct conjugate new inertia groups is \(d/c\), the product of the orders of the minus eigenspaces of \(\tau\) on the successive elementary factors of a characteristic \(p\)-central series of \(P\).

**Which inertia must survive.** In the split situation, suppose an étale \(p\)-group-monodromy refinement of \(D\) maps étale to a hyperbolic curve \(Y\) whose Jacobian has no ordinary simple factor. Use \(P\) on the one-leg normal closure over \(D/H\). If \(\delta(D)=\delta(D/H)\), every inertia subgroup on \(D\) embeds in \(\mathrm{GL}(P/\Phi(P))\) under the action of \(H\). More locally any nonidentity \(t\in H\) fixing a point of \(D\) with \(\delta(D)=\delta(D/\langle t\rangle)\) must act nontrivially there. Thus every prime power \(\ell^b\) dividing an inertia order gives \(\dim_{\mathbf F_p} P/\Phi(P)\ge\operatorname{ord}_{\ell^b}(p)\) under the global equality. If \(H=C_\ell\) for a prime \(\ell\) and ramification occurs, a quotient \((\mathbf F_p)^{\operatorname{ord}_{\ell}(p)}\rtimes C_\ell\) with faithful irreducible action is forced under that equality.



[Proof](../../../Proofs/jacobians/ordinary_covers/genus_and_p_rank_costs_for_every_quotient_above_an_unramified_p_group.md).
