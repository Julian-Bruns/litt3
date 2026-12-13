# One mark and pole counts for positive sublines in rank two

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p>0\). Consider
\[
  0\longrightarrow\mathcal O\longrightarrow E\longrightarrow A
       \longrightarrow0,\qquad
     \deg A>0,\quad 0\ne e\in H^1(X,A^{-1}).
\]
On a connected finite étale level, \(E\) admits a positive line filtration exactly when it acquires a second independent section, equivalently a positive line. This is impossible for \(e\) killed by a Frobenius power.

For \(F^n e\ne0\) for every \(n\), fix **any point** of \(X\). On some connected finite étale level \(Y\) there is a point \(P\) above it and a nonzero map \(\mathcal O(P)\to A\) whose pullback extension \(E_P\) has the following form.

* Its image \(c\in H^1(Y,\mathcal O)\) is killed by \(F^a\) for some \(a\ge1\). With \(q=p^a\) write \(c\) via local regular functions whose differences are \(q\)-th powers, taking the roots of the differences as cocycle. Their common differential is **nonzero at \(P\)**. One can require \(a\) arbitrarily large.
* A positive subline of \(E_P\) on any level gives one of \(E\) there. Thus for proving existence for all these extensions it suffices to treat the indicated degree-one cases. Each such case itself has extension class surviving every Frobenius power.

## Exact count for degree one

For any such \(c,P\), choose a rational representative \(f\) modulo \(q\)-th powers, locally equal to the displayed functions modulo \(q\)-th powers, regular and zero at \(P\). Then the [first étale line slope](../sections/positive_line_filtrations_and_cohomology_on_the_etale_tower.md) of \(E_P\) is
\[
    \max\left(0,\ \sup_{u,g}
    \frac{\#\{Q\mid P:(u^*f+g^q)(Q)=0\}
              -\deg(u^*f+g^q)_\infty/q}
         {\deg u}\right),
\]
where \(u:Z\to Y\) runs through connected finite étale levels and \(g\in k(Z)\). Each zero counted is simple. Thus the remaining question for these extensions is to hit more points above one mark than the pole degree divided by \(q\). An arbitrarily close approach to equality need not supply a positive line.

[Proof](../../Proofs/primitives/one_mark_and_pole_counts_for_positive_sublines_in_rank_two.md)
