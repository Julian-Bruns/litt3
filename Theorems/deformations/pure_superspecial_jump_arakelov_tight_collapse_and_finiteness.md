# All-rank collapse and finiteness of pure superspecial-jump Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). For any \(2\)-torsion line bundle \(\eta\in J_X[2]\), fix a trivialization \(\iota:\eta^{\otimes2}\xrightarrow{\sim}\mathcal O_X\) and set \(M_\eta=\omega_X^{\otimes(p-1)/2}\otimes\eta\). Using \(\iota\), there is a canonical isomorphism \(M_\eta^{\otimes(p-2)}\xrightarrow{\sim}\omega_X\otimes F^*(\omega_{X^{(1)}}^{\otimes(p-3)/2}\otimes\eta^{(1)})\), so the \(k\)-linear relative Cartier operator \(C_{X/k}:F_*\omega_X\to\omega_{X^{(1)}}\) defines a homogeneous polynomial map of degree \(p-2\):
\[
 \mathcal C_\eta:\;H^0(X,M_\eta)\longrightarrow H^0(X^{(1)},M_\eta^{(1)}),\qquad h\longmapsto C_{X/k}(h^{p-2}).
\]
The **rank-one Cartier–Hasse locus** for \(\eta\) is the affine algebraic set
\[
 \mathcal Z_\eta(X)\;:=\;\bigl\{h\in H^0(X,M_\eta)\;:\;C_{X/k}(h^{p-2})=h^{(1)}\bigr\},
\]
whose nonzero elements satisfy \(C_{X/k}(h^{-2})=1\) inside \(H^0_{\mathrm{mer}}(X,\omega_X\otimes F^*\omega_{X^{(1)}}^{-1})\).

## Statement

1. **Exact zero-dimensionality of the rank-one Cartier–Hasse system.** For every smooth projective connected curve \(X/k\) of genus \(g\ge2\), every odd prime \(p\ge3\), and every \(\eta\in J_X[2]\), put \(N(\eta)=\dim_k H^0(X,M_\eta)\). Then the defining equations of \(\mathcal Z_\eta(X)\) form a reduced Gröbner basis in degree-lexicographic order with leading terms \(x_1^p,\dots,x_{N(\eta)}^p\). Consequently \(\mathcal Z_\eta(X)\) is finite of affine scheme length exactly \(p^{N(\eta)}\), and has at most \(\frac{p^{N(\eta)}-1}{2}\) nonzero projective solutions (modulo \(\{\pm1\}\)), where
   \[
    N(\eta)\;=\;\begin{cases}
     (p-2)(g-1) & \text{if }p\ge5,\\
     g & \text{if }p=3\text{ and }\eta=\mathcal O_X,\\
     g-1 & \text{if }p=3\text{ and }\eta\ne\mathcal O_X.
    \end{cases}
   \]
2. **All-rank collapse of pure superspecial-jump Arakelov-tight families.** Let \(\pi:A\to X\) be any smooth proper generically ordinary prime-to-\(p\)-polarized Arakelov-tight abelian scheme of **arbitrary** relative dimension \(r\ge1\) (including \(p\mid r\)) with pure superspecial jumps: every non-ordinary fiber \(A_x\) satisfies \(a(A_x)=r\) and \(\operatorname{ord}_x(\det V^*_A)=r\). Let \(D=\sum_{A_x\text{ superspecial}}[x]\) be its reduced superspecial divisor (of degree \((p-1)(g-1)\)). Then:
   - \(\mathcal O_X(2D)\cong\omega_X^{\otimes(p-1)}\), so \(\mathcal O_X(D)\cong M_\eta\) for a unique \(\eta\in J_X[2]\) (with \(\eta=\mathcal O_X\) forced whenever \(r\) is odd).
   - There exists a nonzero solution \(h_D\in\mathcal Z_\eta(X)\setminus\{0\}\) with \(\operatorname{div}(h_D)=D\) such that the endomorphism \(\Phi_A=F^*((\theta_A^{(1)})^{-1})\circ K_A\) of [the matrix Cartier–Hasse identity](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md) is the scalar morphism \(\Phi_A=h_D^{-2}\cdot\mathrm{id}_{F^*E^{(1)}}\).
   - On the Lange–Stuhler finite étale cover \(u:Y\to X\) trivializing the orthogonal twist of \(E\), one has \(u^*E\cong L_Y^{\oplus r}\) for a theta characteristic \(L_Y\) on \(Y\), \(\theta_{u^*A}=I_r\), and \(u^*V^*=(u^*h_D)\cdot B\) for a constant orthogonal matrix \(B\in\mathrm{O}_r(k)\).
3. **All-rank finiteness of superspecial loci and failure of finite-point avoidance.** Across **all** relative dimensions \(r\ge1\) simultaneously, there are only finitely many divisors \(D\) on \(X\) arising as the reduced superspecial divisor of a pure superspecial-jump Arakelov-tight polarized abelian scheme \(A\to X\): at most
   \[
    \sum_{\eta\in J_X[2]}\frac{p^{N(\eta)}-1}{2}
    \;=\;\begin{cases}
     2^{2g-1}\bigl(p^{(p-2)(g-1)}-1\bigr) & (p\ge5),\\
     \frac{3^g-1}{2}+(2^{2g}-1)\frac{3^{g-1}-1}{2} & (p=3).
    \end{cases}
   \]
   In particular, letting \(\Sigma_X\subset X(k)\) be the finite union of supports of all divisors \(\operatorname{div}(h)\) for \(h\in\bigcup_{\eta\in J_X[2]}(\mathcal Z_\eta(X)\setminus\{0\})\), no pure superspecial-jump Arakelov-tight polarized abelian scheme \(A\to X\) of any dimension \(r\ge1\) can be ordinary at every point of \(\Sigma_X\); hence \(1\notin\bigcap_{T\text{ finite}}\mathcal H_T^{\mathrm{pure\text{-}ss}}(X)\) on **every** curve \(X/k\) of genus \(g\ge2\) in odd characteristic.
