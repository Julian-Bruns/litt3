# Proof of spectral Cartier–Hasse curves and small-degree finite enumeration

[Statement](../../Theorems/deformations/spectral_cartier_hasse_curves_for_small_degree_etale_covers.md). Keep the notation \(M=\omega_X^{\otimes(p-1)/2}\) and \(\mathcal B^{(d)}(X)=\bigoplus_{j=1}^d H^0(X,M^{\otimes j})\).

## 1. Spectral embedding for arbitrary degree \(d\ge1\)

Let \(f:Z\to X\) be a connected finite étale cover of degree \(d\ge1\) and let \(h\in\mathcal Z_{\mathcal O_Z}(Z)\setminus\{0\}\), so \(h\in H^0(Z,\omega_Z^{\otimes(p-1)/2})\) satisfies \(C_{Z/k}(h^{p-2})=h^{(1)}\). Because \(f\) is finite étale, \(\omega_Z\cong f^*\omega_X\), so \(f_*M_Z\cong f_*\mathcal O_Z\otimes M\). Multiplication by \(h\) defines an \(\mathcal O_X\)-linear morphism \(\mu_h:f_*\mathcal O_Z\to f_*\mathcal O_Z\otimes M\) whose characteristic polynomial \(P_{f,h}(T)=\det(T\cdot\mathrm{id}-\mu_h)=\sum_{j=0}^d(-1)^j e_j T^{d-j}\) has coefficients \(e_j\in H^0(X,M^{\otimes j})\) (\(e_0=1\)). Put \(\widetilde P(T)=T^d P_{f,h}(T^{-1})=\sum_{j=0}^d(-1)^j e_j T^j\).

Pass to a connected finite étale Galois closure \(\pi:W\to X\) dominating \(f:Z\to X\). Over \(W\), the finite étale \(\mathcal O_X\)-algebra \(f_*\mathcal O_Z\) splits completely as \(\pi^*(f_*\mathcal O_Z)\cong\mathcal O_W^d\), and \(\pi^*\mu_h\) diagonalizes with entries \(h_1,\dots,h_d\in H^0(W,\omega_W^{\otimes(p-1)/2})\), each a pullback of \(h\) along one of the \(d\) morphisms \(W\to Z\) over \(X\). Because each morphism \(W\to Z\) is finite étale, relative Cartier commutes with pullback, so \(C_{W/k}(h_i^{p-2})=h_i^{(1)}\) for every \(i=1,\dots,d\), and \(\pi^*e_j\) is the \(j\)-th elementary symmetric polynomial in \(h_1,\dots,h_d\).

Consider the symmetric polynomial
\[
 Q(T)\;:=\;\sum_{i=1}^{d}h_i^{p-2}\prod_{m\ne i}\bigl(1-h_m^p T\bigr)
 \;=\;\sum_{j=1}^{d}(-1)^{j-1}Q_j(\pi^*e_1,\dots,\pi^*e_d)\,T^{j-1}.
\]
Each \(Q_j\) is a universal symmetric polynomial with \(\mathbf F_p\)-coefficients of homogeneous degree \(p-2+p(j-1)=pj-2\) in \(h_1,\dots,h_d\), hence weighted-homogeneous of weight \(pj-2\) in \(e_1,\dots,e_d\) under \(\operatorname{wt}(e_a)=a\). Since \(p\) is odd,
\[
 \frac{(pj-2)(p-1)}{2}\;=\;1+p\!\left(\frac{j(p-1)}{2}-1\right),
\]
so \(Q_j(e_1,\dots,e_d)\in H^0(X,\omega_X\otimes F^*(M^{(1)\otimes j}\otimes\omega_{X^{(1)}}^{-1}))\) and \(C_{X/k}(Q_j(e_1,\dots,e_d))\in H^0(X^{(1)},M^{(1)\otimes j})\).

Apply \(C_{W/k}\) coefficientwise in \(T\) to \(Q(T)\). Because \(1-h_m^p T=F^*(1-h_m^{(1)}T)\) is a Frobenius pullback, \(\mathcal O_{W^{(1)}}\)-linearity of \(C_{W/k}\) pulls \(\prod_{m\ne i}(1-h_m^p T)\) outside \(C_{W/k}\), yielding
\[
 C_{W/k}\bigl(Q(T)\bigr)
 \;=\;\sum_{i=1}^{d}C_{W/k}\bigl(h_i^{p-2}\bigr)\prod_{m\ne i}\bigl(1-h_m^{(1)}T\bigr)
 \;=\;\sum_{i=1}^{d}h_i^{(1)}\prod_{m\ne i}\bigl(1-h_m^{(1)}T\bigr)
 \;=\;-\frac{d}{dT}\bigl(\pi^{(1)*}\widetilde P^{(1)}(T)\bigr)
 \;=\;\sum_{j=1}^{d}(-1)^{j-1}j\,(\pi^{(1)*}e_j^{(1)})\,T^{j-1}.
\]
Comparing coefficients of \(T^{j-1}\) gives \(\pi^{(1)*}C_{X/k}(Q_j(e_1,\dots,e_d))=\pi^{(1)*}(j\,e_j^{(1)})\). Since \(\pi^{(1)*}\) is injective on global sections of line bundles, \(C_{X/k}(Q_j(e_1,\dots,e_d))=j\,e_j^{(1)}\) for all \(1\le j\le d\), so \((e_1,\dots,e_d)\in\mathcal Z^{(d)}(X)\).

