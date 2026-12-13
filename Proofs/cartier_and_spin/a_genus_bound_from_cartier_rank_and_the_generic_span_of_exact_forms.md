# Proof by strict decrease of jet ranks

[Statement](../../Theorems/cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md). Write \(D_n\) for \(n\) general points and set
\[
 W_n=H^0(\omega_X(-qD_n)),\qquad h_n=\dim_k W_n,\qquad
 s_n=\dim_{K^q}K^q W_n=h_n-h_{n+1}.
\]
The last equality and the strict decrease used below are the [jet rank lemma](equal_successive_jet_ranks_and_pure_pole_multipliers.md).

## All powers

If \(n\ge r_e\), then \(W_n\subset\ker C^e\). Indeed \(C^e(t^q\alpha)=t C^e(\alpha)\) for regular \(\alpha\), so the image vanishes at points detecting the entire Cartier image. In a separating variable \(x\), rational differentials killed by \(C^e\) omit the basis term \(x^{q-1}dx\) over \(K^q\). Thus
\[
                   0\le s_n\le u_e\le q-1.
\]

**The extra condition at positive rank.** We show \(s_{r_e}\le q-2\) if \(p\) is odd and \(0<r_e<g\). Put \(r=r_e\) and take general \(D=A+Q\) of degree \(r+1\). Use the function \(f_Q\) of the [principal-part construction](equal_successive_jet_ranks_and_pure_pole_multipliers.md#producing-a-separating-multiplier). Write it locally as \(a_Pt_P^{-q}+h_P\) at \(P\in D\). Each \(a_P\ne0\), since any \(r\) of the \(r+1\) evaluations are independent on \(\operatorname{im} C^e\).

At a chosen \(P\in A\) we may assume that \(h_P\) is nonconstant modulo \(t_P^q\). Indeed the sequence
\[
  0\longrightarrow\mathcal O_X\xrightarrow{F^e} F_*^e\mathcal O_X
       \longrightarrow F_*^e\mathcal O_X/\mathcal O_X\longrightarrow0
\]
identifies global sections of the quotient with \(\ker F^e\) on first cohomology. The section obtained from \(f_Q\) by removing its pure polar terms corresponds to \(\eta_Q\) up to sign. Its value at \(P\) is \(h_P\bmod (k+t_P^q k[[t_P]])\). Since the kernel is nonzero, its sections do not all vanish at a general \(P\). With \(A\) fixed, the \(\eta_Q\) span the kernel even when \(Q\) ranges over any nonempty open set.

The principal parts \(a_P^2 t_P^{-2q}\) have obstruction in \(\operatorname{im}F^e\) since they are \(q\)-th powers. Cancel this obstruction by adding scalar multiples of \(t_P^{-q}\) at \(P\in A\), and realize the resulting principal parts by a rational function \(z\). Then \(f_Q^2-z\) has poles bounded by \(qD\). At the chosen \(P\) the cross term \(2a_Pt_P^{-q}h_P\) contributes a nonzero polar term of order strictly between zero and \(q\). Hence \(f_Q\) and \(f_Q^2-z\) are independent **modulo** \(H^0(\mathcal O_X(q(D-P)))\). Both \(D\) and \(D-P\) are general. Riemann–Roch gives
\[
 q-s_r=h^0(\mathcal O_X(qD))-h^0(\mathcal O_X(q(D-P)))\ge2.
\]

**Summation.** If \(r_{e-1}>r_e\), the jet rank lemma gives \(s_{n+1}<s_n\) for \(n\ge r_e\) whenever \(s_n>0\). Hence \(s_{r_e+j}\le (b_e-j)_+\). Summing these bounds gives the residual section estimate, since \(h_n=0\) for large \(n\).

If \(r_{e-1}=r_e\), use the first index \(i\) with \(r_i=r_e\). The space for \(qD_n\) lies in the one for \(p^iD_n\). One has \(u_i\le u_e\) since the kernel only grows and the scalar field shrinks, and thus \(b_i\le b_e\) for \(i>0\). This gives the section bound also in this case. When \(i=0\), \(g\) general points already kill all regular differentials.

Imposing \(qD_{r_e}\) costs at most \(qr_e\) conditions. Adding the residual bound proves the genus inequality. Riemann–Hurwitz gives the stated estimate for every cover, since pullback of differentials is injective and commutes with Cartier.

## Equality examples

The smooth plane curve \(1+x^{q+1}+y^{q+1}=0\) has genus \(\binom q2\). By adjunction its regular forms have basis \(x^iy^j\,dx/y^q\) for \(i,j\ge0,\ i+j\le q-2\). Here \(y=-(1+x^q x)/y^q\) is linear in \(x\) over \(K^q\), so the coefficient of \(x^{q-1}\,dx\) is always zero. Thus \(C^e=0\).

In characteristic two take the smooth model of \(y^2+y=x^{2g+1}\). The sole branch point is infinity with jump \(2g+1\), so \(dx\) has divisor \((2g-2)\infty_X\) and the genus is \(g\). On the basis \(x^i\,dx\) for \(0\le i<g\), Cartier retains just the odd exponents, giving rank \(\lfloor g/2\rfloor\).

In characteristic three take the curve of bidegree \((3,3)\) on \(\mathbf P^1\times\mathbf P^1\) given by
\[
                1+x^3 y^3 +x y^3+x^3 y=0 .
\]
It is smooth, since the partials in this chart are \(y^3,x^3\), and in reciprocal coordinates the equation is \(1+u^2+v^2+u^3v^3=0\) with simple boundary intersections. At the remaining corner \(u=1/x=0,\ y=0\) the equation \(u^3+y^3+u^2y^3+y=0\) has nonzero \(y\)-partial, and the other corner is symmetric. A smooth divisor of positive bidegree here is connected by intersection. The genus is four and adjunction gives the basis \(1,x,y,xy\) times \(dx/x^3\). Since \(y=-(1+x^3y^3+y^3 x)/x^3\), only the last form has a nonzero \(x^2\) coefficient over \(K^3\), giving rank one. For other genus-four examples see [Zhou, equation (4)](https://arxiv.org/pdf/2003.12764#page=8).

## Fixed initial points for one Cartier step

We give the additional argument since exchanging a fixed point with a general one need not preserve jet ranks. In this part \(q=p\), \(u=u_1\) and \(\rho(W)=\dim_{K^p}K^p W\).

For nonzero \(K^p\)-subspaces \(L,M\subset K\) whose product span \(LM\) is proper in \(K\),
\[
            \dim LM\ge\dim L+\dim M-1
            \tag{1}
\]
over \(K^p\). Here is a proof valid for this inseparable extension. Scale \(M\) to contain \(1\) and induct on \(\dim M\), starting with dimension one. Otherwise some \(v\in L\) satisfies \(vM\not\subset L\), since any element of \(M\setminus K^p\) generates this prime degree extension. Replace the pair by
\[
           L+vM,\qquad M\cap v^{-1}L .
\]
The second space contains \(1\) and has smaller dimension. The sum of dimensions is unchanged and the product lies in \(LM\). This proves (1). The same inequality holds with differentials in the second factor by dividing by \(dx\).

Take \(A\) as in the statement. The [principal-part construction](equal_successive_jet_ranks_and_pure_pole_multipliers.md#producing-a-separating-multiplier) for \(e=1\) uses only injectivity of evaluation on \(A\). It gives functions \(f_Q\) with sole principal parts \(t_Q^{-p}\) at \(Q\) and \(-c_P^p t_P^{-p}\) at \(P\in A\), for the projection \(\eta_Q=\xi_Q-\sum_{P\in A}c_P\xi_P\in\ker F\). Their differentials span \(\ker C\) as \(Q\) ranges over any nonempty open set away from \(A\). Indeed
\[
 0\longrightarrow\mathcal O_X\xrightarrow{F} F_*\mathcal O_X
       \xrightarrow{d} B_1\longrightarrow0
\]
in absolute Frobenius notation identifies global exact forms with \(\ker F\). Subtracting the principal parts gives regular local primitives of \(df_Q\), so its connecting class is \(\eta_Q\) up to sign.

Hence one can choose successive general \(Q_1,\ldots,Q_u\) so that
\[
            1,f_{Q_1},\ldots,f_{Q_u}
\]
are independent over \(K^p\). At each step choose \(df_Q\) outside the previous \(K^p\)-span, possible on every nonempty open set by the spanning assertion. Differentiating a relation gives independence because \(\ker(d:K\to\Omega_K)=K^p\). We may simultaneously impose the generic jet rank condition for the space then under consideration.

For this fixed-divisor argument, reset the notation to \(D_j=A+Q_1+\cdots+Q_j\), \(W_j=H^0(\omega_X(-pD_j))\) and \(L_j=\langle 1,f_{Q_1},\ldots,f_{Q_j}\rangle_{K^p}\). If \(\omega\in W_j\), then \(C\omega\) vanishes along \(A\), hence is zero. Indeed \(C(t^p\alpha)=t C(\alpha)\) for regular \(\alpha\).

For every \(i\le j\), \(f_{Q_i}\omega\) is regular. At each point of \(A\) write \(f_{Q_i}=a/t^p+h\) with \(h\) regular. Then
\[
 C(f_{Q_i}\omega)=a^{1/p}t^{-1}C\omega+C(h\omega)
\]
vanishes there. The first term is zero and the second vanishes by the order of \(\omega\). Evaluation on \(A\) therefore gives \(C(f_{Q_i}\omega)=0\) globally. This proves
\[
                 L_j(K^p W_j)\subset K^p\ker C .
\]
The right side has dimension \(u\le p-1\), since rational exact forms omit the basis term \(x^{p-1}\,dx\). If \(W_j\ne0\), (1) gives \(j+\rho(W_j)\le u\). In particular \(W_u=0\).

The successive drops from \(W_j\) to \(W_{j+1}\) are thus at most \(u-j\) by the jet rank formula. Summing backwards gives the asserted section bound with \(A\) fixed.
