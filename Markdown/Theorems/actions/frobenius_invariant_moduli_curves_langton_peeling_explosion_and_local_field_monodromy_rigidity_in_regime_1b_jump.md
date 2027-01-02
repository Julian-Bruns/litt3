# Frobenius-invariant moduli curves, Langton peeling explosion, and local-field monodromy rigidity in Regime 1B-jump

This theorem upgrades the infinite-level dormant-oper tower of [infinite-level dormant opers](infinite_level_dormant_opers_langton_degeneration_and_type_b_inseparability_floors_in_regime_1b_jump.md) to a canonical one-dimensional Frobenius-invariant algebraic curve inside the \(\mathrm{PGL}_2\)-bundle moduli space of a genus-\(2\) Case-A family and derives three sharp global and local-analytic obstructions in **Wall A** (**Regime 1B-jump**). First, in \(\mathcal M_2\) for every odd prime \(p\ge3\), the equalizer \(\mathrm{Eq}_0(W_{\bar\eta})\subset\mathcal M_{X_{\bar\eta}}(\mathrm{PGL}_2,0)^{\mathrm{ss}}\) of any coreless clumpless twin cover has exact dimension \(1\) (zero-dimensional intersection with the Kummer quotient \(\mathcal K/J[2]\)), forcing the forward Kodaira–Spencer orbit \(\{P_k\}_{k\ge0}\) and the untwisted dormant-oper sequence \(\{\mathcal P_N\}_{N\ge1}\) to share the **exact same** one-dimensional transitive \(\Phi\)-cycle \(Z_{\mathrm{cyc}}=Z_0\cup\cdots\cup Z_{r-1}\), with each \(Z_i\) individually defined over \(\mathbf F_{q_0}(S_0)^{p^{-m_Z}}\), preserved pointwise by the **entire** group \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\), having \(\deg(\widetilde V^r:\widetilde Z_0^{(p^r)}\to\widetilde Z_0)\in[1,p^r-1]\), and meeting \(\mathcal K/J[2]\) in a nonempty finite \(\Phi\)-invariant torsion set containing a prime-to-\(p\) torsion class preserved up to sign by all of \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\). Second, in **every** characteristic \(p\ge2\) and genus \(g\ge2\), a canonical Čech cocycle identity proves that Langton's algorithm on \(F_{\mathrm{rel}}^{j*}\mathcal E_{R'}\) for any constant-mod-\(t\mathfrak m_{R'}\) lift of a dormant \(\mathrm{PGL}_2^{(j)}\)-oper terminates at exact depth \(\widetilde\delta=1\) with special fibre \(\mathbf P(E_{v_X(0)})\) whenever \(E_{v_X(0)}\) is semistable, forcing \(\alpha(\mathcal P_n)\le p^{-j(n)}\le p^{-1}\) at every smooth strongly semistable point of a Case-A genus-\(2\) family. Third, in **Regime 1B-jump** (\(p\ge5\), \(m=2\), \(d_1,d_2,d_3\ne0\)), the Langton chain of \((\mathcal O_N)_{N\ge1}\) on \(\mathcal Q_{R'}\) obeys an exact denominator-free affine telescoping expansion whose collision with any Type-(b) component \(C_+\in\mathcal H_+(0)^{(b)}\) yields **\(j(n)\le a_{C_+}\) for all \(n\ge a_{C_+}+M_{\mathrm{op}}\)** and **exponential single-step Langton-depth explosion** \(\delta(n)\ge\frac{\min(\lambda_{C_+},1)}{a_{C_+}p^{a_{C_+}}}p^n\) in every window \([K'-a_{C_+}+1,K']\), unconditionally ruling out every non-contracted good-reduction cycle (including every non-contracted model with \(g(\widetilde Z_0)\ge1\) or \(d=1\)). Fourth, in **Regime 1B-jump** (\(p\ge5\)), the flat Göpel \(V_4\)-bundle \(\mathcal P_{\mathrm{flat}}\) is a \(\Phi\)-fixed point lying on \(Z_{\mathrm{cyc}}\) (forcing \(f_1^*\mathcal P_{\mathrm{flat}}\cong f_2^*\mathcal P_{\mathrm{flat}}\) for **all** \(g\in\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\)) with a periodic cusp branch \(\gamma_\nu\) of exact multiplicity vector \(\ell(\frac{p+1}{2},\frac{p-1}{2},\frac{p-1}{2})\), unramified separable \(\widetilde V^r\), and canonical invariants \(S_{\gamma_\nu}=\zeta'(h_2/h_3)^{\frac{1}{p-1}}\), \(R_{\gamma_\nu}=\zeta h_2^{\frac{p+1}{2(p-1)}}h_1^{-\frac12}\); along \(\gamma_\nu\), integral semistable pro-\(p\) trivialization produces a \(t\)-adically convergent monodromy \(\rho_{\tilde s}:U_Q\to\mathrm{SL}_2(K_0[[\tilde s]])\) with \(\ker(\rho_{\tilde s}|_{U_Q})=\ker(\mathcal A|_{U_Q})\) and \(A_x(\tilde s)\equiv I_2\) on \(\ker(\mathcal A|_{K_0})\), whose Frobenius linearization forces **uniform discreteness** \(v_t(\mathcal A(w)-I_2)\in\frac{2}{\ell(p-1)}\mathbf Z_{\ge1}\) for all \(w\in U_Q\setminus\ker(\mathcal A)\), trace inclusion \(\operatorname{tr}(\mathcal A(w))\in\mathbf F_{p^{r'''}}[[\zeta_0]]\), and **conjugation of the entire group \(\mathcal A(G)\) into \(\mathrm{PGL}_2(E_2)\)** for a single locally compact local field \(E_2=\mathbf F_{q_2}((\pi_2))\subset\mathbf C_t\) with \(\mathcal A(U_Q)\subseteq\mathrm{PGL}_2(\mathcal O_{E_2})\).

