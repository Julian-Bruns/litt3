# Wronskian residues force ramification at marked fibres

Let \(C\to X,\ C\to Y\) be finite separating maps \(f,h\) of smooth projective curves in characteristic \(p>0\). On each endpoint take \(d\le p\) rational \(m\)-differentials independent over the \(p\)-th powers in its function field, for the same \(m\ge0\). Suppose their pullbacks span the same subspace over \(k(C)^p\), with algebraically closed constants. Write \(D_X,D_Y\) for their Wronskian divisors and \(k=md+\binom d2\) for the tensor weight. Then coefficientwise
\[
 U=f^*D_X+k\operatorname{Diff}_f\ \equiv\ h^*D_Y+k\operatorname{Diff}_h\pmod p .
\]
Only residues are intrinsic to each span. If both maps are étale, for every nonzero residue \(c\) the numbers of points with that residue, multiplied by the two map degrees, agree exactly.

There is a quantitative cost for a ramified second leg. Let \(S\subset Y\) be the points where \(v_y=\operatorname{ord}_y D_Y\) is nonzero modulo \(p\), and let \(P\subset C\) be the support of the nonzero residues of \(U\). For \(y\in S\), take \(b_y\) to be the smallest positive integer prime to \(p\) solving
\[
 b_y(v_y+k)\equiv k\pmod p .
\]
Use \(b_y=\infty\) when no such integer exists, and \(w_y=1-1/b_y\). Away from \(P\), every tame point over \(y\) has index at least \(b_y\), and every wild point costs at least its full index in the different. Consequently
\[
 \deg\operatorname{Diff}_h\ \ge\
 \sum_{y\in S} w_y\big(\deg h-|P\cap h^{-1}y|\big).
\]
This controls all fibres at once without bounding degree, monodromy or the depth of a supplied étale refinement.

[Proof by change of basis over \(p\)-th powers](../../Proofs/cartier_and_spin/wronskian_residues_force_ramification_for_shared_differential_spaces.md).
