# Proof by cutting the Abel curve with theta translates

[Statement](../../Theorems/recognition/a_fixed_fibre_test_for_etale_maps_into_an_abel_jacobi_curve.md).

## The degree bound

On \(\operatorname{Pic}^1(Y)\) the Abel curve is set-theoretically the intersection, over effective divisors \(D\) of degree \(g_Y-2\), of the theta translates
\[
                        h^0(Y,A(D))>0.
\]
Indeed if \(h^0(A)=0\), add general points one by one up to degree \(g_Y-1\). Before each addition Riemann–Roch gives a nonzero section of the residual line. Choosing the point away from its zeros reduces the residual dimension by one and keeps \(h^0=0\). Every translate in the intersection contains the reduced Abel curve as a subscheme.

The degree of theta on the Abel curve is \(g_Y\). For instance, for a general line \(B\) of degree \(g_Y-2\) one has \(h^0(B)=0\), and the condition \(h^0(B(P))>0\) cuts out the divisor of the unique residual section up to scalar. Scheme-theoretically the connecting map of the added point is dual to this evaluation, so the degree is \(\deg(K_Y B^{-1})=g_Y\).

If \(v(C)\) is not contained in the Abel curve, one of these translates contains the curve \(j(Y)\) and misses the generic point of \(v(C)\). Its pullback has degree \(cd\) and contains the scheme-theoretic intersection \(f^*S\cap v^{-1}(j(Y))\). This proves the strict bound. Otherwise \(v=jg\) with \(g\) nonconstant, of degree \(cd/g_Y=b_C/b_Y\). Nonzero differential gives separability. Riemann–Hurwitz gives étaleness. Conversely an étale map has this height and has nonzero first derivative at every point.

## Passage through the tower

The height does not depend on translations, by numerical equivalence. Symmetrize theta up to translation. The theorem of the square gives the quadratic law for degrees, and ampleness gives positivity for every nonzero \(u\). Equivalently
\[
                2d h_X(u)=\operatorname{Tr}(u u^\dagger)
\]
on a rational Tate module, with adjoint for the canonical polarizations. Indeed the Abel class is \(\Theta_C^{g_C-1}/(g_C-1)!\) by the Poincaré formula, and comparing linear terms in the degree polynomial of the polarization of \(\Theta_C+t u^*\Theta\) gives the identity.

Pullback multiplies the degree and the length being tested by the same factor. Norm on Jacobians is surjective, so the transition maps are injective. For a refinement, choose compatible Abel origins. The new map to \(J_Y\) is the pullback of the old one up to the allowed constant. This proves invariance in both directions. On Galois levels the deck action gives the asserted smooth action on the limit.

No nonzero translation preserves \(j(Y)\). Indeed such a translation induces an automorphism acting trivially on the Jacobian. The automorphism group of the hyperbolic curve is finite, and the invariant rational first cohomology under the cyclic subgroup has dimension twice the genus of the quotient by pullback and trace. Riemann–Hurwitz forces the subgroup to be trivial. Consequently two maps to \(Y\) inducing the same homomorphism on Jacobians agree, even after passage to a common refinement.

Represent a successful element on a Galois level \(P\to X\) and take the corresponding map \(P\to Y\). By uniqueness its stabilizer in the deck group fixes precisely this map. The fixed field of that stabilizer is the compositum of the two endpoint fields, by Galois correspondence over \(X\). The quotient therefore gives the joint normalization, and both legs are étale by multiplicativity of ramification. The orbit has size the degree of the first leg. Conversely any jointly minimal common cover yields such an orbit by lifting to a Galois level. On a common Galois level two choices of embedding over \(X\) differ by a deck transformation, which proves the bijection.
