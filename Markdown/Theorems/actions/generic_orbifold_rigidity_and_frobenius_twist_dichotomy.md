# Generic orbifold rigidity and the Frobenius-twist dichotomy for common covers

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). Write \(\mathcal C(p)\) for the set of common finite étale cover classes of smooth projective connected hyperbolic curves over \(k\). For any smooth projective connected curve \(X/k\) of genus \(g\ge2\), define
\[
  d_0(X) := \min\{d\ge1 : X\cong_k X^{(p^d)}\},\qquad
  d_{\mathrm{comm}}(X) := \min\{d\ge1 : X\sim X^{(p^d)}\}.
\]
Here \(d_0(X)\) is the degree over \(\mathbf F_p\) of the field of moduli of \(X\), and \(d_{\mathrm{comm}}(X)\) is the size of the Frobenius-twist orbit of the class \([X]\in\mathcal C(p)\). Both are finite positive integers with \(d_{\mathrm{comm}}(X)\mid d_0(X)\). Moreover \(d_{\mathrm{comm}}(X)\) is a common-cover invariant, equals the index
\[
  \bigl[\operatorname{Gal}(\overline{\mathbf F}_p/\mathbf F_p) : \operatorname{im}\bigl(\operatorname{Aut}_{\mathbf F_p}(M_X)\to\operatorname{Gal}(\overline{\mathbf F}_p/\mathbf F_p)\bigr)\bigr],
\]
and satisfies \(d_{\mathrm{comm}}(X)=1\iff X\sim X^{(p)}\). Since \(X\) and \(X^{(p)}\) are isomorphic as abstract schemes over \(\mathbf F_p\), every invariant determined by the abstract profinite fundamental group \(\pi_1(X)\) (or by the abstract scheme \(X\)) takes identical values on \(X\) and \(X^{(p)}\).

## Compactness and Frobenius orbits across \(\mathcal M_g(\overline{\mathbf F}_p)\)

1. **General orbit bound for compact classes (every \(p\ge2, g\ge2\)).** Whenever \(G_X=\operatorname{Aut}_k(M_X)\) is **compact**, the terminal effective orbifold \(\mathcal S_X\) of \([X]\) has trivial automorphism group \(\operatorname{Aut}_k(\mathcal S_X)=\{1\}\), satisfies \(X\sim X^{(p^r)}\iff \mathcal S_X\cong_k\mathcal S_X^{(p^r)}\), and
   \[
     \frac{d_0(X)}{d_{\mathrm{comm}}(X)} \ \le\ \#\{\text{isomorphism classes of genus-}g\text{ curves in }[X]\} \ <\ \infty.
   \]

2. **Global Frobenius-twist / noncompactness dichotomy.** Assume either \(g\ge2\) and \(p>12(g-1)\), or \(g=2\) and any prime \(p\ge5\). Let \(L(g,p)\) be the explicit constant of [tameness and Hurwitz bounds](../towers/tame_orbifold_hurwitz_bound_in_large_characteristic.md) (independent of \(p\) when \(p>12(g-1)\)).
   * Every curve \(X\in\mathcal M_g(\overline{\mathbf F}_p)\) with compact \(\operatorname{Aut}_k(M_X)\) satisfies
     \[
       d_{\mathrm{comm}}(X) \ \ge\ \frac{d_0(X)}{L(g,p)}.
     \]
   * In particular, for **every** \(X\in\mathcal M_g(\overline{\mathbf F}_p)\) with \(d_0(X)>L(g,p)\) (all but finitely many isomorphism classes of genus-\(g\) curves over \(\overline{\mathbf F}_p\)), at least one of the following holds:
     1. **\(X\not\sim X^{(p)}\)** (refuting universality in characteristic \(p\), with at least \(\lceil d_0(X)/L(g,p)\rceil\ge2\) distinct common-cover classes inside the Frobenius orbit \(\{X^{(p^r)}\}\));
     2. **\(\operatorname{Aut}_k(M_X)\) is noncompact** (so \(X\) admits infinitely many genuinely distinct coreless finite étale self-correspondences at a fixed finite set of primes).
   * If \(|\mathcal C(p)|<\infty\) (in particular, if universality holds in characteristic \(p\)), then **all but finitely many** curves in \(\mathcal M_g(\overline{\mathbf F}_p)\) have **noncompact** \(\operatorname{Aut}_k(M_X)\). Equivalently, the existence of infinitely many curves in \(\mathcal M_g(\overline{\mathbf F}_p)\) with compact \(\operatorname{Aut}_k(M_X)\) forces \(|\mathcal C(p)|=\infty\) with \(\sup d_{\mathrm{comm}}(X)=\infty\).

