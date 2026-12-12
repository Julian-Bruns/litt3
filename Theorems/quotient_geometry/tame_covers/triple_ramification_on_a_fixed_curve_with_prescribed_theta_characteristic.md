# Triple ramification on a fixed curve with prescribed theta characteristic

Let \(C\) be a smooth projective connected curve over an algebraically closed field of characteristic \(p\ge5\). Fix **any** theta characteristic \(L\) on \(C\). In every sufficiently large degree \(d\) there is a separable \(f:C\to\mathbf P^1\) with the following properties.

* All ramification is triple, with distinct branch values. In particular the monodromy is \(A_d\).
* The induced theta characteristic \(\mathcal O_C(\tfrac12\operatorname{div} df)\) is \(L\).
* One can prescribe images at finitely many points of \(C\) and keep any finite set of values, including those images, outside the branch locus.

The degree threshold may depend on the fixed data. The construction starts with an [odd tame pencil](../odd_tame_pencils_with_one_pole_and_only_triple_finite_ramification.md). The key step is to arrange enough independent local conditions at its triple points that all its large poles can be split **while keeping \(C\) fixed**.

## Weak cubics in characteristic three

In characteristic three one can still realize **any** \(L\) with the three properties above in arbitrarily large degrees. Every ramified local extension is now cyclic cubic of different exponent four, with a simple Artin–Schreier pole. Necessarily \(d\equiv g(C)-1\bmod 2\). The construction gives a progression prime to three with step twelve.

Together with the [characteristic-two construction](triple_ramification_by_elementary_modifications_in_characteristic_two.md), this gives index three at every ramified point in every positive characteristic. It gives a [cyclic cubic quotient test](universality_is_closure_under_small_cyclic_quotients_of_one_tower.md) for common covers over algebraic closures of finite fields.

[Proof](../../../Proofs/quotient_geometry/tame_covers/triple_ramification_on_a_fixed_curve_with_prescribed_theta_characteristic.md)
