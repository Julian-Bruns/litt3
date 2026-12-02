# All-weight Raynaud–Cartier duality, characteristic-three Shimura \(3\)-rank positivity, and the polynomial Mochizuki oper bound

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\).

## Statement

1. **Exact all-weight (\(1\le m\le p-1\)) Raynaud–Cartier self-duality, boundary Raynaud identification, and slope bounds for nilpotent \(\mathrm{PGL}_2\)-opers.** Let \(h\in\mathcal Z_\eta(X)^{\mathrm{simple}}\) (\(\eta\in J_X[2]\)) be any simple-zero rank-one Cartier–Hasse solution, corresponding via [the explicit oper bijection](explicit_bijection_between_simple_zero_cartier_hasse_solutions_and_nilpotent_pgl2_opers.md) to the nowhere-vanishing nilpotent \(\mathrm{SL}_2\)-oper \((\mathcal V_2,\nabla_2,L_1)\) on \(X\) (with \(L_1=\theta_0\otimes\eta\) and \(h:L_1\to F^*\theta_0^{(1)}\)). For every integer \(1\le m\le p-1\), define the weight-\((m+1)\) twisted Cartier morphism
   \[
    C_{h^m}:F_*\bigl(L_1^{\otimes m}\otimes\omega_X\bigr)\longrightarrow\theta_0^{(1)\,\otimes m}\otimes\omega_{X^{(1)}},\qquad q\longmapsto C_{X/k}\bigl(h^m\cdot q\bigr),
   \]
   via \(h^m\cdot q\in F_*\bigl(F^*(\theta_0^{(1)\,\otimes m})\otimes\omega_X\bigr)\). Then, for **every** odd prime \(p\ge3\) and every \(1\le m\le p-1\):
   - **Kernel invariants:** \(C_{h^m}\) is surjective everywhere on \(X^{(1)}\), and its kernel \(\mathcal K_{h^m}:=\ker(C_{h^m})\) is a vector bundle of rank \(p-1\), degree \((p-1)(g-1)\), slope \(g-1\), and Euler characteristic \(\chi(\mathcal K_{h^m})=0\), with Grothendieck dual \(\mathcal K_{h^m}^\vee\otimes\omega_{X^{(1)}}\cong F_*(L_1^{\otimes(-m)})/(h^m\cdot\theta_0^{(1)\,\otimes(-m)})\);
   - **Global self-duality via \(\operatorname{Sym}^m\mathcal V_2\):** the canonical \((m+1)\)-st order differential operator \(D_{m+1}:F_*(L_1^{\otimes(-m)})\to F_*(L_1^{\otimes m}\otimes\omega_X)\) induced by \(\nabla_{\operatorname{Sym}^m\mathcal V_2}\) on the Hodge-filtered rank-\((m+1)\) flat bundle \(\operatorname{Sym}^m\mathcal V_2\) — given locally away from \(\operatorname{div}(h)\) by \(D_{m+1}(a)=\frac{(-1)^m}{m!\,h^m}\frac{d}{dt}\bigl(h^2\frac{d}{dt}(\cdots h^2\frac{d}{dt}(a/h^m)\cdots)\bigr)\) (\(m+1\) derivatives) — is regular everywhere on \(X\), satisfies \(C_{h^m}\circ D_{m+1}=0\) identically with exact kernel \(h^m\cdot\theta_0^{(1)\,\otimes(-m)}\), and induces a canonical global **self-duality isomorphism**
     \[
      D_{m+1}:\mathcal K_{h^m}^\vee\otimes\omega_{X^{(1)}}\;\cong\;F_*\bigl(L_1^{\otimes(-m)}\bigr)\big/\bigl(h^m\cdot\theta_0^{(1)\,\otimes(-m)}\bigr)\;\xrightarrow{\;\sim\;}\;\mathcal K_{h^m};
     \]
   - **Slope bounds:** \(\mathcal K_{h^m}\) satisfies the exact slope bounds
     \[
      \left(1-\frac{m+1}{p}\right)(g-1)\;<\;\mu_{\min}(\mathcal K_{h^m})\;\le\;\mu_{\max}(\mathcal K_{h^m})\;<\;\left(1+\frac{m+1}{p}\right)(g-1),
     \]
     and is automatically semistable whenever \((m+1)(p-2)(g-1)\le p\) (in particular at \((p,g)=(3,2)\) for all \(m\in\{1,2\}\));
   - **Boundary identification with the Raynaud bundle (\(m=p-1\)) and modification chain:** multiplication by \(h\) induces a **canonical global isomorphism**
     \[
      \cdot h:\mathcal B_1(\eta):=\ker\Bigl(C_{X/k}:F_*(\omega_X\otimes\eta)\to\omega_{X^{(1)}}\otimes\eta^{(1)}\Bigr)\;\xrightarrow{\;\sim\;}\;\mathcal K_{h^{p-1}}
     \]
     (which is therefore stable and independent of \(h\), with \(\dim_k\ker(H^0(C_{h^{p-1}}))=\dim_k H^0(X^{(1)},\mathcal B_1(\eta))=a_\eta(X)\), equal to the \(a\)-number \(a(X)\) when \(\eta=\mathcal O_X\)), and fits into a chain of length-\((p-1)(g-1)\) elementary modifications supported on \(F(\operatorname{div}(h))\),
     \[
      \mathcal B_1(\eta)\;\xrightarrow[\sim]{\;\cdot h\;}\;\mathcal K_{h^{p-1}}\;\hookrightarrow\;\mathcal K_{h^{p-2}}\otimes\theta_0^{(1)}\;\hookrightarrow\;\cdots\;\hookrightarrow\;\mathcal K_h\otimes\theta_0^{(1)\,\otimes(p-2)}\;\hookrightarrow\;\mathcal B_1(\mathcal O_X)\otimes\theta_0^{(1)\,\otimes(p-1)},
     \]
     whose composite is scalar multiplication by \(h^{(1)}\);
   - **All-weight crystalline ordinarity (\(1\le m\le p-2\)):** when \(1\le m\le p-2\) (so weight \(m+1\le p-1<p\)) and \((\mathcal V_2,\nabla_2,L_1)\) comes from a rank-one Arakelov-tight \(p\)-divisible group \(G\to X\), the weight-\((m+1)\) crystalline cohomology \(H^1_{\mathrm{cris}}(X,\operatorname{Sym}^m\mathcal E_G)\) has Hodge numbers \(h^{m+1,0}=h^{0,m+1}=(m+1)(g-1)\) and \(h^{m+1-j,j}=0\) for \(1\le j\le m\), and is ordinary (Newton slopes \(0\) and \(m+1\) each of multiplicity \((m+1)(g-1)\)) **if and only if** \(H^0(X^{(1)},\mathcal K_{h^m})=0\), equivalently \(H^0(C_{h^m}):H^0(X,L_1^{\otimes m}\otimes\omega_X)\to H^0(X^{(1)},\theta_0^{(1)\,\otimes m}\otimes\omega_{X^{(1)}})\) is invertible. On Bolza \(B:y^2=x^5-x\) over \(\overline{\mathbf F}_5\), \(H^0(C_{h^m})\) is invertible for all \(m\in\{1,2,3\}\) (ranks \(2,3,4\); at \(m=2\), \(\det(H^0(C_{h^2}))=c\cdot\operatorname{disc}(h)^3\ne0\) on all \(10\) Shimura maps \(B\to\mathcal S_6\)), certifying crystalline ordinarity of \(H^1_{\mathrm{cris}}(B,\operatorname{Sym}^m\mathcal E_{G_B})\) for \(m=1,2,3\); at the boundary \(m=4=p-1\), \(H^0(C_{h^4})\) has rank \(3=5-a(B)\) for untwisted \(h\) and rank \(5=5-a_\eta(B)\) for simple-zero twisted \(h\). On \(O_3:y^2=x^6+x^3+1\), \(H^0(C_{h^2})\) is invertible on all \(10\) untwisted opers and \(H^0(C_{h^4})\) has rank \(5=5-a(O_3)\).