## 2. Exact zero-dimensionality and weighted Gröbner basis for \(1\le d\le p-1\)

For each \(j\ge1\), \(\deg(M^{\otimes j})=j(p-1)(g-1)\). If \((p,j)=(3,1)\), \(M=\omega_X\) and \(N_1=h^0(X,\omega_X)=g\). For every other pair \((p,j)\), \(j(p-1)\ge4>2\), so \(\deg(M^{\otimes j})>2g-2\), \(H^1(X,M^{\otimes j})=0\), and Riemann–Roch gives \(N_j=(j(p-1)-1)(g-1)\).

Choose a \(k\)-basis \(\{s_{j,1},\dots,s_{j,N_j}\}\) of \(H^0(X,M^{\otimes j})\) for each \(1\le j\le d\), with Frobenius-twisted basis \(\{s_{j,m}^{(1)}\}\) of \(H^0(X^{(1)},M^{(1)\otimes j})\), and write \(e_j=\sum_{m=1}^{N_j}x_{j,m}s_{j,m}\). Assign weight \(\operatorname{wt}(x_{j,m})=j\). Then \(e_j^{(1)}=\sum_{m=1}^{N_j}x_{j,m}^p s_{j,m}^{(1)}\), while \(C_{X/k}(Q_j(e_1,\dots,e_d))=\sum_{m=1}^{N_j}R_{j,m}(x)\,s_{j,m}^{(1)}\) where each polynomial \(R_{j,m}(x)\) is weighted-homogeneous of exact weight \(pj-2\).

Because \(1\le d\le p-1\), every \(j\in\{1,\dots,d\}\) is invertible in \(\mathbf F_p\subset k\). Hence the defining equations of \(\mathcal Z^{(d)}(X)\) in \(\mathbf A^{\sum_{j=1}^d N_j}_k\) are
\[
 f_{j,m}(x)\;:=\;x_{j,m}^p-j^{-1}R_{j,m}(x)\;=\;0\qquad(1\le j\le d,\;1\le m\le N_j).
\]
Endow the polynomial ring \(k[x]\) with the weighted degree-lexicographic monomial order for \(\operatorname{wt}(x_{j,m})=j\). Because \(\operatorname{wt}(x_{j,m}^p)=pj>pj-2=\operatorname{wt}(R_{j,m})\), the leading term of \(f_{j,m}\) is \(x_{j,m}^p\). These leading monomials are pairwise coprime pure powers of distinct variables, so by Buchberger's first criterion \(\{f_{j,m}\}\) is a reduced Gröbner basis of the ideal \(I^{(d)}=(f_{j,m})\). The standard monomials are \(\prod_{j,m}x_{j,m}^{a_{j,m}}\) with \(0\le a_{j,m}\le p-1\), giving \(\dim_k k[x]/I^{(d)}=p^{\sum_{j=1}^d N_j}\).

## 3. Spectral reconstruction and trapping of non-ordinary loci

Let \(1\le d\le p-1\). By parts 1 and 2, the finite set \(\mathcal Z^{(d)}(X)(k)\) has at most \(p^{\sum_{j=1}^d N_j}\) elements (including the zero tuple), so \(e_d=\operatorname{Nm}_{Z/X}(h)\ne0\) takes at most \(p^{\sum_{j=1}^d N_j}-1\) values across all degree-\(d\) finite étale covers \(f:Z\to X\) and all \(h\in\mathcal Z_{\mathcal O_Z}(Z)\setminus\{0\}\). Defining \(\Sigma_X^{(d)}=\bigcup_{(e_1,\dots,e_d)\in\mathcal Z^{(d)}(X),\,e_d\ne0}\operatorname{Supp}(\operatorname{div}(e_d))\) yields a fixed finite subset of \(X(k)\) containing every pushed-forward non-ordinary locus \(f(\operatorname{Supp}(\operatorname{div}(h)))=\operatorname{Supp}(\operatorname{div}(e_d))\).

Consider the spectral curve \(\Sigma_{f,h}=\{P_{f,h}(T)=0\}\subset\operatorname{Tot}(M)\) (finite flat of degree \(d\) over \(X\)) and the canonical finite \(X\)-morphism \(\phi:Z\to\Sigma_{f,h}\), \(z\mapsto(f(z),h(z))\), which satisfies \(P_{f,h}(h)=0\) by Cayley–Hamilton. If \(h\) separates the \(d\) points of the generic fiber of \(f:Z\to X\), then \(\phi\) is generically injective onto an irreducible curve of degree \(d\) over \(X\), hence birational onto \(\Sigma_{f,h}\), so the smooth projective curve \(Z\) is canonically isomorphic to the normalization \(\widetilde{\Sigma}_{f,h}\).

