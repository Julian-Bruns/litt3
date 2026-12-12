# Proof by connected iterates and a transition matrix on points

[Statement](../../Theorems/quotient_geometry/uniformly_small_fibre_intersections_from_one_infinite_return.md). For an equal-degree span write \(M(x,y)\) for the number of edges from \(x\) to \(y\) divided by the degree. This matrix is doubly stochastic, and the **full** product corresponds to matrix multiplication. We retain connectedness separately.

## Connected iterates on a fixed level

Start with the self-span through the given path on the curve at its starting point, and denote its germ by \(\gamma\). Let \(X_i\) be the component of the length-\(i\) path space through the repeated marked path, with \(X_0\) the endpoint. Forgetting either the first or last step gives finite étale maps \(X_{i+1}\to X_i\) of the same degree by Riemann–Hurwitz. These degrees are nonincreasing by base change, so eventually constant, say \(s\).

For an index \(i\) in this range put \(L=X_i\) and let \(T\) be the self-span with source \(X_{i+1}\) and these two legs. All its full powers are connected, since \(X_{i+j}\) is a component of \(T^j\) and already has its full degree \(s^j\). Indeed successive overlapping paths of length \(i+1\) specify the longer path. In the coordinate given by the first vertex, the distinguished germ of \(T^j\) is \(\gamma^j\).

The generic number of distinct outputs of \(T^j\) is unbounded. Otherwise the joint normalizations have bounded degree over \(L\). There are only finitely many such connected étale covers by finite generation of the geometric fundamental group, and only finitely many second étale maps from any of them to \(L\). For the latter use the finite type scheme of maps of the specified degree, whose tangent space at each such map vanishes by negativity of the pulled back tangent line. Only finitely many return germs at the marked point would occur, a contradiction.

## Uniform decay outside a finite set

Write \(M\) for the matrix of \(T\). There is at most one minimal finite nonempty subset closed under transitions. Any finite closed subset is closed also under reversal by double stochasticity. If two disjoint ones existed, torsion of degree-zero line bundles gives a nonconstant function on \(L\) whose divisor is a positive multiple of one set minus a positive multiple of the other. Its two pullbacks differ by a constant factor. This bounds the generic number of outputs of every power by the degree of that function. Write \(C\) for the unique minimal set or the empty set. Every finite closed subset is contained in \(C\) by taking differences.

We claim
\[
                      \sup_{x,y\notin C} M^j(x,y)\longrightarrow0 .
\]
Here is a proof including uniformity in the starting point. Work on the complement. If some entry stays at least \(\delta>0\) for arbitrarily long walks, all the intermediate probability rows \(v\) starting at that same point have maximum at least \(\delta\). Their squared \(\ell^2\)-norms decrease, with total loss at most one. Hence there are such rows \(v_i\) with
\[
                   \|v_i\|_2^2-\|v_i M^i\|_2^2\longrightarrow0
\]
by taking arbitrarily many successive blocks of length \(i\).

For fixed \(h\) the loss after \(h\) steps is
\[
 \sum_{x,y} M^h(x,y)\big(v_i(x)-(v_i M^h)(y)\big)^2 .
\]
Every positive matrix entry here is at least \(s^{-h}\). Thus all outputs from a maximizing point of \(v_i\) have mass at least \(\delta/2\) for \(i\) large. Take \(h\) with generic output count greater than \(2/\delta\). The maximizing points must belong to a fixed finite set, since the distinct generic images of a finite étale span stay distinct off finitely many points.

Pass to a pointwise convergent subsequence with the maximizing point fixed. The limit \(v\) has mass at most one and a value at least \(\delta\). Since columns have finite support, for every \(h\) and every possible path \(x\to y\) of length \(h\),
\[
                              v(x)=(vM^h)(y).
\]
Consequently the sets where \(vM^j\ge\delta\) are nonempty, have bounded size, and pass exactly to one another along all edges. They all lie in the same finite exceptional set by the argument with \(h\). Some set repeats, and the union along the resulting cycle is finite and closed outside \(C\), a contradiction.

