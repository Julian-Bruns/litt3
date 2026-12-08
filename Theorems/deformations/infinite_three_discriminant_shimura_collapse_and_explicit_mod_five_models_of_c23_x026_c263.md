# Infinite three-discriminant Shimura collapse into the Bolza class and explicit mod-\(5\) models of \(C_{23}\), \(X_0(26)\), \(C_{26,3}\), and \(X_0^{26}(3)\)

Over \(\overline{\mathbf F}_5\):

1. **Infinite three-discriminant Shimura collapse into the Bolza class.** Let \(D \in \{6, 14, 21\}\) and let \(N \ge 1\) be coprime to \(5D\) such that the Eichler group \(\Gamma_0^D(N)\) is torsion-free — explicitly:
   - for \(D = 6\): \(N\) has at least one prime factor \(q_1 \equiv 3 \pmod 4\) and at least one prime factor \(q_2 \equiv 2 \pmod 3\) (for example, any \(N\) divisible by a prime \(q \equiv 11 \pmod{12}\));
   - for \(D \in \{14, 21\}\): \(e_3(D) = 0\), so \(\Gamma_0^D(N)\) is torsion-free as soon as \(N\) has any prime factor \(q \equiv 3 \pmod 4\).

   Then the mod-\(5\) Shimura curve \(X_0^D(N)\bmod 5\) — as well as every smooth quotient \(X_0^D(N)/W \bmod 5\) by a subgroup \(W\) of Atkin–Lehner involutions acting freely on \(X_0^D(N)\) — lies unconditionally in the Bolza common finite étale cover class.

2. **Explicit trivial-automorphism geometrically simple RM genus-\(2\) curve in the Bolza class.** The free \(V_4\)-quotient \(C_{23} := X_0^6(23)/\langle w_2^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\) reduces modulo \(5\) to the unique smooth genus-\(2\) curve over \(\mathbf F_5\) (up to \(\overline{\mathbf F}_5\)-isomorphism) with Frobenius polynomial \(T^4 + 2T^3 + 6T^2 + 10T + 25\) admitting a rational \(V_4\)-cover with Prym traces \((+2, 0, -2)\):
   \[
   C_{23}\bmod 5 \;:\; y^2 = x^5 + 2 x^3 + x + 1.
   \]
   This curve is ordinary, has geometrically simple Jacobian with real multiplication by \(\mathbf Q(\sqrt 5)\) and quartic CM Galois group \(D_4\), satisfies \(|\operatorname{Aut}_{\mathrm{red}}(C_{23}\bmod 5)| = 1\), and lies unconditionally in the Bolza class.

3. **Strict mod-\(5\) separation of \(X_0(26)\) and \(\mathcal S_{26}\), and explicit trivial-automorphism partner \(C_{26,3}\) of \(\mathcal S_{26}\bmod 5\).**
   - Although both \(X_0(26)\bmod 5\) and \(\mathcal S_{26}\bmod 5\) are bielliptic genus-\(2\) curves over \(\mathbf F_5\) with Jacobian isogeny class \(\text{26a} \times \text{26b} \bmod 5 \sim E_{j=2} \times E_{j=4}\), they are **strictly non-isomorphic over \(\overline{\mathbf F}_5\)**: \(X_0(26)\bmod 5 : y^2 = 4 u^6 + 3 u^4 + 2 \cong_{\overline{\mathbf F}_5} y^2 = x^6 + x^2 + 1\) has bielliptic branch-difference orders \((9, 5)\) on \((E_{j=2}, E_{j=4})\), whereas \(\mathcal S_{26}\bmod 5 : y^2 = 3 x^6 + 4 x^4 + x^2 + 1 \cong_{\overline{\mathbf F}_5} y^2 = x^6 + x^4 + 3 x^2 + 1\) has branch-difference orders \((3, 5)\).
   - The Shimura curve \(X_0^{26}(3)\) (genus \(5\), finite étale of degree \(4\) over \(\mathcal S_{26}\)) admits the free \(V_4\)-action of \(\langle w_{13}^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\), with genus-\(2\) quotient \(C_{26,3} := X_0^{26}(3)/\langle w_{13}^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle\) (\(J \sim \text{26a} \times \text{78a}\)). Modulo \(5\), \(C_{26,3}\bmod 5\) and \(X_0^{26}(3)\bmod 5\) are uniquely and explicitly given by
     \[
     C_{26,3}\bmod 5 \;:\; y^2 = x^5 + x^3 + x + 2, \qquad X_0^{26}(3)\bmod 5 \;:\; W^2 = 4 t^{12} + t^8 + t^6 + 4 t^4 + 1.
     \]
     In particular, \(C_{26,3}\bmod 5\) is an explicit ordinary, non-bielliptic genus-\(2\) curve over \(\mathbf F_5\) with \(|\operatorname{Aut}_{\mathrm{red}}| = 1\) lying unconditionally in the \(\mathcal S_{26}\bmod 5\) common-cover class via the explicit degree-\(4\)/degree-\(4\) common finite étale cover \(X_0^{26}(3)\bmod 5\).

[Proof](../../Proofs/deformations/infinite_three_discriminant_shimura_collapse_and_explicit_mod_five_models_of_c23_x026_c263.md)
