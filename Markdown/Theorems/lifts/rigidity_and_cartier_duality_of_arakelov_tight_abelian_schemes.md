# Rigidity, unit-root dichotomy, and finiteness for Arakelov-tight abelian schemes

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field \(k\) of arbitrary characteristic \(p\ge0\).

## Universal scalar-line injectivity and base-differential vanishing

1. **Universal scalar-line injectivity (all \(p\ge0\), arbitrary bundle).** Let \(E\) be **any** nonzero vector bundle on \(X\) (with no semistability or rank restriction), and let \(J\) be a line bundle on \(X\) satisfying \(\deg J<-(g-1)\) if \(p>0\), or \(\deg J<0\) if \(p=0\) (in particular, \(J=T_X\) for every \(g\ge2\)). Then the scalar inclusion \(\mathrm{id}_E:J\hookrightarrow\operatorname{End}(E)\otimes J\) induces an **injection**
   \[
     \mathrm{id}_{E,*}:H^1(X,J)\ \hookrightarrow\ H^1\bigl(X,\operatorname{End}(E)\otimes J\bigr).
   \]
2. **Unconditional base-differential vanishing and rigidity.** Let \(\pi:A\to X\) be **any** abelian scheme of relative dimension \(r\ge1\) (polarized or not) whose Kodaira–Spencer map \(\mathrm{KS}_A:E=\omega_{A/X}\to L\otimes\omega_X\) (\(L=R^1\pi_*\mathcal O_A=\operatorname{Lie}(A^\vee/X)\)) is an **isomorphism**.
   * The forgetful map from first-order deformations of the pair \((X,A\to X)\) to \(H^1(X,T_X)\) is **identically zero**, and
     \[
       T_{\operatorname{Def}(X,A)}\ \cong\ H^0\bigl(X,\operatorname{Hom}(E,L)\bigr)\ \cong\ H^0\bigl(X,\operatorname{End}(E)\otimes T_X\bigr).
     \]
     In characteristic \(0\), every smooth family of genus-\(g\) curves carrying an Arakelov-tight abelian scheme is isotrivial; in characteristic \(p>0\), the moduli classifying map of any reduced family of curves carrying an Arakelov-tight abelian scheme has identically zero differential.
   * Whenever \(\mu_{\max}(E)-\mu_{\min}(E)<2(g-1)\), we have \(H^0(X,\operatorname{End}(E)\otimes T_X)=0\), so \((X,A\to X)\) is **infinitesimally rigid** even when \(X\) varies (\(T_{\operatorname{Def}(X,A)}=0\), and hence \(T_{\operatorname{Def}(X,A,\lambda)}=0\) for any polarization \(\lambda\)). When \(A\) carries a prime-to-\(p\) polarization \(\lambda\), Hodge symmetry \(\mu_{\max}(E)+\mu_{\min}(E)=2(g-1)\) makes \(\mu_{\max}(E)-\mu_{\min}(E)<2(g-1)\) equivalent to \(\mu_{\min}(E)>0\).

## Bounded-dimension finiteness and commensurability invariance in every characteristic \(p\ge2\)

