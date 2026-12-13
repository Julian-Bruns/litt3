# A finite test for prescribed simple ramification on the étale tower in characteristic three

Let \(X/\overline{\mathbf F}_3\) be a smooth projective connected curve of genus \(b+1\), \(S\) any reduced effective divisor and \(H=K_X(-S)\). Use absolute Frobenius \(F\), and the [plane of locally exact forms](../../Definitions/theta_cartier.md) \(B_1\) with scalars acting by cubes. Set
\[
  E_S=\ker(B_1\longrightarrow F_*(K_X|_S)),\qquad
  E_0'=E_S,\qquad E_{i+1}'=F^*E_i'\otimes H^{-1}.
\]
All these bundles have rank two and determinant \(H\).

The following are equivalent.

1. On some connected finite étale \(v:Z\to X\) there is a separable map \(t:Z\to\mathbf P^1\) with simple ramification precisely at \(v^*S\) and none elsewhere.
2. On some such level \(v^*E_S\) is the sum of two copies of a line.
3. \(E_i'\simeq E_S\) for some \(i>0\).

On any given level the first two conditions are equivalent there. The pencil is unique up to target projectivity there, and has degree \((\deg v)(\deg S-2b)/2\). The third condition has a **terminating test** by successively testing generation after a fixed twist and repetition. A return at \(i\) gives a realizing level of degree at most \(3^i(3^{2i}-1)\).

## The same bundle on the double

If \(\pi:Y\to X\) is a connected double with branch set \(S\), write \(\pi_*\mathcal O_Y=\mathcal O_X\oplus L^{-1}\). The invariant and anti-invariant summands are
\[
                  \pi_*B_{1,Y}=B_{1,X}\oplus(E_S\otimes L).
\]
Thus one may test projective periodicity of the **anti-invariant summand** alone. By the [critical branch test](the_common_cover_problem_for_cyclic_covers_branched_at_the_critical_points_of_a_pencil.md), universality in characteristic three is equivalent to \(X\sim Y\) for doubles with this periodicity, where \(\sim\) requires a connected common finite étale source.

For \(X=\mathbf P^1\), the bundle \(E_S\) splits as
\[
             \mathcal O(-1-d(S))\oplus\mathcal O(-1-|S|+d(S))
\]
with \(d(S)\) from [branch interpolation](../jacobians/ordinary_partitions_of_hyperelliptic_branch_points_in_characteristic_three.md#nearest-ordinary-partition). In particular an even set of at least two points is the full simple critical set of a rational function **exactly when its hyperelliptic double is ordinary**. For a double of genus \(g\) the function has degree \(g+2\).

## A sharp weighted count

For any rational exact class on a level \(Z\), let \(R\) consist of its points of order one modulo three. On this level use \(S\) for its pullback. The associated saturated line in \(v^*E_S\) has degree
\[
       \frac{2b_Z-\deg S-e}{3},\qquad
       e=|R\setminus S|+2|S\setminus R| .
\]
Thus semistability of \(E_S\) is equivalent to \(e\ge (\deg S-2b_Z)/2\) for every class on every étale level. It already suffices to check this on \(X\).

When \(t\) exists on \(Z\), the class \([(t-u^3)dt]\) has
\[
                            e=\deg t+3\deg u
\]
for every morphism \(u:Z\to\mathbf P^1\), including constants. These are all the classes. The minimizing family itself recovers the pencil.

[Proof](../../Proofs/quotient_geometry/a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md)
