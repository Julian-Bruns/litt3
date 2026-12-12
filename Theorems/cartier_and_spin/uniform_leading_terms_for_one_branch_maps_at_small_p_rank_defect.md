# Uniform leading terms for one-branch maps at small p-rank defect

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Suppose

* the \(p\)-rank is \(g-1\) or \(g-2\), and the \(a\)-number is one,
* a generator \(\omega\) of the exact regular differentials has only zeros of order \(r\), where \(r=1\) in odd characteristic and \(r=2\) in characteristic two.

At each zero use a parameter \(z\) with \(\omega=d(z^{r+1})\). On a connected finite étale level there is a one-branch map \(f\) with \(df=\omega\), poles exactly over these zeros, and
\[
               f=(a_P/z)^p+O(1),\qquad
               a_P^{r+1}\text{ constant and nonzero over all poles}.
\]
The two cases of the proof need at most one preliminary cyclic étale \(p\)-cover, then an ordinary Prym cover and an elementary abelian étale \(p\)-cover.

For odd \(p\) this makes all leading lines \(A\mathbf F_p\) in the [normal-closure formula](../quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md) equal. In characteristic two the hypotheses include **every nonordinary genus-two curve**. Here all the local extensions have order two and break five. Their equations are
\[
                    y^2+y=A f^5+B_P f^3+C_P f
\]
with the **same** \(A\ne0\). For any pair in this characteristic satisfying the hypotheses, one can scale the two maps to get the same \(A\). On any connected component of the normalized fibre product the two projections to the original curves are then étale or locally quadratic of the same break **at most three** at each point.

In particular this removes the top break from the comparison with the genus-two target \(y^2+y=f^5\). It does not match the two lower coefficients.

[Proof](../../Proofs/cartier_and_spin/uniform_leading_terms_for_one_branch_maps_at_small_p_rank_defect.md)
