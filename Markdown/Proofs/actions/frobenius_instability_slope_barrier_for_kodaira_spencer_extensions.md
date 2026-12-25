# Proof via the total second fundamental form of the Frobenius pullback

[Statement](../../Theorems/actions/frobenius_instability_slope_barrier_for_kodaira_spencer_extensions.md).

## Descent of the maximal destabilizing line subbundle to \(k(S)\)

Let \(F_{\mathcal X}^e:\mathcal X\to\mathcal X\) be the \(e\)-th iterate of the absolute Frobenius morphism on \(\mathcal X\), and put \(\mathcal W=F_{\mathcal X}^{e*}\mathcal E\). First check that the geometric generic fibre \(\mathcal W_{\bar\eta}=\mathcal W|_{X_{\bar\eta}}\) is canonically isomorphic to \(F_{X_{\bar\eta}}^{e*}E_{\bar\eta}\). On any smooth affine open \(\operatorname{Spec} R\subset\mathcal X\) over an affine open \(\operatorname{Spec} A\subset S\) with \(K=\operatorname{Frac}(A)=k(S)\), \(R_K=R\otimes_A K\), and \(R_{K_0}=R_K\otimes_K K_0\), absolute Frobenius \(\phi_R(r)=r^q\) maps \(A\setminus\{0\}\) into \(A\setminus\{0\}\) and localizes uniquely to \(\phi_{R_K}\). For a projective \(R\)-module \(M\), the identity \((m/b)\otimes 1 = m\otimes (1/b^q)\) identifies \((M\otimes_{R,\phi_R}R)\otimes_A K\xrightarrow{\sim} M_K\otimes_{R_K,\phi_{R_K}}R_K\). Base-changing further along \(j:K\hookrightarrow K_0\), because \(\phi_{K_0}(u)=u^q\) is bijective on the algebraically closed field \(K_0\), the natural \(R_{K_0}\)-linear map
\[
  \bigl(M_K\otimes_{R_K,\phi_{R_K}}R_K\bigr)\otimes_{K,j}K_0\;\xrightarrow{\ \sim\ }\;
  M_{K_0}\otimes_{R_{K_0},\phi_{R_K}\otimes\phi_{K_0}}R_{K_0},
  \qquad (m\otimes r)\otimes v\longmapsto (m\otimes 1)\otimes(r\otimes v),
\]
is surjective (as \((m\otimes u)\otimes(r\otimes v)=(m\otimes 1)\otimes(r\otimes u^qv)\)) between locally free modules of equal rank, hence an isomorphism.

