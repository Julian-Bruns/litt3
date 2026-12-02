# Power morphisms on Roquette curves, Hodge–Higgs spectra strictly above one-half, and the Wronskian degree ceiling for Bolza maps

Let \(p\ge5\) be an odd prime and let \(k=\overline{\mathbf F}_p\). For every integer \(n\ge1\), let \(R_{p^n}:y^2=x^{p^n}-x\) be the Roquette curve of genus \(g(R_{p^n})=(p^n-1)/2\) (so \(g(R_{p^n})-1=(p^n-3)/2\)), and write \(B=R_5:y^2=x^5-x\) when \(p=5\).

## Statement

1. **Separable power morphisms \(R_{p^n}\to R_p\) (odd \(n\)) and \(Z_{p^n}\to R_p\) (even \(n\)).** For every odd prime \(p\ge5\) and every integer \(n\ge2\), put \(d_n:=\frac{p^n-1}{p-1}=1+p+\cdots+p^{n-1}\equiv1\pmod p\).
   - If \(n\ge3\) is **odd**, then \(d_n\) is odd and
     \[
      f_n:R_{p^n}\longrightarrow R_p,\qquad (x,y)\longmapsto\bigl(x^{d_n},\,x^{(d_n-1)/2}y\bigr)
     \]
     is a **separable** morphism of degree \(d_n=\frac{p^n-1}{p-1}\), tamely ramified only at \(x=0\) and \(x=\infty\) (each of index \(d_n\)).
   - If \(n\ge2\) is **even**, then \(d_n\) is even, the connected finite étale double cover \(Z_{p^n}\to R_{p^n}\) obtained by adjoining \(t=\sqrt x\) has smooth model \(Z_{p^n}:w^2=t^{2(p^n-1)}-1\) (\(w=y/t\), genus \(p^n-2\)), and
     \[
      \tilde f_n:Z_{p^n}\longrightarrow R_p,\qquad (t,w)\longmapsto\bigl(t^{2d_n},\,t^{d_n}w\bigr)
     \]
     is a **separable** morphism of degree \(2d_n=\frac{2(p^n-1)}{p-1}\), tamely ramified only at \(t=0\) and \(t=\infty\).

   In both cases, the normalized Hodge–Higgs pullback ratio is
   \[
    s(f_n)\;=\;s(\tilde f_n)\;=\;\frac{(p-3)(p^n-1)}{(p-1)(p^n-3)},
   \]
   strictly improving the wild trace morphism ratio \(\frac{(p-3)p^{n-1}}{p^n-3}\) for every \(p\ge5\) and \(n\ge2\).

2. **Strict improvement of \(\mathcal H_T^\star(R_{5^n})\) above one-half.** Over \(\overline{\mathbf F}_5\), for every \(n\ge1\), every finite subset \(T\subset R_{5^n}(\overline{\mathbf F}_5)\), and every Weil-restriction-stable refinement \(\star\) (including **\(\mathcal O_6\)-QM**, **\(\mathbf Z\)-Trace-\(A_1\)**, **ET-Hodge**, **SS-Hodge**, **OS-Fibers**, and **Simple-Hasse**),
   \[
    \mathbf Q\cap\left(0,\;\frac{5^n-1}{2(5^n-3)}\right]\;\subseteq\;\mathcal H_T^\star(R_{5^n})\;=\;\mathcal H_T^\star\bigl(O_{(5^n+1)/2}\bigr).
   \]
   In particular, \(\sup\mathcal H_T^\star(R_{5^n})\ge\frac{1}{2}+\frac{1}{5^n-3}>\frac{1}{2}\) for every \(n\ge1\), and for the main test pair \(R_{125}:y^2=x^{125}-x\) and its ordinary companion \(O_{63}:y^2=x^{126}+x^{63}+1\),
   \[
    \mathbf Q\cap\left(0,\;\frac{31}{61}\right]\;\subseteq\;\mathcal H_T^\star(R_{125})\;=\;\mathcal H_T^\star(O_{63}),
   \]
   improving the previous trace lower bound \(25/61\) strictly past \(1/2\).

3. **Exact Wronskian matrix collapse and unconditional degree ceiling for all separable maps \(R_{5^n}\to B\).** Over \(\overline{\mathbf F}_5\), let \(n\ge2\) and let \(f:R_{5^n}\to B\) be **any** separable morphism (not assumed hyperelliptic-equivariant). Then:
   - the exact-differential kernel \(E(R_{5^n})=\ker(C:H^0(R_{5^n},\omega)\to H^0(R_{5^n},\omega))\) consists precisely of all differentials \((a_0(x)^5+x\,a_1(x)^5)\,dx/y\) with \(\deg a_0,\deg a_1\le\frac{5^{n-1}-1}{2}\);
   - the Bolza Wronskian identity \(W(\alpha,\beta)^2=\alpha\beta^5-\alpha^5\beta\) for \(\alpha=f^*(du/v)\), \(\beta=f^*(u\,du/v)\) collapses equivalently to the \(2\times2\) polynomial system
     \[
      a_0^5+x\,a_1^5\;=\;D\cdot\bigl(a_0+x^{5^{n-1}}a_1\bigr),\qquad
      b_0^5+x\,b_1^5\;=\;D\cdot\bigl(b_0+x^{5^{n-1}}b_1\bigr),\qquad
      D:=a_0b_1-a_1b_0\ne0;
     \]
   - consequently, the \(u\)-coordinate of \(f\) is \(u(x)=\frac{b_0(x)+x^{5^{n-1}}b_1(x)}{a_0(x)+x^{5^{n-1}}a_1(x)}\), which obeys the **unconditional degree ceiling**
     \[
      \deg(f)\;\le\;\frac{3\cdot5^{n-1}-1}{2}\;<\;\frac{5^n-3}{2}\;=\;g(R_{5^n})-1.
     \]
   In particular, no finite étale morphism \(R_{5^n}\to B\) exists for any \(n\ge2\); every separable morphism \(R_{25}\to B\) has \(\deg(f)\le7\) (ratio \(\le7/11\)); every separable morphism \(R_{125}\to B\) has \(\deg(f)\le37\) (ratio \(\le37/61\)); and asymptotically \(\deg(f)/(g(R_{5^n})-1)\le3/5\).

## Scope

Part 1 holds over \(\overline{\mathbf F}_p\) for every odd prime \(p\ge5\) and every \(n\ge2\). Parts 2 and 3 hold over \(\overline{\mathbf F}_5\) for every \(n\ge2\) without any symmetry or liftability hypothesis on the morphism \(f\).

[Proof](../../Proofs/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md)
