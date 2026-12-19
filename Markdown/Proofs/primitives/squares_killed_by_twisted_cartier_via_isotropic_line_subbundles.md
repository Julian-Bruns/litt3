# Proof by deforming an orthogonal bundle with an unobstructed section

[Statement](../../Theorems/primitives/squares_killed_by_twisted_cartier_via_isotropic_line_subbundles.md). We first prove the bundle assertion. Write \(b=g-1\), choose a theta characteristic \(\tau\) on \(T\), and put \(V=E\otimes\tau^{-1}\). Thus the form on \(V\) is scalar valued. We seek an isotropic line of degree at least \(-b\).

## A model in the same component

Write \(H(A)=A\oplus A^\vee\) for a hyperbolic bundle. We show that the component of \(V\) in the stack of orthogonal bundles contains
\[
 H(L)\oplus W,\qquad \deg L=-b,
\]
where \(W\) is a sum of degree-zero lines, and we may vary \(L\) arbitrarily in its degree.

First, any odd-rank orthogonal bundle can be connected to a sum \(H(A_1)\oplus\cdots\oplus H(A_m)\oplus\epsilon\) with all \(A_i\) lines and \(\epsilon^2\simeq\mathcal O\). In rank at least three use Tsen's theorem to get a rational isotropic line, then saturate. For such a subline \(A\), degenerate the filtration by \(A,A^\perp\) to its graded form \(H(A)\oplus(A^\perp/A)\). Explicitly use local adapted orthogonal frames and conjugate the transition matrices by diagonal blocks \(t,1,t^{-1}\), which kills the strictly upper blocks at zero. Iterate.

We have \(m\ge2\). We may redistribute the degrees of any two \(A_i\) arbitrarily with their sum fixed, by taking hyperbolic bundles of a connected family of rank-two bundles. In fact any two rank-two bundles of the same degree can be connected by choosing a common very negative subline with locally free quotients, degenerating the extensions to split ones, and varying the quotient lines in their Picard variety. A general section of a sufficiently positive twist is nowhere zero, giving the required subline. Put all degrees except the first two equal to zero, with \(\deg A_1=-b\) and \(\deg A_2=d\) arbitrary.

Absorb this remaining degree in the ternary summand via the trace form
\[
 H(A_2)\oplus\epsilon \simeq
 \epsilon\otimes\operatorname{End}_0(\mathcal O\oplus(A_2\otimes\epsilon)).
\]
Indeed the two off-diagonal entries pair and the diagonal contributes the scalar line before twisting. Deform the inner rank-two bundle to \(\pi_*S\) for any connected étale double \(\pi:T'\to T\) with involution \(\sigma\), taking \(S^2=\pi^*D\) for \(\deg D=d\). Such a root exists by divisibility and \(\deg\pi_*S=d\). By projection formula
\[
             \operatorname{End}(\pi_*S)=\pi_*\mathcal O\oplus\pi_*(S/\sigma^*S).
\]
The ratio has order dividing two and hence is invariant under \(\sigma\). It descends by rescaling the isomorphism with its translate to square to the identity. Both pushforwards therefore split into degree-zero lines. Removing the scalar line from the first gives the required model.

## Persistence of the line

Choose \(L\) general in degree \(-b\). Then \(H^1(L^\vee\otimes W)=0\) since each line summand is general of degree \(b\). The relative tangent along the section of the isotropic-line quadric defined by \(L\) is \(L^\vee\otimes(L^\perp/L)=L^\vee\otimes W\). Hence the space of bundles with such a subline maps smoothly to the stack of orthogonal bundles there. Indeed local lifts of a section under any square-zero deformation exist by smoothness of the quadric, and the obstruction to gluing them is in precisely this first cohomology. Sections of fixed degree form an open part of a relative Hilbert scheme.

The stack of orthogonal bundles is smooth since the orthogonal group is smooth and the obstruction group in degree two on a curve vanishes. Thus its connected components are irreducible, as can also be seen in smooth charts. Existence of a degree \(-b\) isotropic **subsheaf** is closed by the proper relative Quot scheme and the closed isotropy condition. Equivalently on a trait extend the quotient by properness, and the form still vanishes on the kernel by flatness. The locus contains a nonempty open of our component and therefore the entire component. Saturation can only increase the degree. Twisting back proves the bound.

## Applying the bound

On \(E=F_*\theta\) use the pairing \(C(st)\). It is perfect since locally the coefficient of \(z^{p-1}\) in the product modulo \(z^p\) pairs the basis \(1,z,\ldots,z^{p-1}\) perfectly, using a frame squaring to \(dz\). For \(p\ge5\) take an isotropic line subbundle of nonnegative degree and subtract an effective divisor to get an isotropic subsheaf \(N^{-1}\) of degree zero. Adjunction gives \(s\) as claimed. An order congruent to \((p-1)/2\) would make the leading term of the square survive Cartier.

For \(p=3\) start with a saturated isotropic line \(M\subset F_*\theta\) by Tsen. The adjoint section in \(\theta F^*M^{-1}\) has orders zero or two, since saturation bounds them by two and Cartier excludes one. Thus \(b-3\deg M\) is even and \(A=M\tau^{-1}\) has even degree. Degeneration gives \(H(A)\oplus\epsilon\) in \(V\)'s component. By the same trace description, we may replace \(A\) by **any** \(L\) of even degree. Indeed deform the inner rank-two bundle to \(B\oplus(BL\epsilon)\) with \(2\deg B=\deg A-\deg L\). Take the largest even degree at most \(-b\). The persistence proof still applies since the general \(L^\vee\epsilon\) has degree at least \(b\). Twisting back gives degree at least zero or minus one as claimed.

When the twist has order prime to \(p\), trivialize \(N\) on its cyclic étale cover, using the corresponding cover of \(X\). The Cartier equation in this trivialization gives an actual regular exact differential by the Cartier criterion. All degree-zero lines over the finite field closure are torsion and a Jacobian of \(p\)-rank zero has no nontrivial geometric \(p\)-torsion. For \(p=5,\ g\le3\) the divisor of \(s\) has degree at most two and cannot have multiplicity two.