3. **Bounded-dimension finiteness and descent to \(\overline{\mathbf F}_p\) (every \(p\ge2\), no semistability or \(p\nmid r\) hypothesis).** Fix **any** prime \(p\ge2\), a genus \(g\ge2\), and an integer \(R\ge1\). Over any algebraically closed field \(k\) of characteristic \(p\), only **finitely many** smooth projective connected curves \(X\) of genus \(g\) up to isomorphism admit a prime-to-\(p\) polarized abelian scheme \((A,\lambda)\to X\) of relative dimension at most \(R\) with invertible Kodaira–Spencer map and \(\mu_{\min}(E)>0\) (in particular, semistable \(E\) automatically satisfies \(\mu_{\min}(E)=g-1>0\)). All such curves descend to \(\overline{\mathbf F}_p\). On any fixed \(X\) only finitely many nonordinary loci occur at bounded dimension, so any sequence of such families with pairwise disjoint nonempty nonordinary loci has dimensions tending to infinity.
4. **Commensurability invariance, transcendental exclusion, and cofinite divergence.** In **every** characteristic \(p\ge2\), given a finite étale span \(X\xleftarrow{f}Z\xrightarrow{g}Y\) of hyperbolic curves and a prime-to-\(p\) polarized Arakelov-tight abelian scheme \((A,\lambda)\to Y\) of dimension \(r\), the polarized Weil restriction \(B=\operatorname{Res}_{Z/X}(g^*A)\to X\) is prime-to-\(p\) polarized and Arakelov-tight of dimension \(r\deg(f)\) with the **exact same** normalized minimum slope
   \[
     \frac{\mu_{\min}(E_B)}{g_X-1}\ =\ \frac{\mu_{\min}(E_A)}{g_Y-1}
   \]
   (and semistable \(E_B\) whenever \(E_A\) is semistable). In particular, the existence of a prime-to-\(p\) polarized Arakelov-tight abelian scheme with \(\mu_{\min}(E)>0\) is preserved under common finite étale covers, and yields:
   * **Transcendental exclusion (all \(p\ge2\)).** Over any algebraically closed field \(k\) of characteristic \(p\ge2\), no smooth projective connected curve \(X/k\) that fails to descend to \(\overline{\mathbf F}_p\)—in particular, the geometric generic fibre \(X_{\bar\eta}\) of **every** non-isotrivial family of curves over a positive-dimensional base (of any dimension \(d\ge1\))—admits a prime-to-\(p\) polarized Arakelov-tight abelian scheme with \(\mu_{\min}(E)>0\) of **any** dimension on **any** connected finite étale cover.
   * **Cofinite dimension divergence over \(\overline{\mathbf F}_p\).** For every \(g\ge2\) and \(R\ge1\), only finitely many \([X]\in\mathcal M_g(\overline{\mathbf F}_p)\) admit a connected finite étale cover \(f:Z\to X\) carrying a prime-to-\(p\) polarized Arakelov-tight family with \(\mu_{\min}(E)>0\) of dimension \(r\) satisfying \(r\deg(f)\le R\). Along every non-isotrivial family \(\mathcal X\to S\) over \(\overline{\mathbf F}_p\), the minimal dimension \(R_{\min}^{>0}(X_t)\) of such a family on \(X_t\) diverges cofinitely to \(\infty\).

## Global unit-root dichotomy and single \(p\)-rank-\(0\) fibre criterion

5. **Unit-root dichotomy for generically ordinary abelian schemes (every \(p\ge2\)).** Let \(\pi:A\to X\) be **any** generically ordinary abelian scheme over \(X\) in characteristic \(p\ge2\), and put \(L=R^1\pi_*\mathcal O_A=\operatorname{Lie}(A^\vee/X)\) (so \(L\cong E^\vee\) when \(A\) is prime-to-\(p\) polarized).
   * Always \(\mu_{\max}(L)\le0\) (equivalently \(\mu_{\min}(\omega_{A^\vee/X})\ge0\), and \(\mu_{\min}(E)\ge0\) in the prime-to-\(p\) polarized case).
   * If \(\mu_{\max}(L)=0\) and \(U\subset L\) is the maximal-slope Harder–Narasimhan subbundle of rank \(s\ge1\) and slope \(0\), then \(F_X^*U\) is semistable of slope \(0\) and the Hasse–Witt map \(H_{\mathrm{HW}}:F_X^*L\hookrightarrow L\) restricts to an **everywhere isomorphism** \(F_X^*U\xrightarrow{\sim}U\) on \(X\). Consequently:
     1. At **every** closed point \(x\in X(k)\), the fibre \(A_x\) has \(p\)-rank \(f(A_x)\ge s\ge1\).
     2. On a connected finite étale Galois cover \(f:Y\to X\) of degree dividing \(|\mathrm{GL}_s(\mathbf F_p)|\) trivializing the finite étale \(\mathbf F_p\)-local system \(U^{F=1}\), the \(p\)-torsion admits a surjection \(A_Y[p]\twoheadrightarrow(\mathbf Z/p\mathbf Z)^{\oplus s}\) and a closed subgroup scheme \(\mu_p^{\oplus s}\hookrightarrow A_Y^\vee[p]\) (totally isotropic inside \(A_Y[p]\) for any prime-to-\(p\) polarization).
   * **Single \(p\)-rank-\(0\) fibre criterion.** Every generically ordinary, prime-to-\(p\) polarized Arakelov-tight abelian scheme \((A,\lambda)\to X\) in **any** characteristic \(p\ge2\) that has **at least one** geometric fibre \(A_x\) of \(p\)-rank \(0\) (for instance, any supersingular or superspecial fibre) automatically satisfies \(\mu_{\min}(E)>0\), and hence enjoys complete infinitesimal rigidity, bounded-dimension finiteness, descent to \(\overline{\mathbf F}_p\), commensurability invariance, transcendental exclusion, and cofinite dimension divergence.

In odd characteristic, semistability—and hence \(\mu_{\min}(E)=g-1>0\)—is also automatic for [all \(W_2\)-liftable families](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md) and for [generically ordinary abelian surfaces over genus two](hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md).

[Proof](../../Proofs/lifts/rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md)
