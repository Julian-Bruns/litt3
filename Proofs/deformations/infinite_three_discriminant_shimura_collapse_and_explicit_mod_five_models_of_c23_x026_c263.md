# Proof of the infinite three-discriminant Shimura collapse and explicit mod-\(5\) models

## 1. Infinite three-discriminant Shimura collapse

By [the characteristic-five collapse of \(\mathcal S_{21}\), \(\mathcal S_{38}^{\mathrm{coarse}}\), and \(X_0(37)\)](../../Theorems/deformations/characteristic_five_collapse_of_s21_s38_x037_and_real_quadratic_shimura_into_bolza_and_m2_mochizuki_atlas.md) and [torsion-free Shimura Bolza-class curves](../../Theorems/deformations/torsion_free_shimura_bolza_simple_rm_curves_x0629_coarse_s26_bridge_and_x3_all_twists.md), each of the three effective Deligne–Mumford Shimura stacks \(\mathcal S_6\bmod 5\), \(\mathcal S_{14}\bmod 5\), and \(\mathcal S_{21}\bmod 5\) admits a finite étale stack cover by a smooth projective curve already in the Bolza common-cover class:
- \(B \to \mathcal S_6\bmod 5\);
- \(Z_3 \cong X_0^{14}(3)\bmod 5 \to \mathcal S_{14}\bmod 5\);
- \(Z_3^{\mathrm{new}} \cong X_0^6(11)\bmod 5 \to \mathcal S_{21}\bmod 5\).

For any \(D \in \{6, 14, 21\}\), the elliptic point counts on \(\mathcal S_D\) are \(e_2(D) = \prod_{p \mid D}(1 - (\frac{-4}{p}))\) and \(e_3(D) = \prod_{p \mid D}(1 - (\frac{-3}{p}))\), giving \((e_2, e_3) = (2, 2)\) for \(D = 6\), \((2, 0)\) for \(D = 14\), and \((4, 0)\) for \(D = 21\). For \(\gcd(N, 5D) = 1\), the Eichler group \(\Gamma_0^D(N)\) is torsion-free precisely when \(e_2(D, N) = e_2(D)\prod_{q \mid N}(1 + (\frac{-4}{q})) = 0\) and \(e_3(D, N) = e_3(D)\prod_{q \mid N}(1 + (\frac{-3}{q})) = 0\), which yields the stated congruence conditions on the prime factors of \(N\). Under these conditions, \(X_0^D(N)\) has good reduction at \(5\) and \(X_0^D(N)\bmod 5 \to \mathcal S_D\bmod 5\) is a finite étale cover of the effective stack \(\mathcal S_D\bmod 5\). Taking any connected component of the normalization of the fibre product over \(\mathcal S_D\bmod 5\) with the Bolza-class cover (\(B\), \(Z_3\), or \(Z_3^{\mathrm{new}}\)) gives a smooth connected common finite étale cover, placing \(X_0^D(N)\bmod 5\) in the Bolza class. If a subgroup \(W\) of Atkin–Lehner involutions (necessarily a \(2\)-group, hence of order prime to \(5\)) acts freely on \(X_0^D(N)\), its fixed locus over \(\mathbf Z_{(5)}\) is finite étale of degree \(0\), hence empty modulo \(5\), so \(X_0^D(N)\bmod 5 \to (X_0^D(N)/W)\bmod 5\) is finite étale and places \((X_0^D(N)/W)\bmod 5\) in the Bolza class as well.

## 2. Explicit identification of \(C_{23}\bmod 5\)

Computing the joint eigenspaces of the Shimura Atkin–Lehner involutions \((w_2^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}, w_{23}^{\mathrm{Sh}}) = (-w_2^{\mathrm{mod}}, -w_3^{\mathrm{mod}}, +w_{23}^{\mathrm{mod}})\) on the \(5\)-dimensional space \(S_2(\Gamma_0(138))^{6\text{-new}}\) yields:
- \((+1, +1, -1)\): dimension \(2\), \(T_5\)-characteristic polynomial \(x^2 + 2x - 4\) (giving \(C_{23} = X_0^6(23)/\langle w_2^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\));
- \((+1, -1, +1)\), \((-1, +1, +1)\), \((-1, -1, +1)\): each dimension \(1\), with \(T_5\)-polynomials \(x - 2\), \(x\), and \(x + 2\) respectively.