## Removing the remaining set

There is a connected equal-degree span \(A\) on \(L\) for which \(\sum_{x,y\in C}M_A(x,y)\) is arbitrarily small. Indeed, bring the original family to \(L\) as follows. On its original vertex use loop paths going out along fixed paths to the other vertices, traversing one edge and coming back along the chosen path from its end, with reversed paths also allowed. Include the paths going out and immediately back. Use all components and pull these self-spans to \(L\) on both ends, again keeping all components. There can be no finite point orbit. A finite invariant set upstairs projects to one downstairs, and transporting it out along the chosen paths gives finite sets preserved by every edge because the return paths are available.

Average the matrices of this finite family and their transposes. On \(\ell^2(L(k))\) the resulting self-adjoint contraction has no nonzero fixed vector. A fixed vector has equal values across each edge by the sum of squared differences, and orbits are infinite. By mean ergodicity the Cesàro averages of powers send the indicator of \(C\) to zero in norm. Each average is a convex combination of matrices of connected spans by degree-weighting the components. This proves the assertion about \(A\).

Take **any component** of the word \(T^m,A,T^n\). When \(x,y\in C\) its transition probability from \(x\) to \(y\) is at most the displayed sum for \(A\), since the component surjects with constant degree onto \(A\), and both intermediate points must lie in \(C\). When \(x\notin C,\ y\in C\), projecting to the first path of length \(m\) bounds the probability by
\[
                (\deg A)\,|C|\,\sup_{u,v\notin C}M^m(u,v)
\]
since the first path must end at a point that can reach \(C\) across \(A\). When \(y\notin C\), project to the last path of length \(n\). Its starting point lies in a set of size at most \(s^m\deg A\) for fixed \(x\), giving the bound \(s^m(\deg A)\sup_{u,v\notin C}M^n(u,v)\). Choose \(A\), then \(m\), then \(n\). This proves the claim on \(L\).

To change endpoints attach fixed connecting spans from \(X\) and \(Y\) to \(L\), taking any component. Each fixed input or output gives a bounded finite set on \(L\). Projection to the middle span has constant degree and the ratios of the outer degrees to the projection degree times the middle degree are fixed by Riemann–Hurwitz. Thus only a fixed factor is lost. Joint normalization divides all fibre counts and both degrees by the same factor.

## The return test

For completeness let \(f=x+a x^2+b x^3+\cdots\) in odd characteristic with \(a(b-a^2)\ne0\). If \(h=x+c x^{r+1}+e x^{r+2}+\cdots\), \(r\equiv1\bmod p\), the \(p\)-fold iterate minus \(x\) equals \((h^*-1)^p x\), with \(h^*\) substitution. The coefficient at \(pr+1\) is zero by the factor \(1+(p-1)r\). The coefficient at \(pr+2\) is nonzero precisely when \(c\ne0\) and \(e\ne0\) for \(r>1\), or \(c\ne0\) and \(e\ne c^2\) for \(r=1\). Indeed among the \(p\) substitutions of the difference operator we must take the second term once. Only the step starting at exponent \(1+(p-2)r\) contributes, since otherwise the leading factors or the second coefficient at exponent divisible by \(p\) vanish. At that step the second coefficient is \(-e\) plus \(c^2\) if \(r=1\).

Apply this first to \(f\). For later powers \(h=f^{p^j}\) with \(r>1\), commutation with \(f\) in degree \(r+3\) gives \(ae=c(b-a^2)\), so induction never terminates. Finally two rotations as in the criterion give such a germ by taking their commutator. In the coordinates of the first, the second is a scaling conjugated by a jet with both \(A\) and \(B-A^2\) nonzero. Conjugating a tangent-to-identity jet by a scaling acts on these two additive coordinates with weights one and two. The commutator thus has both nonzero since both orders exceed two.
