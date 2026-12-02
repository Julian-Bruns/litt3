# Proof of finite-dimensional invariant section rigidity over \(\overline{\mathbf F}_p\)

[Statement](../../Theorems/cartier_and_spin/locally_finite_section_growth_on_coreless_towers.md). Keep the notation \(L=\bigcup_{i\ge0}k(U_i)\), \(K_X=\operatorname{Gal}(L/k(X))\), \(K_Y=\operatorname{Gal}(L/k(Y))\), and \(\Gamma=\langle K_X,K_Y\rangle\subset\operatorname{Aut}_k(L)\). Because \(k(X),k(Y)\subset k(U_0)\subset L\), the fixed field \(L^\Gamma=L^{K_X}\cap L^{K_Y}\) is precisely the core \(k(X)\cap k(Y)\).

## Injectivity of the direct limit and local finiteness

For any finite étale morphism \(h:V'\to V\) of smooth projective connected hyperbolic curves over \(k\), the pullback \((h^{(e)})^*:H^0(V^{(e)},\mathcal E(V))\to H^0((V')^{(e)},\mathcal E(V'))\) is injective: evaluation at the generic point embeds \(H^0(V^{(e)},\mathcal E(V))\) into the stalk \(\mathcal E(V)_{\eta}\), and tensoring over \(k(V^{(e)})\) with the field extension \(k((V')^{(e)})\) is injective. Every element \(\gamma\in\Gamma\) restricts to a \(k\)-isomorphism between finite stages and induces a \(k\)-isomorphism on their \(e\)-th relative Frobenius twists, hence acts \(k\)-linearly on the direct limit \(\mathcal H(\mathcal E;L)=\varinjlim_i H^0(U_i^{(e)},\mathcal E(U_i))\).

Choose a \(k\)-basis \(s_1,\dots,s_d\) of \(W\). There is a finite stage \(V=U_m\) in the tower such that \(s_1,\dots,s_d\in H^0(V^{(e)},\mathcal E(V))\). Put \(K_V=\operatorname{Gal}(L/k(V))\). Because every \(\sigma\in K_V\) acts trivially on \(V\) and hence on \(V^{(e)}\), it fixes each \(s_j\) and therefore lies in \(N=\ker(\rho:\Gamma\to\operatorname{GL}(W))\). Since \(k(V)/k(X)\) and \(k(V)/k(Y)\) are finite separable extensions, \(K_V\) has finite index in both \(K_X\) and \(K_Y\). Consequently \(\rho(K_X)\) and \(\rho(K_Y)\) are finite subgroups of \(\operatorname{GL}(W)\cong\operatorname{GL}_d(\overline{\mathbf F}_p)\).

With respect to the basis \(s_1,\dots,s_d\), the matrix entries of the finitely many elements in \(\rho(K_X)\cup\rho(K_Y)\) generate a finite subfield \(\mathbf F_q\subset\overline{\mathbf F}_p\). Therefore
\[
 \rho(\Gamma)=\langle\rho(K_X),\rho(K_Y)\rangle\subseteq\operatorname{GL}_d(\mathbf F_q)
\]
is a finite group, and \(N=\ker\rho\) is a normal subgroup of \(\Gamma\) of finite index \(M=|\rho(\Gamma)|\).

## Core extraction when the generic evaluation rank is less than \(d\)

The generic rank \(r_W=\dim_{k(V^{(e)})}\operatorname{span}_{k(V^{(e)})}(s_1,\dots,s_d)\) is unchanged under further finite étale pullback. Suppose \(r_W<d\). Then \(s_1,\dots,s_d\) satisfy a nontrivial linear relation over \(k(V^{(e)})\) in the generic fibre \(\mathcal E(V)_\eta\). Choose a nontrivial relation \(\sum_{j=1}^d f_j s_j=0\) with \(f_j\in k(V^{(e)})\) having support \(J=\{j:f_j\ne0\}\) of minimal cardinality. Since each \(s_j\) is nonzero, \(|J|\ge2\). Fix \(j_0\in J\) and divide by \(f_{j_0}\) so that \(f_{j_0}=1\).

