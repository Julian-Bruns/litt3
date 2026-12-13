# Cartier applied to the inverse Hasse map

Let \(X/k\) be a smooth connected curve over an algebraically closed field of odd characteristic \(p\). Let \(E,\theta,B:E\to F^*E\) denote respectively the Hodge bundle, symmetric Kodaira–Spencer form and Hasse map of a generically ordinary polarized family. Allow abelian schemes with prime-to-\(p\) polarization and principally quasi-polarized \(p\)-divisible groups of height twice their dimension. Here \(F^*E\) means relative Frobenius pullback of \(E^{(1)}\).

**Matrix identity.** The meromorphic form
\[
 K=(B^{-1})^\vee\theta B^{-1}
       \in \operatorname{Sym}^2(F^*E)^\vee\otimes\omega_X
\]
satisfies \(C_{X/k}(K)=\theta^{(1)}\), where \(C\) is relative Cartier on the differential factor. For the iterated Hasse map \(B_n\) the corresponding forms obey \(C(K_{n+1})=K_n^{(1)}\), with \(K_0=\theta\). Equivalently, writing \(\Delta=\det B\),
\[
 C\big(\Delta^{p-2}(\operatorname{adj} B)^\vee\,\theta\,\operatorname{adj}B\big)
           =\Delta^{(1)}\theta^{(1)} .
\]

**Poles and trace.** In local Frobenius-pulled-back frames the residues vanish. If \(e\) is the largest local elementary divisor exponent of \(B\), the pole order is at most \(2e\). For invertible \(\theta\) the meromorphic section
\[
       T=\operatorname{tr}((F^*\theta)^{-1}K)
                   \in \omega_X\otimes F^*T_X
\]
satisfies \(C(T)=\operatorname{rk}E\). It pulls back along étale maps and goes to its trace under finite étale Weil restriction.

[Proof](../../Proofs/deformations/matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md)
