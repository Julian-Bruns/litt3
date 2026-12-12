# Generation of stable rank-two bundles by cyclic étale covers

Let \(X/\overline{\mathbf F}_p\) be smooth projective connected of genus \(g\ge2\), and \(E\) stable of rank two and degree \(2g-2\). Fix any finite set \(S\) of primes containing \(p\).

**After at most two cyclic étale steps of orders prime to \(S\), the pullback of \(E\) is globally generated.** One step suffices if \(g>5\), or if \(2\notin S\) and \(\det E\otimes K_X^{-1}\) has order prime to \(S\).

More precisely the following are equivalent.

1. Some abelian étale cover of order prime to \(S\) gives a nonzero section.
2. The divisor \(\Theta_E=\{T\in\operatorname{Pic}^0 X:h^0(E\otimes T)>0\}\) contains a point of order prime to \(S\).
3. One cyclic étale cover of order prime to \(S\) gives global generation.

Failure requires every component of \(\Theta_E\) to be a fibre of an elliptic quotient of the Jacobian inducing a degree-two map on \(X\). There must be at least two such quotients with distinct kernels.

## Exact differentials

In characteristics two and three a **single cyclic étale cover** of degree avoiding any given finite set of primes makes the locally exact differential bundle globally generated. In characteristic two one can even generate \(F_*\theta\) for the canonical theta characteristic \(\theta\). Thus a general exact regular differential on the cover has only double zeros in characteristic two or only simple zeros in characteristic three. The statement about zeros on unrestricted étale levels in all characteristics is part of [Cartier lifting](../cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md).

## Geometric input

Over any algebraically closed field, the locus of degree-zero twists giving sections of a stable rank-two bundle of degree \(2g-2\) has dimension at most \(g-1\). In degree \(2g-3\) the bound is \(g-2\). Thus for a dense set in **any one** component of \(\Theta_E\), the corresponding twisted sections span every fibre of \(E\) after identifying their one-dimensional twisting factors.

[Proof](../../Proofs/jacobians/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md)
