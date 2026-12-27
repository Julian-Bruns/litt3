# Characteristic-three Shimura displacement and odd-cubic Roquette Hodge–Higgs spectra

This theorem establishes the first value-\(1\) curves and universal uniform Hodge–Higgs positivity in characteristic three, and pushes the characteristic-five Hodge–Higgs spectrum of \(R_{125}\) strictly beyond the direct-map ceiling \(37/61\).

## 1. Supersingular displacement and universal Hodge–Higgs positivity in characteristic three

Work over \(k=\overline{\mathbf F}_3\). Let \(D\) be the indefinite rational division quaternion algebra of reduced discriminant \(14=2\cdot7\), let \(\mathcal S_{14}\) be the associated level-one Shimura stack, and let \(C=X_1^{14}(5)_k\) be the smooth projective geometrically connected genus-seven fine Shimura curve of \(\Gamma_1(5)\)-level structure carrying the universal principally polarized quaternionic abelian surface \((A_{\mathrm{univ}},\iota,\lambda_\mu)\to C\). Put \(i\in\mathbf F_9\) with \(i^2=-1\), and let \(K_4(i):x^4=(z-1)(z-i)/z\) (genus three), \(C_{3,2,i}\) (genus three), and its degree 2 cover quotient \(C_{3,2,i}/\langle\sigma\iota_1\rangle\) (genus two, with \(\mathbf F_3\)-model \(W^2=(s^2-1)(s^4-s^3+s+1)\)) be the [degree-four four-point atlases](../partners/four_point_hyperelliptic_atlases_of_degree_q_plus_one.md) at \((q,r,\lambda)=(3,2,i)\).

1. **Supersingular locus and explicit displacement.** The free Atkin–Lehner involution \(w_7\) on \(\mathcal S_{14}\) yields a quotient \(\mathcal T_{14}=\mathcal S_{14}/\langle w_7\rangle=(E_{14},2[O])\) whose reduction over \(\mathbf F_3\) is ordinary with Frobenius trace \(a_3=-2\) and \(j(E_{14,\mathbf F_3})=2\) (Legendre parameter \(\lambda_0=i\)). On \(C=X_1^{14}(5)_k\), the reduced supersingular locus \(S_C\) has cardinality \(12\) and coincides with the fibre of \(C\to E_{14}\) above \(O\). Pulling back along \([2]:E_{14}\to E_{14}\) and quotienting by \(\langle-1\rangle\) produces a smooth projective connected common cover \(C\xleftarrow{\,u\,}E_0\xrightarrow{\,\pi\,}K_4(i)\) with \(u^{-1}(S_C)=\pi^{-1}(S_K)\), where \(S_K\) is the four-point branch fibre above \(\{0,1,i,\infty\}\subset\mathbf P^1_z\). The explicit degree-four twin cover \(K_4(i)\xleftarrow{\,f\,}Z_{3,2,i}\xrightarrow{\,g\,}K_4(i)\) maps \(\{0,1,i,\infty\}\) bijectively onto \(\{2+2i,2i,2,1+i\}\), whence \(f^{-1}(S_K)\cap g^{-1}(S_K)=\varnothing\). Lifting through \(E_0\) yields a twin cover \(C\xleftarrow{\,v_1\,}D\xrightarrow{\,v_2\,}C\) with
\[
  v_1^{-1}(S_C)\cap v_2^{-1}(S_C)=\varnothing.
\]
2. **Finite point avoidance and value-\(1\) Hodge–Higgs spectra in characteristic three.** Combining \(D\) with prime-to-\(3\) Hecke correspondences gives [finite point avoidance](../partners/displacing_one_exceptional_set_suffices_for_finite_point_avoidance.md) throughout the common-cover class of \(C\sim K_4(i)\sim C_{3,2,i}\sim C_{3,2,i}/\langle\sigma\iota_1\rangle\). Consequently,
\[
  \mathbf Q\cap(0,1]\;\subseteq\;\mathcal H(C)=\mathcal H(K_4(i))=\mathcal H(C_{3,2,i})=\mathcal H\bigl(C_{3,2,i}/\langle\sigma\iota_1\rangle\bigr)
\]
jointly with **all four extra conditions** of [Hodge–Higgs spectra](normalized_hodge_higgs_spectra_of_abelian_schemes.md) for discriminant \(14\), with strongly semistable Hodge bundle at \(1\) (and at a sequence of slopes tending to \(0^+\)), and with arbitrarily many independent quaternionic factors having pairwise disjoint nonempty supersingular loci (non-liftable to mixed characteristic for \(m>1\)).
3. **Universal uniform Hodge–Higgs positivity in characteristic three.** For **every** smooth projective connected curve \(X/\overline{\mathbf F}_3\) of genus \(g\ge2\) with [bounded-degree tail domination](../pencils/universal_tame_and_wild_elliptic_fibre_domination_of_covers.md) (in particular every curve of genus \(2\), every hyperelliptic curve of genus \(3\), every ordinary hyperelliptic curve of any genus \(g\ge2\), every prime-to-\(3\) solvable Galois approximate cover (not unramified) of \(\mathbf P^1\), every non-purely-wild Galois approximate cover (not unramified) of an elliptic curve, every ordinary Artin–Schreier curve, and every curve admitting a cover mapping separably to one), there exists a positive rational \(s_X>0\) independent of the prescribed ordinary set such that
\[
  \mathbf Q\cap(0,s_X]\;\subseteq\;\mathcal H(X)=\bigcap_T\mathcal H_T(X)
\]
jointly with **all four extra conditions** for discriminant \(14\), and with strongly semistable Hodge bundle at \(s_X\).

