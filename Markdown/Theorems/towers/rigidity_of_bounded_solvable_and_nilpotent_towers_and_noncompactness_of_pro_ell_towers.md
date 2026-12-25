# Rigidity of bounded solvable and nilpotent towers and noncompactness of pro-\(\ell\) towers

Let \(k\) be an algebraically closed field of characteristic \(p\ge0\), and let \(X,Y\) be smooth projective connected curves over \(k\) of genera \(g_X,g_Y\ge2\). For a nonempty set of primes \(S\) and integers \(d,c\ge1\), inside a fixed algebraic closure \(\Omega\) of transcendence degree \(1\) over \(k\) containing \(k(X)\), define the following subfields of the separable closure \(k(X)^{\mathrm{sep}}\subset\Omega\):

* \(M_X^{\mathrm{solv},d,S}\): the compositum of the function fields of all Galois covers of \(X\) whose Galois groups are solvable \(S\)-groups of derived length at most \(d\) (so \(d=1\) is the abelian \(S\)-tower \(M_X^{\mathrm{ab},S}\) and \(d=2\) is the metabelian \(S\)-tower \(M_X^{\mathrm{metab},S}\));
* \(M_X^{\mathrm{nilp},c,S}\): the compositum of the function fields of all Galois covers of \(X\) whose Galois groups are nilpotent \(S\)-groups of nilpotency class at most \(c\);
* \(M_X^{\mathrm{nilp},S}\): the compositum of the function fields of all Galois covers of \(X\) whose Galois groups are nilpotent \(S\)-groups (equivalently the compositum of \(M_X^{\{\ell\}}\) over all \(\ell\in S\));
* \(M_X^{\mathrm{solv},S}\) and \(M_X^S\): the composita of the function fields of all Galois covers of \(X\) whose Galois groups are respectively solvable \(S\)-groups or arbitrary \(S\)-groups (with \(M_X^{(p')}:=M_X^{S}\) for \(S=\{q\text{ prime}:q\ne p\}\)).

Equip each automorphism group \(\operatorname{Aut}_k(M)\) with the topology of pointwise convergence on the discrete field \(M\), making the deck group \(U=\operatorname{Gal}(M/k(X))\) a compact open subgroup.

## Rational \(H^1\)-inclusion forces direct domination

1. **General morphism rigidity from one invertible prime.** Let \(f:Z\to X\) be any finite morphism (possibly ramified or inseparable) and let \(h:Z\to Y\) be any finite separable morphism of smooth projective connected curves over \(k\) with \(g_X\ge2\), such that \(k(Z)=f^*k(X)\cdot h^*k(Y)\). If there exists a single prime \(q\ne p\) for which
   \[
     f^*H^1_{\mathrm{\acute{e}t}}(X,\mathbf Q_q) \;\subseteq\; h^*H^1_{\mathrm{\acute{e}t}}(Y,\mathbf Q_q)
     \qquad\text{inside } H^1_{\mathrm{\acute{e}t}}(Z,\mathbf Q_q),
   \]
   then \(\deg(h)=1\), so \(f^*k(X)\subseteq h^*k(Y)\) and \(f\circ h^{-1}:Y\to X\) is a finite morphism. In particular, if both \(f\) and \(h\) are separable and \(f^*H^1_{\mathrm{\acute{e}t}}(X,\mathbf Q_q)=h^*H^1_{\mathrm{\acute{e}t}}(Y,\mathbf Q_q)\), then \(\deg(f)=\deg(h)=1\) and \(h\circ f^{-1}:X\xrightarrow{\sim}Y\) is an isomorphism.

## Unconditional exact rigidity for bounded solvable, bounded nilpotent, and multi-prime pro-nilpotent towers

2. **Exact reconstruction and universal compactness (all \(g\ge2\), all characteristics \(p\ge0\)).** Let \(\mathcal V\) be any of the following classes of finite groups:
   * solvable \(S\)-groups of derived length at most \(d\) (\(d\ge1\)), where \(S\) contains at least one prime \(q\ne p\);
   * nilpotent \(S\)-groups of nilpotency class at most \(c\) (\(c\ge1\)), where \(S\) contains at least one prime \(q\ne p\);
   * all nilpotent \(S\)-groups, where \(S\) contains at least **two** distinct primes different from \(p\) (in particular, the full pro-nilpotent tower \(M_X^{\mathrm{nilp}}\) and prime-to-\(p\) pro-nilpotent tower \(M_X^{\mathrm{nilp},(p')}\)).

   Then with **no** hypothesis on \(p\), \(g_X\), \(g_Y\), or the orbifold atlases of \(X\) and \(Y\):
   * **Domination rigidity:** Inside \(\Omega\) containing both \(k(X)\) and \(k(Y)\),
     \[
       M_X^{\mathcal V}\subseteq M_Y^{\mathcal V} \iff k(X)\subseteq k(Y).
     \]
   * **Isomorphism rigidity:** There exists a \(k\)-isomorphism \(M_X^{\mathcal V}\cong_k M_Y^{\mathcal V}\) if and only if \(X\cong_k Y\).
   * **Exact symmetry group and unconditional compactness:** Every \(\gamma\in\operatorname{Aut}_k(M_X^{\mathcal V})\) preserves \(k(X)\), giving a short exact sequence
     \[
       1 \longrightarrow \operatorname{Gal}\bigl(M_X^{\mathcal V}/k(X)\bigr) \longrightarrow \operatorname{Aut}_k\bigl(M_X^{\mathcal V}\bigr) \longrightarrow \operatorname{Aut}_k\bigl(k(X)\bigr) \longrightarrow 1.
     \]
     In particular, \(\operatorname{Aut}_k(M_X^{\mathcal V})\) is **compact** of exact index \(|\operatorname{Aut}_k(X)|\) over \(\operatorname{Gal}(M_X^{\mathcal V}/k(X))\) for every curve \(X/k\) of genus \(g\ge2\) in every characteristic \(p\ge0\).

## Good-reduction specialization of prime-to-\(p\) tower symmetries

3. **Faithful specialization embedding.** Let \(R\) be a complete discrete valuation ring with algebraically closed residue field \(k\) of characteristic \(p>0\), fraction field \(K\), and algebraic closure \(\bar K\). Let \(\mathcal X/R\) be a smooth projective connected curve of genus \(g\ge2\), with geometric generic fibre \(X_{\bar K}\) and special fibre \(X_s\). Let \(\mathcal C\) be any nonempty pseudovariety of finite groups of order prime to \(p\) (closed under subgroups, quotients, and finite direct products). Then there is a canonical continuous injective homomorphism
   \[
     \mathrm{sp}_*:\operatorname{Aut}_{\bar K}\bigl(M_{X_{\bar K}}^{\mathcal C}\bigr)
     \;\hookrightarrow\;
     \operatorname{Aut}_k\bigl(M_{X_s}^{\mathcal C}\bigr)
   \]
   whose image is an open-and-closed subgroup, which induces a topological isomorphism \(\operatorname{Gal}(M_{X_{\bar K}}^{\mathcal C}/\bar K(X_{\bar K}))\xrightarrow{\sim}\operatorname{Gal}(M_{X_s}^{\mathcal C}/k(X_s))\) on compact open deck groups, and which preserves normalized common self-cover bidegrees, monodromy groups, and corelessness. In particular, noncompactness of \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}}^{\mathcal C})\) implies noncompactness of \(\operatorname{Aut}_k(M_{X_s}^{\mathcal C})\).

## Sharpness: universal noncompactness of pure pro-\(\ell\), pro-solvable, and prime-to-\(p\) towers

4. **Noncompact pure pro-\(\ell\) towers for every prime \(\ell\ge2\) and every characteristic \(p\ge0\).** For **every** prime \(\ell\ge2\) and **every** characteristic \(p\ge0\), there exists a smooth projective connected curve \(X\) of genus \(g\ge2\) over \(\overline{\mathbf Q}\) (when \(p=0\)) or over \(\overline{\mathbf F}_p\) (when \(p>0\)) admitting infinitely many pairwise non-isomorphic normalized **coreless** common self-covers whose monodromy groups on both legs are finite \(\ell\)-groups, so that \(\operatorname{Aut}_k(M_X^{\{\ell\}})\) is **noncompact** (over any algebraically closed field \(k\) of characteristic \(p\)).

   More explicitly, whenever \(\ell\ne p\), let \(D/\mathbf Q\) be the indefinite division quaternion algebra ramified precisely at two distinct primes \(q_1,q_2\notin\{\ell,p\}\) with \(q_1\equiv q_2\equiv3\pmod4\), let \(r\ge7\) be a prime outside \(\{\ell,p,q_1,q_2\}\) with \(r\equiv3\pmod4\) and \(\left(\frac{\ell}{r}\right)=1\), and let \(X\) be a geometric connected component (over \(\overline{\mathbf Q}\) if \(p=0\), or the special fibre over \(\overline{\mathbf F}_p\) of its smooth projective PEL integral model over \(W(\overline{\mathbf F}_p)\) if \(p>0\)) of the Shimura curve \(\mathcal M_K\) of neat pro-\(\ell\) Iwahori level \(K=K_\ell^+\times(\mathbf Z_r^\times)^2(1+rM_2(\mathbf Z_r))\times\prod_{v\notin\{\ell,r\}}\mathcal O_{D,v}^\times\). Then \(X\) carries a **coreless** common self-cover of degree \(\ell^2\) on both legs whose monodromy groups are finite \(\ell\)-groups of order \(\ell^4\) (for odd \(\ell\)) or \(8\) (isomorphic to \(D_4\), for \(\ell=2\)), and consequently:
   * \(\operatorname{Aut}_k(M_X^{\{\ell\}})\) is noncompact;
   * for **every** nonempty set of primes \(S\) and every characteristic \(p\ge0\), there exist curves \(X\) over \(\overline{\mathbf Q}\) (\(p=0\)) or \(\overline{\mathbf F}_p\) (\(p>0\)) for which \(\operatorname{Aut}_k(M_X^{\mathrm{solv},S})\) and \(\operatorname{Aut}_k(M_X^S)\) are **noncompact**; in particular \(\operatorname{Aut}_k(M_X^{\mathrm{solv}})\) and \(\operatorname{Aut}_k(M_X^{(p')})\) are noncompact in every characteristic \(p\ge0\).

[Proof](../../Proofs/towers/rigidity_of_bounded_solvable_and_nilpotent_towers_and_noncompactness_of_pro_ell_towers.md) · [Compactness for abelian towers and noncompactness of pro-\(p\) towers](compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md) · [Jacobian intersections](field_intersection_and_the_relative_prym.md)
