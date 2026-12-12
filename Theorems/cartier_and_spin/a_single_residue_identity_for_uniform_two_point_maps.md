# A single residue identity for uniform two-point maps

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic \(p\). Use \(K=\omega_X\), the canonical theta characteristic \(\theta\) for \(p=2\), and the fixed targets \(H\) from the [even](../quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_three_and_four_on_every_tower_in_characteristic_two.md) and [odd](../quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_on_every_tower_in_odd_characteristic.md) two-point constructions.

| \(p\) | \((S,M)\) | \((q,e)\) |
|---|---|---|
| 2 | \((\theta^3,\theta)\) | \((4,5)\) |
| 3 | \((K^4,K)\) | \((3,5)\) |
| 5 | \((K^2,K)\) | \((5,3)\) |
| 7 | \((K^3,K^2)\) | \((7,2)\) |

Choose a section \(s\) of \(S\) with simple zero divisor \(D\). For each \(P\in D\), choose an \(e\)-th root \(\lambda_P\in M_P\) of the derivative \(s'(P)\in (S K)_P=M_P^e\). Use a parameter \(z\) and the frames from \(dz\) (or its canonical square root). Write \(s=c_P z+\cdots\) in these frames. In the same convention for principal parts require
\[
  \sum_{P\in D}\left[\frac{1}{c_P^2 z}\right]
     =F^{a*}\sum_{P\in D}\left[\frac{\lambda_P}{c_P z}\right]
   \quad\text{in } H^1((M/S)^q),\qquad q=p^a .
\]
Here \(F\) is absolute Frobenius, \(M/S=M\otimes S^{-1}\), and the right sum before pullback belongs to \(H^1(M/S)\). The parts are intrinsic. Equivalently for every \(f\in H^0(K(S/M)^q)\),
\[
               \sum_P\frac{f(P)}{c_P^2}
        =\left(\sum_P\frac{\lambda_P(C^a f)(P)}{c_P}\right)^q
\]
with Cartier acting in the pulled-back frames. For fixed \(s\) this is a finite choice of roots and linear algebra.

**A curve \(Y\) shares a finite étale cover with the indicated target exactly when this identity holds on some connected finite étale \(X\to Y\) for some \(s\) and root choices.** A solution gives a map on \(X\) itself to the two-point line with uniform local class. The target for \(p=5\) here is the genus-five abelian cover in the odd construction. The [Bolza test](one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md) concerns a different target.

The left class never vanishes. It can always be put in the image of \(F^{a*}\) on some étale level by a suitable choice of \(s\). The condition remaining on its preimage is the restriction to \(e\)-th roots. At fixed \(s\) and fixed root choices, a failed identity stays false after every étale pullback. New sections and new choices on different sheets remain allowed.

[Proof](../../Proofs/cartier_and_spin/a_single_residue_identity_for_uniform_two_point_maps.md)
