# Higher-dimensional families of coreless common covers from additive polynomials

Let \(p\ge3\) be **any** odd prime and put \(k=\overline{\mathbf F}_p\). Choose an integer \(c\ge1\) and an odd prime \(\ell\ge3\) dividing \(p^c-2\) (for \(p\ge5\) one may take \(c=1\) and any odd prime \(\ell\mid(p-2)\), giving \(b=2\) whenever \(p\equiv2\bmod3\); for \(p=3\) one may take \(c=3\), \(\ell=5\), \(b=4\)). Let \(b=\operatorname{ord}_\ell(p)\) be the multiplicative order of \(p\) modulo \(\ell\); automatically \(b\ge2\), \(b\nmid c\), and \(p^c\ge5\).

For **every** integer \(d\ge1\), put \(a=c+db\) and \(q=p^a\). Choose \(r\in\mathbf F_{p^b}^\times\) of exact order \(\ell\), set \(\lambda=(r-1)/(r+1)\in\mathbf F_{p^b}\setminus\{0,\pm1\}\), and fix \(c_0,c\in k^\times\) with \(c_0^{q-1}=1+\lambda^2\) and \(c^2=c_0\). Over \(\mathbf A^d_k\) with coordinates \(\alpha=(\alpha_1,\dots,\alpha_d)\), define the separable additive polynomials of degree \(q\)
\[
  L_{1,\alpha}(x)=x^q+\sum_{j=1}^d\alpha_j x^{p^{jb}}-x,\qquad
  L_{2,\alpha}(X)=X^q+\sum_{j=1}^d c_0^{1-p^{jb}}\alpha_j X^{p^{jb}}-X,
\]
\[
  M_\alpha(V)=2V^q+\sum_{j=1}^d\alpha_j V^{p^{jb}}-V,
\]
and the smooth projective hyperelliptic families \(\mathcal X_1,\mathcal X_2\to\mathbf A^d_k\) of genus \(g=(q-1)/2\) and \(p\)-rank \(0\) given by
\[
  \mathcal X_1:\ y^2=L_{1,\alpha}(x),\qquad
  \mathcal X_2:\ Y^2=L_{2,\alpha}(X).
\]

Let \(\mathcal T\to\mathcal X_1\) be the degree 2 cover \(z^2=x\), and let \(\mathcal Z\to\mathcal T\) be the cover defined by \(M_\alpha(V)=2z^q y\), with second projection \(h:\mathcal Z\to\mathcal X_2\) given by
\[
  X=c_0 z^2+c_0\lambda V,\qquad Y=c(y+\lambda z^q).
\]

1. **Coreless family of common covers over all of \(\mathbf A^d_k\).** The diagram \(\mathcal X_1\xleftarrow{\,f\,}\mathcal Z\xrightarrow{\,h\,}\mathcal X_2\) is a smooth projective common cover of degree \(2q\) on each leg over \(\mathbf A^d_k\). Both over \(K_0=\overline{k(\alpha_1,\dots,\alpha_d)}\) and at **every** closed point \(\alpha\in\mathbf A^d(k)\), the fibre \(Z_\alpha\) is connected and **coreless**, with matched single-point clump \(\{\infty_1\}\subset X_{1,\alpha}\) and \(\{\infty_2\}\subset X_{2,\alpha}\) (unique at every closed point \(\alpha\)).
2. **Exact moduli dimension \(d\).** The moduli classifying map \(\mu:\mathbf A^d_k\to\mathcal H_g\subset\mathcal M_g\) for \(\mathcal X_1\) (and likewise for \(\mathcal X_2\)) has finite fibres of size at most \((q+1)q(q-1)\) and is everywhere unramified (the Kodaira–Spencer lifts \(V_j=\partial_{\alpha_j}+x^{p^{jb}}\partial_x\) are mutually commuting, regular away from \(\infty_1\), and have strictly increasing pole orders \(2p^{jb}-3\le g-2\) at \(\infty_1\)). In particular, \(\dim\mu(\mathbf A^d_k)=d\).
3. **Arbitrarily high-dimensional noncompact loci and tame clump branching.** For every \(d\ge1\), every odd prime \(p\ge3\), and every integer \(m\ge1\) prime to \(p\), the curves \(X_{1,\alpha},X_{2,\alpha}\) and their branched tame orbifolds \((X_{1,\alpha},m[\infty_1])\sim(X_{2,\alpha},m[\infty_2])\) have **noncompact** étale symmetry group \(\operatorname{Aut}(M)\) both over \(K_0\) and at every closed point \(\alpha\in\mathbf A^d(k)\). In particular, \(\mathcal M_g(\overline{\mathbf F}_p)\) contains \(d\)-dimensional subvarieties every closed point of which has noncompact \(\operatorname{Aut}_k(M)\).

For \(p\equiv2\bmod3\) (e.g. \(p=5\)), taking \(c=1\), \(\ell=3\), \(b=2\) gives the \(d\)-parameter family \(y^2=x^{p^{2d+1}}+\sum_{j=1}^d\alpha_j x^{p^{2j}}-x\) of genus \((p^{2d+1}-1)/2\) (starting at \(g=(p^3-1)/2\) for \(d=1\)—a one-parameter deformation of \(R_{125}\) when \(p=5\)—and \(g=(p^5-1)/2\) for \(d=2\)).

[Proof](../../Proofs/partners/higher_dimensional_families_of_coreless_spans_from_additive_polynomials.md).