## Uniform orbifold rigidity and exact threshold on a dense open of \(\mathcal M_g\)

3. **Dense open locus of orbifold-rigid curves across all degrees.** Assume \(g\ge2\) and \(p>12(g-1)\) (in particular, \(p\ge13\) for \(g=2\)). There is a nonempty \(\mathbf F_p\)-defined Zariski open subset \(U_g\subset\mathcal M_g\) whose complement \(\overline{Z}_g=\mathcal M_g\setminus U_g\) has dimension at most \(2g-1\) (for \(g\ge3\)) or at most \(2\) (for \(g=2\)), with the following properties for **every** curve \(X\in U_g(K)\) over any algebraically closed extension \(K/\mathbf F_p\):
   * **All effective orbifold atlases:** for \(g\ge3\), the **only** representable finite étale effective orbifold atlas from \(X\) is \(X\xrightarrow{\mathrm{id}}X\) (degree \(1\)); for \(g=2\), the **only** such atlases are \(X\xrightarrow{\mathrm{id}}X\) (degree \(1\)) and the hyperelliptic quotient \(X\to[X/\langle\iota\rangle]\) (degree \(2\)).
   * **Unconditional Galois automorphism rigidity:** for **every** connected finite étale Galois cover \(D\to X\) (of unrestricted degree, with no compactness assumption), \(\operatorname{Aut}_K(D)=\operatorname{Aut}_K(D/X)\) when \(g\ge3\) (so every automorphism of \(D\) acts freely on \(D\)), and \([\operatorname{Aut}_K(D):\operatorname{Aut}_K(D/X)]\le2\) when \(g=2\).
   * **Cored partner rigidity:** every cored finite étale span \(X\leftarrow Z\to Y\) to a genus-\(g\) curve \(Y/K\) forces \(Y\cong_K X\); for \(g\ge3\), every cored finite étale span \(X\leftarrow Z\to Y\) to **any** hyperbolic curve \(Y/K\) forces \(Y\) to be a finite étale cover of \(X\).
   * **Unconditional abelian-tower, bi-Galois, and all-\(\ell\) primary rigidity over \(\overline{\mathbf F}_p\):** by [abelian tower compactness](../towers/compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md) and [primary confluence](../towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md), with no compactness hypothesis on \(\operatorname{Aut}_K(M_X)\), the full abelian étale tower satisfies \(\operatorname{Aut}_K(M_X^{\mathrm{ab}})=\pi_1(X)^{\mathrm{ab}}\) (\(g\ge3\)) or \([\operatorname{Aut}_K(M_X^{\mathrm{ab}}):\pi_1(X)^{\mathrm{ab}}]=2\) (\(g=2\)), and every genus-\(g\) curve \(Y/K\) sharing either a connected bi-Galois finite étale cover or a connected pure pro-\(\ell\) finite étale cover (for **any** prime \(\ell\), including \(\ell=p\) and every \(\ell\ne p\), even non-Galois or coreless) with \(X\) satisfies \(Y\cong_K X\). In particular, whenever \(X\in U_g(\overline{\mathbf F}_p)\) has \(X\not\cong_k X^{(p)}\), any common finite étale cover \(X\leftarrow Z\to X^{(p)}\) must be coreless, not bi-Galois, and have at least two distinct primes dividing the orders of its two monodromy groups.
   * **Exact dichotomy at \(d_0(X)\ge2\) over \(\overline{\mathbf F}_p\):** if \(X\in U_g(\overline{\mathbf F}_p)\) has compact \(\operatorname{Aut}_k(M_X)\), then \(\operatorname{Aut}_k(M_X)=\pi_1(X)\) (for \(g\ge3\)) or \([\operatorname{Aut}_k(M_X):\pi_1(X)]=2\) (for \(g=2\)), \(X\) is the unique genus-\(g\) curve in \([X]\), and \(d_{\mathrm{comm}}(X)=d_0(X)\). Hence for **every** \(X\in U_g(\overline{\mathbf F}_p)\) with \(X\not\cong_k X^{(p)}\), either the \(d_0(X)\) twists \(X,X^{(p)},\dots,X^{(p^{d_0(X)-1})}\) lie in \(d_0(X)\ge2\) pairwise distinct common-cover classes, or \(\operatorname{Aut}_k(M_X)\) is **noncompact**.

