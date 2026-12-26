# Compactness and rigidity of bounded pro-\(p\) and mixed pro-nilpotent towers

Let \(k\) be an algebraically closed field of prime characteristic \(p>0\), and let \(X,Y\) be smooth projective connected curves over \(k\) of genera \(g_X,g_Y\ge2\) and \(p\)-ranks \(\gamma_X,\gamma_Y\). Fix an algebraic closure \(\Omega\) containing the function fields in comparison. For integers \(d,c\ge1\) and a set of primes \(S\), write \(M_X^{\mathrm{solv},d,\{p\}}\), \(M_X^{\mathrm{nilp},c,\{p\}}\), and \(M_X^{\mathrm{nilp},S}\) for the maximal unramified Galois extensions of \(k(X)\) whose finite Galois quotients are respectively \(p\)-groups of derived length at most \(d\), \(p\)-groups of nilpotency class at most \(c\), and nilpotent \(S\)-groups (with \(M_X^{\mathrm{solv},0,\{p\}}:=k(X)\)). Together with [rigidity of bounded solvable and nilpotent towers](rigidity_of_bounded_solvable_and_nilpotent_towers_and_noncompactness_of_pro_ell_towers.md), this completes the compactness and rigidity classification across every prime set \(S\) and every characteristic \(p\ge0\).

## Rational \(\mathbf Q_p\)-cohomology inclusion and hyperbolic quotients

1. **\(p\)-rank lower bound on the common subfield.** Let \(f:Z\to X\) be a finite morphism (possibly ramified or inseparable) and \(h:Z\to Y\) a finite separable morphism of smooth projective connected curves over \(k\) with \(k(Z)=f^*k(X)\cdot h^*k(Y)\). If
   \[
     f^*H^1_{\mathrm{\acute{e}t}}(X,\mathbf Q_p)\ \subseteq\ h^*H^1_{\mathrm{\acute{e}t}}(Y,\mathbf Q_p)
     \qquad\text{inside } H^1_{\mathrm{\acute{e}t}}(Z,\mathbf Q_p),
   \]
   and \(\gamma_X\ge1\), then there exists a smooth projective connected curve \(C\) with \(k(C)\subseteq f^*k(X)\cap h^*k(Y)\) satisfying
   \[
     g(C)\ \ge\ \gamma(C)\ \ge\ \gamma_X.
   \]
   In particular:
   * whenever \(\gamma_X\ge2\), the curve \(C\) is hyperbolic (\(g(C)\ge2\)) and the separable degree of \(X\to C\) is at most \(\lfloor(g_X-1)/(\gamma_X-1)\rfloor\);
   * whenever \(\gamma_X>\frac{g_X+1}{2}\) (equivalently \(\frac{\gamma_X-1}{g_X-1}>\frac12\), in particular whenever \(X\) is **ordinary**), one has \(\deg(h)=1\) and \(f^*k(X)\subseteq h^*k(Y)\).

## Bounded solvable and bounded nilpotent pure pro-\(p\) towers