## Part 1: Universal one-dimensional \(\operatorname{Aut}_{K_0}(M)\)-invariant, \(\Phi\)-invariant moduli curve \(Z_{\mathrm{cyc}}\) in \(\mathcal M_2\) (all odd \(p\ge3\))

Let \(p\ge3\) be an odd prime, \(k=\overline{\mathbf F}_p\), and let \(S_0/\mathbf F_{q_0}\) be a smooth irreducible algebraic curve carrying a smooth projective non-isotrivial genus-\(2\) curve \(\mathcal X_{S_0}\to S_0\) with separable moduli classifying map \(S_0\to\mathcal M_2\). Set \(S:=(S_0)_k\), \(K_0:=\overline{k(S)}\), and assume \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is noncompact (equivalently, \(X_{\bar\eta}\) admits a Case-A coreless clumpless twin cover \(W_{\bar\eta}\rightrightarrows X_{\bar\eta}\) over \(K_0\)). Denote by \(\mathcal M_{X_{\bar\eta}}(\mathrm{PGL}_2,0)^{\mathrm{ss}}=\mathcal M_{X_{\bar\eta}}(2,\mathcal O)^{\mathrm{ss}}/J(X_{\bar\eta})[2]\cong\mathbf P^3/J[2]\) the coarse moduli scheme of even-degree semistable \(\mathrm{PGL}_2\)-bundles on \(X_{\bar\eta}\), with Kummer strictly semistable quotient \(\mathcal K/J[2]\), absolute Frobenius pullback rational map \(\Phi:=F_{\mathrm{abs},X_{\bar\eta}}^*=V_0\circ\mathrm{Frob}_p\) (where \(V_0:=F_{\mathrm{rel},X_{\bar\eta}}^*:\mathcal M_{X_{\bar\eta}^{(p)}}(\mathrm{PGL}_2,0)^{\mathrm{ss}}\dashrightarrow\mathcal M_{X_{\bar\eta}}(\mathrm{PGL}_2,0)^{\mathrm{ss}}\)), and equalizer \(\mathrm{Eq}_0(W_g):=\{[\mathcal Q]:f_1^*\mathcal Q\sim_S f_2^*\mathcal Q\}\) for each \(g\in G:=\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\).

