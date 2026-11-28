# Branch partitions on the ordinary companion

Hurwitz gives the two degree and genus identities. An étale map \(O\to B\) would embed a supersingular abelian surface up to isogeny in an ordinary Jacobian. The [ordinary companion theorem](../../../Theorems/quotient_geometry/tame_covers/ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md) identifies a common cover of degree two over \(O\) with the indicated pencil on \(O\). Its six even fibres account for at least \(6\cdot61\) in the different, exactly the Hurwitz total. Every index there is therefore two, with no ramification elsewhere.

Write \(x\) for the hyperelliptic pencil. If the new pencil factors through \(x\), its rational factor has degree 61. The normalized pullback of \(B\) along that factor is connected since a rational curve has no nonconstant map to \(B\). Its double cover of the line branches only among the 126 branch points of \(O\), since all orders in the six fibres on \(O\) are even. Its genus is at most 62. Its separating degree-61 map to \(B\) forces genus at least 62, so its branch set consists of all 126 marks. This curve is geometrically \(O\), contrary to Jacobian disjointness. Hence the two pencils are independent.

## The finite vector space

Put \(q=5^9\), choose an element \(\zeta\) of order 189, and index the branch roots by \(x=\zeta^{s+3i}\) for \(s=1,-1\) and \(0\le i<63\). Since \(q\equiv-1\pmod{189}\), the coordinate \(t=(\zeta-\zeta^{-1})(x+1)/(x-1)\) puts all 126 marks in \(\mathbf F_q\). The six target marks are rational as well. [Descent at split branch contacts](../../../Theorems/quotient_geometry/split_branch_contacts_descend_hyperelliptic_pencils_and_force_rational_eighth_division.md) puts the nonzero double class in \(4JO[8](\mathbf F_{q^2})\), using a model with the chosen split coordinate. Twists agree over this quadratic extension.

Represent a partition by its even characteristic vector modulo complement. Its unique representative with even weight on each 63-cycle exists because each cycle has odd length. Form \(D\) from the nonsquare pair differences of the \(t\)-coordinates, with the row-sum correction on its diagonal. The [eighth-division formula](../../../Theorems/curve_arithmetic/frobenius_on_eighth_division_of_split_hyperelliptic_jacobians.md) identifies the allowable classes with the kernel of \(D^2+D\) on this quotient. Restricting to period \(m=3,7,9,21,63\) under simultaneous rotation gives dimensions \(4,6,16,10,22\). The period-seven and period-nine spaces intersect trivially, since a period-one representative of even weight on both cycles is zero. Their dimensions add to 22, so they span.

Rotation by \(\zeta^3\) acts on the two periods independently by the Chinese remainder theorem. The fifth-power map sends \((s,i)\) to \((-s,5i+2s)\). The former is a projectivity of the branch line and the latter takes a curve to its Frobenius conjugate. They preserve the double class condition and the geometric isogeny and rank conditions used below. For the fixed-space test the induced split-line models differ at most by projectivity and quadratic twist, which have the same squared Frobenius. Taking rotation orbits in each space and then simultaneous fifth-power orbits enumerates all \(2^{22}\) classes exactly once up to these operations.

## The two component Jacobians

Write \(Y_S,Y_T\) for the two hyperelliptic curves attached to the partition. Each must have a supersingular elliptic isogeny factor, and their two deficits \(g-\text{5-rank}\) must sum to at least three since \(4\nmid122\). [Four-group argument](../../../Theorems/jacobians/supersingular_factors_on_the_two_parts_of_a_hyperelliptic_double.md)

For a monic branch polynomial \(f\) use the semilinear matrix on \(H^1(\mathcal O)\) with entries \([x^{5j-i}]f^2\), \(1\le i,j\le g\). This follows by applying Frobenius to the usual hyperelliptic Čech basis, or by dualizing Cartier on \(x^{i-1}dx/y\). Its stabilized iterated rank is the geometric 5-rank. The powers use the fifth-power twist at every multiplication. Ordinary pieces have no supersingular elliptic factor.

For either nonordinary piece the eighth-division lemma gives another necessary condition, a nonzero fixed vector for its own \(D^2+D\). Indeed \(B\) has just its six Weierstrass points over \(\mathbf F_{25}\), since \(x^5-x\) is a nonsquare there when \(x\notin\mathbf F_5\). Equality in the Weil bound and semisimplicity give Frobenius \([5]\) over \(\mathbf F_{25}\). Its geometric elliptic subvarieties descend there since this scalar preserves them. Over \(\mathbf F_{q^2}\) their Frobenius is \([q]\), with \(q\equiv5\bmod8\). Every geometric supersingular elliptic curve is isogenous to one of these. In computing the fixed space one may use the full permutation module. The matrix \(D\) is symmetric with zero row sum, so \(D^2+D+I\) preserves parity and fixes the all-ones vector. Any kernel vector is even, and a vector mapping to all ones can be corrected by adding all ones.

The [executable finite calculation](../../curve_arithmetic/ordinary_companion_partition_check.py) constructs the field from a degree-18 factor of \(\Phi_{189}\), computes the graph and the five ranks by binary elimination, checks the two genus and rank controls, and tests every orbit. The smaller part is taken first, with either choice valid for ties.

| First applicable reason for exclusion | Orbits |
| --- | ---: |
| Trivial partition | 1 |
| Smaller component ordinary | 4,423 |
| Larger component ordinary | 9 |
| A component has zero Frobenius fixed space | 2 |
| Sum of the two deficits below three | 1 |
| **Total** | **4,436** |

The last three pairs of deficits are \((12,12),(1,2),(1,1)\). The first two have fixed-space dimensions \((0,12),(4,0)\) respectively; the third violates the sum bound. This exhausts the nonzero double classes and proves the result.
