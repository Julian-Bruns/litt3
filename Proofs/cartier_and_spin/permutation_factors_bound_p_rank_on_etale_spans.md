# Proof of the permutation-factor bounds

Write \(\mathcal E=\mathcal L\otimes_{\mathbf F_p}\mathcal O_X\) for the vector bundle associated to an étale local system. It has degree zero because a finite étale trivialization pulls it back to a trivial bundle. The trivialization can be taken connected and Galois, so its global regular functions are \(k\). Descent of constant sections gives \(h^0(\mathcal E)=\dim_{\mathbf F_p}H^0_{\mathrm{et}}(X,\mathcal L)\).

In an étale trivialization the map \(F-1\) on \(\mathcal E\) is coordinatewise Artin–Schreier. It therefore gives an exact sequence of étale sheaves
\[
 0\longrightarrow\mathcal L\longrightarrow\mathcal E
 \xrightarrow{F-1}\mathcal E\longrightarrow0 .
\]
On each coherent cohomology space, the induced \(F-1\) is a surjective additive map. Its derivative is minus the identity, so its image is an open subgroup of the connected vector group. The Frobenius-fixed subspace has \(\mathbf F_p\)-dimension at most the dimension of that vector space over \(k\). Indeed, a shortest \(k\)-linear dependence among \(\mathbf F_p\)-independent fixed vectors can be normalized to have one coefficient equal to one. Subtracting its Frobenius image forces every coefficient to lie in \(\mathbf F_p\).

It follows that \(H^i_{\mathrm{et}}(X,\mathcal L)=0\) for \(i\ge2\) and that \(\dim_{\mathbf F_p}H^1_{\mathrm{et}}(X,\mathcal L)\le h^1(\mathcal E)\). Riemann–Roch gives
\[
 h^1(\mathcal E)=\operatorname{rk}(\mathcal L)(g_X-1)+h^0(\mathcal E).
\]
This proves \(a_X(\mathcal L)\ge0\). A nontrivial simple \(\mathcal L\) has zero invariants, giving \(b_X(\mathcal L)\ge0\). The long exact sequence in étale cohomology proves additivity of \(b_X\), and rank additivity gives the same for \(a_X\). For the constant rank-one system these two functions have values \(\gamma_X-1\) and \(\delta_X\), respectively.

For a finite étale \(f:Z\to X\), pushforward on étale sheaves is exact because étale locally \(f\) is a finite disjoint union of identity maps. Leray identifies cohomology on \(Z\) with cohomology of the pushforward on \(X\). Also
\(\operatorname{rk}(f_*\mathcal L)(g_X-1)=\operatorname{rk}(\mathcal L)(g_Z-1)\)
by étale Riemann–Hurwitz. Thus both functions commute with pushforward as stated. In particular \(f_*\mathbf F_p\) has values \(\gamma_Z-1\) and \(\delta_Z\). Additivity over its composition factors gives both inequalities, since all the residual simple contributions are nonnegative. It also gives the assertion about relations between permutation classes on intermediate covers.

## Counting the trivial factors

For the geometric fibre \(S\) of \(f\), use the constant submodule \(\mathbf F_p\mathbf 1\) of \(\mathbf F_p[S]\) and its augmentation map to \(\mathbf F_p\). If \(p\mid |S|\), the constant submodule is contained in the augmentation kernel, yielding two trivial factors. For \(p\)-group monodromy all simple factors are trivial, so the two formulas are exact.

If \(G=P\rtimes Q\) as in the statement, every simple \(\mathbf F_p[G]\)-module is trivial on \(P\). Indeed a nonzero module for a finite \(p\)-group in characteristic \(p\) has nonzero \(P\)-invariants, and normality makes this space \(G\)-invariant. Taking \(Q\)-invariants is exact by averaging. A simple \(G\)-module contributes one invariant precisely when it is trivial and zero otherwise. Hence \(t_f=\dim\mathbf F_p[S]^Q\), which counts the orbits. This establishes the claimed lower bound by their maximum size \(|Q|\).

More precisely, restriction along \(Q\subseteq G\) and inflation along \(G\to Q\) induce inverse maps on Grothendieck groups. The simple classes form bases, and every simple for \(G\) is inflated from \(Q\). The restriction of \(\mathbf F_p[S]\) decomposes as the direct sum of the orbit modules \(\mathbf F_p[Q/Q_s]\). Inflated to \(G\), these modules give the permutation systems for \(W/Q_s\to X\). This proves the claimed orbit sums. For coefficients, tensor the equality of classes with \(\mathcal L\), use the projection formula on each finite étale map, and apply pushforward compatibility. If \(G\) is a \(p\)-group, all orbit systems on \(X\) in the sum are the constant system and their number is \(\deg f\).

## Applying both bounds to the same source

On the two legs of the given span use \(\delta_Z\ge t_f\delta_X\) and \(\gamma_Z-1\ge t_h(\gamma_Y-1)\). Their sum is bounded by \(\delta_Z+\gamma_Z-1=g_Z-1\).

If \(g_X=2\), \(\gamma_X=0\), \(p=5\), and \(f\) has degree five, then \(g_Z=6\) and \(t_f\ge2\), giving \(\gamma_Z\le2\). For an étale map from \(Z\) to \(Y\) of genus at least two, the degree divides \(g_Z-1=5\). Degree one would force \(\gamma_Z=g_Z\) if \(Y\) were ordinary. Degree five would give \(g_Y=2\), and ordinarity would give \(\gamma_Z-1\ge2(\gamma_Y-1)=2\). Both contradict \(\gamma_Z\le2\).

For a span with the stated normal Sylow subgroups, let \(n_X,n_Y\) be the two degrees. Since \(\delta_X=2\) and \(\gamma_Y=g_Y\), the common-source inequality becomes
\[
 2\frac{t_f}{n_X}+\frac{t_h}{n_Y}\le1.
\]
The orbit bounds give \(2/|Q_X|+1/|Q_Y|\le1\). For \((|Q_X|,|Q_Y|)=(3,3)\) or \((4,2)\) the latter inequality is equality. For powers of five the ceilings are strictly larger than the corresponding fractions \(n_X/|Q_X|\) and \(n_Y/|Q_Y|\), so both cases are impossible.
