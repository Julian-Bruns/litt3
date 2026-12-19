# Differences, residual divisors and the unique completion of three exact classes

Work on a smooth projective connected curve \(X\) over an algebraically closed field of characteristic three. Write \(K=k(X)\). An **exact class** is a nonzero rational exact differential modulo multiplication by nonzero cubes. Write \(\mathcal T_R\) for the classes of divisor congruent modulo three to the reduced effective divisor \(R\), and \(t_R=|\mathcal T_R|\). At \(R=0\) these are **Tango classes**, using the level-one condition as in [Hoshi](https://www.kurims.kyoto-u.ac.jp/~yuichiro/rims1917revised.pdf). Poles are allowed.

All rational differentials modulo nonzero cubes form a projective plane over \(K^3\). The exact classes form a line. The same plane is an affine space over \(\mathbf F_3\) with differences
\[
                   [\alpha]-[\beta]=d\log(\alpha/\beta)
\]
in the rational Cartier-fixed forms. Its translations take the exact line simply transitively to all projective lines.

## Pairs and the counts with prescribed poles

Ordered distinct pairs of exact classes correspond bijectively to **all** nonzero rational Cartier-fixed \(h\). For \(h=dx/x\) the pair with difference \(h\) is
\[
                           ([h/x],[xh]).
\]
Write \(A,B\) for the poles of residues \(+1,-1\), respectively. Let \(D\) consist of the zeros of \(h\) of order one modulo three. The two remainders are \(D+A,D+B\), in this order.

For **any** disjoint reduced \(A,B\) with \(\deg A\equiv\deg B\bmod3\), writing \(f_X\) for the three-rank,
\[
 \sum_{D\cap(A+B)=\varnothing}t_{D+A}t_{D+B}=3^{f_X}
                     \quad(A+B\ne0),\qquad
 \sum_D t_D(t_D-1)=3^{f_X}-1 .
\]
The sums use reduced effective \(D\) and have finite support. In the first sum only \(\deg D\le 2g_X-2+\deg(A+B)\) can contribute. In particular two distinct classes with the same remainder give a regular fixed form with precisely that remainder. Thus \(t_R(t_R-1)\le3^{f_X}-1\). At three-rank two, if three classes share a remainder, precisely one other remainder occurs twice and all the rest occur at most once. On a hyperelliptic curve each \(t_R\le2\), and equality forces \(R\) invariant under the involution.

## Every triple and the first dependence

Any four or fewer distinct exact classes are affinely independent. Given **any three distinct classes**, there is a unique completion
\[
            \alpha_0+\alpha_1+\alpha_2+\beta-\gamma=0
\]
by two more distinct classes. Labelled in order, the triple has a unique separating coordinate \(t\) with
\[
       \alpha_j=[(t-j)dt],\qquad
       \beta=[dt],\qquad \gamma=[(t^3-t)dt].
\]
The trace of the triple, meaning the sum of its logarithmic derivatives in any common frame, is \(\gamma-\beta=d\log(t^3-t)\ne0\). Permuting the triple acts on \(t\) by affine transformations over \(\mathbf F_3\). Every affine dependence of length five is of this form up to signs and reordering.

The three classes belong to one \(\mathcal T_R\) precisely when the trace is regular and \(\operatorname{div}(t\,dt)\equiv R\bmod3\). The two completing classes then have common remainder the zero orders of the trace modulo three. **All five** lie in \(\mathcal T_R\) precisely when \(\operatorname{div}(dt)\equiv R\bmod3\) and every index over \(\mathbf P^1(\mathbf F_3)\) is divisible by three. Their differences span \(1,t,t^2\) times \(dt/(t^3-t)\) over the prime field.

**Generating differences.** For five in a single configuration, differences generating the canonical line require \(R=0\). Such a five-term dependence with generating differences exists exactly when three independent regular Cartier-fixed forms generate the canonical line and satisfy a smooth conic equation over \(\mathbf F_3\). Equivalently there is a map \(t\) étale off the four rational values with different equal to index over them. It has degree \(g_X-1\).

At three-rank three, five classes with a common remainder automatically satisfy a five-term relation after relabeling, and there cannot be a sixth with that remainder.

The smallest genus admitting the generating configuration is **four**, realized by a degree-three map to the line. A positive answer to the common-cover problem in characteristic three thus requires such five classes on some étale level of every tower.

[Proof](../../Proofs/tango/tango_pairs_and_five_term_relations_in_characteristic_three.md)
