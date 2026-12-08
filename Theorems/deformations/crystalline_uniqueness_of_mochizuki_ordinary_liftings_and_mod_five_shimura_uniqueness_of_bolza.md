# Crystalline uniqueness of Mochizuki-ordinary rank-one \(W(k)\)-liftings, characteristic-three ordinarity equivalence, and mod-five Shimura uniqueness of Bolza

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). Call a simple-zero rank-one Cartier–Hasse solution \(h\in\mathcal Z_\eta(X)^{\mathrm{simple}}\) (\(\eta\in J_X[2]\)) **Mochizuki-ordinary** if its weight-three twisted Cartier map \(H^0(C_{h^2}):H^0(X,\omega_X^{\otimes2})\to H^0(X^{(1)},\omega_{X^{(1)}}^{\otimes2})\) of [all-weight Raynaud–Cartier duality](weight_three_raynaud_cartier_duality_char_three_shimura_positivity_and_mochizuki_oper_bound.md) is invertible (equivalently \(H^0(X^{(1)},\mathcal K_{h^2})=0\)).

## Statement

1. **Self-contained crystalline uniqueness of Mochizuki-ordinary rank-one \(W(k)\)-liftings.** Let \(G_1,G_2\to X\) be two principally quasi-polarized, Arakelov-tight height-two, dimension-one \(p\)-divisible groups over \(X/k\) with the same twist \(\eta\in J_X[2]\) and the same simple-zero Hasse divisor \(\operatorname{div}(h_{G_1})=\operatorname{div}(h_{G_2})\) (equivalently \(h_{G_1}=\pm h_{G_2}\in\mathcal Z_\eta(X)^{\mathrm{simple}}\)). If \(h:=h_{G_1}\) is Mochizuki-ordinary, then the unique \(W(k)\)-liftings \((\widetilde X_{G_1},\widetilde G_1)\) and \((\widetilde X_{G_2},\widetilde G_2)\) of [unique \(W(k)\)-lifting at rank one](nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md) are **canonically isomorphic** over \(W(k)\):
   \[
    \bigl(\widetilde X_{G_1},\,\widetilde G_1\bigr)\;\cong\;\bigl(\widetilde X_{G_2},\,\widetilde G_2\bigr),
   \]
   and in particular \(G_1\cong G_2\) over \(X/k\).

2. **Exact characteristic-three Mochizuki-ordinarity criterion.** In characteristic \(p=3\), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\) and every \(h\in\mathcal Z_\eta(X)^{\mathrm{simple}}\) (\(\eta\in J_X[2]\)), the boundary identification \(\mathcal K_{h^2}\cong\mathcal B_1(\eta)\) gives \(\dim_k\ker(H^0(C_{h^2}))=a_\eta(X)\). Hence \(h\) is Mochizuki-ordinary **if and only if** \(a_\eta(X)=0\). In particular:
   - for untwisted opers (\(\eta=\mathcal O_X\)), \(h\) is Mochizuki-ordinary **if and only if** \(X\) is ordinary (\(a(X)=0\));
   - on every ordinary curve \(X/\overline{\mathbf F}_3\), **every** untwisted simple-zero nilpotent \(\mathrm{PGL}_2\)-oper is automatically Mochizuki-ordinary, whereas on every non-ordinary curve (such as \(\mathcal S_{26}\bmod 3\), given by \(y^2=13x^6+10x^4-3x^2-4\) with \(a(\mathcal S_{26}\bmod3)=1\) and \(\operatorname{rk}H^0(C_{h^2})=2<3\)), no untwisted simple-zero oper is Mochizuki-ordinary.

3. **Unconditional mod-\(p\) Shimura disjointness and mod-five Shimura uniqueness of Bolza.**
   - Let \(D_1\ne D_2\) be distinct squarefree indefinite rational discriminants with \(p\nmid D_1 D_2\). Suppose \(Z/\overline{\mathbf F}_p\) is a smooth projective connected curve admitting finite étale morphisms \(g_1:Z\to\mathcal S_{D_1,\overline{\mathbf F}_p}\) and \(g_2:Z\to\mathcal S_{D_2,\overline{\mathbf F}_p}\) such that \(g_1^*h_{D_1}\) is Mochizuki-ordinary on \(Z\) (which holds automatically whenever \(p=3\) and \(Z\) is ordinary). Then
     \[
      \operatorname{div}\bigl(g_1^*h_{D_1}\bigr)\;\ne\;\operatorname{div}\bigl(g_2^*h_{D_2}\bigr)
      \qquad\text{and}\qquad
      \widetilde Z_{g_1,2}\;\not\cong\;\widetilde Z_{g_2,2}.
     \]
     In particular, the product \(g_1^*\mathcal A_{D_1}\times_Z g_2^*\mathcal A_{D_2}\) never lifts to \(W_2(\overline{\mathbf F}_p)\), and \(|D_1(Z)\setminus D_2(Z)|\ge\operatorname{gon}(Z)\).
   - Over \(\overline{\mathbf F}_5\), for **every** squarefree indefinite rational discriminant \(D>1\) with \(5\nmid D\) and \(D\ne6\), the Bolza curve \(B:y^2=x^5-x\) admits **no finite étale morphism** \(B\to\mathcal S_{D,\overline{\mathbf F}_5}\) and **no** Arakelov-tight \(\mathcal O_D\)-QM abelian surface.

## Scope

Part 1 holds over every algebraically closed field \(k\) of odd characteristic \(p\ge3\) and every smooth projective connected curve \(X/k\) of genus \(g\ge2\); its proof is completely self-contained via \(W_n(k)\)-oper deformation theory and does not appeal to Mochizuki's general moduli-space theory. Part 2 holds over every algebraically closed field of characteristic \(3\). Part 3 holds over \(\overline{\mathbf F}_p\) for all odd \(p\ge3\) (with Bolza uniqueness over \(\overline{\mathbf F}_5\)).

[Proof](../../Proofs/deformations/crystalline_uniqueness_of_mochizuki_ordinary_liftings_and_mod_five_shimura_uniqueness_of_bolza.md)
