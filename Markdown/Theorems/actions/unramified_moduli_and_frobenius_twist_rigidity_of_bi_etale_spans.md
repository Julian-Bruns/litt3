# Unramified moduli and Frobenius-twist rigidity of bi-étale spans

Fix integers \(g_X,g_Y\ge2\) and \(d_1,d_2\ge1\) with \(d_1(g_X-1)=d_2(g_Y-1)\), and put \(g_Z=1+d_1(g_X-1)\). For any integer \(n\ge3\), let \(\mathcal M_g[n]\) denote the smooth quasi-projective fine moduli scheme over \(\mathbf Z[1/n]\) of smooth proper genus-\(g\) curves equipped with a full level-\(n\) structure \(\alpha:(\mathbf Z/n\mathbf Z)^{2g}\xrightarrow{\sim}J(X)[n]\), and let
\[
  \mathcal H_{g_X,g_Y,d_1,d_2}[n]
\]
be the finite-type quasi-projective fine moduli scheme over \(\mathbf Z[1/n]\) parametrizing tuples \((X,\alpha_X;\,Y,\alpha_Y;\,Z,\alpha_Z;\,f,g)\) with \((X,\alpha_X)\in\mathcal M_{g_X}[n]\), \((Y,\alpha_Y)\in\mathcal M_{g_Y}[n]\), \((Z,\alpha_Z)\in\mathcal M_{g_Z}[n]\), and finite étale morphisms \(f:Z\to X\) of degree \(d_1\) and \(g:Z\to Y\) of degree \(d_2\). Write \(\pi_X,\pi_Y,\pi_Z\) for the three forgetful projections to \(\mathcal M_{g_X}[n]\), \(\mathcal M_{g_Y}[n]\), \(\mathcal M_{g_Z}[n]\).

## Unramified projections on the moduli of bi-étale spans

1. **Exact tangent space and unramifiedness (every characteristic \(p\ge0\)).** At every geometric point \(s=(X,\alpha_X;Y,\alpha_Y;Z,\alpha_Z;f,g)\in\mathcal H_{g_X,g_Y,d_1,d_2}[n](K)\) (over any algebraically closed field \(K\) of characteristic \(p\nmid n\)), the differential of \((\pi_X,\pi_Y,\pi_Z)\) identifies the Zariski tangent space canonically with
   \[
     T_{\mathcal H,s}\ \xrightarrow{\ \sim\ }\ \bigl\{(\xi_X,\xi_Y,\xi_Z)\in H^1(X,T_X)\times H^1(Y,T_Y)\times H^1(Z,T_Z) : f^*\xi_X=\xi_Z=g^*\xi_Y\bigr\}.
   \]
   Because pullback along a finite étale cover of hyperbolic curves is injective on \(H^1(T)\) (by [separable moduli descent](../towers/separable_moduli_descent_and_frobenius_twist_separation.md)), all three projections \(\pi_X,\pi_Y,\pi_Z\) are **unramified** (hence quasi-finite with finite étale geometric fibres). In particular:
   * Every bi-étale span \(X\leftarrow Z\to Y\) is infinitesimally rigid once any one of \(X\), \(Y\), or \(Z\) is fixed, and for every fixed \(X/K\) and degree bound \(D\ge1\) only finitely many bi-étale spans \(X\leftarrow Z\to Y\) with \(\deg(f)\le D\) exist up to isomorphism.
   * For every irreducible subvariety \(W\subset(\mathcal H_{g_X,g_Y,d_1,d_2}[n]_K)_{\mathrm{red}}\), all three restrictions \(W\to\overline{\pi_X(W)}\), \(W\to\overline{\pi_Y(W)}\), and \(W\to\overline{\pi_Z(W)}\) are generically finite and **separable** of equal image dimension \(\dim W\).

## Finite-étaleness and rigidity of Frobenius-twist spans

2. **Frobenius-twist moduli schemes are finite étale over \(\mathbf F_p\) (every \(p\ge2, g\ge2\)).** Fix any prime \(p\ge2\), \(g\ge2\), \(d\ge1\), \(r\ge1\), and \(n\ge3\) with \(p\nmid n\). Over \(\mathbf F_p\), let \(F:\mathcal M_g[n]_{\mathbf F_p}\to\mathcal M_g[n]_{\mathbf F_p}\) be the absolute \(\mathbf F_p\)-Frobenius endomorphism, and define
   \[
     \mathcal F_{g,d,r}[n]\ :=\ \coprod_{\gamma\in\mathrm{GL}_{2g}(\mathbf Z/n\mathbf Z)}\Bigl(\mathcal H_{g,g,d,d}[n]_{\mathbf F_p}\times_{\mathcal M_g[n]_{\mathbf F_p}\times_{\mathbf F_p}\mathcal M_g[n]_{\mathbf F_p}}\Gamma_{\gamma\circ F^r}\Bigr),
   \]
   whose geometric points parametrize all degree-\(d\) bi-étale Frobenius-twist spans \(X\leftarrow Z\to X^{(p^r)}\) with level-\(n\) structures. Then \(T_{\mathcal F_{g,d,r}[n],s}=0\) at every geometric point \(s\), so \(\mathcal F_{g,d,r}[n]\) is **finite étale over \(\mathbf F_p\)**. Consequently:
   * Every bi-étale Frobenius-twist span \(X\leftarrow Z\to X^{(p^r)}\) (\(r\ge1\), cored or coreless) over any algebraically closed field \(K/\mathbf F_p\) is infinitesimally rigid and descends to \(\overline{\mathbf F}_p\).
   * For every \(g\ge2\), \(D\ge1\), and \(r\ge1\), only **finitely many** isomorphism classes of curves \(X\in\mathcal M_g(\overline{\mathbf F}_p)\) admit a connected bi-étale span \(X\leftarrow Z\to X^{(p^r)}\) of degree at most \(D\).
   * Along **every** non-isotrivial family of genus-\(g\) curves \(\mathcal X\to S\) over \(\overline{\mathbf F}_p\) (of any dimension), the minimal Frobenius-twist span degree \(D_{\mathrm{Frob},r}(X_s)=\inf\{\deg(Z\to X_s):X_s\leftarrow Z\to X_s^{(p^r)}\text{ connected bi-étale}\}\) diverges cofinitely to \(\infty\) for each fixed \(r\ge1\).

