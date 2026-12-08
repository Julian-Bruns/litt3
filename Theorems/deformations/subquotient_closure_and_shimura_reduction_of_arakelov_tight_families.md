# Sub-quotient closure, Serre–Tate order maximality, and Shimura reduction of Arakelov-tight abelian schemes

Let \(k=\overline{\mathbf F}_p\) be an algebraic closure of \(\mathbf F_p\) with odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). For any smooth proper abelian scheme \(\pi:A\to X\) of relative dimension \(r\ge1\) with Hodge bundle \(E_A=e^*\Omega^1_{A/X}\) and dual abelian scheme \(A^\vee\to X\), denote by
\[
 \theta_A^{\mathrm{can}}:E_A\longrightarrow\operatorname{Lie}(A^\vee)\otimes\omega_X
\]
the canonical (unpolarized) Kodaira–Spencer morphism induced by the Gauss–Manin connection on \(H^1_{\mathrm{dR}}(A/X)\) via \(R^1\pi_*\mathcal O_A\cong\operatorname{Lie}(A^\vee)\). When \(A\) carries a prime-to-\(p\) polarization \(\lambda:A\to A^\vee\), \(\lambda\) identifies \(\operatorname{Lie}(A^\vee)\cong E_A^\vee\) and \(\theta_A^{\mathrm{can}}\) with the symmetric Kodaira–Spencer map \(\theta_A:E_A\to E_A^\vee\otimes\omega_X\). Say that \(A\to X\) is **canonically Arakelov-tight** if \(\theta_A^{\mathrm{can}}\) is an isomorphism everywhere on \(X\).

## Statement

1. **Canonical determinant duality and unconditional sub-quotient closure.**
   - For every smooth proper abelian scheme \(\pi:C\to X\) over \(X\) (in any characteristic, without polarization hypotheses), there is a canonical isomorphism of line bundles \(\det(E_C)\cong\det(E_{C^\vee})\), and in particular \(\deg(E_C)=\deg(E_{C^\vee})\).
   - If \(A\to X\) is canonically Arakelov-tight and \(0\to A_1\to A\to A_2\to0\) is any short exact sequence of abelian schemes over \(X\), then both \(A_1\to X\) and \(A_2\to X\) are automatically canonically Arakelov-tight, with \(\deg(E_{A_i})=\dim(A_i/X)(g-1)\), without any prime-to-\(p\) polarization assumption on \(A_1\) or \(A_2\).
2. **No everywhere-ordinary rational \(F\)-isocrystal summand.** Let \(A\to X\) be a smooth proper, generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme over \(X\) defined over a finite field \(\mathbf F_q\subset k\). Then its rational Dieudonné \(F\)-isocrystal \(\mathcal E_A[1/p]\otimes_{K_0}\overline{\mathbf Q}_p\) (where \(K_0=\operatorname{Frac}(W(k))\)) contains no nonzero \(F\)-sub-isocrystal whose Newton polygon at every closed point \(x\in|X|\) has slopes purely in \(\{0,1\}\) (constant ordinary slopes).
3. **Serre–Tate order maximality at \(p\) for Arakelov-tight quaternionic surfaces.** Let \(A_0\to Y\) be a smooth proper, generically ordinary, canonically Arakelov-tight abelian surface over a smooth projective connected curve \(Y/k\) of genus \(g(Y)\ge2\) such that \(\operatorname{End}^0(A_0/Y)=D\) is an indefinite division quaternion algebra over \(\mathbf Q\). Then:
   - \(D\) is split at \(p\) (\(p\nmid\operatorname{disc}(D)\));
   - a maximal order \(\mathcal O_{D,p}\cong M_2(\mathbf Z_p)\) of \(D\otimes_{\mathbf Q}\mathbf Q_p\) acts automatically on the \(p\)-divisible group \(A_0[p^\infty]\) over all of \(Y\) (i.e., \(\operatorname{End}(A_0/Y)\otimes\mathbf Z_p\) is already maximal);
   - after a prime-to-\(p\) étale isogeny \(A_0\to A_0'\) over \(Y\), \(A_0'\to Y\) is a principally polarized \(\mathcal O_D\)-quaternionic abelian surface whose classifying morphism \(Y\to\mathcal S_D\) to the smooth proper level-one Shimura stack \(\mathcal S_D\) is **finite étale**.
