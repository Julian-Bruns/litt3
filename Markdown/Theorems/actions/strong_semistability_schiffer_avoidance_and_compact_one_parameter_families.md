# Strong semistability, Schiffer avoidance, and compact one-parameter families in \(\mathcal M_g\)

Work over \(k=\overline{\mathbf F}_p\) for **any** prime \(p\ge2\) and **any** genus \(g\ge2\). For a smooth projective connected curve \(X/k\) of genus \(g\) and any class \(v\in H^1(X,T_X)\), write \(0\to T_X\to E_v\to\mathcal O_X\to0\) for the associated rank-two extension of \(\mathcal O_X\) by \(T_X\) (slope \(-(g-1)\)), and for any point \(P\in X(k)\) write \(v_P\in H^1(X,T_X)\) for the Schiffer variation at \(P\) (the coboundary of a generator of \(T_X(P)/T_X\)).

## Strict semistability and universal Schiffer-sum avoidance

1. **Exact characterization of strictly semistable Kodaira–Spencer extensions (all \(p\ge2, g\ge2\)).**
   * For **any** rank-two vector bundle \(E\) on \(X\), if \(E,F^*E,\dots,F^{e*}E\) are semistable and \(F^{e*}E\) is **strictly** semistable (semistable and not stable), then \(E\) is **strongly semistable** (every \(F^{m*}E\) is semistable).
   * A nonzero class \(v\in H^1(X,T_X)\) has \(E_v\) strictly semistable if and only if \(v=\delta(\xi)\) for an effective divisor \(D\) of degree \(g-1\) on \(X\) and a principal part \(\xi\in H^0(X,T_X(D)/T_X)\) with **exact** pole divisor \(D\) (meaning \(\xi\notin H^0(X,T_X(D-P)/T_X)\) for every \(P\in\operatorname{Supp}(D)\)). Every such \(v\) is nonzero, fits in a short exact sequence \(0\to\mathcal O_X(-D)\to E_v\to T_X(D)\to0\) of two line bundles of equal degree \(-(g-1)\), and has **strongly semistable** \(E_v\).
   * Let \(\mathcal S_X^{\mathrm{tot}}\subset\mathbf PH^1(X,T_X)\cong\mathbf P^{3g-4}\) be the projective locus of all such exact degree-\((g-1)\) principal-part classes; its reduced open stratum of Schiffer sums \(\bigl[\sum_{i=1}^{g-1}c_iv_{P_i}\bigr]\) (\(P_1,\dots,P_{g-1}\in X(k)\) distinct, \(c_i\in k^\times\)) has exact dimension \(2g-3\). For **every** coreless bi-étale span \(X\leftarrow Z\to Y\) of **any** degree over \(k\), the projected deformation space \(\operatorname{pr}_X(W_1(Z))\subset H^1(X,T_X)\) contains **no** nonzero class whose extension \(E_v\) is strongly semistable, and in particular is **disjoint from \(\mathcal S_X^{\mathrm{tot}}\)**.

2. **Finiteness of bounded-step Frobenius-instability loci in genus two (all \(p\ge2\)).** Assume \(g=2\). Then \(\mathcal S_X^{\mathrm{tot}}=C_{\mathrm{Sch}}(X)=\{[v_P]:P\in X(k)\}\subset\mathbf PH^1(X,T_X)\cong\mathbf P^2\) is the smooth bicanonical Schiffer conic (of degree \(2\)), and for every integer \(e\ge0\) the Frobenius-instability locus
   \[
     \Sigma_e(X) := \bigl\{[v]\in\mathbf PH^1(X,T_X) : F^{e*}E_v\text{ is unstable}\bigr\}
   \]
   is a **finite** subset of \(\mathbf P^2\setminus C_{\mathrm{Sch}}(X)\) (with \(\Sigma_0(X)=\varnothing\)). Globally, for every \(n\ge3\) with \(p\nmid n\), the universal \(e\)-step Frobenius-instability locus \(\Sigma_e\subset\mathbf P(T_{\mathcal M_2[n]})\) is **finite over \(\mathcal M_2[n]\)**. In particular, at every fixed genus-two curve \(X/k\) and every fixed clump-size bound \(S\ge1\), all coreless bi-étale spans \(X\leftarrow Z\to Y\) of arbitrary degrees with \(W_1(Z)\ne0\) and clump size \(|S_X|\le S\) share only finitely many tangent directions in \(\mathbf PH^1(X,T_X)\).

## Strong-semistability compactness criterion over function fields