## Frobenius-twist crossings on one-parameter families and explicit coreless realizations

3. **Lefschetz–Weil Frobenius crossings on non-diagonal one-parameter families (every \(p\ge2\)).** Let \(T\subset(\mathcal H_{g,g,d,d}[n]_{\overline{\mathbf F}_p})_{\mathrm{red}}\) be an irreducible curve such that \(\pi_X(T)\) and \(\pi_Y(T)\) have the same one-dimensional closure in the coarse moduli space \(M_g\) (equivalently, \(\overline{\pi_X(T)}=\overline{(\gamma\circ\pi_Y)(T)}=:V\subset\mathcal M_g[n]_{\overline{\mathbf F}_p}\) for some \(\gamma\in\mathrm{GL}_{2g}(\mathbf Z/n\mathbf Z)\)), and suppose \(X_t\not\cong_k Y_t\) generically on \(T\). Choose a finite field \(\mathbf F_{q_0}\) (\(q_0=p^m\)) defining \(T,V,\pi_1=\pi_X|_T,\pi_2=(\gamma\circ\pi_Y)|_T\) and their smooth projective normalizations \(\tilde\pi_1,\tilde\pi_2:\widetilde T\to\widetilde V\), and put \(e_1=\deg(\tilde\pi_1)\ge1\). Then for all sufficiently large \(k\ge1\), the number of smooth interior points \(t\in T(\overline{\mathbf F}_p)\) with \(\pi_2(t)=F_{q_0}^k(\pi_1(t))\) and \(X_t\not\cong_k Y_t\) equals
   \[
     e_1\,q_0^k + O\bigl(q_0^{k/2}\bigr),
   \]
   each occurring with exact intersection multiplicity \(1\). In particular, \(T\) produces \(\asymp q_0^k\) pairwise non-isomorphic curves \(X_t\in\mathcal M_g(\overline{\mathbf F}_p)\) satisfying \(X_t\sim X_t^{(q_0^k)}\) (in fixed degree \(d\)) yet \(X_t\not\cong_k X_t^{(q_0^k)}\), so the [Frobenius-orbit invariants](generic_orbifold_rigidity_and_frobenius_twist_dichotomy.md) satisfy \(d_{\mathrm{comm}}(X_t)\mid km\) and \(d_{\mathrm{comm}}(X_t)<d_0(X_t)\).
4. **Explicit coreless realizations of \(d_{\mathrm{comm}}(X)=1<d_0(X)\) in every odd characteristic.** Let \(p\ge3\) be any odd prime and \(d\ge1\) any integer. Take \(c=1\) and an odd prime \(\ell\mid(p-2)\) with \(2^{\operatorname{ord}_\ell(p)}\not\equiv1\pmod p\) when \(p\ge5\) (which always exists), or \((c,\ell)=(7,23)\) (giving \(b=\operatorname{ord}_{23}(3)=11\)) when \(p=3\). In the [additive-polynomial coreless family](../partners/higher_dimensional_families_of_coreless_spans_from_additive_polynomials.md) \(\mathcal X_1\leftarrow\mathcal Z\to\mathcal X_2\) of genus \(g=(q-1)/2\) (\(q=p^{c+db}\)) over \(\mathbf A^d_{\overline{\mathbf F}_p}\):
   * At **every** point \(\alpha=(\alpha_1,\dots,\alpha_d)\in\mathbf A^d(\overline{\mathbf F}_p)\) with \(\alpha_1\ne0\), the two endpoints are non-isomorphic: \(X_{1,\alpha}\not\cong_{\overline{\mathbf F}_p} X_{2,\alpha}\).
   * For every integer \(r\ge1\), every solution \(\alpha\in(\overline{\mathbf F}_p^\times)^d\) of \(\alpha_j^{p^r-1}=c_0^{1-p^{jb}}\) (\(1\le j\le d\)) gives \(X_{2,\alpha}=X_{1,\alpha}^{(p^r)}\) and hence a **coreless** degree-\(2q\) bi-étale Frobenius-twist span \(X_{1,\alpha}\leftarrow Z_\alpha\to X_{1,\alpha}^{(p^r)}\) with \(X_{1,\alpha}\not\cong_{\overline{\mathbf F}_p}X_{1,\alpha}^{(p^r)}\). Taking \(r=1\) produces explicit curves \(X/\overline{\mathbf F}_p\) with \(X\sim X^{(p)}\) yet \(X\not\cong_{\overline{\mathbf F}_p} X^{(p)}\) (i.e. \(d_{\mathrm{comm}}(X)=1<d_0(X)\)); varying \(r\ge1\) produces infinitely many pairwise non-isomorphic curves of fixed genus \(g\) with \(d_{\mathrm{comm}}(X)\mid r<d_0(X)\), \(d_0(X)\to\infty\), and coreless span degree \(2q\).

[Proof](../../Proofs/actions/unramified_moduli_and_frobenius_twist_rigidity_of_bi_etale_spans.md)
