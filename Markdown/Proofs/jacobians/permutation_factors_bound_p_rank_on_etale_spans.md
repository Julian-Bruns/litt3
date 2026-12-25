# Proof of the permutation-factor bounds

[Statement](../../Theorems/jacobians/permutation_factors_bound_p_rank_on_etale_spans.md)

## Tame coefficients

Over any affine open of \(X\) the module of sections of \(\pi_*\mathcal O_C\otimes V\) has zero higher \(G\)-cohomology. Indeed we may check after completion at each closed point. Completion is flat and the group cochain complex has finite modules in each degree. The completed module is induced from one point stabilizer, whose order is invertible by tameness. This proves the assertion by Shapiro and averaging. In particular \(E\) is exact. Its global sections are \(k\otimes V^G\) since \(C\) is connected and projective.

On finite-dimensional \(k\)-spaces with semilinear Frobenius, taking fixed vectors is exact and gives dimension over \(\mathbf F_p\) at most the original dimension. Indeed \(F-1\) is surjective since its derivative is minus the identity and its image is an open subgroup of a connected vector group. A shortest linear dependence on fixed vectors, normalized to have one coefficient one, is defined over \(\mathbf F_p\) by subtracting its Frobenius transform. Thus both the ordinary Euler characteristic and the Euler characteristic on fixed vectors are additive, giving the claims for \(a,b\).

To see the exact sequence, compute the cohomology of \(C\) with coefficients \(\mathcal O_C\otimes V\) using the inverse images of two affine opens covering \(X\). Both terms of this Čech complex are acyclic for invariants, as just shown. Its invariant complex computes cohomology of \(E(V)\). Taking the two long exact sequences of group cohomology at the image of the Čech differential gives
\[
 0\to H^1(G,k\otimes V)\to H^1(X,E(V))\to
 (H^1(C,\mathcal O_C)\otimes V)^G\to H^2(G,k\otimes V)\to0.
\]
Take Frobenius-fixed vectors. On the curve term use Artin–Schreier, which gives \(H^1(C,\mathcal O_C)^{F=1}=H^1_{\rm et}(C,\mathbf F_p)\). For \(V=\mathbf F_p\) the middle map is pullback. The construction is compatible with restriction to subgroups.

For a permutation module \(\mathbf F_p[G/H]\), evaluation at the identity coset identifies \(E(V)\) with the direct image of \(\mathcal O_{C/H}\), compatibly with Frobenius. This gives the asserted values of \(a,b\) and both inequalities by additivity, using the injection from \(H^1(G,V)\) on nontrivial simple modules.

In the étale case \(E(V)=\mathcal L\otimes\mathcal O_X\) has degree zero by finite étale trivialization. The sequence with map \(F-1\) and kernel \(\mathcal L\) is exact étale locally by Artin–Schreier. This gives the displayed étale expressions using Riemann–Roch. Finite étale pushforward is exact by local splitting, preserves cohomology, and scales ranks as required by Riemann–Hurwitz.

## Counting the trivial factors

For the geometric fibre \(S\) of \(f\), use the constant submodule \(\mathbf F_p\mathbf 1\) of \(\mathbf F_p[S]\) and its augmentation map to \(\mathbf F_p\). If \(p\mid |S|\), the constant submodule is contained in the augmentation kernel, yielding two trivial factors. For \(p\)-group monodromy all simple factors are trivial, so the two formulas are exact.

If \(G=P\rtimes Q\) as in the statement, every simple \(\mathbf F_p[G]\)-module is trivial on \(P\). Indeed a nonzero module for a finite \(p\)-group in characteristic \(p\) has nonzero \(P\)-invariants, and normality makes this space \(G\)-invariant. Taking \(Q\)-invariants is exact by averaging. A simple \(G\)-module contributes one invariant precisely when it is trivial and zero otherwise. Hence \(t_f=\dim\mathbf F_p[S]^Q\), which counts the orbits. This establishes the claimed lower bound by their maximum size \(|Q|\).

More precisely, restriction along \(Q\subseteq G\) and inflation along \(G\to Q\) induce inverse maps on Grothendieck groups. The simple classes form bases, and every simple for \(G\) is inflated from \(Q\). The restriction of \(\mathbf F_p[S]\) decomposes as the direct sum of the orbit modules \(\mathbf F_p[Q/Q_s]\). Inflated to \(G\), these modules give the permutation systems for \(W/Q_s\to X\). This proves the claimed orbit sums. For coefficients, tensor the equality of classes with \(\mathcal L\), use the projection formula on each finite étale map, and apply pushforward compatibility. If \(G\) is a \(p\)-group, all orbit systems on \(X\) in the sum are the constant system and their number is \(\deg f\).

## Applying both bounds to the same source

On the two legs of the given common cover use \(\delta_Z\ge t_f\delta_X\) and \(\gamma_Z-1\ge t_h(\gamma_Y-1)+c_h\). Their sum is bounded by \(\delta_Z+\gamma_Z-1=g_Z-1\).

If \(g_X=2\), \(\gamma_X=0\), and \(f\) has degree \(p\ge3\), then \(g_Z=p+1\) and \(t_f\ge2\), giving \(\delta_Z\ge4\) and hence \(\gamma_Z\le p-3\). For \(p\in\{3,5\}\) and an étale map from \(Z\) to \(Y\) of genus at least two, the degree divides \(g_Z-1=p\). Degree one would force \(\gamma_Z=g_Z\) if \(Y\) were ordinary. Degree \(p\) would give \(g_Y=2\), and ordinarity would give \(\gamma_Z-1\ge2(\gamma_Y-1)=2\), i.e. \(\gamma_Z\ge3\), contradicting \(\gamma_Z\le p-3\le2\).

For a common cover with the stated normal Sylow subgroups in any characteristic \(p\), let \(n_X,n_Y\) be the two degrees. Since \(\delta_X=2\) and \(\gamma_Y=g_Y\), the common-source inequality implies
\[
 2\frac{t_f}{n_X}+\frac{t_h}{n_Y}\le1.
\]
The orbit bounds give \(2/|Q_X|+1/|Q_Y|\le1\). For \((|Q_X|,|Q_Y|)=(3,3)\) or \((4,2)\) the latter inequality is equality. If \(|Q_X|\nmid n_X\) or \(|Q_Y|\nmid n_Y\) (in particular whenever \(n_X,n_Y\) are powers of \(p\), since \(p\nmid|Q_X|,|Q_Y|\)), at least one ceiling is strictly larger than the corresponding fraction, so both equality cases are impossible.