Thus \(C_{23}\bmod 5\) has Frobenius polynomial \(P(T) = T^4 + 2T^3 + 6T^2 + 10T + 25\) (irreducible over \(\mathbf Q\); real subfield \(\mathbf Q(\sqrt 5)\); discriminant \(\alpha^2 - 20 = -2\alpha - 16\) of norm \(176 = 16 \cdot 11 \notin (\mathbf Q^\times)^2\), so Galois group \(D_4\) and \(J(C_{23}\bmod 5)\) is geometrically simple and ordinary), and \(X_0^6(23)\bmod 5 \to C_{23}\bmod 5\) is an \(\mathbf F_5\)-rational \(V_4\)-étale cover with Prym traces \((+2, 0, -2)\) on which the hyperelliptic involution \(w_{23}^{\mathrm{Sh}}\) acts with signs \((+1, +1, +1)\) — matching an isotropic \(V_4\)-subgroup of \(J(C_{23}\bmod 5)[2](\mathbf F_5)\) with lift \(\iota_{--} : (y, z_1, z_2) \mapsto (-y, -z_1, -z_2)\).

Exhausting all smooth genus-\(2\) curves over \(\mathbf F_5\) (all degree-\(5\) models and all degree-\(6\) models with no \(\mathbf F_5\)-rational Weierstrass points) with Frobenius polynomial \(T^4 \pm 2T^3 + 6T^2 \pm 10T + 25\) and an \(\mathbf F_5\)-rational \(V_4\)-subgroup having Prym traces \(|a_5| = (0, 2, 2)\) yields a **unique** \(\overline{\mathbf F}_5\)-isomorphism class, represented over \(\mathbf F_5\) by
\[
C_{23}\bmod 5 \;:\; y^2 = x^5 + 2 x^3 + x + 1 = (x + 4)(x^2 + 2x + 4)(x^2 + 4x + 1).
\]
Direct cross-ratio check over \(\mathbf F_{25}\) confirms \(|\operatorname{Aut}_{\mathrm{red}}(C_{23}\bmod 5)| = 1\). Its isotropic \(V_4\)-cover \(z_1^2 = Q_1\), \(z_2^2 = 2 Q_2\) realizes the exact signed Prym traces \((-2, 0, +2)\). By Part 1, \(C_{23}\bmod 5\) lies unconditionally in the Bolza class.

## 3. Separation of \(X_0(26)\bmod 5\) and \(\mathcal S_{26}\bmod 5\), and explicit \(C_{26,3}\bmod 5\) and \(X_0^{26}(3)\bmod 5\)

**Non-isomorphism of \(X_0(26)\bmod 5\) and \(\mathcal S_{26}\bmod 5\).** Reducing the standard hyperelliptic model \(y^2 = x^6 - 8x^5 + 8x^4 - 18x^3 + 8x^2 - 8x + 1\) of \(X_0(26)\) modulo \(5\) and setting \(u = (x+1)/(x-1)\) puts \(X_0(26)\bmod 5\) in bielliptic form \(y^2 = 4 u^6 + 3 u^4 + 2\) (geometrically isomorphic to \(y^2 = x^6 + x^2 + 1\)), while \(\mathcal S_{26}\bmod 5\) is \(y^2 = 3 x^6 + 4 x^4 + x^2 + 1\) (geometrically isomorphic to \(y^2 = x^6 + x^4 + 3 x^2 + 1\)). For any bielliptic curve \(y^2 = c_6 u^6 + c_4 u^4 + c_2 u^2 + c_0\) with elliptic quotients \(E_1 : Y^2 = X^3 + c_4 X^2 + c_6 c_2 X + c_6^2 c_0\) and \(E_2 : Y^2 = X^3 + c_2 X^2 + c_0 c_4 X + c_0^2 c_6\) of distinct \(j\)-invariants \((2, 4)\), the bielliptic involution is unique and the branch-difference orders \((\operatorname{ord}_{E_1}(2 P_1), \operatorname{ord}_{E_2}(2 P_2))\) at \(P_1 = (0, c_6\sqrt{c_0})\), \(P_2 = (0, c_0\sqrt{c_6})\) are \(\overline{\mathbf F}_5\)-isomorphism invariants. Direct computation over \(\mathbf F_{25}\) yields \((9, 5)\) for \(X_0(26)\bmod 5\) and \((3, 5)\) for \(\mathcal S_{26}\bmod 5\) (distinct projective cubic invariants \((0, 0, 1)\) vs \((3, 1, 2)\)), proving \(X_0(26)\bmod 5 \not\cong_{\overline{\mathbf F}_5} \mathcal S_{26}\bmod 5\).

