# Proof of characteristic-five collapse of \(\mathcal S_{14}\) into the Bolza class, simultaneous distinct \(W(\overline{\mathbf F}_5)\)-lifts on \(Z_3\), and a non-\(W_2\)-liftable \(\mathcal O_{14}\)-QM abelian fourfold on Bolza

[Statement](../../Theorems/deformations/characteristic_five_collapse_of_shimura_curve_fourteen_into_bolza_class.md).

## 1. Reduction of \(\mathcal S_{14}\) modulo \(5\) and explicit morphism \(Z_3\to\mathcal S_{14}\bmod5\)

For the indefinite rational quaternion algebra \(B_{14}\) of discriminant \(D=14=2\cdot7\), Eichler's formulas give orbifold Euler characteristic \(\chi_{\mathrm{orb}}(\mathcal S_{14})=-\frac16(2-1)(7-1)=-1\) and elliptic point counts
\[
 e_2=\Bigl(1-\Bigl(\frac{-4}{2}\Bigr)\Bigr)\Bigl(1-\Bigl(\frac{-4}{7}\Bigr)\Bigr)=1\cdot2=2,\qquad
 e_3=\Bigl(1-\Bigl(\frac{-3}{2}\Bigr)\Bigr)\Bigl(1-\Bigl(\frac{-3}{7}\Bigr)\Bigr)=2\cdot0=0.
\]
Riemann–Hurwitz \(2g-2+e_2/2=1\) yields genus \(g=1\), so \(\mathcal S_{14}\) has orbifold signature \((1;2,2)\). By the Eichler–Shimura / Jacquet–Langlands correspondence, \(\operatorname{Jac}(\mathcal S_{14})\) is isogenous over \(\mathbf Q\) to the \(14\)-new quotient of \(J_0(14)\), which is the unique elliptic isogeny class `14a`.

