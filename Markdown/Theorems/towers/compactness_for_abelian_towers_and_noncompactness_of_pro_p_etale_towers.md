# Compactness for abelian towers and noncompactness of pro-\(p\) étale towers

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field \(k\) of characteristic \(p\ge0\). Inside a fixed separable closure of \(k(X)\), write \(M_X^{\mathrm{ab}}\) for the compositum of all finite abelian Galois étale extensions of \(k(X)\), and for any set of primes \(S\) write \(M_X^{\mathrm{ab},S}\subset M_X^{\mathrm{ab}}\) (respectively \(M_X^S\)) for the compositum of all finite abelian Galois (respectively all finite Galois) étale extensions of \(k(X)\) whose Galois groups have all prime divisors in \(S\). Equip \(\operatorname{Aut}_k(M_X^{\mathrm{ab}})\), \(\operatorname{Aut}_k(M_X^{\mathrm{ab},S})\), and \(\operatorname{Aut}_k(M_X^S)\) with the topology of pointwise convergence on the discrete field, making the corresponding deck group \(U=\operatorname{Gal}(M/k(X))\) a compact open subgroup.

## Universal compactness for abelian towers and \(p\)-rank at most one

1. **Fixed prime support (all \(g\ge2\), all characteristics).** For **every** finite set of primes \(S\), the group \(\operatorname{Aut}_k(M_X^{\mathrm{ab},S})\) is **compact**: there is an effective constant \(D=D(g,p,S)\) such that every \(\gamma\in\operatorname{Aut}_k(M_X^{\mathrm{ab},S})\) satisfies
   \[
     [U : U\cap\gamma U\gamma^{-1}] \ \le\ D!.
   \]
   In particular, in characteristic \(p>0\), **every** curve \(X/k\) with \(p\)-rank \(\gamma_X\le1\) satisfies \(M_X^{\{p\}}=M_X^{\mathrm{ab},\{p\}}\) and has **compact** pro-\(p\) symmetry group \(\operatorname{Aut}_k(M_X^{\{p\}})\) (including the infinite \(\mathbf Z_p\)-tower when \(\gamma_X=1\)).

2. **Full abelian tower and bi-Galois rigidity.** Assume either \(p=0\), or \(p>12(g-1)\), or \((g=2,\ p\ge5)\). Then the symmetry group \(\operatorname{Aut}_k(M_X^{\mathrm{ab}})\) of the **full** abelian étale tower (all primes simultaneously) is **unconditionally compact** over \(k\) (in particular over \(k=\overline{\mathbf F}_p\)), with \([U:U\cap\gamma U\gamma^{-1}]\le L(g,p)!\) where \(L(g,p)\) is the effective orbifold degree bound of [tameness and Hurwitz bounds](tame_orbifold_hurwitz_bound_in_large_characteristic.md) and [char-5 genus-two bounds](genus_two_orbifold_bound_characteristic_five.md).

   More sharply, in **any** characteristic \(p\ge0\):
   * if \(X\) admits no nontrivial representable finite étale [effective orbifold](../../Definitions/orbifolds.md) atlas, then \(\operatorname{Aut}_k(M_X^{\mathrm{ab}})=\pi_1(X)^{\mathrm{ab}}\) and every connected **bi-Galois** finite étale span \(X\leftarrow Z\to Y\) (not necessarily abelian) forces \(Y\) to be a finite étale cover of \(X\) (so \(Y\cong_k X\) when \(g(Y)=g\));
   * if \(X\) is hyperelliptic and its only nontrivial effective orbifold atlas is \(X\to[X/\langle\iota\rangle]\), then \([\operatorname{Aut}_k(M_X^{\mathrm{ab}}):\pi_1(X)^{\mathrm{ab}}]=2\) and every connected bi-Galois finite étale span \(X\leftarrow Z\to Y\) with \(g(Y)=g\) forces \(Y\cong_k X\).

## Noncompactness of \(\operatorname{Aut}_k(M_X^{\{p\}})\) in every characteristic \(p\ge2\)

