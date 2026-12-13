# Proof by extracting a root of the Cartier ratio

[Statement](../../Theorems/cartier_and_spin/a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md). The root line is \(\mathcal O(A)\). Conversely choose a rational section of the root, take its \(p\)-th power and include into \(\omega_X\). Changing the isomorphism contributes only a constant. Cartier locally keeps exponents \(pj+p-1\) and replaces them by \(j\), so its order is at least \(A_P\). Multiplying by \(u^p\) adds \(\operatorname{div}u\) both to \(A\) and to \(\operatorname{div}(\mathcal C\alpha)\). The construction is natural for étale maps.

On a realizing level we must have \(h=z^p\alpha\), suppressing pullbacks. The fixedness equation is exactly \(z^{p-1}=\mathcal C\alpha/\alpha\). The ratio has divisor \((p-1)(D_\alpha-A)\). Thus étaleness forces integrality, and the divisor of \(h\) forces effectivity. Conversely integrality gives an étale Kummer cover, since units have roots in the completed local rings. The same equation proves existence, factorization, and uniqueness up to \(\mathbf F_p^*\).

## The invariant class

An étale map from a hyperelliptic curve \(Y\) to \(X\) intertwines the involutions. The hyperelliptic coordinate downstairs is a ratio of regular differentials, hence invariant after pullback. The involution upstairs cannot induce the identity on \(X\), since that would give a nonconstant map from the line to \(X\). On \(Y\) every regular differential is anti-invariant. This forces the remainder to be invariant also on \(X\) by surjectivity.

For invariant \(R\), the classes form a nonempty torsor under \(\operatorname{Pic}^0(X)[p](k)\) by the degree condition and surjectivity of multiplication by \(p\). The involution acts by inversion on this group. As \(p\) is odd, the affine involution has one fixed point. Its pullback is therefore the unique invariant class on \(Y\). This proves the claimed exhaustiveness.

Write the invariant representative as \(a(x)\,dx/y\). Indeed at each branch root use an order of \(a\) congruent to \(R_P/2\bmod p\), and at all unbranched fibres use the common remainder. The last order at infinity follows by the degree condition, using reciprocal coordinates for \(dx/y\). Thus the ratio \(r=\mathcal C\alpha/\alpha\) is on the line. Étaleness says that every order of \(r\) on the line is divisible by \(m=(p-1)/2\), and away from the branch set by \(2m\). Hence \(r=s^m\) for a rational function \(s\) on the line. A component just adjoins \(\sqrt s\), after a constant adjustment. The odd orders of \(s\) give the first part of the partition. Empty or full gives degree one, since the base curve already adjoins \(\sqrt f\).

In the nontrivial case the realizing double is the compositum of the two double lines branched at the two parts. It is hyperelliptic if either double line is rational. Conversely on any hyperelliptic realizing source the involution takes \(\sqrt s\) to \(\pm\sqrt s\) and \(y\) to \(-y\). Thus either \(\sqrt s\) or \(y\sqrt s\) descends to its rational quotient. One of the two double lines is rational, which forces a part of size two.

## Binary test

For \(R=0\) take \(\alpha=dx/y\). Then \(\mathcal C\alpha=P\,dx/y\) by using \(y^{p-1}=f^m\). Since \(\operatorname{div}\alpha\) is \(b\) times the fibre at infinity, \(B_\alpha\) is the pullback of the binary zero divisor of \(P\). Integrality of \(D_\alpha=B_\alpha/(p-1)\) requires multiplicity divisible by \(m\) at the branch roots and by \(2m\) elsewhere. This gives exactly the factorization. Reducedness of \(D_\alpha\) requires multiplicity \(m\) at any branch root used and \(2m\) at each other root. The complementary part has degree at least \(2b+4-2b/p>2\).
