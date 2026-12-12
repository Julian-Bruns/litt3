# Proof by elliptic contraction and removal of branch points

[Statement](../../../Theorems/quotient_geometry/tame_covers/universality_is_closure_under_small_cyclic_quotients_of_one_tower.md). Use transitivity of \(\sim\) by forming a connected component of a fibre product over each middle curve.

## Controlling the branch values

Begin with a separable map \(f:Y\to\mathbf P^1\) with only indices \(1,\ell\) and distinct branch values for the ramification points. For \(\ell=2\) use a [general function](../a_bounded_branch_double_cover_test_for_the_full_common_cover_problem.md#linking-arbitrary-endpoints) with a large reduced pole divisor of any sufficiently high degree. In characteristic two each different exponent at ramification is then two. For \(\ell=3\) use [triple ramification in characteristic two](triple_ramification_by_elementary_modifications_in_characteristic_two.md) or [the spin construction in odd characteristic](triple_ramification_on_a_fixed_curve_with_prescribed_theta_characteristic.md). In characteristic three the resulting local cubics have jump one. The map can be chosen unramified on both prescribed sets, with distinct values there away from the branch values. For doubles this follows by the same independent jet argument, and for triples use the assertion with prescribed unramified points. Choose the degree prime to the listed primes, allowing a factor two in the cubic row when forced by parity.

Choose the target values among the branch values of \(H\) when constructing the diagram. In the constructions below, postcompose \(f\) by a rational map unramified on its branch values, sending them all to one chosen target \(b\). Send also the values at points required to branch in \(Z/Y\) to \(b\), and those at points required to stay unramified to a point outside the whole branch set of \(H\), again without ramifying. We may always prescribe at least one point to branch.

### Tame case

Of the five or four target points take all except \(b\) as the branch set \(B\) of a cyclic degree-\(\ell\) elliptic quotient \(\pi:E\to\mathbf P^1\). In odd characteristic use the double, in the tame cubic row the cubic equivalent to \(u^3=x(x-1)\). Take a ramification point as origin. Use [Lattès interpolation](lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md) for the postcomposition, of degree \(M^2\) with \(M\) avoiding the listed primes. All its ramification is of index \(\ell\) over \(B\).

### Wild double

Normalize the three values to \(0,1,\infty\) and take \(b=1\). A ramified quadratic of different exponent two is given by an Artin–Schreier simple pole. Use [interpolation of first jets](lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md#first-jets-in-characteristic-two) with the prescribed three local classes. At each branch value of \(f\) prescribe derivative equal to the desired coefficient at one divided by the original simple-pole coefficient there, in the chosen parameters. This carries each ramified sheet to exactly the desired extension. At a point \(P\) required to branch in \(Z/Y\) with prescribed simple-pole coefficient \(c_P\), make the derivative of the composite equal to the target coefficient at one divided by \(c_P\), using the chosen parameter at \(P\). This is possible since \(f\) is unramified there. Use any invertible derivative for the remaining interpolation points. All new ramification realizes the prescribed extensions as well.

### Wild cubic

Normalize the two jump-two values to zero and infinity and the jump-one value to \(b=1\). Use [interpolation of first jets in characteristic three](lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md#first-jets-in-characteristic-three). Just as for doubles, an invertible derivative matches the simple-pole coefficient at each branch value of \(f\) to the desired one at \(b\). For each additional point just prescribe an invertible derivative. All branching of the postcomposition is over the two remaining values with the prescribed local extensions.

### Count and minimality

The maps never ramify in succession. For a composite of degree \(d\) with \(v\) branch values and different exponent \(\delta\) on ramified sheets, Riemann–Hurwitz gives \(2g(Y)-2\le d(-2+v\delta/\ell)\), proving minimality for hyperbolic \(Y\) in the first three rows. The same inequality, and even branch count for a tame double, give enough values on \(H\). In characteristic two the ordinary genus-two model is [an Artin–Schreier double with three simple poles](../../../Theorems/cartier_and_spin/two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md).

For the simultaneous examples in the statement, scaling \(x\) by a primitive cube root on \(y^2=x^6-1\) has four fixed points. In characteristic two the transformation \(x\mapsto1/(x+1)\) preserves the displayed right side and fixes two fibres of size two pointwise. Thus both cubic quotients have genus zero. In characteristic three the stated Artin–Schreier example has total different \(6+6+4\), giving genus six.

## The two projections

Normalize the product of this composite with \(H\to\mathbf P^1\). Every ramified completed extension from \(Y\) is already present on \(H\), by tame uniqueness or the jet prescription. Hence the projection to \(H\) is étale. The projection to \(Y\) is ramified exactly on the unramified sheets over branch values of \(H\), including the point prescribed above. The extension is therefore connected cyclic of degree \(\ell\) over \(Y\), and the degree over \(H\) is \(d\).

The use of an elliptic isogeny to contract a branch set comes from [Bogomolov and Tschinkel, §2](https://math.nyu.edu/~tschinke/papers/yuri/02ram/ram4.pdf). Controlling the primary components lets the contraction descend to the line with a prescribed nonbranch value of the elliptic quotient as target.

## Solvable, symmetric and alternating steps

In the double rows take the initial degree \(n\) to be a sufficiently large prime and require at least one ramification point in \(Z/Y\). Write \(R\) for the postcomposition on the line. The normalization \(V\) obtained by pulling \(H\) back along \(R\) is connected since the extra point gives a ramified sheet. It is an étale level of \(H\) by the same local calculation. A Lattès map for an elliptic double has Galois closure group a quotient of \(E[M]\rtimes\{\pm1\}\), using the Galois map \(\pi[M]\). Taking one or two such steps gives derived length at most four, since the kernel over the outer closure is a subgroup of a product of groups from the inner step. Base change to \(H\) only takes subgroups and quotients. The degree is an odd square on choosing the multipliers odd.

The initial \(f\) has monodromy \(S_n\). Its inertia generators are transpositions and their conjugates generate a transitive group, so the graph of transpositions is connected. The quadratic field of \(V\) is disjoint from that Galois closure since it branches also away from the branch values of \(f\), at the image under \(f\) of the extra point. Consequently \(Z\to V\) has the full \(S_n\) as monodromy. The involution acts on the coordinate from \(H\) in both products. This proves the assertion and the quotient test since \(Y\) was arbitrary.

For cubics use the same intermediate construction. The elliptic steps have Galois closures given by subquotients of translations extended by a cyclic group of order three. The first map \(f\) has monodromy \(A_n\), with \(n\) as in the statement. For \(n\ge5\) its Galois closure has no cyclic cubic quotient, so base change by the cyclic cubic defining \(V\) preserves that monodromy.

## Reducing cyclic quotients to \(r\) points

Assume the stated closure for \(r\) points. Suppose \(Z_0\sim H\) and \(Z_0\to Y_0\) is a cyclic degree-\(\ell\) quotient with hyperbolic base. Write \(n\) for its branch count. If zero there is nothing to prove. In the tame double case \(n\) is even. In the tame triple case \(n\ge2\) since a principal divisor cannot have just one valuation nonzero modulo three.

For wild cubics always pull back by an étale cyclic cover of degree \(m=4\) of \(Y_0\). For the other cases, if \(n<r\), pull back by a connected étale cyclic cover of degree \(m=\ell\) in the tame rows and \(m=3\) in the wild double row of \(Y_0\). The new source is étale over \(Z_0\) and connected by ramification of the cyclic quotient. The branch count becomes \(mn\ge r\), and the new base is equivalent to \(Y_0\). For wild cubics we can now reserve three points of the same jump to be the last three.

For \(n>r\), choose a cyclic degree-\(\ell\) cover \(Z_1\to Y_0\) branched precisely at a subset of \(n-r/\ell\) of the points. In the wild cases prescribe the identical completed extensions there by the [principal parts construction](../a_bounded_branch_double_cover_test_for_the_full_common_cover_problem.md#prescribing-quadratic-ramification), using \(F-1\) also for cubics. For wild cubics retain the three reserved points. Each step omits one point, so the three lifts in the next comparison have the same jump. In the tame rows use Kummer theory. In the triple case any count at least two is a sum of twos and threes, so assign nonzero exponents summing to zero modulo three. In the tame double case the count is even.

The normalized compositum is connected because the prime-degree fields have distinct branch sets. It is étale over \(Z_0\), since every branch of \(Z_1\) already has the same completed extension there. It is cyclic of degree \(\ell\) over \(Z_1\), branched at just the \(r\) lifts of the omitted points. The hypothesis gives \(Z_1\sim H\). Repeat on the same base with the smaller branch list, stopping at \(r\). Thus all cyclic degree-\(\ell\) quotients with hyperbolic base preserve the class. Apply this to the diagram to obtain \(Y\sim H\). Necessity is immediate.

## Testing actual levels of the fixed curve

In the stated test on \(V\), the curve \(Z=V/N\) shares the source \(V\) with \(H\). Conversely given \(Z\sim H\) and the cyclic quotient to \(Y\), choose an actual common étale source \(A\to Z,H\). Take the Galois closure \(V\) of \(A\to Z\to Y\). Its map to \(Z\) is étale since \(Z/Y\) is Galois and the fields over \(Z\) being joined are conjugates of the étale extension \(A/Z\). In particular \(V\to A\to H\) is étale. Take \(P=\operatorname{Gal}(V/Y)\) and \(N=\operatorname{Gal}(V/Z)\). This proves the equivalence without assuming a common Galois cover of \(H\) and \(Y\).