Define the **forward Kodaira–Spencer orbit** \(P_k:=[\mathbf P(F_{\mathrm{abs},X_{\bar\eta}}^{k*}E_{v_{\bar\eta}})]\) (\(k\ge0\)) and the **untwisted dormant-oper sequence** \(\mathcal P_N:=[((W_{K_0}^N)^{-1})^*\mathcal Q_N]\) (\(N\ge1\)), where \((\mathcal Q_N)_{N\ge1}\) is the unique compatible infinite dormant-oper tower of [infinite-level dormant opers](infinite_level_dormant_opers_langton_degeneration_and_type_b_inseparability_floors_in_regime_1b_jump.md) Part 1.1 and \(W_{K_0}^N:X_{\bar\eta}^{(p^N)}\xrightarrow{\sim}X_{\bar\eta}\) is the \(N\)-fold base-change scheme isomorphism.

1. **Exact dimension \(1\) of equalizers (all \(p\ge2\)).** For **every** coreless clumpless twin cover \(W_{\bar\eta}\rightrightarrows X_{\bar\eta}\) of a smooth genus-\(2\) curve over an algebraically closed field \(K_0\) of **any** characteristic \(p\ge2\),
   \[
     \dim\bigl(\mathrm{Eq}_0(W_{\bar\eta})\cap(\mathcal K/J[2])\bigr) \;=\; 0,
     \qquad\text{and hence}\qquad
     \dim\mathrm{Eq}_0(W_{\bar\eta}) \;\le\; 1.
   \]
2. **Coincidence of forward and backward \(\Phi\)-closures and \(\mathbf F_{q_0}(S_0)^{p^{-m_Z}}\)-descent.** Returning to odd \(p\ge3\):
   * Both \(\{P_k:k\ge0\}\) and \(\{\mathcal P_N:N\ge1\}\) consist of pairwise distinct strictly stable points inside \(\bigcap_{g\in G}\mathrm{Eq}_0(W_g)\), satisfying \(\Phi(P_k)=P_{k+1}\) (\(k\ge0\)), \(\Phi(\mathcal P_{N+1})=\mathcal P_N\) (\(N\ge1\)), \(\Phi(\mathcal P_1)=\mathbf P(E_{\mathrm{op},X_{\bar\eta}})\), and \(\mathcal P_{N,s}=P_{e(s)-N,s}\) at cofinitely many closed points \(s\in S(k)\).
   * The one-dimensional irreducible components of \(\overline{\{P_k:k\ge0\}}^{\mathrm{Zar}}\) form a **single transitive \(\Phi\)-cycle** \(Z_{\mathrm{cyc}}=Z_0\cup Z_1\cup\cdots\cup Z_{r-1}\) (\(r\ge1\), \(\overline{\Phi(Z_i)}=Z_{i+1\bmod r}\)), with \(P_k\in Z_{k\bmod r}\) for all \(k\ge k_0\), such that:
     - each irreducible component \(Z_i\) is individually defined over \(\mathbf F_{q_0}(S_0)^{p^{-m_Z}}\) for a single finite integer \(m_Z\ge0\), and is preserved pointwise by the **entire** group \(G=\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) (\(Z_{\mathrm{cyc}}\subseteq\bigcap_{g\in G}\mathrm{Eq}_0(W_g)\));
     - \(\mathcal P_N\in Z_{\mathrm{cyc}}(K_0)\) for **every** \(N\ge1\), and \(\overline{\{\mathcal P_N:N\ge1\}}^{\mathrm{Zar}}=Z_{\mathrm{cyc}}\);
     - letting \(\widetilde Z_i\) be the smooth normalization of \(Z_i\) and \(\widetilde V_i:\widetilde Z_i^{(p)}\to\widetilde Z_{i+1}\) the morphism induced by \(V_0\), the basepoint \(\mathcal Q_1\in Z_{\mathrm{cyc}}^{(p)}\cap\mathcal Op_1^{\mathrm{Zzz...}}(X_{\bar\eta})\) forces
       \[
         1 \;\le\; d \;:=\; \deg\Bigl(\widetilde V^r:=\widetilde V_{r-1}\circ\widetilde V_{r-2}^{(p)}\circ\cdots\circ\widetilde V_0^{(p^{r-1})}:\widetilde Z_0^{(p^r)}\to\widetilde Z_0\Bigr) \;\le\; p^r - 1.
       \]
