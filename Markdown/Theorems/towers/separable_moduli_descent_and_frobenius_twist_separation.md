# Separable moduli descent of étale towers and Frobenius-twist separation

Let \(K\) be an algebraically closed field of any characteristic \(p\ge0\), and let \(X/K\) be a smooth projective connected curve of genus \(g\ge2\). Write \(M_X\) for the union of the function fields of all connected finite étale covers of \(X\) inside a fixed separable closure of \(K(X)\).

## Descent of common covers and étale symmetries to separably closed subfields

1. **Full descent to any separably closed field of definition.** Let \(L\subset K\) be any separably closed subfield over which \(X\) admits a smooth projective model \(X_L\) (so \(X\cong_K X_L\times_L K\)), and let \(M_{X_L}\) be the union of the function fields of all connected finite étale covers of \(X_L\) inside a compatible separable closure of \(L(X_L)\).
   * Every connected finite étale cover \(Z\to X\), every smooth projective connected hyperbolic curve \(Y/K\) sharing a common finite étale cover with \(X\), and every finite étale span \(X\leftarrow Z\to Y\) over \(K\) descend to \(L\). Moreover, for any two smooth projective connected curves \(W_L,W'_L\) of genus at least two over \(L\), every nonconstant \(K\)-morphism \(W_L\times_L K\to W'_L\times_L K\) is already defined over \(L\).
   * Base change induces a topological group isomorphism
     \[
       \operatorname{Aut}_L(M_{X_L})\ \xrightarrow{\ \sim\ }\ \operatorname{Aut}_K(M_X).
     \]
     In particular, extending an algebraically closed base field \(K_1\hookrightarrow K_2\) (such as \(\overline{\mathbf F}_p\hookrightarrow K\)) adds neither new common-cover partners nor new automorphisms of the maximal étale field.

## Exact invariance of the separable moduli closure

2. **Minimal separably closed field of definition and Kodaira–Spencer kernels.** Fix any base subfield \(F\subset K\) (for instance the prime field) and any integer \(n\ge3\) not divisible by \(p\). For a smooth projective connected curve \(X/K\) of genus \(g\ge2\), let \(K_n(X)\subset K\) be the subfield generated over \(F\) by the residue field of \([X,\alpha_n]\in\mathcal M_g[n](K)\) for a symplectic level-\(n\) structure \(\alpha_n\) on \(J(X)[n]\), and define the **separable moduli closure** \(L^{\mathrm{sep}}(X)\subset K\) to be the separable closure of \(K_n(X)\) in \(K\).
   * \(L^{\mathrm{sep}}(X)\) is independent of \(n\) and \(\alpha_n\), and equals the unique minimal separably closed subfield of \(K\) containing \(F\) over which \(X\) admits a model.
   * For **every** finite étale span \(X\leftarrow Z\to Y\) of smooth projective connected hyperbolic curves over \(K\),
     \[
       L^{\mathrm{sep}}(X) = L^{\mathrm{sep}}(Z) = L^{\mathrm{sep}}(Y) \qquad\text{inside }K.
     \]
   * In particular, if \(X,Y\) admit models \(X_E,Y_E\) over a subfield \(E\subset K\) containing \(F\) and share a common finite étale cover over \(K\), then every bi-étale span \(X\leftarrow Z\to Y\) descends to a finite separable extension of \(E\), and the Kodaira–Spencer maps \(\mathrm{KS}_{X_E}:\operatorname{Der}_F(E)\to H^1(X_E,T_{X_E})\) and \(\mathrm{KS}_{Y_E}:\operatorname{Der}_F(E)\to H^1(Y_E,T_{Y_E})\) have the **exact same kernel**:
     \[
       \ker(\mathrm{KS}_{X_E}) = \ker(\mathrm{KS}_{Y_E}) \ \subseteq\ \operatorname{Der}_F(E).
     \]

## Unconditional Frobenius-twist separation over non-algebraic fields

3. **Strict Frobenius descent of \(L^{\mathrm{sep}}\) in positive characteristic.** Assume \(p>0\) and take \(F=\mathbf F_p\). Let \(X/K\) be any smooth projective connected curve of genus \(g\ge2\) that does **not** descend to \(\overline{\mathbf F}_p\) (equivalently, \(\operatorname{trdeg}_{\mathbf F_p} L^{\mathrm{sep}}(X)\ge1\)). Then for every integer \(r\ge1\),
   \[
     L^{\mathrm{sep}}\bigl(X^{(p^r)}\bigr) = L^{\mathrm{sep}}(X)^{p^r}\ \subsetneq\ L^{\mathrm{sep}}(X).
   \]
   Consequently, in **every** characteristic \(p\ge2\) and **every** genus \(g\ge2\)—**including when \(\operatorname{Aut}_K(M_X)\) is noncompact**—the bi-infinite Frobenius orbit \(\{X^{(p^n)}:n\in\mathbf Z\}\) consists of **pairwise non-commensurable** curves over \(K\):
   \[
     X^{(p^m)}\ \not\sim\ X^{(p^n)}\qquad\text{for all }m\ne n\in\mathbf Z.
   \]
   Equivalently, the natural homomorphism \(\operatorname{Aut}_{\mathbf F_p}(M_X)\to\operatorname{Aut}_{\mathbf F_p}(K)\) contains no nonzero power of the Frobenius automorphism \(a\mapsto a^p\) in its image.

[Proof](../../Proofs/towers/separable_moduli_descent_and_frobenius_twist_separation.md)
