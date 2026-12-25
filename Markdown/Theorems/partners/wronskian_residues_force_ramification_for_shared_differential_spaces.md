# Wronskian residues force ramification at marked fibres

Let \(C\to X,\ C\to Y\) be finite separating maps \(f,h\) of smooth projective curves in characteristic \(p>0\). On each endpoint take \(d\le p\) rational \(m\)-differentials independent over the \(p\)-th powers in its function field, for the same \(m\ge0\). Suppose their pullbacks span the same subspace over \(k(C)^p\), with algebraically closed constants. Write \(D_X,D_Y\) for their Wronskian divisors and \(k=md+\binom d2\) for the tensor weight. Then coefficientwise
\[
 U=f^*D_X+k\operatorname{Diff}_f\ \equiv\ h^*D_Y+k\operatorname{Diff}_h\pmod p .
\]
There is a finer local invariant. At a point \(x\), let \(R_x\) be the residues modulo \(p\) of all orders of nonzero members of the rational span. It has exactly \(d\) elements. At a point where both maps are tame, of indices \(e_f,e_h\), one has
\[
              e_f(R_{f(P)}+m)=e_h(R_{h(P)}+m)
                      \quad\text{in }\mathbf F_p .
\]
Here addition translates every residue. Thus one may compare the entire sets even when their sums agree.

If both maps are étale, for each \(c\ne0\) the numbers of points with **Wronskian order** \(c\bmod p\), multiplied by the respective map degrees, agree.

For a common cover with basis \(\eta,t\eta,\ldots,t^{d-1}\eta\) and \(t\) separating, there is a set formula even at wild points. On any separating pullback \(f\), the order residues are
\[
  \operatorname{ord}_P(f^*\eta)
  +\big(1+\operatorname{ord}_P d(f^*t)\big)\{0,\ldots,d-1\}
                         \quad\bmod p .
\]
When \(2\le d\le(p+1)/2\) the step up to sign is determined by the set.

There is a quantitative cost for a ramified second leg. Let \(S\subset Y\) be the points where \(v_y=\operatorname{ord}_y D_Y\) is nonzero modulo \(p\), and let \(P\subset C\) be the support of the nonzero residues of \(U\). For \(y\in S\), take \(b_y\) to be the smallest positive integer prime to \(p\) solving
\[
 b_y(v_y+k)\equiv k\pmod p .
\]
Use \(b_y=\infty\) when no such integer exists, and \(w_y=1-1/b_y\). Away from \(P\), every tame point over \(y\) has index at least \(b_y\), and every wild point costs at least its full index in the different. Consequently
\[
 \deg\operatorname{Diff}_h\ \ge\
 \sum_{y\in S} w_y\big(\deg h-|P\cap h^{-1}y|\big).
\]
The same cost estimate works with any chosen exceptional set \(P\) if the local set test forces every tame index outside \(P\) above each selected \(y\) to be at least \(b_y\). This controls all fibres at once without bounding degree, monodromy or the depth of a supplied étale refinement.

[Proof by change of basis over \(p\)-th powers](../../Proofs/partners/wronskian_residues_force_ramification_for_shared_differential_spaces.md).