3. **Kummer torsion intersection.** The intersection \(S_{\mathcal K}:=Z_{\mathrm{cyc}}\cap(\mathcal K/J[2])\) is nonempty, finite, and \(\Phi\)-invariant (\(\Phi(S_{\mathcal K})\subseteq S_{\mathcal K}\)). Every point \([L\oplus L^{-1}]\in S_{\mathcal K}\) has \(L\in J(X_{\bar\eta})(K_0)_{\mathrm{tors}}\), and \(S_{\mathcal K}\) contains at least one strictly \(\Phi\)-periodic prime-to-\(p\) torsion class \([L_0\oplus L_0^{-1}]\) satisfying \(f_1^*(L_0^{\otimes2})=\pm f_2^*(L_0^{\otimes2})\) in \(J(W_g)\) for **every** \(g\in\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\).

## Part 2: Canonical Langton–Kodaira–Spencer identity (all \(p\ge2\), all \(g\ge2\))

Let \(k\) be an algebraically closed field of **any** characteristic \(p\ge2\), \(R=k[[t]]\), \(R'=k[[u]]\) with \(t=u^e\) (\(e\ge1\)), and \(\mathcal X_R/R\) a smooth projective curve of genus \(g\ge2\) with special fibre \(X_0\) and nonzero first-order Kodaira–Spencer class \(v_X(0)\in H^1(X_0,T_{X_0})\setminus\{0\}\). Fix an integer \(j\ge1\) and a rank-\(2\) vector bundle \(\mathcal E_{R'}\) on \(\mathcal X_{R'}^{(p^j)}\) such that:
* on \(X_0\), \(F_{\mathrm{rel},X_0}^{j*}\mathcal E_0\) admits a saturated line subbundle \(\mathcal L_0\subset F_{\mathrm{rel}}^{j*}\mathcal E_0\) with quotient \(\mathcal Q_0:=(F_{\mathrm{rel}}^{j*}\mathcal E_0)/\mathcal L_0\) whose Kodaira–Spencer map \(\mathrm{KS}_0:\mathcal L_0\to\mathcal Q_0\otimes\Omega^1_{X_0}\) is an isomorphism (hence \(\deg\mathcal L_0-\deg\mathcal Q_0=2g-2>0\) and \(\operatorname{Hom}(\mathcal L_0,\mathcal Q_0)\cong T_{X_0}\) canonically via \(\mathrm{KS}_0^{-1}\));
* \(\mathcal E_{R'}\bmod t\mathfrak m_{R'}\cong\mathrm{pr}_1^*\mathcal E_0\) is constant on \(\mathcal X_{R'}^{(p^j)}\bmod t\mathfrak m_{R'}\cong X_0^{(p^j)}\times_k R'/(t\mathfrak m_{R'})\) (automatically trivialized since \(p^j\ge2\)).

