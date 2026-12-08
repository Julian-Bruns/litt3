# Exact equivalence of \(W_2\)-liftability and pure superspecial jumps for Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), and let \(\pi:(A,\lambda)\to X\) be a smooth proper, generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme of **arbitrary** relative dimension \(r\ge1\) (or a generically ordinary, principally quasi-polarized, Arakelov-tight \(p\)-divisible group \(G\to X\) of height \(2r\) and dimension \(r\)). Fix a theta characteristic \(\theta_0\) on \(X\) and put \(U:=E\otimes\theta_0^{-1}\) with symmetric isomorphism \(\sigma:U\xrightarrow{\sim}U^\vee\) induced by \(\theta_A\).

## Statement

1. **Exact all-rank characterization of \(W_2(k)\)-liftability (no monodromy or semistability hypothesis).** The following four conditions on \((A,\lambda)\to X\) are **equivalent**:
   - **(i) \(W_2(k)\)-liftability:** \((A,\lambda)\to X\) lifts over some smooth \(W_2(k)\)-lift \(\widetilde X_2/W_2(k)\) of \(X\) (equivalently \(\overline{\alpha}(A)=0\in H^1(X,N_{\phi_A})\)).
   - **(ii) Pure superspecial jumps:** every non-ordinary fibre \(A_x\) (\(x\in X(k)\)) satisfies \(a(A_x)=r\) and \(\operatorname{ord}_x(\det V^*_A)=r\) (equivalently, every local Smith exponent of \(V^*_A\) at every non-ordinary point equals \(1\)).
   - **(iii) Strong semistability and scalar Cartier–Hasse form:** \(E\) satisfies **(SS-Hodge)** and \(K_A=h^{-2}\cdot F^*(\theta_A^{(1)})\) for a simple-zero rank-one Cartier–Hasse solution \(h\in\mathcal Z_\eta(X)\setminus\{0\}\) (\(\eta\in J_X[2]\)).
   - **(iv) Flat symplectic nilpotent-oper factorization:** \((\mathcal H^1_{\mathrm{dR}}(A/X),\nabla_{\mathrm{GM}},\langle\cdot,\cdot\rangle_\lambda)\cong(\mathcal V_2,\nabla_2,\omega_{\mathcal V_2})\otimes(F^*U^{(1)},\nabla_{\mathrm{can}},F^*\sigma^{(1)})\) with \(E\xrightarrow{\sim}L_1\otimes F^*U^{(1)}\) for a nilpotent \(\mathrm{SL}_2\)-oper \((\mathcal V_2,\nabla_2,L_1)\) on \(X\) associated to a \(W_2(k)\)-lift \(\widetilde X_2\).

2. **Exact \(W_2\)-lift reconstruction from simple-zero rank-one Hasse divisors.** For any two generically ordinary, principally quasi-polarized, Arakelov-tight height-two, dimension-one \(p\)-divisible groups \(G_1,G_2\to X\), with their unique \(W_2(k)\)-lift bases \(\widetilde X_{G_1,2},\widetilde X_{G_2,2}\in\operatorname{Lift}_{W_2}(X)\), one has the exact equivalences
   \[
    \operatorname{div}(h_{G_1})=\operatorname{div}(h_{G_2})
    \;\Longleftrightarrow\;
    \widetilde X_{G_1,2}\cong\widetilde X_{G_2,2}\text{ over }W_2(k)
    \;\Longleftrightarrow\;
    \bigl(\mathcal H^1_{\mathrm{dR}}(G_1/X),\nabla_1\bigr)\cong\bigl(\mathcal H^1_{\mathrm{dR}}(G_2/X),\nabla_2\bigr)\otimes(\eta,\nabla_{\mathrm{can}})
   \]
   for some \(\eta\in J_X[2]\). Explicitly, the simple-zero Hasse divisor \(D=\operatorname{div}(h_{G_1})\) uniquely determines \(h_{G_1}^{-2}\in H^0_{\mathrm{mer}}(X,\omega_X\otimes F^*T_{X^{(1)}})\), whose local antiderivative principal parts at \(D\) uniquely recover the Deligne–Illusie class \([h_{\widetilde X_{G_1,2}}]\in H^1(X,F^*T_{X^{(1)}})\) and hence \(\widetilde X_{G_1,2}\in\operatorname{Lift}_{W_2}(X)\).

3. **Sharpness of non-\(W_2\)-liftability and exact criterion for unramified-at-\(p\) HB/QM families.**
   - Under **(Simple-Hasse)** (in particular, for every Shimura Weil restriction \(A=\operatorname{Res}_{Z/X}(g^*A_B)\)), \((A,\lambda)\to X\) fails to lift to \(W_2(k)\) (\(\overline{\alpha}(A)\ne0\)) **if and only if** \(A\to X\) possesses at least one strictly mixed fibre (\(0<a(A_x)<r\)).
   - Let \(A\to X\) be any generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight unramified-at-\(p\) Hilbert–Blumenthal (\(\mathcal O_F\)-HB) or totally-real quaternionic (\(\mathcal O_D\)-QM over \(F\)) abelian scheme ([all-rank collapse](pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md), Part 5). Then \((A,\lambda)\to X\) (together with its \(\mathcal O_F\)- or \(\mathcal O_D\)-action) lifts to \(W_2(k)\) **if and only if** all \([F:\mathbf Q]\) partial Hasse invariants \(h_\sigma\in\mathcal Z_{\eta_\sigma}(X)\setminus\{0\}\) share the **exact same reduced (simple-zero) divisor** \(\operatorname{div}(h_\sigma)=D\) on \(X\).

## Scope

Holds over every algebraically closed field \(k\) of odd characteristic \(p>2\), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\), and for every relative dimension \(r\ge1\) (including \(p\mid r\)), with no monodromy or semistability assumption in (i) \(\Leftrightarrow\) (ii).

[Proof](../../Proofs/deformations/exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md)