4. **Function-field maximality versus countable covering by curves.** Still assume \(g\ge2\) and \(p>12(g-1)\).
   * Let \(S/k\) be any irreducible variety of finite type carrying a smooth projective genus-\(g\) family \(\mathcal X\to S\) whose classifying map \(\mu:S\to\mathcal M_g\) has image of dimension at least \(2\) meeting \(U_g\). Over \(K_0=\overline{k(S)}\), the geometric generic fibre \(X_{\bar\eta}\) satisfies
     \[
       \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})=\pi_1(X_{\bar\eta}) \quad (g\ge3),
       \qquad
       \bigl[\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}):\pi_1(X_{\bar\eta})\bigr]=2 \quad (g=2)
     \]
     simultaneously in all degrees.
   * For every degree bound \(D\ge1\), the locus \(\mathcal L_{\le D}\subset\mathcal M_g\) of curves admitting a coreless bi-étale span of degree at most \(D\) on both legs is constructible of dimension at most \(1\). Yet if \(X\sim X^{(p)}\) holds for all \(X\in U_g(\overline{\mathbf F}_p)\) (in particular, if universality holds in characteristic \(p\)), then the countable union \(\bigcup_{D\ge1}\mathcal L_{\le D}(\overline{\mathbf F}_p)\) must contain **every** point \([X]\in U_g(\overline{\mathbf F}_p)\) with \(d_0(X)\ge2\).

## Unconditional function-field rigidity in every characteristic \(p\ge2\)

5. **Exact \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) above the bielliptic threshold (all \(p\ge2, g\ge2\)).** Drop the hypothesis \(p>12(g-1)\): let \(p\ge2\) be **any** prime and \(g\ge2\) **any** genus. Let \(S/k\) be an irreducible variety of finite type carrying a smooth projective genus-\(g\) family \(\mathcal X\to S\) whose classifying map \(\mu:S\to\mathcal M_g\) has image of dimension \(d=\dim\mu(S)\ge2g-1\), and put \(K_0=\overline{k(S)}\).
   * **Non-hyperelliptic generic fibre (\(g\ge3\), including \(\mathcal M_g\) and every family with \(d\ge2g\)):** \(X_{\bar\eta}\) admits **no** nontrivial representable finite étale effective orbifold atlas (tame or wild, of any degree), every connected finite étale Galois cover \(D\to X_{\bar\eta}\) satisfies \(\operatorname{Aut}_{K_0}(D)=\operatorname{Aut}_{K_0}(D/X_{\bar\eta})\),
     \[
       \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}) = \pi_1(X_{\bar\eta}),
     \]
     and a hyperbolic curve \(Y/K_0\) shares a common finite étale cover with \(X_{\bar\eta}\) if and only if \(Y\) is a finite étale cover of \(X_{\bar\eta}\).
   * **Hyperelliptic generic fibre (\(\mu(S)\) dominating \(\mathcal H_g\) for any \(g\ge2\), including \(\mathcal M_2\) in every characteristic \(p\ge2\)):** the **only** representable finite étale effective orbifold atlases of \(X_{\bar\eta}\) are \(\mathrm{id}\) and \(X_{\bar\eta}\to[X_{\bar\eta}/\langle\iota\rangle]\), every connected finite étale Galois cover \(D\to X_{\bar\eta}\) satisfies \([\operatorname{Aut}_{K_0}(D):\operatorname{Aut}_{K_0}(D/X_{\bar\eta})]\le2\),
     \[
       \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}) = \pi_1^{\mathrm{orb}}\bigl([X_{\bar\eta}/\langle\iota\rangle]\bigr),
       \qquad
       \bigl[\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}):\pi_1(X_{\bar\eta})\bigr] = 2,
     \]
     and \(X_{\bar\eta}\) is the **unique** genus-\(g\) curve in its common-cover class over \(K_0\) (including in characteristic two).

[Proof](../../Proofs/actions/generic_orbifold_rigidity_and_frobenius_twist_dichotomy.md)