2. **Unconditional characteristic-three \(3\)-rank positivity of rational Shimura curves.** Over \(k=\overline{\mathbf F}_3\), let \(\mathcal S_D\) be **any** rational quaternionic Shimura curve of squarefree indefinite discriminant \(D\) with \(3\nmid D\). Then **every** smooth projective connected finite étale cover \(X\to\mathcal S_D\) has \(3\)-rank
   \[
    \sigma(X)\;\ge\;1.
   \]
   Explicitly, the mod-\(3\) Hasse invariant \(h_{G_D}\) of the rank-one \(3\)-divisible group factor \(G_D\) of \(\mathcal A_D[3^\infty]|_X\) is a canonical nonzero Cartier-fixed holomorphic \(1\)-form \(h_{G_D}\in H^0(X,\Omega^1_X)^{C=1}\setminus\{0\}\) with simple zeros precisely at the supersingular locus \(\mathrm{SS}(X\to\mathcal S_D)\). (In particular, every smooth fine-moduli Shimura curve \(\mathcal S_D\) with \(3\nmid D\) and \(e_2(D)=e_3(D)=0\) has \(\sigma(\mathcal S_D)\ge1\), and no \(3\)-rank-\(0\) curve over \(\overline{\mathbf F}_3\) admits a finite étale map to any \(\mathcal S_D\) with \(3\nmid D\).)

3. **Polynomial-in-\(p\) upper bound on all simple-zero rank-one Cartier–Hasse solutions.** For every odd prime \(p\ge3\) and every smooth projective connected curve \(X/k\) of genus \(g\ge2\), combining [the explicit oper bijection](explicit_bijection_between_simple_zero_cartier_hasse_solutions_and_nilpotent_pgl2_opers.md) with Mochizuki's degree formula \(\deg(\mathcal N_g^{\mathrm{nilp}}/\mathcal M_g)=p^{3g-3}\) yields
   \[
    \sum_{\eta\in J_X[2]}\frac{\bigl|\mathcal Z_\eta(X)^{\mathrm{simple}}\bigr|}{2}\;\le\;p^{3g-3},
   \]
   sharpening the exponential-in-\(p\) Gröbner upper bound \(2^{2g-1}(p^{(p-2)(g-1)}-1)\) of [all-rank collapse](pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md) to a polynomial bound in \(p\) across all \(2^{2g}\) twists simultaneously.

## Scope

Parts 1 and 3 hold over every algebraically closed field \(k\) of odd characteristic \(p\ge3\) and every smooth projective connected curve \(X/k\) of genus \(g\ge2\) (with weight-\((m+1)\) de Rham–Higgs comparison in Part 1(e) for \(1\le m\le p-2\)). Part 2 holds over \(\overline{\mathbf F}_3\) for every indefinite rational quaternion algebra \(D/\mathbf Q\) unramified at \(3\), contrasting with characteristic \(5\) where Bolza \(B\to\mathcal S_6\) has \(5\)-rank \(0\).

[Proof](../../Proofs/deformations/weight_three_raynaud_cartier_duality_char_three_shimura_positivity_and_mochizuki_oper_bound.md)