1. **Exact Langton limit at depth \(\widetilde\delta=1\).** Setting \(\mathcal V_{R'}:=F_{\mathrm{rel}}^{j*}\mathcal E_{R'}\) and iteratively applying Langton's elementary modification \(\mathcal V_{R'}^{(m+1)}:=\ker(\mathcal V_{R'}^{(m)}\twoheadrightarrow\mathcal Q_0)\) along the unique maximal destabilizing quotient \(\mathcal Q_0\), one has \(\mathcal V_0^{(m)}\cong\mathcal L_0\oplus\mathcal Q_0\) for all \(1\le m\le e-1\), and at exact step \(m=e\) (determinant \(t\)-valuation \(\widetilde\delta=1\)),
   \[
     \mathcal V_0^{(e)}\otimes\mathcal L_0^\vee \;\cong\; E_{v_X(0)}
   \]
   as non-split extensions of \(\mathcal O_{X_0}\) by \(T_{X_0}\) (up to sign). Whenever \(E_{v_X(0)}\) is semistable (automatic for all \(g=2\), and for every strongly semistable \(E_{v_X(0)}\) in any genus \(g\ge2\)), Langton's algorithm terminates at **exact depth \(\widetilde\delta=1\)** with special fibre \(\mathbf P(\mathcal V_0^{(e)})\cong\mathbf P(E_{v_X(0)})\).
2. **Distance ceiling at smooth strongly semistable points in \(\mathcal M_2\).** In the setting of Part 1 (odd \(p\ge3\), \(g=2\)), at every smooth closed point \(s_0\in S(k)\) where \(E_{v(s_0)}\) is strongly semistable, let \(j(n)\in\{1,\dots,n\}\) be the first unstable Frobenius pullback step of \(\mathcal Q_{n,0}\) on \(X_0^{(p^n)}\). Then for **every** \(n\ge M_{\mathrm{op}}(s_0)\), the \(t\)-adic distance \(\alpha(\mathcal P_n):=v_t(\mathcal P_n-\mathcal P_{n,0})\) satisfies
   \[
     \alpha(\mathcal P_n) \;\le\; p^{-j(n)} \;\le\; p^{-1},
   \]
   and every basepoint \(P_0\in\mathcal Op_1^{\mathrm{Zzz...}}(X_0)\) has exact vanishing order \(1\) in \(t\) under \(V_0(t,P_0)\).

## Part 3: Exact telescoping peeling theorem, exponential Langton-depth explosion, and non-contracted good-reduction exclusion in Regime 1B-jump (all \(p\ge5\))

Work in the Göpel \(V_4\) **Regime 1B-jump** setting (**Wall A**, \(p\ge5\), \(m=2\), \(d_1,d_2,d_3\ne0\)), assuming \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is noncompact (so \(\mathcal X_R/R\) factors through a smooth algebraic curve \(S_0/\mathbf F_{q_0}\) with smooth point \(s_0\in S_0(\mathbf F_{q'})\) and carries \((\mathcal O_N)_{N\ge1}\), \(Z_{\mathrm{cyc}}\), and \(M_{\mathrm{op}}=M_{\mathrm{op}}(s_0)\ge2\)). For each \(n\ge M_{\mathrm{op}}\) with \(n':=n-j(n)\ge1\), let \(\delta(n):=v_t(\det(\mathcal E_{n',R'}\hookrightarrow F_{\mathrm{rel}}^{j(n)*}\mathcal E_{n,R'}))\in\mathbf Q_{>0}\) denote the exact single-step Langton determinant \(t\)-valuation (normalized by \(\widetilde\delta(n):=\delta(n)/p^{n-j(n)}>0\)).

1. **Exact denominator-free affine telescoping expansion.** For every \(K'\ge M_{\mathrm{op}}\), let \(K'=n_0>n_1>\cdots>n_s\) be the Langton chain defined by \(n_{i+1}:=n_i-j(n_i)\) (\(0\le i\le s-1\)) with \(1\le n_s\le M_{\mathrm{op}}-1\), and put \(\Delta_0:=0\), \(\Delta_i:=\sum_{\ell=0}^{i-1}\delta(n_\ell)\). Descended to \(\mathcal Q_{R'}\), the local projective oper coordinates at \(\eta_{Q_0}\) satisfy the exact affine telescoping identity (with zero Möbius denominator)
   \[
     W^{(n_0)} \;=\; \sum_{i=0}^{s-1} t^{\Delta_i}\,\tilde u_i^{p^{n_{i+1}}} \;+\; t^{\Delta_s}\,W^{(n_s)},
   \]
   where every \(\tilde u_i\in\mathcal O_{\mathcal Q_{\bar R},\eta_{Q_0}}^\times\) and \(W^{(n_s)}\in\mathcal O_{\mathcal Q_{\bar R},\eta_{Q_0}}^\times\) reduces modulo \(\mathfrak m_{\bar R}\) to a smooth local projective coordinate of a dormant oper on \(Q_0\) (in particular in \(k(Q_0)\setminus k(Q_0)^p\) with differential regular and nowhere vanishing at \(R_1,R_2,R_3,R_4\)).
2. **Upper bound on \(j(n)\) and exponential single-step Langton-depth explosion.** For **every** \(x\in\ker(\mathcal A|_{K_0})\setminus U_Q\) and **every** Type-(b) horizontal component \(C_+\in\mathcal H_+(0)^{(b)}\) of \(W_{x,Q}^{(1)}\) (with inseparability degree \(a:=a_{C_+}\ge M_{\mathrm{op}}-1\ge1\) and uniform \(a\)-th-power approximation radius \(\lambda:=\lambda_{C_+}>0\)):
   * \(j(n)\le a_{C_+}\) for **every** integer \(n\ge a_{C_+}+M_{\mathrm{op}}\) (hence \(a_{C_+}\ge\limsup_{n\to\infty}j(n)\));
   * for **every** integer \(K'\ge a_{C_+}+M_{\mathrm{op}}\), there exists \(n\in[K'-a_{C_+}+1,K']\) such that
     \[
       \delta(n) \;\ge\; \frac{\min(\lambda_{C_+},1)}{a_{C_+}\,p^{a_{C_+}}}\cdot p^n,
       \qquad\text{equivalently}\qquad
       \widetilde\delta(n) \;\ge\; \frac{\min(\lambda_{C_+},1)}{a_{C_+}\,p^{a_{C_+}}}\cdot p^{j(n)} \;>\; 0.
     \]
3. **Good-reduction backward repulsion and exclusion of non-contracted good-reduction cycles.** Suppose \(\widetilde V^r:\widetilde Z_0^{(p^r)}\to\widetilde Z_0\) is separable (proved unconditionally in Part 4.2 below) and \(\widetilde Z_0,\dots,\widetilde Z_{r-1}\) admit smooth models \(\mathcal C_0,\dots,\mathcal C_{r-1}/\bar R\) on which \(\widetilde V_i:\mathcal C_i^{(p)}\to\mathcal C_{i+1}\) has **good reduction** (which holds **automatically** whenever \(g(\widetilde Z_0)\ge1\)—where Kodaira–Spencer vanishing forces \(\widetilde Z_0\) to be isotrivial—or whenever \(d=1\), via Lang's theorem on \(\mathrm{PGL}_2\)). Then:
   * every non-periodic backward orbit \(b_m=\widetilde{\mathcal P}_{n_0+mr}\in\mathcal C_i(\bar R)\) satisfies \(v_t(b_m-\bar b_m)=O(p^{-mr})\) as \(m\to\infty\);
   * if the classifying maps \(\iota_{Z_i}:\mathcal C_i\dashrightarrow\mathcal M_{\mathcal X_{\bar R}/\bar R}(\mathrm{PGL}_2,0)^{\mathrm{ss}}\) do **not** contract the special fibres \(C_0,\dots,C_{r-1}\), then \(\delta(n)=O(1)\) for all \(n\ge1\), directly contradicting Part 3.2. Thus in **Wall A**, either \(\widetilde V^r\) has **bad reduction** at \(s_0\) (forcing \(g(\widetilde Z_0)=0\) and \(2\le d\le p^r-1\)) or \(\iota_{Z_i}\) **contracts** special-fibre components in a good-reduction cycle (a phenomenon sharply realized in abstract \(3\)-dimensional dynamics over \(\mathbf F_p(t)\) by the \(r=3,d=1\) twisted cubic \((v^{-5},v^{-6},tv^6)\) at valuation triple \((\frac{5}{31},\frac{6}{31},\frac{25}{31})\) for \(p=5\)).

## Part 4: Göpel flat-bundle invariance, exact cusp singularity, and local-field monodromy rigidity in Regime 1B-jump (all \(p\ge5\))

Continue in the **Regime 1B-jump** setting of Part 3 (\(p\ge5\), \(m=2\), \(d_1,d_2,d_3\ne0\)), assuming \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is noncompact. Let \(\mathcal P_{\mathrm{flat},R}\in\mathcal M_{\mathcal X_R/R}(\mathrm{PGL}_2,0)^{\mathrm{st}}(R)\) be the smooth \(\Phi\)-fixed flat \(\mathrm{PGL}_2\)-bundle associated to the irreducible projective Göpel representation \(V_4\hookrightarrow\mathrm{PGL}_2(\mathbf F_p)\) (pulled back along the lifted Göpel \(V_4\)-cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\), globally defined over the level-\(2\) cover \(\widetilde S_0\to S_0\)).

1. **\(\Phi\)-dynamics at \(\mathcal P_{\mathrm{flat},R}\) and global invariance of \(\mathcal P_{\mathrm{flat}}\).**
   * The tangent space \(T_{\mathcal P_{\mathrm{flat},R}}\mathcal M_{\mathcal X_R/R}(\mathrm{PGL}_2,0)=H^1(\mathcal X_R,\operatorname{Ad}(\mathcal P_{\mathrm{flat},R}))=R e_1\oplus R e_2\oplus R e_3\) (\(e_i=\alpha_i\otimes H_i\), \(\alpha_i\in H^1(\mathcal E_{i,R},\mathcal O)\) a basis with \(F_{\mathrm{rel}}^*(\alpha_i^{(p)})=h_i(t)\alpha_i\)) diagonalizes \(dV_0(\mathbf 0)=\operatorname{diag}(h_1(t),h_2(t),h_3(t))\).
   * In smooth formal coordinates \((x_1,x_2,x_3)\) at \(\mathcal P_{\mathrm{flat},R}\) dual to \((e_1,e_2,e_3)\), the forward Kodaira–Spencer orbit \(P_k=(x_1^{(k)},x_2^{(k)},x_3^{(k)})\) has exact valuations
     \[
       v_t\bigl(x_1^{(k)}\bigr) \;=\; \frac{p+1}{p-1}\,p^k - \frac{2}{p-1},
       \qquad
       v_t\bigl(x_2^{(k)}\bigr) \;=\; v_t\bigl(x_3^{(k)}\bigr) \;=\; p^k
       \qquad (\forall\,k\ge0),
     \]
     hence \(P_k\to\mathcal P_{\mathrm{flat}}\) \(t\)-adically, forcing **\(\mathcal P_{\mathrm{flat}}\in Z_{\mathrm{cyc}}(K_0)\)** and therefore an actual isomorphism
     \[
       f_1^*\mathcal P_{\mathrm{flat}} \;\cong\; f_2^*\mathcal P_{\mathrm{flat}}
       \qquad\text{for EVERY }g\in\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}).
     \]
2. **Exact cusp singularity, canonical branch invariants, and separability of \(\widetilde V^r\).** Infinitely many \(P_k\) lift to a single periodic smooth branch \(q_\nu\in\widetilde Z_{\mathrm{cyc}}(K_0)\) over \(\mathcal P_{\mathrm{flat}}\) (period \(r'=m_{\mathrm{br}}r\ge r\) under \(\Phi\), after relabelling \(q_\nu\in\widetilde Z_0\)) with exact cusp multiplicity vector
   \[
     (m_1,m_2,m_3) \;=\; \ell\cdot\Bigl(\frac{p+1}{2},\;\frac{p-1}{2},\;\frac{p-1}{2}\Bigr)
     \qquad (\ell\in\mathbf Z_{\ge1}),
   \]
   exact canonical branch invariants (independent of local uniformizer \(s\) at \(q_\nu\))
   \[
     S_{\gamma_\nu} \;:=\; \frac{c_3}{c_2} \;=\; \zeta'\left(\frac{h_2}{h_3}\right)^{\frac{1}{p-1}},
     \qquad
     R_{\gamma_\nu} \;:=\; \frac{c_1^{\frac{p-1}{2}}}{c_2^{\frac{p+1}{2}}} \;=\; \zeta\,\frac{h_2^{\frac{p+1}{2(p-1)}}}{h_1^{\frac12}}
     \qquad (\zeta,\zeta'\in\mathbf F_{p^{r'}}^\times),
   \]
   and local degree \(p^{r'}\) for \(\Phi^{r'}\) at \(q_\nu\); in particular, \(\widetilde V^{r'}\) is **unramified at \(q_\nu^{(p^{r'})}\)**, forcing **\(\widetilde V^r:\widetilde Z_0^{(p^r)}\to\widetilde Z_0\) to be separable** of degree \(1\le d\le p^r-1\).
3. **Convergent pro-\(p\) monodromy along \(\gamma_\nu\) and local-field rigidity of \(\mathcal A(G)\).** Descending \(\pi^*\mathcal P(s)\) along \(Y_{\bar\eta}\to Q_{\bar\eta}\) yields an algebraic family \(\mathcal P_Q(s)\) on \(Q_{\bar\eta}\times U_Z\) extending across \(q_\nu\) as a formal \(\mathrm{SL}_2\)-bundle \(\mathcal P_Q(\tilde s)\) on \(Q_{\bar K}\times_{\bar K}\operatorname{Spec}\bar K[[\tilde s]]\) deforming \(\mathcal O_{Q_{\bar K}}^{\oplus2}\). Pulling back along the Deligne–Mumford–Knudsen semistable pro-\(p\) tower \(\mathcal Q^{(m)}/R_m\) of \(Q_{\bar K}\) yields a canonical continuous homomorphism \(\rho_{\tilde s}:U_Q\to\ker(\mathrm{SL}_2(K_0[[\tilde s]])\to\mathrm{SL}_2(K_0))\) with **strictly positive \(t\)-adic radius of convergence** (\(v_t(\tilde s)>C_1\)) such that:
   * for every \(x\in\ker(\mathcal A|_{K_0})\), the conjugating matrix \(A_x(\tilde s)\in\mathrm{PGL}_2(\bar K((\tilde s)))\) satisfies \(A_x(\tilde s)\equiv I_2\) identically, and
     \[
       \ker\bigl(\rho_{\tilde s}\big|_{U_Q}\bigr) \;=\; \ker\bigl(\mathcal A\big|_{U_Q}\bigr);
     \]
   * the trace series \(T_w(\tilde s):=\operatorname{tr}(\rho_{\tilde s}(w))\in K_0[[\tilde s]]\) satisfy \(T_w^{(p^{r'})}(\tilde s^{p^{r'}})=T_w(\Phi^{r'}(\tilde s))\) and \(T_w(\tilde s_k)=(\operatorname{tr}(\widetilde{\mathcal A}(w)))^{p^k}\) for all \(k\gg0\) along \(k\equiv k_0\pmod{r'}\) (where \(\widetilde{\mathcal A}:U_Q\to\mathrm{SL}_2(\mathcal O_{\mathbf C_t})\) is the unique \(\mathrm{SL}_2\)-lift of \(\mathcal A|_{U_Q}\));
   * **uniform congruence-valuation discreteness:** for **every** \(w\in U_Q\setminus\ker(\mathcal A)\),
     \[
       v_t\bigl(\mathcal A(w)-I_2\bigr) \;\in\; \frac{1}{m_2}\mathbf Z_{\ge1} \;=\; \frac{2}{\ell(p-1)}\mathbf Z_{\ge1};
     \]
   * **local-field monodromy rigidity:** writing \(2m_2=p^e m_0\) (\(p\nmid m_0\)), linearizing \(\Phi^{r'''}\) via \(y(\tilde s)\propto(T_{u_2}(\tilde s)-2)^{1/m_0}\) yields a single element \(\zeta_0\in\mathcal O_{\mathbf C_t}\) of exact valuation \(v_t(\zeta_0)=\frac{2}{p^e\ell(p-1)}\) and a finite multiple \(r'''\) of \(r'\) such that
     \[
       \operatorname{tr}\bigl(\widetilde{\mathcal A}(w)\bigr) \;\in\; \mathbf F_{p^{r'''}}[[\zeta_0]]
       \qquad\text{for EVERY }w\in U_Q,
     \]
     and consequently the **entire** global homomorphism \(\mathcal A:G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\to\mathrm{PGL}_2(\mathbf C_t)\) conjugates in \(\mathrm{PGL}_2(\mathbf C_t)\) into **\(\mathrm{PGL}_2(E_2)\)** for a single locally compact local field \(E_2=\mathbf F_{q_2}((\pi_2))\subset\mathbf C_t\) (\([E_2:\mathbf F_{p^{r'''}}((\zeta_0))]\le2\)), with \(\mathcal A(U_Q)\subseteq\mathrm{PGL}_2(\mathcal O_{E_2})\).

[Proof](../../Proofs/actions/frobenius_invariant_moduli_curves_langton_peeling_explosion_and_local_field_monodromy_rigidity_in_regime_1b_jump.md).
