# Normalized Hodge–Higgs spectra of abelian schemes are finite-étale commensurability invariants

Version 1. Let \(k\) be an algebraically closed field of characteristic \(p>0\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). Consider smooth proper abelian schemes \(\pi:A\to X\) of relative dimension \(r\ge1\) equipped with a prime-to-\(p\) polarization \(\lambda:A\to A^\vee\), generically ordinary, whose Kodaira–Spencer (Higgs) map on the Hodge bundle \(E=\pi_*\Omega^1_{A/X}\),
\[
 \theta_A:E\longrightarrow E^\vee\otimes\omega_X,
\]
is generically invertible. Define the normalized Hodge degree
\[
 s_X(A)=\frac{\deg E}{r(g-1)}\in\mathbf Q\cap(0,1],
\]
and its Higgs defect divisor \(D_A=\operatorname{div}(\det\theta_A)\), which is effective of degree \(2r(g-1)-2\deg E\). Attainment of \(s_X(A)=1\) (**Arakelov-tightness**) holds precisely when \(\theta_A\) is an isomorphism everywhere on \(X\).

For a finite set \(T\subset X(k)\), let \(\mathcal H_T(X)\) denote the set of values \(s_X(A)\) over such abelian schemes that are ordinary at every point of \(T\), and put \(\mathcal H(X)=\bigcap_{T\text{ finite}}\mathcal H_T(X)\). Let \(\mathcal H_\emptyset(X)\) denote the unmarked spectrum (\(T=\emptyset\)). For every \(n,j\ge1\), also define the normalized \(j\)-th Smith-threshold count of the \(n\)-fold Hasse–Witt map \(V^{(n)*}:E\to F^{n*}E^{(n)}\),
\[
 c_{n,j}(X,A)=\frac{1}{r(g-1)}\sum_{x\in X(k)}\#\bigl\{i\in\{1,\dots,r\}:e_{n,i}(x)\ge j\bigr\}\in\mathbf Q_{\ge0},
\]
where \(e_{n,1}(x)\le\cdots\le e_{n,r}(x)\) are the local Smith exponents of \(V^{(n)*}\) over \(\widehat{\mathcal O}_{X,x}\).

## Finite-étale invariance, ramified drop, and Weil-restriction refinements

1. **Exact finite-étale invariance.** For every connected finite étale morphism \(u:Y\to X\) (allowing non-Galois covers and degrees divisible by \(p\)), pullback and Weil restriction \(A\mapsto\operatorname{Res}_{Y/X}(A)\) yield
   \[
    \mathcal H_T(X)=\mathcal H_{u^{-1}T}(Y),\qquad \mathcal H(X)=\mathcal H(Y),\qquad \mathcal H_\emptyset(X)=\mathcal H_\emptyset(Y),
   \]
   and preserve the full collection of normalized Smith-threshold arrays \(\bigl(c_{n,j}(X,A)\bigr)_{n,j\ge1}\).
2. **Ramified pullback drop.** For a finite separable ramified morphism \(v:D\to X\),
   \[
    D_{v^*A}=v^*D_A+r\,\operatorname{Diff}(v),\qquad
    s_D(v^*A)=\frac{\deg(v)\,(g(X)-1)}{g(D)-1}\,s_X(A)<s_X(A).
   \]
   Thus the invariant separates finite étale covers from ramified dominance.
