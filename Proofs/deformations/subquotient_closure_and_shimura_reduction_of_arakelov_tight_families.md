# Isolating a surface without changing the base by ramification

[Statement](../../Theorems/deformations/subquotient_closure_and_shimura_reduction_of_arakelov_tight_families.md). In an exact sequence of abelian schemes the Hodge bundles and the Lie bundles of the duals give two contravariant short exact sequences. Kodaira–Spencer maps the first sequence to the second tensored by \(\omega_X\). If the middle map is invertible, the last is surjective, hence invertible by equal ranks. The first is then invertible too.

For the degree, \(\det\omega_C=\det\omega_{C^\vee}\) canonically. Indeed the top direct image of the normalized Poincaré line bundle on \(C\times_X C^\vee\) along the projection to \(C^\vee\) is the pushforward from zero of \((\det\omega_C)^{-1}\), with other direct images zero by the relative Fourier–Mukai formula and duality. Pushing down to \(X\) in the opposite order gives the same expression for the dual. Take degrees in Kodaira–Spencer.

## Extending the projector

All geometric endomorphisms are defined on one finite étale extension of \(X\). They are defined over a finite separable extension of the function field by rigidity and finite generation. Inertia acts trivially there on the endomorphism lattice by its faithful realization on a prime-to-\(p\) Tate module and good reduction. The Néron mapping property extends the endomorphisms over the resulting curve \(Y\).

Clear denominators by \(n\) prime to \(p\) and put \(u=ne,\ v=n-u\). The kernel of \(v\) is smooth. Indeed \(v^2=nv\), so over a square-zero extension a lift \(a\) of a kernel point can be corrected by subtracting \(v(a)/n\) in the infinitesimal kernel of reduction. Its identity component \(B\) is an abelian subscheme, equal to the image of \(u\) since \(u|_B=[n]\). Thus \(B\) is a generically ordinary surface with invertible canonical Kodaira–Spencer map. Restriction gives the action of \(D\) in \(\operatorname{End}^0_Y B\).

## Maximality at the characteristic

Let \(R=D\cap\operatorname{End}_Y B\), an order of rank four. It is saturated in the endomorphism lattice. By [detection on étale torsion](nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md#the-two-ordinary-factors) there is an injection
\[
        R/pR\lhook\joinrel\longrightarrow
        \operatorname{End}_{\mathbf F_p}(B_{\bar\eta}[p]^{\rm et}).
\]
Both sides have dimension four. Nakayama's lemma on the étale Tate module now gives \(R\otimes\mathbf Z_p=M_2(\mathbf Z_p)\).

Enlarge \(R\) to a maximal order \(\mathcal O\) and choose \(m\) prime to \(p\) with \(m\mathcal O\subset R\). Quotient \(B\) by the sum of \((ma)B[m]\) for a basis \(a\) of \(\mathcal O\). This is finite étale. At each prime dividing \(m\) the new Tate lattice is exactly \(\mathcal O_\ell T_\ell B\), using \(B[m]=m^{-1}T/T\) locally. Thus \(\mathcal O\) acts integrally on the quotient. Indeed a denominator at these primes can be cancelled by testing vanishing on the corresponding torsion. The isogeny and its dual are étale, so the canonical map stays invertible.

## The two maps

The Lie algebra is the standard two-dimensional module for \(\mathcal O\otimes k=M_2(k)\). This gives the determinant condition for the [quaternionic moduli stack](https://ems.press/content/serial-article-files/26211#page=8) and its compatible principal polarization. By Serre–Tate theory and Morita equivalence the local deformation problem is that of one height-two, dimension-one factor. Its tangent is the space of maps from the Hodge line to the quotient. The classifying differential is precisely the Kodaira–Spencer map on that factor, hence invertible. This gives a representable finite étale map by properness. Passing to the effective stack and taking any connected component after pullback to \(S_D\) gives a smooth source finite étale over both \(Y\) and \(S_D\), hence over \(X\) and \(S_D\).

Conversely, on a connected span \(X\xleftarrow{f}Z\xrightarrow{g}S_D\), take the Weil restriction along \(f\) of the universal surface pulled back by \(g\). On a Galois closure this is a product of the conjugate pullbacks. Each has invertible Kodaira–Spencer by the same deformation description and is generically ordinary by the [height-two calculation](nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md#height-two). The product polarization descends, and projection to any one surface gives the required integral idempotent.
