# Spectral Cartier–Hasse curves and finite enumeration of small-degree étale covers

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), and let \(d\ge1\) be an integer. Set \(M=\omega_X^{\otimes(p-1)/2}\) and define the degree-\(d\) Cartier–Hasse Hitchin base
\[
 \mathcal B^{(d)}(X)\;:=\;\bigoplus_{j=1}^{d} H^0\bigl(X,\,M^{\otimes j}\bigr)
 \;=\;\bigoplus_{j=1}^{d} H^0\bigl(X,\,\omega_X^{\otimes j(p-1)/2}\bigr).
\]
For formal variables \(h_1,\dots,h_d\) with elementary symmetric polynomials \(e_1,\dots,e_d\) (of weights \(\operatorname{wt}(e_a)=a\)), define the universal weighted-homogeneous polynomials \(Q_j(e_1,\dots,e_d)\in\mathbf F_p[e_1,\dots,e_d]\) of exact weight \(pj-2\) (\(1\le j\le d\)) by the generating identity
\[
 \sum_{i=1}^{d} h_i^{p-2}\prod_{m\ne i}\bigl(1-h_m^p T\bigr)
 \;=\;\sum_{j=1}^{d}(-1)^{j-1}Q_j(e_1,\dots,e_d)\,T^{j-1}.
\]
Because \((pj-2)(p-1)/2=1+p\bigl(j(p-1)/2-1\bigr)\), evaluating \(Q_j\) on \((e_1,\dots,e_d)\in\mathcal B^{(d)}(X)\) yields a section of \(\omega_X\otimes F^*(M^{(1)\otimes j}\otimes\omega_{X^{(1)}}^{-1})\), to which the \(k\)-linear relative Cartier operator \(C_{X/k}:F_*\omega_X\to\omega_{X^{(1)}}\) applies, landing in \(H^0(X^{(1)},M^{(1)\otimes j})\). Define the **degree-\(d\) spectral Cartier–Hasse locus** \(\mathcal Z^{(d)}(X)\subset\mathcal B^{(d)}(X)\) by the system
\[
 C_{X/k}\bigl(Q_j(e_1,\dots,e_d)\bigr)\;=\;j\,e_j^{(1)}\qquad(j=1,\dots,d).
\]

## Statement

1. **Spectral embedding of étale Cartier–Hasse covers (all degrees \(d\ge1\)).** Let \(f:Z\to X\) be any connected finite étale cover of degree \(d\ge1\) (Galois or non-Galois), and let \(h\in\mathcal Z_{\mathcal O_Z}(Z)\setminus\{0\}\) be any nonzero untwisted rank-one Cartier–Hasse solution on \(Z\) (i.e. \(h\in H^0(Z,\omega_Z^{\otimes(p-1)/2})\) with \(C_{Z/k}(h^{p-2})=h^{(1)}\); for instance \(h=g^*h_B\) for any finite étale span \(X\xleftarrow{f}Z\xrightarrow{g}B\) over \(\overline{\mathbf F}_5\)). Let
   \[
    P_{f,h}(T)\;=\;\det(T\cdot\mathrm{id}-\mu_h)\;=\;T^d-e_1T^{d-1}+e_2T^{d-2}-\cdots+(-1)^d e_d
   \]
   be the characteristic polynomial of multiplication by \(h\) on \(f_*\mathcal O_Z\). Then \((e_1,\dots,e_d)\in\mathcal Z^{(d)}(X)\).
2. **Exact zero-dimensionality and weighted Gröbner basis for \(1\le d\le p-1\).** Whenever \(1\le d\le p-1\), put \(N_j=\dim_k H^0(X,\omega_X^{\otimes j(p-1)/2})\) (so \(N_1=g\) if \(p=3\), and \(N_j=(j(p-1)-1)(g-1)\) for every \((p,j)\ne(3,1)\)). In any basis of \(\mathcal B^{(d)}(X)\) assigning weight \(j\) to coordinates of \(H^0(X,M^{\otimes j})\), the defining equations of \(\mathcal Z^{(d)}(X)\) form a reduced weighted degree-lexicographic Gröbner basis with pairwise coprime leading terms \(x_{j,m}^p\). Consequently, \(\mathcal Z^{(d)}(X)\) is **zero-dimensional (finite)** of exact affine scheme length
   \[
    \operatorname{len}\bigl(\mathcal Z^{(d)}(X)\bigr)\;=\;p^{\sum_{j=1}^{d}N_j}.
   \]