We check that this normalized relation is unique even over the field \(L^{(e)}=\bigcup_i k(U_i^{(e)})\). Any nontrivial relation \(\sum_{j\in J'} c_j s_j=0\) with \(c_j\in L^{(e)}\) and \(J'\subsetneq J\) would yield a nontrivial relation over \(k(V^{(e)})\) of support contained in \(J'\) by expanding the \(c_j\) in a \(k(V^{(e)})\)-basis of \(L^{(e)}\), contradicting minimality of \(J\). Hence if \(\sum_{j\in J} g_j s_j=0\) with \(g_j\in L^{(e)}\) and \(g_{j_0}=1\), subtracting eliminates \(j_0\) and forces \(g_j=f_j\) for all \(j\in J\).

Because \(s_1,\dots,s_d\) are linearly independent over \(k\), at least one coefficient \(f_{j_1}\) (\(j_1\in J\)) does not lie in \(k\). For every \(n\in N\), applying \(n^{(e)}\) to \(\sum_{j\in J} f_j s_j=0\) gives \(\sum_{j\in J} n^{(e)}(f_j) s_j=0\) with \(n^{(e)}(f_{j_0})=1\), since \(n\) fixes every \(s_j\). Uniqueness forces \(n^{(e)}(f_{j_1})=f_{j_1}\) for all \(n\in N\). Now pull \(f_{j_1}\) back along the \(k\)-morphism \(F_V^e:V\to V^{(e)}\), obtaining \(h=(F_V^e)^*(f_{j_1})\in k(V)\setminus k\). Relative Frobenius commutes with \(k\)-automorphisms of \(L\), so \(n(h)=h\) for all \(n\in N\).

Since \([\Gamma:N]<\infty\), the \(\Gamma\)-orbit \(\{\gamma_1(h),\dots,\gamma_t(h)\}\) of \(h\) is finite. The monic polynomial
\[
 P(T)=\prod_{\nu=1}^t(T-\gamma_\nu(h))\in L^\Gamma[T]=(k(X)\cap k(Y))[T]
\]
vanishes at \(h\). Because \(k\) is algebraically closed and \(h\notin k\), \(h\) is transcendental over \(k\), so at least one coefficient of \(P(T)\) lies in \((k(X)\cap k(Y))\setminus k\). Thus the span has a core.

## Subbundle and clump descent when \(r_W=d\)

Suppose \(r_W=d\le r\). Because \(K_V\subseteq N\), the subgroups \(N_X=N\cap K_X\) and \(N_Y=N\cap K_Y\) are open normal subgroups of \(K_X\) and \(K_Y\) containing \(K_V\). Their fixed fields define smooth projective connected finite étale Galois covers \(X'\to X\) and \(Y'\to Y\) inside \(k(V)\), with \(V\to X'\) and \(V\to Y'\) finite étale Galois. Because \(N\) acts trivially on \(W\), étale Galois descent of sections along \(V^{(e)}\to(X')^{(e)}\) and \(V^{(e)}\to(Y')^{(e)}\) places \(W\) inside both \(H^0((X')^{(e)},\mathcal E(X'))\) and \(H^0((Y')^{(e)},\mathcal E(Y'))\).

The saturation \(\mathcal W_{X'}\subset\mathcal E(X')\) of the evaluation image of \(W\otimes_k\mathcal O_{(X')^{(e)}}\) is preserved by \(\operatorname{Gal}(X'/X)\) because \(K_X\) stabilizes \(W\); by étale Galois descent it comes from a rank-\(d\) subbundle \(\mathcal W_X\subset\mathcal E(X)\). Similarly we obtain \(\mathcal W_Y\subset\mathcal E(Y)\), and both pull back to the saturation \(\mathcal W_V\subset\mathcal E(V)\) of \(\mathrm{ev}_W(W\otimes_k\mathcal O_{V^{(e)}})\).

For every \(\gamma\in\Gamma\), the induced action on \(\bigwedge^d W\) is multiplication by the nonzero scalar \(\det\rho(\gamma)\in k^\times\), which preserves the zero divisor \(D_V=\operatorname{div}(\bigwedge^d\mathrm{ev}_W)\) on \(V^{(e)}\). Pulling \(D_V\) back along \(F_V^e:V\to V^{(e)}\) gives an effective divisor on \(V\) invariant under both \(K_X\) and \(K_Y\). Its support is therefore the inverse image of a finite subset of \(X\) and of a finite subset of \(Y\); since \(V\to U_0\) is surjective, these pull back to the same finite subset of \(U_0\), forming a nonempty étale clump on \(X\leftarrow U_0\to Y\) whenever \(D_V\ne0\). If \(D_V=0\), then \(\mathrm{ev}_W\) is an isomorphism \(W\otimes_k\mathcal O_{V^{(e)}}\xrightarrow{\sim}\mathcal W_V\), so \(\mathcal W_X\) and \(\mathcal W_Y\) are trivialized on the finite étale Galois covers \((X')^{(e)}\to X^{(e)}\) and \((Y')^{(e)}\to Y^{(e)}\), giving common finite-monodromy subbundles.

## Line bundles and strict growth of Cartier invariants

Take \(\mathcal E(V)=\omega_V^{\otimes m}\) with \(m\ge1\) and \(e=0\), so \(r=1\). On a coreless span, part 2 rules out \(d\ge2\). If \(d=1\) and \(W=k\cdot s\), then \(\deg\operatorname{div}(s)=m(2g(V)-2)>0\), so \(D_V=\operatorname{div}(s)\ne0\) yields a nonempty étale clump on \(X\leftarrow U_0\to Y\). Moreover, \(\rho(\Gamma)\subset k^\times\) has order \(M\), so \(s^M\) is fixed by \(\Gamma\) and descends to a nonzero invariant canonical tensor in \(H^0(\Omega^{\otimes mM})\). On a clumpless coreless span no nonzero finite-dimensional \(\Gamma\)-stable subspace can exist.

For any functorial subspace rule \(S(V)\subseteq H^0(V,\omega_V^{\otimes m})\) preserved by curve isomorphisms and carried into itself by finite étale pullbacks, fix \(i\ge1\). One of the two endpoints—say \(Y\)—has \(U_i/Y\) Galois, while \(U_{i+1}/X\) is Galois. Every element of \(K_Y\) restricts to a \(k\)-automorphism of \(U_i\) and therefore stabilizes \(S(U_i)\); similarly \(K_X\) stabilizes \(S(U_{i+1})\). Pullback \(S(U_i)\hookrightarrow S(U_{i+1})\) is injective. If \(\dim_k S(U_{i+1})=\dim_k S(U_i)\), then \(S(U_i)=S(U_{i+1})\) inside the direct limit, making \(W=S(U_i)\) a \(\Gamma\)-stable subspace. On a coreless span this is impossible when \(\dim_k S(U_i)\ge2\), and on a clumpless coreless span it is impossible when \(\dim_k S(U_i)\ge1\). At \(i=0\) the same argument compares \(S(X)\) (or \(S(U_0)\) when \(U_0/X\) is Galois) with \(S(U_1)\).

Finally, the Cartier operator \(C\) on \(H^0(V,\omega_V)\) is \(p^{-1}\)-semilinear and commutes with \(k\)-isomorphisms and finite étale pullbacks. Hence \(\ker(C^n)\) and \(\operatorname{im}(C^n)\) satisfy the functoriality hypotheses, with \(\dim_k\ker(C)=a(V)\). For the \(p\)-rank space \(S(V)=H^0(V,\omega_V)^{C=1}\otimes_{\mathbf F_p}k\), the natural map to \(H^0(V,\omega_V)\) is injective: if \(\sum_{j=1}^t c_j\omega_j=0\) were a minimal nontrivial \(k\)-relation among \(\mathbf F_p\)-linearly independent \(C\)-fixed forms with \(c_1=1\), applying \(C\) and subtracting would give \(\sum_{j=2}^t(c_j-c_j^{1/p})\omega_j=0\), forcing all \(c_j\in\mathbf F_p\), a contradiction. Thus \(\dim_k S(V)=\dim_{\mathbf F_p}H^0(V,\omega_V)^{C=1}=\sigma(V)\), giving strict growth of \(\sigma(U_i)\) as well.

On a Hecke correspondence \(B\leftarrow H_\ell\to B\) of the Bolza curve in characteristic five, the quaternionic Hasse form \(H_B=(x^2-2)(dx)^2/(x^5-x)\in H^0(B,\omega_B^{\otimes 2})\) has proportional pullbacks on both legs, realizing the one-dimensional clump case. [Clumpless and Hasse calculation](../examples/clumpless_correspondences_throughout_the_bolza_common_cover_class.md#excluding-every-common-rational-projective-connection).
