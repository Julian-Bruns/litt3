# Abelian levels and fixed primitives on maximal hyperelliptic curves

Let \(q\equiv1\bmod4\) be an odd prime power and \(s\) an odd power of \(q\). Let \(X\) be hyperelliptic of genus at least two, maximal over \(\mathbf F_{s^2}\). Work geometrically. Use an input \(w\) for the [Roquette additive test](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) at \(d=2\), with

* hyperelliptic inversion sending the primitive class to its negative, automatic for prime \(q\), and
* no nonzero solution on \(X\).

Then **no connected abelian étale cover of \(X\) gives any nonzero solution for this input**. On the full tower there are just two possibilities.

1. The reciprocal test fails. There are no nonzero solutions on any finite étale level.
2. It passes. The three-dimensional solution space on the tower is absolutely irreducible. Its projective monodromy in \(\operatorname{PSL}_2(\mathbf F_q)\) preserves neither a point nor a pair on the geometric projective line.

This applies to \(X=R_Q\) with \(Q\ne q\) and \(s\) also an odd power of \(Q\), by the [local order obstruction](local_orders_bound_cartier_pairings_and_exclude_additive_solutions_on_hyperelliptic_levels.md).

## First solutions for Bolza

For \(q=5\), in the second case the group is \(A_4\) or \(A_5\). These are the exact least degrees of connected étale levels over \(X\) for the specified input.

| Group | Any nonzero solution | Nonzero discriminant | All three dimensions |
|---|---:|---:|---:|
| \(A_4\) | 4 | 4 | 12 |
| \(A_5\) | 12 | 20 | 60 |

The middle column of degrees gives an actual étale map to Bolza. In the \(A_5\) case even a level with solvable Galois closure gives no nonzero solution.

For \(X=R_{125}\) these alternatives apply to **every regular exact differential with simple zeros on the base**. Occurrence of \(A_4\) for some such input is equivalent to a separable map from \(R_{125}\) to a supersingular elliptic curve of degree 244 with one branch value and all indices two above it. The elliptic map would have to be [primitive with respect to isogenies](../quotient_geometry/rational_division_and_lifting_through_cyclic_covers.md).

These tests leave the existence of either group open. They do not impose descent on a new input chosen on a higher level.

[Proof](../../Proofs/cartier_and_spin/abelian_levels_detect_no_new_solutions_for_fixed_primitives_on_maximal_hyperelliptic_curves.md)
