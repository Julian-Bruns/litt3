# Proof of power morphisms on Roquette curves, Hodge–Higgs spectra strictly above one-half, and the Wronskian degree ceiling for Bolza maps

[Statement](../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md).

## 1. Separable power morphisms \(R_{p^n}\to R_p\) and \(Z_{p^n}\to R_p\)

Fix an odd prime \(p\ge5\) and \(n\ge2\), and put \(d_n=\frac{p^n-1}{p-1}=1+p+\cdots+p^{n-1}\). Then \(d_n\equiv1\pmod p\) and \(d_n\equiv n\pmod2\).

- **Odd \(n\ge3\).** Since \(d_n\) is odd, \((d_n-1)/2\) is a nonnegative integer. Setting \(U=x^{d_n}\) and \(V=x^{(d_n-1)/2}y\) on \(R_{p^n}:y^2=x^{p^n}-x\) gives
  \[
   V^2\;=\;x^{d_n-1}(x^{p^n}-x)\;=\;x^{d_n+p^n-1}-x^{d_n}\;=\;x^{d_n+d_n(p-1)}-x^{d_n}\;=\;x^{pd_n}-x^{d_n}\;=\;U^p-U.
  \]
  Because \(dU/dx=d_n x^{d_n-1}=x^{d_n-1}\ne0\) in characteristic \(p\), \(f_n=(U,V):R_{p^n}\to R_p\) is separable; since \(V\in k(x,y)\setminus k(x)\), \(\deg(f_n)=[k(x):k(U)]=d_n\). The derivative \(dU/dx=x^{d_n-1}\) vanishes only at \(x=0\), so \(f_n\) is tamely ramified only at \(x=0\) and \(x=\infty\), each of index \(d_n\).

- **Even \(n\ge2\).** On \(R_{p^n}:y^2=x(x^{p^n-1}-1)\), \(\operatorname{div}_{R_{p^n}}(x)=2(0,0)-2\infty\) is even, and \(x\) is not a square in \(k(R_{p^n})\) because \(R_{p^n}\to\mathbf P^1_x\) is branched at the \(p^n-1\) nonzero roots of \(x^{p^n-1}-1\). Hence adjoining \(t=\sqrt x\) yields a connected finite étale double cover \(Z_{p^n}\to R_{p^n}\) with smooth model \(w^2=t^{2(p^n-1)}-1\) (\(w=y/t\)) of genus \(g(Z_{p^n})=p^n-2\). Setting \(U=t^{2d_n}\) and \(V=t^{d_n}w\) gives
  \[
   V^2\;=\;t^{2d_n}\bigl(t^{2(p^n-1)}-1\bigr)\;=\;t^{2d_n+2d_n(p-1)}-t^{2d_n}\;=\;U^p-U.
  \]
  Since \(dU/dt=2d_n t^{2d_n-1}=2t^{2d_n-1}\ne0\) (as \(p>2\)), \(\tilde f_n:Z_{p^n}\to R_p\) is separable of degree \([k(t):k(U)]=2d_n\).

In both cases,
\[
 \frac{\deg(f_n)\cdot(g(R_p)-1)}{g(R_{p^n})-1}
 \;=\;\frac{d_n\cdot\frac{p-3}{2}}{\frac{p^n-3}{2}}
 \;=\;\frac{(p-3)(p^n-1)}{(p-1)(p^n-3)}
 \;=\;\frac{2d_n\cdot\frac{p-3}{2}}{p^n-3}
 \;=\;\frac{\deg(\tilde f_n)\cdot(g(R_p)-1)}{g(Z_{p^n})-1}.
\]
Because \(\frac{p^n-1}{p-1}=p^{n-1}+p^{n-2}+\cdots+1>p^{n-1}\) for all \(n\ge2\), this strictly beats the wild trace morphism ratio \(\frac{(p-3)p^{n-1}}{p^n-3}\).

## 2. Improvement of \(\mathcal H_T^\star(R_{5^n})\) above one-half