2. **Unconditional compactness, hyperbolic quotients, and sharp rigidity thresholds.** Let \(\mathcal V\) be either \((\mathrm{solv},d,\{p\})\) (\(d\ge1\)) or \((\mathrm{nilp},c,\{p\})\) (\(c\ge1\)).
   * **Unconditional compactness (all \(g_X\ge2\), all \(\gamma_X\ge0\)).** The symmetry group \(\operatorname{Aut}_k(M_X^{\mathcal V})\) is **unconditionally compact** for every smooth projective connected curve \(X/k\) of genus \(g_X\ge2\) and every \(p\)-rank \(\gamma_X\ge0\).
   * **Hyperbolic common quotients (\(\gamma_X\ge2\)).** Whenever \(\gamma_X\ge2\) and \(M_X^{\mathcal V}\subseteq M_Y^{\mathcal V}\) inside \(\Omega\), there exists a smooth projective connected curve \(C\) with \(k(C)\subseteq k(X)\cap k(Y)\) and \(g(C)\ge\gamma(C)\ge\gamma_X\ge2\) (and when \(k(X)\cdot k(Y)/k(X)\) is separable, both \(k(X)/k(C)\) and \(k(Y)/k(C)\) may be taken separable).
   * **Exact isomorphism and automorphism rigidity above the Sylow threshold \(\frac{\gamma_X-1}{g_X-1}>\frac{1}{p+1}\).** Whenever
     \[
       \frac{\gamma_X-1}{g_X-1}\ >\ \frac{1}{p+1}
     \]
     (which automatically implies \(\gamma_X\ge2\), holds for **every** curve with \(\gamma_X\ge2\) when \(p\ge g_X-1\), and holds for **every ordinary curve** of genus \(g_X\ge2\) in every characteristic \(p\ge2\)):
     1. \(M_X^{\mathcal V}\cong_k M_Y^{\mathcal V}\) if and only if \(X\cong_k Y\);
     2. every \(\gamma\in\operatorname{Aut}_k(M_X^{\mathcal V})\) stabilizes \(k(X)\), giving a short exact sequence
        \[
          1\longrightarrow\operatorname{Gal}\bigl(M_X^{\mathcal V}/k(X)\bigr)\longrightarrow\operatorname{Aut}_k\bigl(M_X^{\mathcal V}\bigr)\longrightarrow\operatorname{Aut}_k\bigl(k(X)\bigr)\longrightarrow1,
        \]
        so \(\operatorname{Aut}_k(M_X^{\mathcal V})\) is compact of exact index \(|\operatorname{Aut}_k(X)|\) over \(\operatorname{Gal}(M_X^{\mathcal V}/k(X))\).
   * **Exact domination rigidity above half-ordinary \(p\)-rank \(\gamma_X>\frac{g_X+1}{2}\).** Whenever \(\gamma_X>\frac{g_X+1}{2}\) (equivalently \(\frac{\gamma_X-1}{g_X-1}>\frac12\), in particular for every ordinary curve), one has \(M_X^{\mathcal V}\subseteq M_Y^{\mathcal V}\) inside \(\Omega\) if and only if \(k(X)\subseteq k(Y)\).
   * **Failure of domination and isomorphism rigidity at \(\gamma_X=1\).** For every curve \(X_2/k\) of genus \(g\ge2\) with \(\gamma_{X_2}=1\) and its unique degree-\(p\) cover \(X_1\to X_2\), one has \(\gamma_{X_1}=1\) and \(M_{X_1}^{\mathcal V}=M_{X_2}^{\mathcal V}=M_{X_2}^{\{p\}}\) for all \(d,c\ge1\), yet \(g(X_1)=1+p(g-1)>g\), so \(X_1\not\cong_k X_2\) and \(k(X_1)\not\subseteq k(X_2)\).

## Mixed two-prime pro-nilpotent towers \(M_X^{\mathrm{nilp},\{p,q\}}\)

3. **Compactness for \(\gamma_X\ge1\) and exact rigidity above half-ordinary \(p\)-rank.** Fix any prime \(q\ne p\) and put \(S=\{p,q\}\).
   * **Compactness for all positive \(p\)-ranks (\(\gamma_X\ge1\)).** For every curve \(X/k\) of genus \(g_X\ge2\) with \(\gamma_X\ge1\), every \(\gamma\in\operatorname{Aut}_k(M_X^{\mathrm{nilp},\{p,q\}})\) gives a cored common self-cover (containing a common subfield of genus at least \(\gamma_X\ge1\)), and \(\operatorname{Aut}_k(M_X^{\mathrm{nilp},\{p,q\}})\) is **unconditionally compact**. (At \(\gamma_X=0\), \(M_X^{\mathrm{nilp},\{p,q\}}=M_X^{\{q\}}\) reduces to the pure pro-\(q\) tower.)
   * **Hyperbolic quotients and exact rigidity.** Whenever \(\gamma_X\ge2\) and \(M_X^{\mathrm{nilp},\{p,q\}}\subseteq M_Y^{\mathrm{nilp},\{p,q\}}\) inside \(\Omega\), there exists a smooth projective connected curve \(C\) with \(k(C)\subseteq k(X)\cap k(Y)\) and \(g(C)\ge\gamma(C)\ge\gamma_X\ge2\). Whenever \(\gamma_X>\frac{g_X+1}{2}\) (in particular for every ordinary curve of genus \(g_X\ge2\)), exact domination rigidity (\(M_X^{\mathrm{nilp},\{p,q\}}\subseteq M_Y^{\mathrm{nilp},\{p,q\}}\iff k(X)\subseteq k(Y)\)), isomorphism rigidity (\(M_X^{\mathrm{nilp},\{p,q\}}\cong_k M_Y^{\mathrm{nilp},\{p,q\}}\iff X\cong_k Y\)), and exact automorphism rigidity
     \[
       1\longrightarrow\operatorname{Gal}\bigl(M_X^{\mathrm{nilp},\{p,q\}}/k(X)\bigr)\longrightarrow\operatorname{Aut}_k\bigl(M_X^{\mathrm{nilp},\{p,q\}}\bigr)\longrightarrow\operatorname{Aut}_k\bigl(k(X)\bigr)\longrightarrow1
     \]
     hold unconditionally.

[Proof](../../Proofs/towers/compactness_and_rigidity_of_bounded_pro_p_and_mixed_pro_nilpotent_towers.md).
