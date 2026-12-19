# One-branch maps of break four or two from exact powers

Over an algebraically closed field of characteristic \(p\) take \((p,r)=(3,4)\) or \((5,2)\). Let \(X\) be smooth, projective and connected of genus at least two.

A regular exact form \(\omega\) with \(\operatorname{div}\omega=rD\), \(D\) reduced, gives after finite étale pullback a map \(f\) to the line, unramified off infinity. Its pole divisor is \(pD\) with \(D\) pulled back, and \(df=\omega\). Every completed extension above infinity is cyclic of degree \(p\) and break \(r\). Conversely any such one-branch map gives such an exact form on its source.

These are the only pairs \((p,r)\) for which a cyclic pole of degree \(p\) and break \(r\) has differential order \(r\).

One may prescribe arbitrary cyclic completions of break \(r\) on **fewer than \(\deg D/r\)** chosen poles, on all sheets. More generally one may fix only the leading Artin–Schreier coefficient at other poles, at a cost of one condition per pole instead of \(r\), provided the total cost is less than \(\deg D\). For any fixed \(n\), one connected solvable Galois étale cover of \(X\) works for every such input and permits independent choices of the full completions at up to \(n\) additional poles upstairs, even over the same base point.

## When is the input available?

In characteristic three this works on every tower. Given any fourth root \(M^4=K\) of the canonical line, one can take \(\omega=s^4\) for a section of \(M\) with simple zeros after finite étale pullback. Such a root exists after an étale double. More precisely \(s\) with \(C(s^4)=0\) form a linear space identified with \(\operatorname{Hom}(M,B_1)\) for the bundle of locally exact forms. Simple zeros correspond to saturated inclusions. After étale pullback \(B_1M^{-1}\) is generated and pullback kills its first cohomology.

For characteristic five see the [residual degree criterion](the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) for exact squares with simple roots.

## Matching the completed fields

The target \(u^p-u=f^r\) is isomorphic to the Fermat quartic in characteristic three, and is Bolza in characteristic five. A common finite étale cover with the target exists exactly when, on some finite étale level, a map as above can be chosen with \(f^r\) Artin–Schreier trivial at every pole. A final étale step of degree at most \(p\) suffices. The proof gives the explicit coefficients to match. The construction of \(f\) alone leaves this last condition open.

[Proof](../../Proofs/primitives/one_branch_maps_of_break_four_or_two_from_exact_powers.md)
