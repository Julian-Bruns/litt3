# Proof by generic twists and repeated multiplication covers

[Statement](../../Theorems/jacobians/cofinal_section_growth_and_upper_bounds_for_cartier_kernels.md). Write \(b=g-1\) on a curve of genus \(g\).

## The best constant

For any bundle \(E\), the subbundle of Harder–Narasimhan slopes above \(b\) has Euler characteristic \(P_X(E)\), so \(h^0(E)\ge P_X(E)\). Riemann–Roch gives the equality of errors. For a semistable bundle the error is the smaller cohomology dimension. Subadditivity on the filtration therefore gives the bound \(c(X)b\operatorname{rk}E\) for arbitrary \(E\). To see finiteness use Serre duality to reduce to semistable slope at most \(b\). Evaluation at \(g\) distinct points is then injective.

If \(f:Y\to X\) is finite étale of degree \(d\), pushforward preserves semistability and divides slopes by \(d\). Indeed, pull back to a Galois closure. One obtains a direct sum of conjugate pullbacks. Semistability is preserved by étale pullback since a maximal destabilizing subbundle would descend from the Galois closure. The slope formula follows from Riemann–Roch. Thus \(c(Y)\le c(X)\), since cohomology and the denominator are unchanged on pushing forward.

## The factor of two

For semistable \(E\) of rank \(r\) and slope \(\mu\le b\), take a general degree-zero twist \(A=E\otimes\alpha\). Write \(h=h^0(A)\). Every contraction
\[
 H^0(A)\otimes H^0(A^\vee\omega_X)\longrightarrow H^0(\omega_X)
\]
is zero. Indeed on a nonempty open set in the Jacobian the section spaces have constant dimension and commute with base change. Each section lifts along every first-order variation of \(\alpha\). For a tangent vector in \(H^1(\mathcal O_X)\) the obstruction is its cup product with the section, as seen by varying the transition functions. Pair with a dual section and use Serre duality.

The saturated images of the two evaluations have ranks \(r_+,r_-\) with \(r_++r_-\le r\), since they are orthogonal at the generic point. Their slopes are bounded above by \(\mu\) and \(2b-\mu\), respectively, meaning bounds on all Harder–Narasimhan slopes. Apply the estimate for arbitrary bundles on \(X\) to these images. All sections factor through them, so
\[
 h\le c(X)b r_+,\qquad
 h+(b-\mu)r\le c(X)b r_- + (b-\mu)r_-.
\]
Adding yields \(h\le c(X)b r/2\).

## From general twists to all bundles on a cover

The cover \(X_m\to X\) corresponds to the kernel of the maximal abelian quotient of exponent dividing \(m\) of the geometric fundamental group. This follows by the Abel map on prime-to-characteristic torsion, or by adjoining simultaneously the Kummer covers of the degree-zero \(m\)-torsion lines. In particular it is characteristic and kills all these lines. For a semistable bundle on \(X_m\), push it to \(E\) on \(X\). By dualizing with the canonical line on \(X_m\) first if needed, assume \(\mu(E)\le b\). Projection formula makes \(E\) invariant under all \(m\)-torsion twists. Thus the [uniform estimate](a_uniform_bound_for_extra_sections_at_torsion_twists.md) gives
\[
 h^0(E)\le \tfrac12 c(X)b\operatorname{rk}E+
                      g^2\operatorname{rk}E/m^2 .
\]
This proves the contraction. At each step choose an invertible integer \(m\) making the additive error in the bound on \(c\) at most \(\varepsilon/4\). Take enough steps that \(2^{-j}g_X/b_X\le\varepsilon/2\). The construction is characteristic by transitivity. Monotonicity proves the assertion on every further level. Pullback multiplies the Harder–Narasimhan slopes and \(b\) by the same degree, giving the two limits.

## Frobenius

Use absolute Frobenius notation for the [bundle \(B_1\) of locally exact forms](../../Definitions/theta_cartier.md). It is semistable of slope \(b_Y\) and rank \(p-1\). For any bundle \(E\) trivialized on a finite étale cover, \(B_1\otimes E\) is semistable of the same slope by pullback to that cover. In
\[
      0\longrightarrow E\longrightarrow F_*F^*E
              \longrightarrow B_1\otimes E\longrightarrow0
\]
the map on global sections of the first two bundles is bijective, by descent of constant invariant vectors over a perfect field. Thus the first Frobenius kernel has dimension \(h^0(B_1\otimes E)\). Use the uniform bound on each twist and add the kernel bounds for successive maps. For the trivial line apply Serre duality and the elementary inequality \(\dim\ker C^e\le e\dim\ker C\).