3. **Rational convexity.** Each \(\mathcal H_T(X)\) and \(\mathcal H(X)\) is a rational interval in \(\mathbf Q\cap(0,1]\).
4. **Refined invariants.** Restricting to abelian schemes satisfying any subset of the following conditions yields a refined spectrum \(\mathcal H_T^\star(X),\mathcal H^\star(X)\) that remains strictly invariant under all connected finite étale covers:
   * **(SS-Hodge):** \(E\) is strongly semistable;
   * **(OS-Fibers):** every fibre \(A_x\) satisfies \(a(A_x)=\dim A_x-\sigma(A_x)\) (pure ordinary-times-superspecial \(p\)-kernel; Newton slopes contained in \(\{0,1/2,1\}\));
   * **(Simple-Hasse):** \(\operatorname{ord}_x(\det V^*_A)=a(A_x)\) at every \(x\in X(k)\) (equivalently \(\theta_A\) is nondegenerate on \(\ker V^*_x\) everywhere);
   * **(\(\mathcal O_D\)-QM):** compatible action of a fixed maximal order \(\mathcal O_D\) in an indefinite rational quaternion algebra unramified at \(p\);
   * **(\(A_1\)-Monodromy):** the connected geometric \(\ell\)-adic monodromy group \(G_{\mathrm{mon}}^\circ(A/X)\) (\(\ell\ne p\)) is isomorphic to a product \(\mathrm{SL}_2^m\).

   Under **(OS-Fibers)** and **(Simple-Hasse)**, the local Smith exponents of \(V^{(n)*}\) at \(x\) are \(r-a(A_x)\) zeros and \(a(A_x)\) copies of \(1+p+\cdots+p^{n-1}\), so \(c_{n,j}(X,A)=(p-1)s_X(A)\) for \(1\le j\le 1+p+\cdots+p^{n-1}\) and \(0\) otherwise.

## Evaluation on the Bolza and Roquette classes over \(\overline{\mathbf F}_5\)

Over \(k=\overline{\mathbf F}_5\), take \(D\) to be the indefinite rational quaternion algebra of discriminant \(6\).

1. **Bolza class.** For every curve \(X\) in the finite-étale commensurability class of \(B:y^2=x^5-x\) (including \(O_3:y^2=x^6+x^3+1\), \(R_{25}:y^2=x^{25}-x\), and \(O_{13}:y^2=x^{26}+x^{13}+1\)), all refined spectra above equal the full interval:
   \[
    \mathcal H^\star(X)=\mathcal H_\emptyset(X)=\mathbf Q\cap(0,1].
   \]
   In particular, \(X\) carries an infinite sequence of Arakelov-tight abelian schemes satisfying all five refinements with pairwise disjoint nonempty non-ordinary loci. Moreover, for every \(m\ge1\) there is a single connected finite étale level \(W\to X\) carrying an Arakelov-tight \(\mathcal O_D\)-abelian scheme of relative dimension \(2m\) satisfying all refinements whose connected geometric \(\ell\)-adic monodromy (\(\ell\notin\{2,3,5,7\}\)) is \(\mathrm{SL}_2^m\). For \(m\ge2\), neither this family on \(W\) nor its Weil restriction to \(X\) lifts to any mixed-characteristic discrete valuation ring.
2. **Roquette class.** For every \(a\ge1\), the Roquette curve \(R_{5^a}:y^2=x^{5^a}-x\) satisfies
   \[
    \mathbf Q\cap\left(0,\frac{2\cdot 5^{a-1}}{5^a-3}\right]\subseteq\mathcal H^\star(R_{5^a}).
   \]
   In particular, \(\mathbf Q\cap(0,25/61]\subseteq\mathcal H^\star(R_{125})=\mathcal H^\star(O_{63})\), with the trace map \(R_{125}\to B\) producing Higgs defect \(72r\) from an Arakelov-tight family of dimension \(r\) on \(B\). Any common finite étale span \(R_{125}\xleftarrow{f}Z\to B\) of degree \(n=\deg f\) yields an Arakelov-tight abelian scheme on \(R_{125}\) satisfying all five refinements of relative dimension at most \(192n\).

Attainment of \(1\) in \(\mathcal H_\emptyset(R_{125})\) or \(\mathcal H^\star(R_{125})\) remains open; showing \(1\notin\mathcal H_\emptyset(X)\) (or \(1\notin\mathcal H^\star(X)\)) for any smooth projective curve \(X/\overline{\mathbf F}_5\) of genus at least two would separate \(X\) from the Bolza class. [Proof](../../Proofs/curve_arithmetic/normalized_hodge_higgs_spectra_of_abelian_schemes.md).