**Explicit models of \(C_{26,3}\bmod 5\) and \(X_0^{26}(3)\bmod 5\).** Since \(e_2(26) = e_3(26) = 0\), \(\mathcal S_{26}\) is already torsion-free, so \(X_0^{26}(3) \to \mathcal S_{26}\) is finite étale of degree \(4\) (\(g(X_0^{26}(3)) = 5\)). On \(S_2(\Gamma_0(78))^{26\text{-new}}\), the joint eigenspaces of \((w_2^{\mathrm{Sh}}, w_{13}^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}) = (-w_2^{\mathrm{mod}}, -w_{13}^{\mathrm{mod}}, +w_3^{\mathrm{mod}})\) are:
- \((-1, +1, +1)\): dimension \(2\), \(T_5 = (x - 2)(x + 3)\) (giving \(C_{26,3} = X_0^{26}(3)/\langle w_{13}^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\));
- \((+1, -1, +1)\) and \((+1, -1, -1)\): dimension \(1\) each, \(T_5 = x + 1\);
- \((-1, +1, -1)\): dimension \(1\), \(T_5 = x + 3\).

By Riemann–Hurwitz (\(2 \cdot 5 - 2 = 2(2 \cdot 3 - 2) = 4(2 \cdot 2 - 2)\)), every nontrivial element of \(\langle w_{13}^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\) acts freely on \(X_0^{26}(3)\), hence also modulo \(5\). Thus \(C_{26,3}\bmod 5\) has Frobenius polynomial \((T^2 - 2T + 5)(T^2 + 3T + 5)\) and an \(\mathbf F_5\)-rational \(V_4\)-étale cover with Prym traces \((-1, -1, -3)\) on which \(w_2^{\mathrm{Sh}}\) acts with signs \((+1, +1, -1)\) (matching a non-isotropic \(V_4\)-subgroup). Exhausting all smooth genus-\(2\) curves over \(\mathbf F_5\) with Frobenius polynomial \((T^2 \mp 2T + 5)(T^2 \pm 3T + 5)\) yields exactly \(3\) \(\overline{\mathbf F}_5\)-isomorphism classes, of which a **unique** class admits any \(\mathbf F_5\)-rational \(V_4\)-subgroup in \(J[2]\):
\[
C_{26,3}\bmod 5 \;:\; y^2 = x^5 + x^3 + x + 2 = (x + 2)(x + 4)(x^3 + 4x^2 + 4x + 4),
\]
which satisfies \(|\operatorname{Aut}_{\mathrm{red}}(C_{26,3}\bmod 5)| = 1\). Its unique \(\mathbf F_5\)-rational \(V_4\)-cover \(z_1^2 = x - 3\), \(z_2^2 = x - 1\) realizes the exact signed Prym traces \((-3, -1, -1)\). Parametrizing \(z_2 - z_1 = t\), \(z_2 + z_1 = 2/t\) gives \(x = (4t^4 + 2t^2 + 1)/t^2\) and the explicit smooth genus-\(5\) hyperelliptic model
\[
X_0^{26}(3)\bmod 5 \;:\; W^2 = 4 t^{12} + t^8 + t^6 + 4 t^4 + 1,
\]
whose Frobenius polynomial over \(\mathbf F_5\) is directly certified to equal \((T^2 - 2T + 5)(T^2 + T + 5)^2(T^2 + 3T + 5)^2 = P_{78\text{a}}(T) P_{26\text{b}}(T)^2 P_{26\text{a}}(T)^2\). Since \(X_0^{26}(3)\bmod 5\) maps finite étale of degree \(4\) to both \(\mathcal S_{26}\bmod 5\) and \(C_{26,3}\bmod 5\), this puts \(C_{26,3}\bmod 5\) unconditionally in the \(\mathcal S_{26}\bmod 5\) common-cover class.