By hypothesis, \(\mathcal W_{\bar\eta}\cong F_{X_{\bar\eta}}^{e*}E_{\bar\eta}\) is an unstable rank-two bundle of degree \(-2q(g-1)\) on \(X_{\bar\eta}\) with unique saturated maximal destabilizing line subbundle \(\mathcal L_{\bar\eta}=\mathcal O_{X_{\bar\eta}}(-D_{\bar\eta})\subset\mathcal W_{\bar\eta}\) of degree \(-d>-q(g-1)\) and line quotient \(\mathcal Q_{\bar\eta}=\mathcal W_{\bar\eta}/\mathcal L_{\bar\eta}\) of degree \(d-2q(g-1)<-q(g-1)<-d\). Let \(P\) be the Hilbert polynomial of \(\mathcal Q_{\bar\eta}\) with respect to \(\omega_{X_\eta/K}\), and consider the projective \(K\)-scheme \(\mathrm Q=\operatorname{Quot}_{\mathcal W_\eta/X_\eta/K}^P\). For any point \([\mathcal W_{\bar\eta}\twoheadrightarrow\mathcal Q']\in\mathrm Q(K_0)\), if \(\mathcal Q'\) had torsion of length \(\tau>0\) then \(\ker(\mathcal W_{\bar\eta}\twoheadrightarrow\mathcal Q'/\mathcal Q'_{\mathrm{tors}})\) would be a line subbundle of degree \(-d+\tau>-d\), contradicting maximality of \(\deg(\mathcal L_{\bar\eta})\). Hence \(\mathcal Q'\) is locally free and its kernel is a saturated line subbundle of degree \(-d\), which must equal \(\mathcal L_{\bar\eta}\). Thus \(\mathrm Q(K_0)=\{[\mathcal Q_{\bar\eta}]\}\). Moreover, the Zariski tangent space of \(\mathrm Q_{K_0}\) at \([\mathcal Q_{\bar\eta}]\) is
\[
  \operatorname{Hom}_{X_{\bar\eta}}(\mathcal L_{\bar\eta},\mathcal Q_{\bar\eta})
  = H^0\bigl(X_{\bar\eta},\,\mathcal L_{\bar\eta}^\vee\otimes\mathcal Q_{\bar\eta}\bigr)
  = 0,
\]
since \(\deg(\mathcal L_{\bar\eta}^\vee\otimes\mathcal Q_{\bar\eta})=2d-2q(g-1)<0\). Hence \(\mathrm Q_{K_0}\cong\operatorname{Spec} K_0\), giving \(\dim_K H^0(\mathrm Q,\mathcal O_{\mathrm Q})=1\) and \(\mathrm Q\cong\operatorname{Spec} K\). Therefore \(\mathcal L_{\bar\eta}\hookrightarrow\mathcal W_{\bar\eta}\) descends uniquely to a line subbundle \(\mathcal L_\eta\hookrightarrow\mathcal W_\eta\) over \(K=k(S)\) without any field extension.

Because \(F_{X_{\bar\eta}}^{e*}v_{\bar\eta}\ne0\) (absolute Frobenius pullback is injective on \(H^1(T^{p^j})\) since its kernel is a quotient of \(H^0(T^{p^j}\otimes B_1)\hookrightarrow H^0(\omega\otimes T^{p^{j+1}})=0\)), \(\mathcal W_{\bar\eta}\) does not split, so \(d\ge1\). Since \(\deg(\mathcal L_{\bar\eta})=-d>-q(g-1)>-2q(g-1)=\deg(T_{X_{\bar\eta}}^{\otimes q})\), the composite \(\mathcal L_\eta\hookrightarrow\mathcal W_\eta\twoheadrightarrow\mathcal O_{X_\eta}\) is nonzero. Shrinking \(S\) to a nonempty smooth open subscheme \(U\subseteq S\), \(\mathcal L_\eta\hookrightarrow\mathcal W_\eta\) spreads out to a saturated line subbundle \(\mathcal L\hookrightarrow\mathcal W_U=F_{\mathcal X_U}^{e*}\mathcal E_U\) (with locally free line quotient \(\mathcal Q=\mathcal W_U/\mathcal L\)) whose composite \(\mathcal L\hookrightarrow\mathcal W_U\twoheadrightarrow\mathcal O_{\mathcal X_U}\) is nonzero on every fibre of \(\mathcal X_U\to U\). Its zero locus is therefore an effective horizontal Cartier divisor \(\mathcal D\subset\mathcal X_U\), flat over \(U\) of fibre degree \(d=\deg(D_{\bar\eta})\), identifying \(\mathcal L\xrightarrow{\sim}\mathcal O_{\mathcal X_U}(-\mathcal D)\) and (by taking determinants in \(0\to T_{\mathcal X_U/U}^{\otimes q}\to\mathcal W_U\to\mathcal O_{\mathcal X_U}\to0\))
\[
  \mathcal Q \;\cong\; \det(\mathcal W_U)\otimes\mathcal L^\vee \;\cong\; T_{\mathcal X_U/U}^{\otimes q}(\mathcal D).
\]

## The total second fundamental form and the universal degree barrier

Factor \(F_{\mathcal X_U}^e=W_q\circ F_{\mathcal X_U/k}^e\) where \(F_{\mathcal X_U/k}^e:\mathcal X_U\to\mathcal X_U^{(q)}\) is the \(k\)-linear \(e\)-th relative Frobenius of \(\mathcal X_U/k\). Because \(\mathcal W_U=(F_{\mathcal X_U/k}^e)^*(\mathcal E_U^{(q)})\), it carries the canonical \(k\)-linear flat connection
\[
  \nabla_{\mathrm{can}}^{\mathrm{tot}}:\mathcal W_U\longrightarrow\mathcal W_U\otimes_{\mathcal O_{\mathcal X_U}}\Omega^1_{\mathcal X_U/k}
\]
in both vertical and horizontal directions. The composite \(\mathcal L\hookrightarrow\mathcal W_U\xrightarrow{\nabla_{\mathrm{can}}^{\mathrm{tot}}}\mathcal W_U\otimes\Omega^1_{\mathcal X_U/k}\twoheadrightarrow\mathcal Q\otimes\Omega^1_{\mathcal X_U/k}\) is \(\mathcal O_{\mathcal X_U}\)-linear by the Leibniz rule, yielding the global total second fundamental form
\[
  \Phi^{\mathrm{tot}}\;\in\;H^0\Bigl(\mathcal X_U,\,\mathcal L^\vee\otimes\mathcal Q\otimes\Omega^1_{\mathcal X_U/k}\Bigr)
  = H^0\Bigl(\mathcal X_U,\,T_{\mathcal X_U/U}^{\otimes q}(2\mathcal D)\otimes\Omega^1_{\mathcal X_U/k}\Bigr).
\]
Because \(\partial\in H^0(U,T_U)\) is nowhere vanishing, \(\mathcal E_U\hookrightarrow T_{\mathcal X_U/k}\) is a rank-two subbundle; dualizing gives a surjection \(\Omega^1_{\mathcal X_U/k}\twoheadrightarrow\mathcal E_U^\vee\) compatible with the vertical projection \(\mathcal E_U^\vee\twoheadrightarrow\omega_{\mathcal X_U/U}\) (dual to \(T_{\mathcal X_U/U}\hookrightarrow\mathcal E_U\)). Composing \(\Phi^{\mathrm{tot}}\) with \(\Omega^1_{\mathcal X_U/k}\twoheadrightarrow\mathcal E_U^\vee\) produces a global section
\[
  \Phi_\partial\;\in\;H^0\Bigl(\mathcal X_U,\,T_{\mathcal X_U/U}^{\otimes q}(2\mathcal D)\otimes\mathcal E_U^\vee\Bigr)
\]
whose vertical image under \(\mathcal E_U^\vee\twoheadrightarrow\omega_{\mathcal X_U/U}\) is \(\alpha=\mathrm{vert}(\Phi_\partial)\in H^0\bigl(\mathcal X_U,T_{\mathcal X_U/U}^{\otimes(q-1)}(2\mathcal D)\bigr)\).

Restrict to the geometric generic fibre \(X_{\bar\eta}\). The restriction \(\alpha_{\bar\eta}\in H^0\bigl(X_{\bar\eta},T_{X_{\bar\eta}}^{\otimes(q-1)}(2D_{\bar\eta})\bigr)\) is the relative second fundamental form of \(\mathcal L_{\bar\eta}\subset F_{X_{\bar\eta}}^* \bigl(F_{X_{\bar\eta}}^{(e-1)*}E_{\bar\eta}\bigr)\) with respect to its canonical connection. If \(\alpha_{\bar\eta}=0\), then \(\mathcal L_{\bar\eta}\) is horizontal for that canonical connection, so by Cartier descent \(\mathcal L_{\bar\eta}\cong F_{X_{\bar\eta}}^*M\) for a line subbundle \(M\subset F_{X_{\bar\eta}}^{(e-1)*}E_{\bar\eta}\) of degree \(-d/p>-p^{e-1}(g-1)\), contradicting semistability of \(F_{X_{\bar\eta}}^{(e-1)*}E_{\bar\eta}\). Hence \(\alpha_{\bar\eta}\ne0\).

Let \(Z_{\bar\eta}=\operatorname{div}_0(\alpha_{\bar\eta})\) be the effective zero divisor of \(\alpha_{\bar\eta}\) on \(X_{\bar\eta}\), of degree
\[
  \deg(Z_{\bar\eta}) = \deg\bigl(T_{X_{\bar\eta}}^{\otimes(q-1)}(2D_{\bar\eta})\bigr) = 2\deg(D_{\bar\eta})-2(q-1)(g-1).
\]
Then \(\alpha_{\bar\eta}\) induces an isomorphism \(\alpha_{\bar\eta}:T_{X_{\bar\eta}}(Z_{\bar\eta})\xrightarrow{\sim}T_{X_{\bar\eta}}^{\otimes q}(2D_{\bar\eta})\). Applying \(\alpha_{\bar\eta}^{-1}\otimes\mathrm{id}_{E_{\bar\eta}^\vee}\) to \(\Phi_{\partial,\bar\eta}\) yields a homomorphism
\[
  \sigma = (\alpha_{\bar\eta}^{-1}\otimes\mathrm{id})(\Phi_{\partial,\bar\eta})
  \;\in\; H^0\bigl(X_{\bar\eta},\,T_{X_{\bar\eta}}(Z_{\bar\eta})\otimes E_{\bar\eta}^\vee\bigr)
  = \operatorname{Hom}_{X_{\bar\eta}}\bigl(E_{\bar\eta},\,T_{X_{\bar\eta}}(Z_{\bar\eta})\bigr)
\]
whose restriction to \(T_{X_{\bar\eta}}\hookrightarrow E_{\bar\eta}\) is the canonical inclusion \(T_{X_{\bar\eta}}\hookrightarrow T_{X_{\bar\eta}}(Z_{\bar\eta})\). In particular \(\sigma\ne0\), so \(\operatorname{im}(\sigma)=T_{X_{\bar\eta}}(Z'_{\bar\eta})\) for an effective divisor \(Z'_{\bar\eta}\le Z_{\bar\eta}\), and \(K=\ker(\sigma)\subset E_{\bar\eta}\) is a line subbundle of degree
\[
  \deg(K) = \deg(E_{\bar\eta})-\deg\bigl(T_{X_{\bar\eta}}(Z'_{\bar\eta})\bigr) = -\deg(Z'_{\bar\eta})\;\ge\;-\deg(Z_{\bar\eta}).
\]
Since \(E_{\bar\eta}\) is semistable while \(F_{X_{\bar\eta}}^{e*}E_{\bar\eta}\) is unstable, \(E_{\bar\eta}\) must in fact be **stable** (every line subbundle \(M\subset E_{\bar\eta}\) satisfies \(\deg(M)\le -g\)): indeed, if \(E_{\bar\eta}\) admitted a line subbundle of degree \(-(g-1)\), saturating it would give a short exact sequence \(0\to\widetilde M\to E_{\bar\eta}\to Q_0\to0\) of two line bundles of equal degree \(-(g-1)\), whose flat \(F_{X_{\bar\eta}}^{e*}\)-pullback would be an extension of two line bundles of equal degree \(-q(g-1)\) and hence semistable, a contradiction. Applying stability to \(K=\ker(\sigma)\subset E_{\bar\eta}\) yields \(-\deg(Z_{\bar\eta})\le\deg(K)\le-g\), i.e. \(\deg(Z_{\bar\eta})\ge g\). Substituting \(\deg(Z_{\bar\eta})=2\deg(D_{\bar\eta})-2(q-1)(g-1)\) gives
\[
  2\deg(D_{\bar\eta})\;\ge\;2q(g-1)-(g-2)
  \quad\Longleftrightarrow\quad
  \deg(D_{\bar\eta})\;\ge\;q(g-1)-\frac{g-2}{2}.
\]
Since \(\deg(D_{\bar\eta})\) is an integer and \(\lceil A-B/2\rceil=A-\lfloor B/2\rfloor\) for integers \(A,B\), this is equivalent to
\[
  q(g-1)-\left\lfloor\frac{g-2}{2}\right\rfloor\;\le\;\deg(D_{\bar\eta})\;\le\;q(g-1)-1.
\]

## Prime-to-\(p\) multiplicity refinement

Assume now that \(D_{\bar\eta}=\sum_{i=1}^s m_i P_i\) with distinct points \(P_1,\dots,P_s\in X_{\bar\eta}(K_0)\) and positive integers \(m_i\) satisfying \(p\nmid m_i\). Write the descended generic divisor \(\mathcal D_\eta=\sum_{j=1}^r a_j Z_j\) as a sum of distinct closed points \(Z_j\in X_\eta\) with positive integer multiplicities \(a_j\) and finite residue field extensions \(K_j=\kappa(Z_j)\) of \(K=k(S)\). Under base change to \(K_0=\overline K\), each local factor of \(K_j\otimes_K K_0\) has length equal to the inseparability degree \([K_j:K]_i=p^{b_j}\), so every point \(P\in X_{\bar\eta}(K_0)\) lying over \(Z_j\) appears in \(D_{\bar\eta}=(\mathcal D_\eta)_{K_0}\) with multiplicity \(a_j p^{b_j}\). Because \(p\nmid\operatorname{ord}_P(D_{\bar\eta})\) for all \(P\in\operatorname{Supp}(D_{\bar\eta})\), we obtain \(b_j=0\) and \(p\nmid a_j\) for every \(j\). Hence every extension \(K_j/K\) is finite separable, so \((\mathcal D_\eta)_{\mathrm{red}}=\bigsqcup_{j=1}^r\operatorname{Spec} K_j\to\operatorname{Spec} K\) is finite étale. Shrinking \(U\subseteq S\) to a nonempty smooth open subscheme, the closure \(\mathcal S=(\mathcal D)_{\mathrm{red}}\subset\mathcal X_U\) is **finite étale** over \(U\).

Pass to a nonempty smooth affine open \(U'\) of a finite étale cover of \(U\) over which \(\mathcal S=\mathcal S_1\sqcup\dots\sqcup\mathcal S_s\) splits into disjoint smooth sections and \(\mathcal D=\sum_{i=1}^s m_i\mathcal S_i\). Near any point of \(\mathcal S_i\), choose étale coordinates \((t_1,\dots,t_d)\) on \(U'\) and a local defining equation \(z\) of \(\mathcal S_i\) on \(\mathcal X_{U'}\), so \((z,t_1,\dots,t_d)\) are étale coordinates on \(\mathcal X_{U'}\). Writing \(\partial=\sum_{\alpha=1}^d h_\alpha(t)\partial_{t_\alpha}\) on \(U'\), the horizontal lift \(\partial_{\mathrm h}=\sum_{\alpha=1}^d h_\alpha(t)\partial_{t_\alpha}\in T_{\mathcal X_{U'}/k}\) kills \(z\) and projects to \(\pi^*\partial\), so \((\partial_z,\partial_{\mathrm h})\) is a local frame of \(\mathcal E_{U'}\) with dual frame \((dz,\theta_{\mathrm h})\) of \(\mathcal E_{U'}^\vee\). Since every Frobenius pullback section \(F^{e*}(s)\) of a local section \(s\in\mathcal E_{U'}\) is flat for \(\nabla_{\mathrm{can}}^{\mathrm{tot}}\), \((F^{e*}\partial_z,F^{e*}\partial_{\mathrm h})\) is a **flat** local frame of \(\mathcal W_{U'}\) in which \(\mathcal W_{U'}\to\mathcal O_{\mathcal X_{U'}}\) sends \(F^{e*}\partial_z\mapsto0\) and \(F^{e*}\partial_{\mathrm h}\mapsto1\). The saturated line subbundle \(\mathcal L=\mathcal O_{\mathcal X_{U'}}(-\mathcal D)\) is locally generated by \(s_0=z^{m_i}F^{e*}\partial_{\mathrm h}+u(z,t)F^{e*}\partial_z\) with \(u(0,t)\in\mathcal O^\times\), while \(\mathcal Q=\mathcal W_{U'}/\mathcal L\) is locally generated by \(\overline{F^{e*}\partial_{\mathrm h}}\), satisfying \(\overline{F^{e*}\partial_z}=-u^{-1}z^{m_i}\overline{F^{e*}\partial_{\mathrm h}}\). Under \(\mathcal L\otimes\mathcal Q\xrightarrow{\sim}\det(\mathcal W_{U'})=T_{\mathcal X_{U'}/U'}^{\otimes q}\), we have \(s_0\wedge\overline{F^{e*}\partial_{\mathrm h}}=u\,(F^{e*}\partial_z\wedge F^{e*}\partial_{\mathrm h})\), so the identification \(\mathcal L^\vee\otimes\mathcal Q\xrightarrow{\sim}T_{\mathcal X_{U'}/U'}^{\otimes q}(2\mathcal D)\) sends the local basis element \(s_0^\vee\otimes\overline{F^{e*}\partial_{\mathrm h}}\) to \(u\,z^{-2m_i}F^{e*}\partial_z\). Applying \(\nabla_{\mathrm{can}}^{\mathrm{tot}}\) gives
\[
  \nabla_{\mathrm{can}}^{\mathrm{tot}}(s_0)
  = m_iz^{m_i-1}dz\otimes F^{e*}\partial_{\mathrm h} + du\otimes F^{e*}\partial_z
\]
and hence in \(\mathcal Q\otimes\Omega^1_{\mathcal X_{U'}/k}\),
\[
  \Phi^{\mathrm{tot}}(s_0)
  = \bigl(m_iz^{m_i-1}dz - u^{-1}z^{m_i}du\bigr)\otimes\overline{F^{e*}\partial_{\mathrm h}}.
\]
Under \(\mathcal L^\vee\otimes\mathcal Q\xrightarrow{\sim}T_{\mathcal X_{U'}/U'}^{\otimes q}(2\mathcal D)\) and \(\Omega^1_{\mathcal X_{U'}/k}\twoheadrightarrow\mathcal E_{U'}^\vee\) (which sends \(du\mapsto(\partial_z u)dz+(\partial_{\mathrm h} u)\theta_{\mathrm h}\)), this becomes
\[
  \Phi_\partial
  = \left[\left(\frac{m_i u}{z^{m_i+1}}-\frac{\partial_z u}{z^{m_i}}\right)dz - \frac{\partial_{\mathrm h}u}{z^{m_i}}\,\theta_{\mathrm h}\right]\otimes F^{e*}\partial_z.
\]
Both the \(dz\) and \(\theta_{\mathrm h}\) coefficients have pole order at most \(m_i+1\) along \(\mathcal S_i=\{z=0\}\). Hence \(\Phi_\partial\in H^0\bigl(\mathcal X_{U'},T_{\mathcal X_{U'}/U'}^{\otimes q}(2\mathcal D)\otimes\mathcal E_{U'}^\vee\bigr)\) lies in \(H^0\bigl(\mathcal X_{U'},T_{\mathcal X_{U'}/U'}^{\otimes q}(\mathcal D+\mathcal S)\otimes\mathcal E_{U'}^\vee\bigr)\). Restricting to \(X_{\bar\eta}\), the reduced vertical section \(\alpha_{\bar\eta}\in H^0\bigl(X_{\bar\eta},T_{X_{\bar\eta}}^{\otimes(q-1)}(D_{\bar\eta}+S_{\bar\eta})\bigr)\) is nonzero with effective zero divisor \(Z_{\bar\eta}^{\mathrm{red}}\) of degree \(\deg(D_{\bar\eta})+|S_{\bar\eta}|-2(q-1)(g-1)\), and dividing \(\Phi_{\partial,\bar\eta}\) by \(\alpha_{\bar\eta}\) produces as above a line subbundle \(K\subset E_{\bar\eta}\) of degree \(\ge-\deg(Z_{\bar\eta}^{\mathrm{red}})\). Stability of \(E_{\bar\eta}\) forces \(\deg(Z_{\bar\eta}^{\mathrm{red}})\ge g\), i.e. \(\deg(D_{\bar\eta})+|S_{\bar\eta}|\ge(2q-1)(g-1)+1\). This proves Part 1.

## Genus two, genus three, and first-order non-liftability

For Part 2, whenever \(g\in\{2,3\}\) we have \(\lfloor(g-2)/2\rfloor=0\), so no integer \(\deg(D_{\bar\eta})\) satisfies Part 1 for any \(q=p^e\ge2\). Hence any smooth family \(\mathcal X\to S\) of genus \(g\in\{2,3\}\) with \(\mathrm{KS}(\partial)_{\bar\eta}\ne0\) and semistable \(E_{\bar\eta}\) has **strongly semistable** \(E_{\bar\eta}\). When \(g=2\), semistability of \(E_{\bar\eta}\) is automatic for every \(v_{\bar\eta}\ne0\) (any destabilizing line subbundle would have degree \(\ge0\) and split \(E_{\bar\eta}\)). If a smooth irreducible curve \(C\) mapped with nonconstant separable classifying map \(\mu:C\to\mathcal M_g[n]\) (\(g\in\{2,3\}\)) whose tangent lift landed in \(\Sigma_e\setminus\Sigma_0\) (\(e\ge1\), with \(\Sigma_0=\varnothing\) for \(g=2\)), then \(E_{\bar\eta}\) would be semistable while \(F^{e*}E_{\bar\eta}\) would be unstable by closedness of \(\Sigma_e\), contradicting strong semistability of \(E_{\bar\eta}\).

For Part 3, let \(\mathcal X_1\to S_1=\operatorname{Spec} k[t]/(t^2)\) be the first-order deformation of \(X_0\) classified by \(v_0\ne0\), with closed fibre inclusion \(i:X_0\hookrightarrow\mathcal X_1\). Because \(F_{S_1/k}^e:S_1\to S_1^{(q)}\) sends \(t\mapsto t^q=0\), it factors through \(\operatorname{Spec} k\hookrightarrow S_1^{(q)}\), so \(F_{\mathcal X_1/k}^e\) factors through a \(k\)-morphism \(f_{e/k}:\mathcal X_1\to X_0^{(q)}\) whose pullback maps every local section to a \(q\)-th power in \(\mathcal O_{\mathcal X_1}\) (hence has identically zero differential on Kähler differentials), and \(i\circ f_e=F_{\mathcal X_1}^e\) for \(f_e=W_q\circ f_{e/k}:\mathcal X_1\to X_0\). Hence \(f_e^*E_0=f_{e/k}^*(E_0^{(q)})\) carries the canonical \(k\)-linear flat connection \(\nabla_{\mathrm{can}}^{\mathrm{tot}}:f_e^*E_0\to f_e^*E_0\otimes\Omega^1_{\mathcal X_1/k}\). Moreover, \(\Omega^1_{S_1/k}\otimes_{k[t]/(t^2)}k\cong k\cdot dt\) is one-dimensional in every characteristic \(p\ge2\) (the relation \(2t\,dt=0\) vanishes modulo \((t)\)), and if \(z_\beta=g_0(z_\alpha)+t g_1(z_\alpha)\) are transition functions of \(\mathcal X_1\) over \(S_1\), then \(\Omega^1_{\mathcal X_1/k}|_{X_0}\) is locally free of rank two with \(dz_\beta=g_0'(z_\alpha)dz_\alpha+g_1(z_\alpha)dt\) and \(dt=dt\), identifying \(\Omega^1_{\mathcal X_1/k}|_{X_0}\cong E_0^\vee\) canonically compatibly with projection to \(\omega_{X_0}\).

Suppose for contradiction that \(L_0=\mathcal O_{X_0}(-D_0)\subset F_{X_0}^{e*}E_0\) lifts to a line subbundle \(\mathcal L_1\subset f_e^*E_0\) over \(\mathcal X_1\). As in Part 1, semistability of \(E_0\) together with instability of \(F_{X_0}^{e*}E_0\) forces \(E_0\) to be **stable**. The composite \(\mathcal L_1\hookrightarrow f_e^*E_0\twoheadrightarrow\mathcal O_{\mathcal X_1}\) restricts to the nonzero map \(L_0\hookrightarrow\mathcal O_{X_0}\) on \(X_0\) and hence (by the fibral criterion over \(S_1\)) cuts out an effective Cartier divisor \(\mathcal D_1\subset\mathcal X_1\), flat over \(S_1\) with \(\mathcal D_1|_{X_0}=D_0\), identifying \(\mathcal L_1\cong\mathcal O_{\mathcal X_1}(-\mathcal D_1)\) and \(\mathcal Q_1=(f_e^*E_0)/\mathcal L_1\cong (f_e^*T_{X_0})(\mathcal D_1)\cong T_{\mathcal X_1/S_1}^{\otimes q}(\mathcal D_1)\) (since \(f_e^*T_{X_0}=F_{\mathcal X_1}^{e*}T_{\mathcal X_1/S_1}\cong T_{\mathcal X_1/S_1}^{\otimes q}\)). The total second fundamental form \(\Phi^{\mathrm{tot}}\in H^0\bigl(\mathcal X_1,T_{\mathcal X_1/S_1}^{\otimes q}(2\mathcal D_1)\otimes\Omega^1_{\mathcal X_1/k}\bigr)\) restricts on \(X_0\) to a section \(\Phi_0\in H^0\bigl(X_0,T_{X_0}^{\otimes q}(2D_0)\otimes E_0^\vee\bigr)\) whose vertical projection is the nonzero relative second fundamental form \(\alpha_0\in H^0\bigl(X_0,T_{X_0}^{\otimes(q-1)}(2D_0)\bigr)\). Dividing \(\Phi_0\) by \(\alpha_0\) yields as in Part 1 a line subbundle \(K\subset E_0\) of degree at least \(-\deg(\operatorname{div}_0(\alpha_0))=2(q-1)(g-1)-2\deg(D_0)\). Stability of \(E_0\) forces \(2\deg(D_0)-2(q-1)(g-1)\ge g\), hence \(\deg(D_0)\ge q(g-1)-\lfloor(g-2)/2\rfloor\), contradicting the hypothesis. This proves Part 3.

## The \(e=0\) foliation \(p\)-curvature barrier

For Part 4, assume \(\partial^{[p]}\in\mathcal O_S\cdot\partial\) and that \(E_{\bar\eta}\) is unstable with unique saturated maximal destabilizing line \(\mathcal L_{\bar\eta}=\mathcal O_{X_{\bar\eta}}(-D_{\bar\eta})\subset E_{\bar\eta}\), where \(D_{\bar\eta}=\sum_{j=1}^s m_j P_j\) has \(1\le\deg(D_{\bar\eta})\le g-2\). By the exact same Quot-scheme argument as in Part 1 (with \(e=0,q=1\), since \(\operatorname{Hom}(\mathcal L_{\bar\eta},\mathcal Q_{\bar\eta})=0\)), \(\mathcal L_{\bar\eta}\) descends uniquely to a line subbundle \(\mathcal L_\eta\subset\mathcal E_\eta\) over \(K=k(S)\) and spreads out over a nonempty smooth affine open \(U\subseteq S\) to a saturated line subbundle \(\mathcal L=\mathcal O_{\mathcal X_U}(-\mathcal D)\hookrightarrow\mathcal E_U\subseteq T_{\mathcal X_U/k}\) with locally free quotient \(\mathcal Q=\mathcal E_U/\mathcal L\cong T_{\mathcal X_U/U}(\mathcal D)\).

Because \(\partial\in H^0(U,T_U)\) is nowhere vanishing and satisfies \(\partial^{[p]}\in\mathcal O_U\cdot\partial\), the rank-one subbundle \(\mathcal O_U\cdot\partial\subset T_U\) is a smooth \(p\)-closed foliation on \(U\). Letting \(A_0=\ker(\partial:\mathcal O_U\to\mathcal O_U)\) and \(U_0=\operatorname{Spec} A_0\), the quotient \(U\to U_0\) is finite flat purely inseparable of degree \(p\) with \(T_{U/U_0}=\mathcal O_U\cdot\partial\); hence \(\mathcal E_U=T_{\mathcal X_U/U_0}=\operatorname{Der}_{A_0}(\mathcal O_{\mathcal X_U},\mathcal O_{\mathcal X_U})\) is closed under \(p\)-th powers of derivations. For any local section \(D\in\mathcal L\subset\mathcal E_U\) and \(f\in\mathcal O_{\mathcal X_U}\), Jacobson's identity \((fD)^{[p]}=f^pD^{[p]}+(fD)^{p-1}(f)D\equiv f^pD^{[p]}\pmod{\mathcal L}\) shows that \(D^{\otimes p}\mapsto\overline{D^{[p]}}\in\mathcal Q\) defines a global \(\mathcal O_{\mathcal X_U}\)-linear morphism \(\psi_p:\mathcal L^{\otimes p}\to\mathcal Q\), i.e. a global section
\[
  \psi_p\;\in\;H^0\Bigl(\mathcal X_U,\,\mathcal L^{\otimes(-p)}\otimes\mathcal Q\Bigr)
  = H^0\Bigl(\mathcal X_U,\,T_{\mathcal X_U/U}\bigl((p+1)\mathcal D\bigr)\Bigr).
\]

Write \(\mathcal D_\eta=\sum_r a_r Z_r\) on \(X_\eta/K\). As proved in Part 1, every closed point \(Z_r\) whose points over \(K_0\) have multiplicity \(m_j\) not divisible by \(p\) satisfies \([\kappa(Z_r):K]_i=1\); hence after shrinking \(U\) and passing to a nonempty smooth affine open \(U'\) of a finite étale cover of \(U\), all components of \(\mathcal D\) with prime-to-\(p\) multiplicity split into pairwise disjoint smooth sections \(\mathcal S_j\subset\mathcal X_{U'}\) (disjoint from all components with \(p\mid m_j\)), while \(\partial\) pulls back to a nowhere-vanishing vector field on \(U'\) still satisfying \(\partial^{[p]}\in\mathcal O_{U'}\cdot\partial\).

Fix any prime-to-\(p\) section \(\mathcal S_j\), and near a point of \(\mathcal S_j\) choose étale coordinates \((t_1,\dots,t_d)\) on \(U'\) and a local defining equation \(z\) of \(\mathcal S_j\) on \(\mathcal X_{U'}\). Write \(\partial=\sum_{\alpha=1}^d h_\alpha(t)\partial_{t_\alpha}\) (reindexing so \(h_1(t)\in\mathcal O^\times\)) and lift \(\pi^*\partial\) horizontally to \(\partial_{\mathrm h}=\sum_{\alpha=1}^d h_\alpha(t)\partial_{t_\alpha}\in\mathcal E_{U'}\) (killing \(z\)). In the local frame \((\partial_z,\partial_{\mathrm h})\) of \(\mathcal E_{U'}\), \(\mathcal L=\mathcal O_{\mathcal X_{U'}}(-\mathcal D)\) is generated by \(D_0=z^{m_j}\partial_{\mathrm h}+u(z,t)\partial_z\) with \(u(0,t)=a(t)\in\mathcal O^\times\), while \(\mathcal Q=\mathcal E_{U'}/\mathcal L\cong T_{\mathcal X_{U'}/U'}(\mathcal D)\) is generated by \(\overline{\partial_{\mathrm h}}\) with \(D_0\wedge\overline{\partial_{\mathrm h}}=u(\partial_z\wedge\partial_{\mathrm h})\), identifying \(\overline{\partial_{\mathrm h}}\leftrightarrow u\,z^{-m_j}\partial_z\) and \(\overline{\partial_z}\leftrightarrow-\partial_z\). Since \(D_0^{[p]}\in\mathcal E_{U'}\) satisfies \(D_0^{[p]}(t_1)=D_0^p(t_1)\) and \(D_0^{[p]}(z)=D_0^p(z)\), we have \(D_0^{[p]}=(D_0^p(t_1)/h_1(t))\partial_{\mathrm h}+D_0^p(z)\partial_z\). Projecting to \(\mathcal Q\cong T_{\mathcal X_{U'}/U'}(\mathcal D)\) and dividing by \(z^{pm_j}\) under \(\mathcal L^{\otimes(-p)}\otimes\mathcal Q\cong T_{\mathcal X_{U'}/U'}((p+1)\mathcal D)\) expresses \(\psi_p\) locally as
\[
  \psi_p = \left(\frac{u(z,t)}{h_1(t)}\,z^{-(p+1)m_j}\,D_0^p(t_1) - z^{-pm_j}\,D_0^p(z)\right)\partial_z.
\]
Write \(m_j=k_j p+r_j\) with \(k_j\ge0\) and \(1\le r_j\le p-1\):
* Because \(D_0(z^{k_j p}f)=z^{k_j p}D_0(f)\), the ideal \((z^{k_j p})\) is \(D_0\)-invariant. Since \(D_0(t_1)=h_1(t)z^{m_j}\in(z^{k_j p})\), we obtain \(D_0^p(t_1)\in(z^{k_j p})\), so \(z^{-(p+1)m_j}D_0^p(t_1)\) has pole order at most \((p+1)m_j-k_j p=pm_j+r_j\), while \(z^{-pm_j}D_0^p(z)\) has pole order at most \(pm_j<pm_j+r_j\). Hence \(\psi_p\) has pole order **at most \(pm_j+r_j\)** along \(\mathcal S_j\).
* When \(m_j\equiv-1\pmod p\) (so \(r_j=p-1\) and \(m_j\ge p-1\ge1\)), induction on \(1\le n\le p\) shows
  \[
    D_0^n(t_1) = \left(\prod_{\nu=0}^{n-2}(m_j-\nu)\right)h_1(t)\,a(t)^{n-1}\,z^{m_j-n+1} + O\bigl(z^{m_j-n+2}\bigr),
  \]
  because at each step applying \(z^{m_j}\partial_{\mathrm h}\) raises \(z\)-order to at least \(2m_j-n+1\ge m_j-n+2\). At \(n=p\), \(\prod_{\nu=0}^{p-2}(m_j-\nu)\equiv(p-1)!\equiv-1\pmod p\) and \(m_j-p+1=k_j p\), yielding
  \[
    \psi_p = \Bigl(-a(t)^p\,z^{-(pm_j+p-1)} + O\bigl(z^{-(pm_j+p-2)}\bigr)\Bigr)\partial_z,
  \]
  which is **nonzero** with **exact** pole order \(pm_j+p-1=p(m_j+1)-1\) along \(\mathcal S_j\).

Thus whenever some \(m_i\equiv-1\pmod p\), restricting \(\psi_p\ne0\) to \(X_{\bar\eta}\) produces a nonzero global section of
\[
  T_{X_{\bar\eta}}\!\left(\sum_{p\nmid m_j}\bigl(pm_j+(m_j\bmod p)\bigr)P_j + \sum_{p\mid m_j}(p+1)m_j P_j\right),
\]
forcing the degree of this line bundle to be nonnegative, i.e. \(\sum_{p\nmid m_j}(pm_j+(m_j\bmod p))+\sum_{p\mid m_j}(p+1)m_j\ge2(g-1)\). Since \(m_j\bmod p\le m_j\), this also implies \((p+1)\deg(D_{\bar\eta})\ge2(g-1)\).

In characteristic \(p=2\): for \(g=3\), an unstable \(E_{\bar\eta}\) has \(1\le\deg(D_{\bar\eta})\le g-2=1\), forcing \(D_{\bar\eta}=P_1\) (\(m_1=1\equiv-1\pmod2\)) and contradicting \(3\ge2(3-1)=4\); thus \(E_{\bar\eta}\) is semistable, hence **strongly semistable** by Part 2, ruling out nonconstant separably parametrized integral curves in \(\Sigma_e\subset\mathbf P(T_{\mathcal M_3[n]})\) for every \(e\ge0\). For general \(g\ge3\) in characteristic \(2\), if every \(m_j\) is odd then \(m_j\bmod2=1\), giving \(\sum_{j=1}^s(2m_j+1)\ge2(g-1)\) (and for a sum of \(s\) distinct Schiffer variations, \(m_j=1\) gives \(3s\ge2(g-1)\)). This proves Part 4.