3. **Explicit ordinary curves with noncompact pure pro-\(p\) symmetry group.** Let \(k\) be an algebraically closed field of **any** prime characteristic \(p\ge2\). Choose a primitive \((2p+1)\)-th root of unity \(z\in\overline{\mathbf F}_p^\times\subset k^\times\), set
   \[
     d := (z-1)^{1/p},\qquad c := d^p - d \in k^\times,\qquad c' := zc,
   \]
   and consider the smooth projective connected **ordinary** curves of genus \(g=p(p-1)\ge2\) and \(p\)-rank \(\gamma=p(p-1)\) (defined over \(\mathbf F_{p^{\operatorname{ord}_{2p+1}(p)}}\)):
   \[
     X_c :\ y^p - y = c\!\left(x + \frac{1}{x^p - x}\right),\qquad
     X_{c'} :\ v^p - v = c'\!\left(t + \frac{1}{t^p - t}\right).
   \]
   * **Shared degree-\(p\) étale cover:** \(X_c\) and \(X_{c'}\) share the connected degree-\(p\) cyclic étale cover \(C\) defined over \(k(u)\) by \(x^p-x=cu\), \(t^p-t=c'u\), \(w^p-w=u^{-1}-cd^p u\), so \(M_{X_c}^{\{p\}}=M_C^{\{p\}}=M_{X_{c'}}^{\{p\}}\). (For \(p=2\), \(X_c\) is an ordinary genus-\(2\) curve over \(\mathbf F_{16}\) with \(X_{c'}=X_c^{(4)}\not\cong_k X_c\) and \(C\) of genus \(3\).)
   * **Disjoint \(\mathrm{PGL}_2(\mathbf F_p)\)-quotients:** the elementary abelian finite étale \((\mathbf Z/p\mathbf Z)^p\)-covers \(Y_c\to X_c\) and \(Y_{c'}\to X_{c'}\) defined by \(y_\infty^p-y_\infty=cx\), \(y_a^p-y_a=c/(x-a)\) (\(a\in\mathbf F_p\)) carry lifted \(\mathrm{PGL}_2(\mathbf F_p)\)-actions with invariant subfields \(k(F_p(s_1))\) and \(k(F_p(\lambda s_1))\) inside \(k(s_1)\subset k(C)\), where \(s_1=(cu)^{p-1}\), \(\lambda=z^{p-1}\ne1\), and \(F_p(s)=(s+1)^{p+1}/s^p\). These subfields satisfy
     \[
       k\bigl(F_p(s_1)\bigr)\cap k\bigl(F_p(\lambda s_1)\bigr) = k.
     \]
   * **Noncompactness and coreless pure pro-\(p\) self-spans:** consequently, \(\operatorname{Aut}_k(M_{X_c}^{\{p\}})\) is **noncompact**, and \(X_c\) admits **infinitely many** pairwise non-isomorphic normalized **coreless** bi-étale self-spans \(X_c\xleftarrow{f}Z\xrightarrow{g}X_c\) whose monodromy groups on **both** legs are finite \(p\)-groups, all preserving the \((p+1)\)-point matched clump \(S_{X_c}\subset X_c(k)\) lying over \(\mathbf P^1(\mathbf F_p)\subset\mathbf P^1_x\).
   * **Finitely many partners of every genus does not force compactness:** by [primary confluence](confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md) and [partner finiteness](bounded_atlas_partner_finiteness.md), every curve in the pure pro-\(p\) common-cover class of \(X_c\) admits a finite étale \(p\)-group atlas to the single terminal \(p\)-orbifold \(M_p(X_c)\), so for **every** genus \(h\ge2\) there are only **finitely many** isomorphism classes of genus-\(h\) curves sharing a pure pro-\(p\) étale cover with \(X_c\) (exactly \(3\) for \(p=2,h=2\))—yet \(\operatorname{Aut}_k(M_{X_c}^{\{p\}})\) is noncompact.

4. **Infinitely many noncompact pro-\(p\) classes with \(p\)-rank ratios tending to zero.** In every characteristic \(p\ge2\), the normalized \(p\)-rank ratio \((\gamma_X-1)/(g_X-1)\) is invariant under pure pro-\(p\) étale equivalence. Applying [wild Artin–Schreier clump branching](wild_branching_along_a_clump_preserves_noncompactness.md) of increasing conductor jumps \(m\ge1\) (\(p\nmid m\)) to a clumped coreless pure pro-\(p\) self-span of \(X_c\) over \(\overline{\mathbf F}_p\) produces **infinitely many** pairwise distinct pure pro-\(p\) common-cover classes of curves over \(\overline{\mathbf F}_p\) with \((\gamma-1)/(g-1)\to0^+\), **every** one of which has **noncompact** pure pro-\(p\) symmetry group \(\operatorname{Aut}_{\overline{\mathbf F}_p}(M^{\{p\}})\).

## Universal pro-\(p\) partner rigidity for \(p>2g+1\)

5. **Sharp characteristic threshold for \(M_p(X)=X\).** Let \(k\) be an algebraically closed field of characteristic \(p>0\), let \(g\ge2\), and assume \(p>2g+1\) (or \(g=2\), \(p=5\), and \(X\not\cong_k B:\,y^2=x^5-x\); the threshold \(p>2g+1\) is sharp, attained at \(p=2g+1\) by \(y^p-y=x^2\)). Then **every** smooth projective connected curve \(X/k\) of genus \(g\) satisfies \(M_p(X)=X\). Consequently:
   * Every hyperbolic curve \(Y/k\) sharing a connected finite étale cover with \(X\) whose monodromy groups on both legs are finite \(p\)-groups is itself a finite étale \(p\)-group-monodromy cover of \(X\).
   * **Universal pro-\(p\) partner rigidity across all of \(\mathcal M_g(k)\):** two genus-\(g\) curves \(X,Y\in\mathcal M_g(k)\) share a pure pro-\(p\) finite étale cover (even non-Galois or coreless) if and only if \(X\cong_k Y\). In particular, over \(k=\overline{\mathbf F}_p\), every \(X\in\mathcal M_g(\overline{\mathbf F}_p)\) with \(X\not\cong_k X^{(p)}\) satisfies \(X\not\sim_{\mathrm{pro}\text{-}p} X^{(p)}\) (contrast Part 3 for \(p\le 2g+1\)).
   * **Free \(p\)-actions and Hurwitz bound on arbitrary pure pro-\(p\) covers:** for **every** connected finite étale cover \(Z\to X\) with finite \(p\)-group monodromy (Galois or non-Galois, of arbitrary degree), every \(p\)-subgroup \(Q\le\operatorname{Aut}_k(Z)\) acts **freely** on \(Z\) with \(Z/Q\to X\) finite étale of \(p\)-group monodromy, and hence \(|\operatorname{Aut}_k(Z)|\le 84(g(Z)-1)\).

[Proof](../../Proofs/towers/compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md)