## 2. Fermat curves \(F_7,F_9\) in the Bolza class and \(\mathcal H(R_{5^{3k}})\) in characteristic five

Work over \(k=\overline{\mathbf F}_5\). Let \(B=R_5:y^2=x^5-x\) be the Bolza curve, let \(F_m:U^m+V^m+W^m=0\) be the plane Fermat curve of degree \(m\), and let \(Q_m:y^2=x^m-1\) be the smooth projective hyperelliptic curve.

1. **Bolza commensurability of \(F_7,Q_7,F_9,Q_9\).** Both the Fermat septic \(F_7\) (genus \(15\)) and the Fermat nonic \(F_9\) (genus \(28\)), together with the hyperelliptic curves \(Q_7\) (genus \(3\)) and \(Q_9\) (genus \(4\)), lie in the common-cover class of Bolza \(B\):
   * \(F_7\) is a common degree-seven cover of the Klein quartic \(K\) (already in the Bolza class by the [uniform triple elliptic fibre](../partners/one_triple_elliptic_fibre_on_an_etale_bolza_level.md)) and \(Q_7\);
   * the map \((U,V,W)\mapsto[3](U^3,V^3,W^3)\) makes \(F_9\) a degree-\(81\) atlas of \((E_{\mathrm{ss}},3[O])\) (also in the Bolza class via the [uniform triple elliptic fibre](../partners/one_triple_elliptic_fibre_on_an_etale_bolza_level.md)), and \(F_9\to Q_9\) is a degree-nine cover.

   In particular, \(\mathbf Q\cap(0,1]\subseteq\mathcal H(F_7)=\mathcal H(Q_7)=\mathcal H(F_9)=\mathcal H(Q_9)\) jointly with all four extra conditions for discriminant \(6\) and strongly semistable Hodge bundle at \(1\).
2. **Hodge–Higgs spectra of \(R_{5^{3k}}\) for odd \(k\), and \(42/61\in\mathcal H(R_{125})\).** For **every** odd integer \(k\ge1\) and \(q=5^{3k}\), pulling back along the tame power morphism \(R_q\cong\{y^2=x^{q+1}-1\}\to Q_9\), \((x,y)\mapsto(x^{(q+1)/9},y)\), of degree \((q+1)/9\) yields
\[
  \mathbf Q\cap\left(0,\,\frac{2(q+1)}{3(q-3)}\right]\;\subseteq\;\mathcal H(R_q)
\]
jointly with **all four extra conditions** for discriminant \(6\) and strongly semistable Hodge bundle at the right endpoint. At \(k=1\) (\(q=125\)), this gives
\[
  \mathbf Q\cap\left(0,\,\frac{42}{61}\right]\;\subseteq\;\mathcal H(R_{125}),
\]
improving the previous bound \(31/61\) and strictly exceeding the unconditional ceiling \(37/61\) imposed by the [Cartier-space degree gap](../partners/degree_gap_from_shared_cartier_spaces_on_roquette_covers.md) on every direct separating map from \(R_{125}\) to \(B\) or to \((E_{\mathrm{ss}},3[O])\). (The analogous pullback along \(R_q\to Q_7\) gives \(4(q+1)/(7(q-3))\), i.e. \(36/61\) at \(q=125\).)

[Proof](../../Proofs/lifts/characteristic_three_shimura_displacement_and_roquette_hodge_spectra_in_characteristic_five.md)