Now assume \(f:Z\to X\) is primitive (no nontrivial intermediate cover between \(Z\) and \(X\)). Factor \(\phi\) through the normalization \(Z_0\) of \(\phi(Z)\subset\Sigma_{f,h}\): we obtain \(Z\xrightarrow{\pi}Z_0\xrightarrow{f_0}X\) with \(f=f_0\circ\pi\). Primitivity forces either \(\deg(\pi)=1\) (in which case \(\deg(f_0)=d\), \(\phi\) is birational, \(P_{f,h}(T)\) is irreducible over \(k(X)\), and \(Z\cong\widetilde{\Sigma}_{f,h}\)) or \(\deg(f_0)=1\) (in which case \(Z_0=X\), so \(h=f^*h_X\) for a section \(h_X\in H^0(X,M)\setminus\{0\}\), which satisfies \(C_{X/k}(h_X^{p-2})=h_X^{(1)}\) by injectivity of \(f^{(1)*}\), giving a nonempty finite matched set \(\operatorname{div}(h_X)\) on \(X\)).

## 4. Sharpness at \(d\ge p\) and verification on \(R_{25}\leftarrow V_{25}\to B\)

For \(d\ge p\), let \(s\in H^0(X,M)\) be arbitrary and let \(\widetilde Q(T)=\prod_{i=1}^{d-p}(1-h_i T)\in\mathcal Z^{(d-p)}(X)\). Putting \(\widetilde P(T)=(1-s^p T^p)\widetilde Q(T)\) corresponds to adjoining \(p\) identical roots \(h_{d-p+1}=\dots=h_d=s\). In the generating polynomial \(Q(T)\), the \(p\) identical summands \(s^{p-2}(1-s^p T)^{p-1}\prod_{m\le d-p}(1-h_m^p T)\) sum to \(0\) in characteristic \(p\), leaving
\[
 Q(T)\;=\;(1-s^p T)^p\sum_{i=1}^{d-p}h_i^{p-2}\prod_{\substack{m\le d-p\\m\ne i}}(1-h_m^p T)
 \;=\;F^*\bigl(1-(s^{(1)})^p T^p\bigr)\,Q_{\widetilde Q}(T).
\]
Applying \(C_{X/k}\) gives \(\bigl(1-(s^{(1)})^p T^p\bigr)\bigl(-\frac{d}{dT}\widetilde Q^{(1)}(T)\bigr)=-\frac{d}{dT}\bigl((1-(s^{(1)})^p T^p)\widetilde Q^{(1)}(T)\bigr)=-\frac{d}{dT}\widetilde P^{(1)}(T)\), identically for every \(s\in H^0(X,M)\). Thus \(\mathcal Z^{(d)}(X)\) contains a positive-dimensional inseparable ghost component of dimension at least \(N_1=\dim H^0(X,M)\) whenever \(d\ge p\).

At \(d=2<p=5\), expanding \(h_1^3(1-h_2^5T)+h_2^3(1-h_1^5T)=(h_1^3+h_2^3)-(h_1^3h_2^5+h_2^3h_1^5)T\) gives \(Q_1=e_1^3-3e_1e_2=e_1^3+2e_1e_2\) and \(Q_2=e_2^3(h_1^2+h_2^2)=e_2^3(e_1^2-2e_2)\), yielding the stated equations of \(\mathcal Z^{(2)}(X)\). On \(R_{25}:w^2=x^{25}-x\) with \(G=x^5-x\) and \(V_{25}:z^2=1+G^4\) ([quadratic fibre product](../quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md)), the étale map \(g:V_{25}\to B\) has canonical pullbacks \(\alpha=(z-bG)\,dx/w\) and \(\beta=(xz-bx^5G)\,dx/w\) (\(b^4=-1\)). On \(B:V^2=U^5-U\), the normalized Hasse quadratic \(h_B=2(U^2-2)(dU/V)^2\) satisfies \(C_{B/k}(h_B^3)=h_B^{(1)}\) (since \([x^{5i+4}]((x^5-x)^2(x^2-2)^3)=-(x^2-2)_i^5\) and \(2^3(-1)=2=2^5\) in \(\mathbf F_5\)). Pulling back to \(V_{25}\) yields \(h=g^*h_B=2(\beta^2-2\alpha^2)=(P(x)+Q(x)z)(dx/w)^2\) with
\[
 P(x)=2\bigl((x^2-2)(1+G^4)+b^2G^2(x^{10}-2)\bigr),\qquad Q(x)=bG(x^6-2).
\]
Since the deck involution \(\tau\) of \(V_{25}/R_{25}\) negates \(z\), the elementary symmetric sections on \(R_{25}\) are \(e_1=2P(x)(dx/w)^2\) and \(e_2=(P(x)^2-Q(x)^2(1+G^4))(dx/w)^4\), which satisfy \(\mathcal Z^{(2)}(R_{25})\) by part 1 and have discriminant \(e_1^2-4e_2=4Q(x)^2(1+G^4)(dx/w)^4\), whose squarefree factor \(1+G^4\) recovers \(V_{25}\to R_{25}\).
