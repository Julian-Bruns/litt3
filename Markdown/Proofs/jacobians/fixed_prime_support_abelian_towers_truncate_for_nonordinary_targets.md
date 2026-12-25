# Proof by truncating the tame and wild characters

Let \(D=X^{(1)}\), \(J=\operatorname{Pic}^0(D)\), and let \(\mathcal B=\operatorname{coker}(\mathcal O_D\to F_{X/k,*}\mathcal O_X)\). The Raynaud theta divisor \(\Theta\) is the locus where \(H^0(D,\mathcal B\otimes L)\ne0\). If \(J\) is simple, \(\Theta\) contains no translate of a positive-dimensional abelian subvariety. In genus two, any positive-dimensional abelian translate in \(\Theta\) would be a whole component, excluded by the [Frobenius rank bound](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md).

Put \(S'=S\setminus\{p\}\). In either case the [finite-support torsion-coset theorem](uniform_torsion_cosets_on_bounded_degree_subvarieties.md) implies that \(\Theta\cap J[S'^\infty]\) is finite. Let \(M\) be the least common multiple of the orders of its elements, with \(M=1\) if the set is empty.

## The tame bound survives all abelian \(p\)-layers

Write the deck group of \(Z\to X\) as \(G_p\times G_{p'}\), where \(G_p\) is the \(p\)-primary factor. The corresponding two intermediate covers have connected fibre product \(Z\) over \(X\). On the Frobenius twist \(D\) the prime-to-\(p\) cover's pushforward splits into torsion character lines \(L_\chi\), of order equal to the order of the tame character \(\chi\). The \(p\)-primary cover's pushforward \(\mathcal U\) has a filtration with trivial line quotients. Indeed its regular representation in characteristic \(p\) has such a filtration by \(G_p\)-stable subspaces, and faithfully flat descent turns this into a filtration of bundles on \(D\).

Relative Frobenius is Cartesian for the étale morphism \(Z\to X\). The exact differential bundle of \(Z\) is therefore the pullback of \(\mathcal B\). The \(\chi\)-part of its global sections is
\[
H^0(D,\mathcal B\otimes L_\chi\otimes \mathcal U)
\]
by the projection formula. If the order of \(\chi\) does not divide \(M\), then \(H^0(D,\mathcal B\otimes L_\chi)=0\), and the trivial-quotient filtration gives the same vanishing after tensoring by \(\mathcal U\).

Let \(H_{p'}=M G_{p'}\), using additive notation. Its order is prime to \(p\). The averaging projector for \(H_{p'}\) is integral at \(p\), so the summand of the Jacobian complementary to \(J(Z/H_{p'})\), up to a prime-to-\(p\) isogeny, has Cartier kernel equal to the noninvariant part of the full kernel. The characters there are precisely those whose order does not divide \(M\). Thus the complementary abelian variety is ordinary. To see the prime-to-\(p\) splitting, the norm and pullback for \(Z\to Z/H_{p'}\) compose to multiplication by \(|H_{p'}|\) on the quotient Jacobian. This splits its \(p\)-divisible group from the complementary one.

## The \(p\)-bound and descent

When \(p\in S\), choose \(m\) with \(E/\varphi(p^{m+1})<\delta\), where \(E\) is the uniform theta order bound for all tame twists of primitive directions on \(X\). It exists by the [formal theta bound](../../Theorems/jacobians/raynaud_theta_controls_unramified_cyclic_p_towers.md) since \(\Theta\) contains no translate of a positive-dimensional abelian subvariety. Apply the [Newton slope estimate](raynaud_theta_bounds_newton_slopes_in_cyclic_p_towers.md) to \(Z/H_{p'}\) over \(X\). The Prym lost on quotienting by \(p^mG_p\) has no slope in \([\delta,1-\delta]\), by splitting into cyclic characters and applying the estimate to each tame twist. If \(p\notin S\), omit this step.

With \(H=H_{p'}\times p^mG_p\), the Jacobian summand lost on \(Z\to Z/H\) has no slope in \([\delta,1-\delta]\). The [isogeny multiplicity descent theorem](../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md) descends every separating second map with the required slope support to \(Z_0=Z/H\). Its first leg is still étale, with abelian group of exponent dividing \(Mp^m\) and primes in \(S\). The maximal abelian cover of \(X\) of exponent dividing \(Mp^m\) exists and is finite, by finiteness of \(\mathrm H^1_{\mathrm{et}}(X,\mathbf Z/Mp^m)\). Use this as \(T\), taking \(p^m=1\) if \(p\notin S\). It dominates \(Z_0\), hence its composition with an étale map from \(Z_0\) to \(Y\) gives the two actual legs.

For a separating second leg, the normalized degree \(\deg(Z\to Y)(2g(Y)-2)/(2g(Z)-2)\) has the same value after either finite étale pullback from \(Z_0\). Thus every value already occurs on \(T\), which itself belongs to the allowed system. Riemann–Hurwitz bounds the integer degree of a separating map \(T\to Y\). The maximum equals one precisely when an étale map exists. Otherwise Riemann–Hurwitz gives a positive integral different degree and the stated gap. This is the abelian fixed-support version of the [directed ramification score](https://www.ulam.ai/research/litt-3.pdf).

For \(2\le g_Y\le h\) and \(JY\) nonordinary, use \(\delta=1/h\). At least one simple factor meets this interval by the [denominator bound](raynaud_theta_bounds_newton_slopes_in_cyclic_p_towers.md#a-single-bound-for-the-target-genus). Apply the [mixed target bound](../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md#targets-with-some-positive-weight-factors) to the étale map \(Z\to Z/H\), counting factors that meet the interval. The orbit under \(H\) of the actual étale second leg has at most \(4(h-1)\) members. Thus its stabilizer contains \(QH\), with \(Q\) the stated \(S\)-part, giving the enlarged exponent uniformly in \(Y\).

## Effective bounds

Apply the [effective torsion-coset decomposition](uniform_torsion_cosets_on_bounded_degree_subvarieties.md) to the determinantal divisor \(\Theta\) and the tame primes \(S'\). If the intersection is finite the returned points give \(M\).

To certify \(E\) for the finitely many tame twists that divide \(M\), enumerate finite primitive cyclic \(p^n\) characters on \(X\) for increasing \(n\). Compute the twisted Cartier kernels for these characters as in the formal theta argument. If every dimension is strictly less than \(p^n\), the Smith block formula shows that each order sum is its computed dimension, uniformly over all infinite directions restricting to those finite characters. The scan terminates by uniform finite contact. The abelian covers needed in the scan are finite algebraic data. They can be constructed from the finite étale isogeny onto \(JX\) obtained from \([p^n]\) by quotienting its connected kernel first, followed by Abel–Jacobi pullback.

The resulting \(T\) or \(T_h\) is a fixed finite source. Étaleness fixes the second degree by Riemann–Hurwitz. One can decide whether there is an étale map of that degree by the Hilbert scheme of graphs in the product with \(Y\), with Hilbert polynomial determined by the two degrees, and the open étale locus. This is a finite-type nonemptiness test over the algebraic closure.