3. **Compactness of \(\operatorname{Aut}(M)\) over one-parameter curves and arbitrary-dimensional families (all \(p\ge2, g\ge2\)).**
   * **One-parameter curves:** Let \(\mathcal X\to S\) be a smooth projective family of genus-\(g\) curves over a smooth irreducible curve \(S/k\) whose classifying map \(\mu:S\to\mathcal M_g\) is nonconstant and separable (equivalently, its Kodaira–Spencer class \(v(s)\in H^1(X_s,T_{X_s})\) is nonzero generically). Suppose that at **infinitely many** closed points \(s\in S(k)\), the class \(v(s)\) is nonzero and its extension \(E_{v(s)}\) is **strongly semistable** (for example, \([v(s)]\in\mathcal S_{X_s}^{\mathrm{tot}}\) infinitely often). Then at every such \(s\), no coreless bi-étale span \(X_s\leftarrow Z\to Y\) of any degree deforms to first order along \(S\); and over \(K_0=\overline{k(S)}\), the geometric generic fibre \(X_{\bar\eta}\) admits **no** coreless bi-étale span to any hyperbolic curve over \(K_0\), so **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is compact**.
   * **Higher-dimensional families without genus restrictions:** Let \(\mathcal X\to S\) be a smooth projective family of genus-\(g\) curves over an irreducible variety \(S/k\) of dimension \(d\ge2\) whose classifying map \(\mu:S\to\mathcal M_g\) is generically unramified. If a Zariski-dense set of smooth closed points \(s\in S(k)\) admits at least one nonzero tangent vector \(v\in T_{S,s}\) whose Kodaira–Spencer extension \(E_{\mathrm{KS}(v)}\) is semistable (when \(p\ge3\)) or has \(F^*E_{\mathrm{KS}(v)}\) semistable (when \(p=2\)), then **\(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is compact** over \(K_0=\overline{k(S)}\).
   * **Exact one-parameter rigidity in large characteristic:** Whenever \(p>12(g-1)\) and \(\mu(S)\) meets the dense open orbifold-rigid locus \(U_g\subset\mathcal M_g\) of [generic orbifold rigidity](generic_orbifold_rigidity_and_frobenius_twist_dichotomy.md), compactness above upgrades to exact rigidity over \(K_0=\overline{k(S)}\):
     \[
       \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})=\pi_1(X_{\bar\eta}) \quad (g\ge3),
       \qquad
       \bigl[\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}):\pi_1(X_{\bar\eta})\bigr]=2 \quad (g=2)
     \]
     simultaneously in all degrees.

## Universal existence of compact one-parameter curves in \(\mathcal M_g\)

4. **Every curve in odd characteristic and every genus in characteristic two.**
   * **Odd characteristic (\(p\ge3\), every \(g\ge2\), every curve in \(\mathcal M_g\)):** **Every** smooth projective connected curve \(X\in\mathcal M_g(\overline{\mathbf F}_p)\) (hyperelliptic or non-hyperelliptic) lies on an explicit smooth one-parameter Hurwitz curve \(S\to\mathcal M_g\) (unramified everywhere, obtained from a simply branched degree-\((2g+3)\) cover \(\pi_0:X\to\mathbf P^1\) by moving any \(g-1\) simple branch points with arbitrary nonzero velocities \(\lambda_1,\dots,\lambda_{g-1}\in k^\times\)) whose Kodaira–Spencer class at **every** closed point \(s\in S(k)\) is an exact Schiffer sum \(\sum_{j=1}^{g-1}\frac{\lambda_j}{2}v_{P_j(s)}\in\mathcal S_{X_s}\). Consequently, \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is **compact** over \(K_0=\overline{k(S)}\) (and exact whenever \(p>12(g-1)\) and \(X\in U_g\)). Explicitly on the hyperelliptic locus \(\mathcal H_g\), moving \(g-1\) branch points in \(y^2=\prod_{i=1}^{g+3}(x-a_i)\prod_{j=1}^{g-1}(x-b_j-\lambda_j t)\) (\(\lambda_j\in k^\times\)) realizes this family for every \(g\ge2\).
   * **Characteristic two (every \(g\ge2\), and every curve in \(\mathcal M_2\)):** For every genus \(g\ge2\) and any \(g\) distinct elements \(a_1,\dots,a_g\in\overline{\mathbf F}_2\) with \(h(x)=\prod_{i=1}^g(x-a_i)\) and \(p(x)=\prod_{i=1}^{g-1}(x-a_i)\), the smooth one-parameter family of ordinary hyperelliptic curves of genus \(g\) over \(S=\mathbf A^1_t\setminus\{0\}\) given by
     \[
       X_t:\ w^2 + h(x)\,w = x\,h(x)^2 + p(x)^2 + t\,(x-a_g)^2\,h'(x)^2
     \]
     has exact Schiffer-sum Kodaira–Spencer class \(\sum_{i=1}^{g-1}(a_i-a_g)^2h'(a_i)^2\,v_{W_i}\in\mathcal S_{X_t}\) at every \(t\in\overline{\mathbf F}_2^\times\), so \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is **compact** over \(K_0=\overline{\mathbf F_2(t)}\). Moreover, for \(g=2\) in characteristic \(2\), **every** curve \(X_0\in\mathcal M_2(\overline{\mathbf F}_2)\) (ordinary, \(2\)-rank \(1\), or supersingular) lies on an explicit smooth one-parameter curve \(S\to\mathcal M_2\) tangent to the Schiffer conic at all but finitely many closed points, hence with **compact** \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) over \(K_0=\overline{\mathbf F_2(S)}\).

[Proof](../../Proofs/actions/strong_semistability_schiffer_avoidance_and_compact_one_parameter_families.md).