For \(p=5\), \(R_5=B\) satisfies \(\mathcal H_{T'}^\star(B)=\mathbf Q\cap(0,1]\) for every finite set \(T'\subset B(\overline{\mathbf F}_5)\) and every Weil-restriction-stable refinement \(\star\) (by [normalized Hodge–Higgs spectra](../curve_arithmetic/normalized_hodge_higgs_spectra_of_abelian_schemes.md) and [Shimura reduction](../deformations/subquotient_closure_and_shimura_reduction_of_arakelov_tight_families.md)). Given any finite set \(T\subset R_{5^n}(\overline{\mathbf F}_5)\) and any \(s\in\mathbf Q\cap(0,\frac{5^n-1}{2(5^n-3)}]\), put \(s':=s\cdot\frac{2(5^n-3)}{5^n-1}\in\mathbf Q\cap(0,1]\). For odd \(n\), set \(T'=f_n(T)\subset B(\overline{\mathbf F}_5)\) and choose a witness \(A'\to B\) of type \(\star\), ordinary along \(T'\), with normalized Hodge degree \(s'\); pulling back along the separable morphism \(f_n:R_{5^n}\to B\) produces a witness \(f_n^*A'\to R_{5^n}\) of type \(\star\), ordinary along \(T\), with normalized Hodge degree \(s(f_n)\cdot s'=s\). For even \(n\), choose \(A'\to B\) ordinary along \(\tilde f_n(\pi^{-1}(T))\) with normalized Hodge degree \(s'\) and take the Weil restriction \(\operatorname{Res}_{Z_{5^n}/R_{5^n}}(\tilde f_n^*A')\) along the finite étale double cover \(\pi:Z_{5^n}\to R_{5^n}\), which preserves type \(\star\), ordinarity along \(T\), and normalized Hodge degree \(s(\tilde f_n)\cdot s'=s\). Finally, \(\mathcal H_T^\star(R_{5^n})=\mathcal H_T^\star(O_{(5^n+1)/2})\) by finite-étale commensurability ([ordinary companions](tame_covers/ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md)).

## 3. Exact Wronskian matrix collapse and unconditional degree ceiling for \(R_{5^n}\to B\)

Let \(p=5\), \(n\ge2\), and set \(q:=5^n\), \(q_1:=5^{n-1}\). On \(R_q:y^2=x^q-x\), \(H^0(R_q,\omega)\) has basis \(\{x^j dx/y:0\le j\le(q-3)/2\}\). Since \((x^q-x)^2=x^{2q}-2x^{q+1}+x^2\) has exponents congruent to \(0,1,2\pmod5\), the Cartier operator \(C(x^j dx/y)=C(x^j(x^q-x)^2 dx/y^5)\) vanishes on \(x^j dx/y\) if and only if \(j\equiv0\text{ or }1\pmod5\). Thus every \(\alpha\in E(R_q)=\ker(C|_{H^0(R_q,\omega)})\) has the unique form
\[
 \alpha\;=\;\bigl(a_0(x)^5+x\,a_1(x)^5\bigr)\frac{dx}{y},\qquad\deg a_0,\deg a_1\;\le\;\left\lfloor\frac{q-3}{10}\right\rfloor\;=\;\frac{q_1-1}{2}.
\]

Let \(f:R_q\to B\) be any separable morphism, and set \(\alpha=f^*(du/v)=A(x)dx/y\), \(\beta=f^*(u\,du/v)=B(x)dx/y\). By [Wronskian recognition](../cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md), \(\alpha,\beta\in E(R_q)\) are linearly independent and satisfy \(W(\alpha,\beta)^2=\alpha\beta^5-\alpha^5\beta\), which after multiplying by \(y^6/(dx)^6\) becomes the polynomial identity
\[
 (x^q-x)(AB'-A'B)^2\;=\;AB^5-A^5B.
\]
Writing \(A=a_0^5+x a_1^5\) and \(B=b_0^5+x b_1^5\) gives \(A'=a_1^5\), \(B'=b_1^5\), and therefore \(AB'-A'B=(a_0b_1-a_1b_0)^5=D^5\) where \(D:=a_0b_1-a_1b_0\ne0\) (since \(\alpha,\beta\) are linearly independent). Substituting into \((x^q-x)D^{10}=AB^5-A^5B\) and separating exponents congruent to \(0\) and \(1\pmod5\) yields
\[
 x^q D^{10}=(a_0^5 b_0^{25}-a_0^{25}b_0^5)+x^5(a_0^5 b_1^{25}-a_1^{25}b_0^5),\qquad
 -D^{10}=(a_1^5 b_0^{25}-a_0^{25}b_1^5)+x^5(a_1^5 b_1^{25}-a_1^{25}b_1^5).
\]
Extracting \(5\)-th roots gives the matrix identity
\[
 \begin{pmatrix}a_0&b_0\\a_1&b_1\end{pmatrix}\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}a_0^5&a_1^5\\b_0^5&b_1^5\end{pmatrix}\begin{pmatrix}1\\x\end{pmatrix}\;=\;D^2\begin{pmatrix}x^{q_1}\\-1\end{pmatrix}.
\]
Multiplying on the left by the adjugate \(\bigl(\begin{smallmatrix}b_1&-b_0\\-a_1&a_0\end{smallmatrix}\bigr)\) and dividing by \(D\ne0\) yields precisely
\[
 a_0^5+x\,a_1^5\;=\;D\cdot\bigl(a_0+x^{q_1}a_1\bigr),\qquad
 b_0^5+x\,b_1^5\;=\;D\cdot\bigl(b_0+x^{q_1}b_1\bigr).
\]
Dividing the second identity by the first cancels \(D\), expressing the \(u\)-coordinate of \(f\) as
\[
 u\;=\;\frac{\beta}{\alpha}\;=\;\frac{B(x)}{A(x)}\;=\;\frac{b_0(x)+x^{q_1}b_1(x)}{a_0(x)+x^{q_1}a_1(x)}\in k(x).
\]
Since \(u\in k(x)\) and \(f^*(du/v)=\alpha\ne0\) forces \(v=f^*(v)\notin k(x)\), the degree of \(f\) equals \(\deg(u)\). Both numerator and denominator of \(u\) have degree at most \(q_1+\frac{q_1-1}{2}=\frac{3q_1-1}{2}\), so
\[
 \deg(f)\;=\;\deg(u)\;\le\;\frac{3\cdot5^{n-1}-1}{2}\;<\;\frac{5^n-3}{2}\;=\;g(R_{5^n})-1
\]
for every \(n\ge2\) (since \(5^n-3-(3\cdot5^{n-1}-1)=2\cdot5^{n-1}-2>0\)).
