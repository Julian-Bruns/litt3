# Finite truncation of abelian étale towers with fixed prime support

Let \(X/\overline{\mathbf F}_p\) be smooth projective connected of genus \(g\ge2\). Assume \(JX\) is geometrically simple or \(X\) has genus two. Fix a finite set \(S\) of primes, which may contain \(p\). For \(0<\delta\le1/2\), there is a single connected finite abelian cover \(T\to X\) with prime support in \(S\) with the following property.

Let \(Z\to X\) be any connected finite abelian cover with prime support in \(S\). Every separating map \(Z\to Y\) to a smooth projective connected \(Y\) of genus at least two descends to an intermediate curve \(Z_0\) dominated by \(T\) over \(X\) if every simple factor of \(JY\) has a Newton slope in \([\delta,1-\delta]\). If the second leg is étale, so is the descended leg. In particular a common cover with abelian first-leg monodromy supported in \(S\) exists for such a target if and only if \(T\) admits an étale map to \(Y\).

For **all** \(Y\) of genus between two and \(h\) with nonordinary Jacobian, one cover \(T_h\) suffices for all étale second legs. Other factors may be ordinary. In the construction for \(\delta=1/h\), multiply the exponent by the \(S\)-part of \(\operatorname{lcm}(1,\ldots,4(h-1))\).

The tame bound comes from the orders of the prime-to-\(p\) points of \(S\)-primary support on the Raynaud theta divisor. The conclusion also holds whenever this torsion set is finite and the [formal direction bounds](raynaud_theta_controls_unramified_cyclic_p_towers.md) hold. The formal direction hypothesis is unnecessary when \(p\notin S\).

If \(\Theta\) contains no translate of a positive-dimensional abelian subvariety, the bounds are effective. Frobenius displacement computes the entire relevant tame torsion set through proper intersections of translates. A finite Cartier calculation then certifies the required \(p\)-bound. Given equations for the endpoints with \(JY\) nonordinary, existence of a common cover with abelian first leg supported in \(S\) is decidable. No isogeny decomposition of the target is needed.

Under the common slope-interval hypothesis, the supremum of \(\deg(Z\to Y)(2g(Y)-2)/(2g(Z)-2)\) over separating second legs and abelian first legs supported in \(S\) is attained on \(T\) whenever the set is nonempty. If there is no span with those first legs, the supremum is at most \(1-1/(2g(T)-2)\), with value zero for an empty set.

[Proof](../../Proofs/jacobians/fixed_prime_support_abelian_towers_truncate_for_nonordinary_targets.md)
