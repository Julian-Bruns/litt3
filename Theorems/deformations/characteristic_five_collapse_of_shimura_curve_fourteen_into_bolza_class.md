# The discriminant-fourteen Shimura curve in the Bolza class and its distinct Witt lift

Version 2.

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

2. **Two distinct marked Witt lifts.** The maps from \(Z_3\) to the effective Shimura stacks of discriminants six and fourteen lift over their respective Witt models. Their induced marked lifts on \(Z_3\) already differ over \(W_2(k)\). The discriminant-fourteen square lifts over the Witt lift of \(B\) induced by its map to the free Atkin–Lehner quotient. For an actual lifted quaternionic family on that square, its Weil restriction lifts there as well. The two sheets above each geometric Bolza point have the same supersingularity status.

3. **Exact classification of genus-two finite étale covers of \(\mathcal S_{14}\bmod5\).** Every smooth genus-two finite étale cover \(X\to\mathcal S_{14}\bmod5\) has degree \(2\), corresponding to the \(4\) double covers of \((E_{j=0};O_2,T_2)\), which coincide with the \(4\) dihedral atlases \(X_{\mathrm{dih},0}\) of \((E_{j=0};O_2)\) and form **exactly \(2\) geometric isomorphism classes** (a single \(\operatorname{Gal}(\mathbf F_{25}/\mathbf F_5)\)-orbit of \(5\)-rank-\(1\) curves). Each carries a direct \(W(k)\)-liftable Arakelov-tight \(\mathcal O_{14}\)-QM abelian surface while carrying **zero** Arakelov-tight \(\mathcal O_6\)-QM abelian surfaces.

[Proof](../../Proofs/deformations/characteristic_five_collapse_of_shimura_curve_fourteen_into_bolza_class.md).
