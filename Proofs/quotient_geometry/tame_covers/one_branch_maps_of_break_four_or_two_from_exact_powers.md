# Proof by a subline at the slope bound and local Artin–Schreier reduction

[Statement](../../../Theorems/quotient_geometry/tame_covers/one_branch_maps_of_break_four_or_two_from_exact_powers.md). Use absolute Frobenius, write \(K\) for the canonical bundle, and take \(b=g-1\).

## Fourth powers in characteristic three

For \(M^4=K\), adjunction identifies maps \(M\to F_*K\) with sections of \(K M^{-3}=M\). The image is in \(B_1=\ker C\) exactly when the coefficient form in a pulled-back frame of \(M^3\) is Cartier killed. For a nonzero section \(s\) this is equivalent to \(C(s^4)=0\), since the additional factor \(s^3\) pulls out as \(s\). Thus this is a linear kernel. In a local frame the coefficient differential has order equal to \(\operatorname{ord}s\), so that order cannot be two modulo three. The inclusion in \(B_1\) is a subbundle exactly when the order is everywhere less than three, by the local basis \(dz,z\,dz\) over cubes. This proves the saturation criterion. Conversely an exact form with divisor \(4D\) gives \(M=\mathcal O(D)\) and the corresponding section by using the form to identify \(M^4\) with \(K\).

For \(g\) odd the [Mukai–Sakai line bound](https://projecteuclid.org/journals/arkiv-for-matematik/volume-43/issue-1/Mukai-Sakai-bound-for-equivariant-principal-bundles/10.1007/BF02383614.pdf) gives \(N\subset B_1\) with degree at least \((2b-g)/2=(b-1)/2\), hence at least \(b/2\) by integrality. In the equality case trivialize \(N^4/K\) by a cyclic étale cover when its order is prime to three. This order condition holds in 3-rank zero. The inclusion stays saturated.

In the strict case take any fourth root \(M\) of \(K\), available by evenness of \(b\) and divisibility. The bundle \(B_1 M^{-1}\) has a filtration by two positive lines. For the quotient use stability of \(B_1\), so \(\deg N<b\). By [positive line pullback](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), on a finite étale level both lines become globally generated. After further pullback a generating set of the quotient lifts, by killing the cohomology obstructions in the subline. Thus the bundle becomes globally generated and a general section has no zero, giving the required saturated inclusion.

For characteristic five use the [isotropic line theorem](../../cartier_and_spin/squares_killed_by_twisted_cartier_via_isotropic_line_subbundles.md). In the genera claimed all zeros of its square root are simple and the twist can be removed étale locally.

## A primitive with exactly the prescribed poles

Local regular primitives of \(\omega\) exist since polar terms of a primitive are \(p\)-th powers. Taking \(p\)-th roots of their differences gives a cocycle in \(\mathcal O(D)\). Kill its class by the positive line theorem. Corrections by \(p\)-th powers then give a rational primitive with poles bounded by \(pD\). After further étale pullback make \(\mathcal O(D)\) globally generated. Adding a general \(p\)-th power gives equality at all poles. Everywhere else \(df\) is a unit. Conversely a degree-\(p\) cyclic local extension of break \(r\) has different exponent \((p-1)(r+1)=2p+r\), giving the stated divisor of the derivative.

## Local calculation

Choose \(z\) so that a local regular primitive after subtracting a constant and \(p\)-th powers is \(z^{r+1}\). This is possible by its leading order and \(p\nmid r+1\). Then
\[
         f=A z^{-p}+B+C z^p+D_2 z^{2p}+\cdots+z^{r+1},
\]
where the series before the last term uses only multiples of \(p\) and \(A\ne0\).

In characteristic five the reduced coefficients of \(a f^2+b_1 f\) in pole orders two and one are
\[
       (a A^2)^{1/5}+2a A,\qquad
       (2a A B+b_1 A)^{1/5}.
\]
In characteristic three those of \(a f^4+b_2 f^2+b_1 f\) in orders four, two and one are
\[
 \begin{aligned}
 &(a A^4)^{1/3}+a A^3,\\
 &(a A^3 C+b_2 A^2)^{1/3},\\
 &(a A^3 B)^{1/9}
      +\big(a(A^3 D_2+B^3 A)+2b_2 A B+b_1 A\big)^{1/3}.
 \end{aligned}
\]
These follow by expanding, using \(f^4=f^3 f\) in characteristic three and replacing \(c z^{-pj}\) by \(c^{1/p}z^{-j}\). No other polar orders survive. Choose \(a\ne0\) to kill the first expression and then the remaining coefficients successively. This polynomial in \(f\) defines an Artin–Schreier extension of break \(r\) over the completed line, since its leading order is prime to \(p\). It splits in the completed source, hence accounts for the entire local degree \(p\).

For the specified target the test is that the same expressions vanish with \(a=1\) and all \(b_i=0\) at every pole. Its necessity follows by pulling the target coordinate up an étale cover, and sufficiency by taking a component of the normalized fibre product. Both maps are étale by the equality of completed fields, using Galoisness. For \(p=3\) the projective quartic \(u^3 v-u v^3=f^4\) is Fermat over the algebraic closure. For instance substituting \(u=x+y,\ v=i(x-y)\) with \(i^2=-1\) gives a constant times \(x^4-y^4\).