4. **Exact linear reduction in characteristic three.** When \(p=3\), for every curve \(X/k\) of genus \(g\ge2\) and every \(\eta\in J_X[2]\), the rank-one Cartier–Hasse equation simplifies linearly to \(C_{X/k}(h)=h^{(1)}\) for \(h\in H^0(X,\omega_X\otimes\eta)\). Thus \(|\mathcal Z_\eta(X)|=3^{\sigma_\eta(X)}\) (where \(\sigma_\eta(X)\) is the \(\eta\)-twisted \(3\)-rank, with \(\sigma_{\mathcal O_X}(X)=\sigma(X)\)). In particular, no \(3\)-rank-\(0\) curve \(X/\overline{\mathbf F}_3\) of any genus \(g\ge2\) carries a generically ordinary pure superspecial-jump Arakelov-tight polarized abelian scheme of any **odd** relative dimension \(r\ge1\).
5. **All-rank collapse for Hilbert–Blumenthal and totally-real quaternionic families (mixed fibers allowed).** Let \(F\) be any totally real number field of degree \(m\ge1\) unramified at \(p\), and let \(\pi:A\to X\) be any smooth proper generically ordinary prime-to-\(p\)-polarized Arakelov-tight abelian scheme on \(X\) satisfying one of:
   - **(\(\mathcal O_F\)-HB)** relative dimension \(r=m\) with real multiplication by \(\mathcal O_F\) fixed pointwise by the Rosati involution and \(\operatorname{Lie}(A/X)\) locally free of rank \(1\) over \(\mathcal O_X\otimes_{\mathbf Z}\mathcal O_F\); or
   - **(\(\mathcal O_D\)-QM over \(F\))** relative dimension \(r=2m\) with action of a maximal order \(\mathcal O_D\) of a quaternion algebra \(D/F\) split at every prime \(\mathfrak p\mid p\) of \(F\), preserved by the Rosati involution (fixing \(F\) pointwise), with \(\operatorname{Lie}(A/X)\) locally free of rank \(2\) over \(\mathcal O_X\otimes_{\mathbf Z}\mathcal O_F\).
   Then, with no bound on \(m=[F:\mathbf Q]\) and allowing arbitrary mixed non-ordinary fibers (\(0\le a(A_x)\le r\)):
   - Under \(\mathcal O_F\otimes_{\mathbf Z}k\cong\prod_{\sigma\in\Sigma}k\), the Hodge bundle splits as \(E=\bigoplus_{\sigma\in\Sigma}L_\sigma^{\oplus e}\) (\(e=1\) for HB, \(e=2\) for QM) where every \(L_\sigma\) is a theta characteristic (\(L_\sigma^{\otimes2}\cong\omega_X\)). In particular, \(A\to X\) automatically satisfies **(ET-Hodge)**, **(SS-Hodge)**, and infinitesimal rigidity \(H^0(X,N_{\phi_A})=0\).
   - Writing \(\tau\) for the Frobenius permutation of \(\Sigma=\operatorname{Hom}(\mathcal O_F/p,k)\) and \(\eta_\sigma=L_{\tau^{-1}\sigma}\otimes L_\sigma^{-1}\in J_X[2]\), every partial Hasse invariant \(h_\sigma\in H^0(X,M_{\eta_\sigma})\setminus\{0\}\) belongs (after scalar normalization) to \(\mathcal Z_{\eta_\sigma}(X)\setminus\{0\}\).
   - Consequently, the **entire** non-ordinary locus \(\operatorname{Supp}(\operatorname{div}(\det V^*_A))\) is contained in the fixed finite set \(\Sigma_X\subset X(k)\) (independent of \(F\), \(D\), and \(r\)). In particular, no Arakelov-tight family on Bolza \(B\) avoiding \(\Sigma_B\) can carry such an \(\mathcal O_F\)-HB or \(\mathcal O_D\)-QM structure, and in characteristic \(p=3\) no \(3\)-rank-\(0\) curve \(X/\overline{\mathbf F}_3\) of any genus \(g\ge2\) carries such an \(\mathcal O_F\)-HB or \(\mathcal O_D\)-QM Arakelov-tight family whenever \(F\) has at least one prime \(\mathfrak p\mid3\) of residue degree \(1\) (for instance, whenever \(3\) splits completely in \(F\)).

## Scope

Holds over every algebraically closed field \(k\) of odd characteristic \(p>2\), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\) and every relative dimension \(r\ge1\) (including \(p\mid r\)), without assuming **(SS-Hodge)** or \(W_2\)-liftability. Combined with the avoidance control on Bolza \(B\) in [normalized Hodge–Higgs spectra](../curve_arithmetic/normalized_hodge_higgs_spectra_of_abelian_schemes.md), part 3 proves that the infinitely many Arakelov-tight abelian schemes on \(B\) avoiding \(\Sigma_B\) necessarily have strictly mixed non-ordinary fibers (\(0<a(A_x)<r\)).

[Proof](../../Proofs/deformations/pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md)
