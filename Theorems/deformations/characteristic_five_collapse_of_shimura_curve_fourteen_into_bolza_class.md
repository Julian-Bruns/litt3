# Characteristic-five collapse of \(\mathcal S_{14}\) into the Bolza class, simultaneous distinct \(W(\overline{\mathbf F}_5)\)-lifts on \(Z_3\), and a non-\(W_2\)-liftable \(\mathcal O_{14}\)-QM abelian fourfold on Bolza

Version 1.

Work over \(k=\overline{\mathbf F}_5\), with Bolza curve \(B:v^2=u^6+2\) (isomorphic over \(k\) to \(y^2=x^5-x\)) and its unique (up to \(\operatorname{Aut}(B)\)) connected étale double cover \(Z_3:z^2=u^2+2u+3,\ v^2=u^6+2\) of genus \(3\). Let \(\mathcal S_{14}=X_0^{14}(1)\) be the level-one Shimura curve of discriminant \(D=14=2\cdot7\) over \(\mathbf Q\) (good reduction at \(5\)).

1. **Exact identification of \(\mathcal S_{14}\bmod5\) and explicit genus-three collapse with \(\mathcal S_6\bmod5\).** Over \(\mathbf Z[1/14]\), \(\mathcal S_{14}\) has orbifold signature \((1;2,2)\) (\(\chi_{\mathrm{orb}}=-1\)), Jacobian in the elliptic isogeny class `14a`, and free Atkin–Lehner involution \(w_7\) (since \(-7\equiv1\pmod8\) splits at \(2\mid14\), so \(\mathbf Q(\sqrt{-7})\) does not embed in \(B_{14}\)) swapping its two order-two elliptic points. Hence \(\mathcal S_{14}/\langle w_7\rangle=(E'_{14};O_2)\) with \(E'_{14}\in\mathrm{14a}\). Since every elliptic curve in `14a` has \(a_5=0\) and \(j\equiv0\pmod5\), reducing modulo \(5\) yields
   \[
    \mathcal S_{14}\bmod5\;\cong\;(E_{14}:Y^2=w^4+w^2+2;\ \infty_{+,2},\,\infty_{-,2})
    \;\xrightarrow{\;\deg 2\text{ étale}\;}\;(E_s:y^2=x^3+2;\ O_2),
   \]
   with \(j(E_{14})=j(E_s)=0\) and \(\infty_+-\infty_-\) of order \(2\) on \(E_{14}\). Pulling back \(\mathcal S_{14}\bmod5\to(E_s;O_2)\) along \(B\to(E_s;O_2)\) (\(x=u^4+u,\,y=(u^3-1)v\)) yields the explicit identity \(u^4+u-2=(u-1)^2(u^2+2u+3)\) over \(\mathbf F_5\), giving an explicit degree-\(4\) finite étale stack morphism
   \[
    Z_3\;\longrightarrow\;\mathcal S_{14}\bmod5,\qquad (u,v,z)\;\longmapsto\;\Bigl((u-1)z,\ \frac{(u^2+u+1)v}{z}\Bigr).
   \]
   Thus \(\mathcal S_{14}\bmod5\) lies in the **Bolza (\(\mathcal S_6\bmod5\)) common-cover class** over \(k\), giving a **fifth** pairwise-incommensurable characteristic-\(0\) Shimura curve (and a **second** rational Shimura curve over \(\mathbf Q\) with good reduction at \(5\)) collapsing into the Bolza class modulo \(5\).

2. **Simultaneous distinct \(W(k)\)-lifts on \(Z_3\) and a non-\(W_2\)-liftable \(\mathcal O_{14}\)-QM abelian fourfold on Bolza \(B\).**
   - The single genus-three curve \(Z_3/k\) admits finite étale stack morphisms \(Z_3\xrightarrow{\deg12}\mathcal S_6\bmod5\) and \(Z_3\xrightarrow{\deg4}\mathcal S_{14}\bmod5\), hence carries **both** a \(W(k)\)-liftable Arakelov-tight \(\mathcal O_6\)-QM abelian surface \(A_6\to Z_3\) and a \(W(k)\)-liftable Arakelov-tight \(\mathcal O_{14}\)-QM abelian surface \(A_{14}\to Z_3\). By [mod-\(p\) Shimura disjointness](crystalline_uniqueness_of_mochizuki_ordinary_liftings_and_mod_five_shimura_uniqueness_of_bolza.md), Part 3, their canonical \(W_2(k)\)-lifts \(\widetilde Z_{3,6}\) and \(\widetilde Z_{3,14}\) (and Hasse divisors) are distinct.
   - Pushing \(A_{14}\) down along the étale double cover \(Z_3\to B\) yields an explicit Arakelov-tight \(\mathcal O_{14}\)-QM abelian fourfold \(A_{14,B}=\operatorname{Res}_{Z_3/B}(A_{14})\to B\) directly on Bolza \(B\) (so \(1\in\mathcal H^{\mathcal O_{14}\text{-QM}}(B)\)). Because \(B\) admits **no** finite étale stack morphism \(B\to\mathcal S_{14}\bmod5\) (both by [mod-\(5\) Shimura uniqueness of Bolza](crystalline_uniqueness_of_mochizuki_ordinary_liftings_and_mod_five_shimura_uniqueness_of_bolza.md), Part 3, and directly because every bielliptic quotient of \(B\) has branch-difference order \(3\ne2\)), \(A_{14,B}\to B\) **does not lift to \(W_2(k)\)** and has **strictly mixed fibres**.

3. **Exact classification of genus-two finite étale covers of \(\mathcal S_{14}\bmod5\).** Every smooth genus-two finite étale cover \(X\to\mathcal S_{14}\bmod5\) has degree \(2\), corresponding to the \(4\) double covers of \((E_{j=0};O_2,T_2)\), which coincide with the \(4\) dihedral atlases \(X_{\mathrm{dih},0}\) of \((E_{j=0};O_2)\) and form **exactly \(2\) geometric isomorphism classes** (a single \(\operatorname{Gal}(\mathbf F_{25}/\mathbf F_5)\)-orbit of \(5\)-rank-\(1\) curves). Each carries a direct \(W(k)\)-liftable Arakelov-tight \(\mathcal O_{14}\)-QM abelian surface while carrying **zero** Arakelov-tight \(\mathcal O_6\)-QM abelian surfaces.

[Proof](../../Proofs/deformations/characteristic_five_collapse_of_shimura_curve_fourteen_into_bolza_class.md).