3. **Spectral reconstruction and non-ordinary locus trapping for \(1\le d\le p-1\).** For every \(1\le d\le p-1\):
   - Across **all** connected finite étale covers \(f:Z\to X\) of degree \(d\) simultaneously, there are at most \(p^{\sum_{j=1}^d N_j}-1\) possible nonzero norm sections \(e_d=\operatorname{Nm}_{Z/X}(h)\in H^0(X,M^{\otimes d})\) arising from \(h\in\mathcal Z_{\mathcal O_Z}(Z)\setminus\{0\}\), and all pushed-forward non-ordinary loci \(f(\operatorname{Supp}(\operatorname{div}(h)))=\operatorname{Supp}(\operatorname{div}(e_d))\) lie inside a fixed finite subset \(\Sigma_X^{(d)}\subset X(k)\).
   - Whenever \(h\) separates the generic fiber of \(f:Z\to X\), the morphism \(z\mapsto(f(z),h(z))\) identifies \(Z\) canonically with the normalization of the spectral curve \(\Sigma_{f,h}=\{P_{f,h}(T)=0\}\subset\operatorname{Tot}(M)\). In particular, if \(f:Z\to X\) is **primitive** (for example, any prime degree \(d<p\)), then either \(h=f^*h_X\) descends to \(h_X\in\mathcal Z_{\mathcal O_X}(X)\setminus\{0\}\) (forcing a nonempty finite matched set \(\operatorname{div}(h_X)\) on \(X\)) or \(P_{f,h}(T)\) is irreducible over \(k(X)\) and \(Z\cong\widetilde{\Sigma}_{f,h}\).
4. **Sharpness of \(d<p\) and wild non-liftable control.**
   - For every \(d\ge p\), \(\mathcal Z^{(d)}(X)\) contains the positive-dimensional inseparable ghost family \(\widetilde P(T)=(1-s^p T^p)\widetilde Q(T)\) with \(s\in H^0(X,M)\) arbitrary and \(\widetilde Q\in\mathcal Z^{(d-p)}(X)\), showing that the hypothesis \(d<p\) for unconditional zero-dimensionality of \(\mathcal Z^{(d)}(X)\) is sharp.
   - At \(d=2<p=5\), the explicit equations of \(\mathcal Z^{(2)}(X)\) are
     \[
      C_{X/k}\bigl(e_1^3+2e_1e_2\bigr)=e_1^{(1)},\qquad C_{X/k}\bigl(e_2^3(e_1^2-2e_2)\bigr)=2e_2^{(1)}.
     \]
     On the wild non-liftable span \(R_{25}\xleftarrow{\deg2}V_{25}\xrightarrow{\deg22}B\), \(h=g^*h_B\) yields an explicit irreducible non-split solution \((e_1,e_2)\in\mathcal Z^{(2)}(R_{25})\) whose spectral discriminant \(e_1^2-4e_2=4Q(x)^2(1+(x^5-x)^4)(dx/w)^4\) reconstructs the étale double cover \(V_{25}:z^2=1+(x^5-x)^4\) directly from \(R_{25}\).

## Scope

Holds over every algebraically closed field \(k\) of odd characteristic \(p>2\), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\), without assuming that \(f:Z\to X\) is Galois, liftable, or cored, and applies directly to both actual Arakelov-tight Weil restrictions and purely \(p\)-adic tight height-two \(p\)-divisible groups on \(Z\). The same proof extends verbatim to twisted solutions \(h\in\mathcal Z_{f^*\eta}(Z)\) pulled back from \(\eta\in J_X[2]\).

[Proof](../../Proofs/deformations/spectral_cartier_hasse_curves_for_small_degree_etale_covers.md)