4. **All-rank \(A_1\)-monodromy reduction and exact Shimura-curve equivalence.** Call a prime-to-\(p\)-polarized abelian scheme \(A\to X\) of **standard \(A_1\)-monodromy** if for a prime \(\ell\ne p\) the connected geometric monodromy group \(G_{\mathrm{mon}}^\circ(A/X)\subset\mathrm{GSp}_{2r,\overline{\mathbf Q}_\ell}\) is isomorphic to \(\mathrm{SL}_2^m\) (\(m\ge1\)) acting on \(H^1(A_{\bar\eta},\overline{\mathbf Q}_\ell)\) as a direct sum of standard two-dimensional representations of the individual \(\mathrm{SL}_2\)-factors. Suppose \(A\to X\) is generically ordinary, Arakelov-tight, and has standard \(A_1\)-monodromy, and let \(u:Y\to X\) be the connected finite étale Galois cover trivializing the finite component group \(G_{\mathrm{mon}}(A/X)/G_{\mathrm{mon}}^\circ(A/X)\). Then:
   - Over a sufficiently large finite field \(\mathbf F_{q^N}\) of definition, on every \(\mathrm{SL}_2\)-isotypic component \(V_j\cong V_{\mathrm{std},j}\otimes W_j\) of \(H^1((u^*A)_{\bar\eta},\overline{\mathbf Q}_\ell)\), the Frobenius action on the multiplicity space \(W_j\) has **finite order**.
   - Over \(Y\), \(u^*A\) is isogenous to a product of powers of simple canonically Arakelov-tight abelian subschemes \(A_0\to Y\), each of which is either **(Type I: Hilbert–Blumenthal)** with \(\operatorname{End}^0(A_0)=F\) totally real and \(\dim(A_0)=[F:\mathbf Q]\ge2\), or **(Type II: totally-real quaternionic)** with \(\operatorname{End}^0(A_0)=D_0\) a totally indefinite division quaternion algebra over a totally real field \(F\) and \(\dim(A_0)=2[F:\mathbf Q]\).
   - Define the Weil-restriction-stable refinement **(\(\mathbf Z\)-Trace-\(A_1\))** by requiring standard \(A_1\)-monodromy together with rational-integer Frobenius traces \(a_{y,j}\in\mathbf Z\) for each \(\mathrm{SL}_2\)-factor on \(Y\). Then for every smooth projective connected curve \(X/k\) of genus \(g\ge2\):
     \[
      1\in\mathcal H_\emptyset^{\mathbf Z\text{-Trace-}A_1}(X)
      \;\Longleftrightarrow\;
      X\text{ is finite-étale commensurable with some Shimura curve }\mathcal S_D\;(p\nmid\operatorname{disc}(D)),
     \]
     and for any fixed indefinite rational quaternion algebra \(D\) unramified at \(p\) (such as \(D=6\) for the Bolza curve \(B/\overline{\mathbf F}_5\)),
     \[
      1\in\mathcal H_\emptyset^{\mathbf Z\text{-Trace-}A_1,\;\mathcal O_D\text{-QM}}(X)
      \;\Longleftrightarrow\;
      X\text{ is finite-étale commensurable with }\mathcal S_D.
     \]

## Scope

Part 1 holds over every smooth projective connected curve in any characteristic. Parts 2–4 hold over \(k=\overline{\mathbf F}_p\) for every odd prime \(p>2\) and every genus \(g\ge2\), across arbitrary abelian relative dimension \(r\ge1\), without assuming characteristic-zero liftability, semistability of \(E\), or pure superspecial-jump fibers. In particular, Part 4 gives an exact all-rank endpoint-only equivalence between commensurability with the Bolza curve \(B/\overline{\mathbf F}_5\) and attainment of \(1\in\mathcal H_\emptyset^{\mathbf Z\text{-Trace-}A_1,\;\mathcal O_6\text{-QM}}(X)\).

[Proof](../../Proofs/deformations/subquotient_closure_and_shimura_reduction_of_arakelov_tight_families.md)
