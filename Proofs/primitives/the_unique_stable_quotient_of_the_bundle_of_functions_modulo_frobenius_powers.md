# Proof by testing the earlier factors against Cartier

[Statement](../../Theorems/primitives/the_unique_stable_quotient_of_the_bundle_of_functions_modulo_frobenius_powers.md). The inclusions by taking powers give exact sequences
\[
              0\to B_{m-1}\to B_m\to S_{m-1}\to0
\]
with \(B_0=0\). All \(S_j\) are stable by [Joshi's theorem](../../Definitions/theta_cartier.md) and [Sun's theorem on Frobenius direct images](https://arxiv.org/abs/math/0611360). Euler characteristics give their slopes. General acyclicity follows by projection formula from Raynaud's theorem for \(B_1\), since \(T\mapsto T^{p^j}\) is surjective. The factors have distinct ranks.

Suppose \(m>j+1=r\). A map \(B_m\to S_j\) gives by composition
\[
                    F_*^m\mathcal O_X\longrightarrow F_*^r K_X
\]
whose image is killed by \(F_*^{r-1}C\), where \(C\) is Cartier. By adjunction a map to the displayed target comes from \(F^{r*}F_*^r W\to K_X\) for \(W=F_*^{m-r}\mathcal O_X\). The evaluation to \(W\) has kernel filtered by
\(W\otimes K_X^i\), \(1\le i<p^r\), by the powers of the diagonal ideal. Locally this is the filtration by powers of \(1\otimes z-z\otimes1\) up to degree \(p^r-1\), for a parameter \(z\). These factors are stable of slope strictly above \(2g-2\) since \(W\) is stable of positive slope. Thus the adjoint factors through evaluation, and the original map is \(F_*^r\) of a map \(W\to K_X\). Any nonzero such map is generically onto. Its direct image cannot be killed by Cartier. This excludes all earlier factors as quotients.

Every stable quotient of slope \(g-1\) is among the factors. The last occurs with multiplicity one and has endomorphisms just the scalars, giving uniqueness. A proper equal-slope subbundle in the direct sum would be killed by some stable quotient map of that slope. Such a map is a nonzero scalar combination of the displayed projections for a single \(m\), which cannot kill the given principal part.