Every fixed point of the Atkin–Lehner involution \(w_7\) on \(\mathcal S_{14}=X_0^{14}(1)\) is a CM point by an order in \(\mathbf Q(\sqrt{-7})\) (Ogg 1983). Since \(-7\equiv1\pmod8\), the prime \(2\mid14\) splits in \(\mathbf Q(\sqrt{-7})\), so \(\mathbf Q(\sqrt{-7})\otimes_{\mathbf Q}\mathbf Q_2\cong\mathbf Q_2\times\mathbf Q_2\) contains zero divisors and cannot embed in the division algebra \(B_{14}\otimes_{\mathbf Q}\mathbf Q_2\). Hence \(w_7\) has **zero** fixed points on \(\mathcal S_{14}\). As \(w_7\) is an automorphism of the moduli stack \(\mathcal S_{14}\), it must swap the two order-two elliptic points \(P_1,P_2\), so the quotient stack \(\mathcal S_{14}/\langle w_7\rangle=(E'_{14};O_2)\) is an elliptic curve \(E'_{14}\) in isogeny class `14a` with a single order-two mark \(O_2\). Because \(5\nmid14\), \(\mathcal S_{14}\), its order-two locus, and \(w_7\) have smooth proper good reduction over \(\mathbf Z_5\). Direct inspection of all \(6\) elliptic curves `14a1`–`14a6` in Sage shows that every curve in `14a` has \(a_5=0\) and \(j\equiv0\pmod5\). Thus \(E'_{14}\bmod5\cong E_s:y^2=x^3+2\) (supersingular, \(j=0\)), and \(\mathcal S_{14}\bmod5\to(E_s;O_2)\) is a connected degree-two étale cover (a \(2\)-isogeny of \(E_{j=0}\)).

On \(E_s:y^2=x^3+2=(x-2)(x^2+2x+4)\), all \(3\) nontrivial \(2\)-torsion points are equivalent under \(\operatorname{Aut}(E_s)=C_6\), so we may take the \(2\)-isogeny \(w^2=x-2\) with dual kernel \(\{O,(2,0)\}\). Putting \(Y=y/w\) yields the smooth genus-one model \(E_{14}:Y^2=(w^2+2)^2+2(w^2+2)+4=w^4+w^2+2\) (binary invariant \(I=ae+3c^2=2+3\equiv0\pmod5\), confirming \(j(E_{14})=0\)), marked with order two at the two infinities \(\infty_\pm\) lying over \(O=(x=\infty)\in E_s\).

Recall from [one marked elliptic atlas](../quotient_geometry/one_marked_elliptic_atlases_and_bolza.md) the degree-four finite étale stack map \(B:v^2=u^6+2\to(E_s;O_2)\) given by \(x=u^4+u,\,y=(u^3-1)v\). Pulling back \(w^2=x-2\) yields the exact \(\mathbf F_5[u]\)-factorization
\[
 u^4+u-2\;=\;(u-1)^2(u^2+2u+3),
\]
where \(u^2+2u+3\) divides \(u^6+2=(u^2+3)(u^2+2u+3)(u^2+3u+3)\). Setting \(z=w/(u-1)\) therefore gives the connected smooth genus-three étale double cover \(Z_3:z^2=u^2+2u+3,\ v^2=u^6+2\) of \(B\) (unique up to \(\operatorname{Aut}(B)\), since \(\operatorname{Aut}(B)\) acts transitively on all \(15\) pairs of Weierstrass points of \(B\)), together with the morphism
\[
 \psi:Z_3\longrightarrow E_{14},\qquad w=(u-1)z,\quad Y=\frac{(u^2+u+1)v}{z}.
\]
Direct polynomial verification in \(\mathbf F_5[u]\) confirms
\[
 Y^2\;=\;(u^2+u+1)^2\frac{u^6+2}{u^2+2u+3}\;=\;(u^4+u+3)^2+(u^4+u+3)+2\;=\;w^4+w^2+2.
\]
Since \(\deg(Z_3\to B)\cdot\deg(B\to E_s)=8\) and \(\deg(E_{14}\to E_s)=2\), we have \(\deg(\psi)=4\). Over \(u=\infty\), \(Z_3\) has \(4\) unramified points (since both \(u^6+2\) and \(u^2+2u+3\) have even degree), at each of which \(w=(u-1)z\) has a pole of order \(2\). These \(4\) points map \(2\)-to-\(1\) to each of \(\infty_+,\infty_-\) with ramification index \(2\), contributing \(4(2-1)=4=2g(Z_3)-2\) to the different of \(\psi\). By Riemann–Hurwitz, \(\psi\) has no other ramification, so \(\psi:Z_3\to\mathcal S_{14}\bmod5\) is finite étale of degree \(4\).

Over \(\mathbf Q\), \(B_6\not\cong B_{14}\), so \(\mathcal S_6\) and \(\mathcal S_{14}\) are incommensurable in characteristic \(0\) (and both are incommensurable with the three non-rational Shimura curves \((2,4,8)\), \((2,3,12)\), \((2,3,7)\) of [characteristic-five Shimura collapse](genus_two_non_shimura_bolza_controls_shimura_collapse_and_p_divisible_no_go_barrier.md), Part 2).

## 2. Distinct \(W(k)\)-lifts on \(Z_3\) and non-\(W_2\)-liftable \(\mathcal O_{14}\)-QM fourfold on \(B\)

Pulling back the universal \(\mathcal O_6\)-QM and \(\mathcal O_{14}\)-QM abelian surfaces along the finite étale stack morphisms \(Z_3\xrightarrow{\deg12}\mathcal S_6\bmod5\) and \(Z_3\xrightarrow{\deg4}\mathcal S_{14}\bmod5\) yields \(W(k)\)-liftable, generically ordinary, prime-to-\(5\)-polarized Arakelov-tight abelian surfaces \(A_6\to Z_3\) and \(A_{14}\to Z_3\) on the same genus-three curve \(Z_3\). By [mod-\(p\) Shimura disjointness](crystalline_uniqueness_of_mochizuki_ordinary_liftings_and_mod_five_shimura_uniqueness_of_bolza.md), Part 3, \(D_1=6\ne14=D_2\) forces their canonical \(W_2(k)\)-lifts \(\widetilde Z_{3,6}\) and \(\widetilde Z_{3,14}\) (and their Hasse divisors) to be distinct.

Applying Weil restriction along the étale double cover \(f:Z_3\to B\) yields the prime-to-\(5\)-polarized, generically ordinary Arakelov-tight \(\mathcal O_{14}\)-QM abelian fourfold \(A_{14,B}=\operatorname{Res}_{Z_3/B}(A_{14})\to B\), certifying \(1\in\mathcal H^{\mathcal O_{14}\text{-QM}}(B)\) by [normalized Hodge–Higgs spectra](../curve_arithmetic/normalized_hodge_higgs_spectra_of_abelian_schemes.md). If \(A_{14,B}\) lifted to \(W_2(k)\), then by [exact \(W_2\)–superspecial equivalence](exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md) and [all-rank collapse of \(W_2\)-liftable \(\mathcal O_D\)-QM families](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md), \(B\) would admit a finite étale stack morphism \(B\to\mathcal S_{14}\bmod5\) (of degree \(\chi(B)/\chi_{\mathrm{orb}}(\mathcal S_{14})=2\)). This is impossible both by [mod-\(5\) Shimura uniqueness of Bolza](crystalline_uniqueness_of_mochizuki_ordinary_liftings_and_mod_five_shimura_uniqueness_of_bolza.md), Part 3, and directly by [degree-two Bolza classification](../cartier_and_spin/wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md), Part 3 (every bielliptic quotient of \(B\) has branch-difference order \(3\ne2\)). Hence \(A_{14,B}\to B\) does not lift to \(W_2(k)\) and, by [exact \(W_2\)–superspecial equivalence](exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md), Part 1, has strictly mixed fibres.

## 3. Genus-two finite étale covers of \(\mathcal S_{14}\bmod5\)

Since \(\chi_{\mathrm{orb}}(\mathcal S_{14}\bmod5)=-1\), every smooth genus-two finite étale cover \(X\to\mathcal S_{14}\bmod5=(E_{j=0};O_2,T_2)\) has degree \(2\), hence is one of the \(4\) double covers of \(E_{j=0}\) branched at \(\{O,T\}\). Composing with the \(2\)-isogeny \((E_{j=0};O_2,T_2)\to(E_{j=0};O_2)\) identifies these \(4\) covers precisely with the \(4\) dihedral atlases \(X_{\mathrm{dih},0}:y^2=(x^2-1)(x^2-t)(x^2-(1-t))\) where \((t^2-t)^2-(t^2-t)+1=0\) over \(\mathbf F_{25}\). Explicit pairwise \(\mathrm{PGL}_2(\overline{\mathbf F}_5)\)-isomorphism checks in Sage over \(\mathbf F_{625}\) partition the \(4\) parameters into \(2\) geometric isomorphism classes swapped by \(\operatorname{Gal}(\mathbf F_{25}/\mathbf F_5)\). Each class has \(5\)-rank \(1\), carries a direct \(W(k)\)-liftable Arakelov-tight \(\mathcal O_{14}\)-QM abelian surface by pullback from \(\mathcal S_{14}\bmod5\), and carries zero Arakelov-tight \(\mathcal O_6\)-QM abelian surfaces by [genus-two non-\(\mathcal S_6\) controls](genus_two_non_shimura_bolza_controls_shimura_collapse_and_p_divisible_no_go_barrier.md), Part 3.
