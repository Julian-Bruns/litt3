# The Frobenius equation for a Roquette quotient

Write \(\alpha=f^*(du/v)\) and \(\beta=f^*(u\,du/v)\) for a separating map \(f:R_Q\to R_q\), using \(u,v\) also for the pulled-back functions. Both forms are regular and Cartier-killed. With \(\eta=dx/y\), the [Cartier formula](../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md) gives
\[
\alpha=(A^5+xB^5)\eta,\qquad \beta=(C^5+xD^5)\eta,
\qquad \deg A,\deg B,\deg C,\deg D\le (Q/5-1)/2.
\]
Their ratio is \(u\in k(x)\), and \(u\) is separating with rational-map degree \(\deg f\). Write \(P=A^5+xB^5,\ S=C^5+xD^5,\ \Delta=AD-BC\). The Wronskian is \(\Delta^5 dx\,\eta^2\), and \(\Delta\ne0\) by separability. On \(R_q\) the Wronskian of \(du/v,u\,du/v\) has square \((u^q-u)(du/v)^6\). Pulling back and multiplying by \(P^{q-5}\) gives
\[
\Delta^{10}(x^Q-x)P^{q-5}=P S^q-P^q S.
\]
Set \(X=x^{Q/5}\) and \(s=q/5\). Comparing the coefficients of \(1,x\) over \(k(x)^5\) and taking fifth roots gives
\[
\Delta^2P^{s-1} X=A S^s-C P^s,\qquad
-\Delta^2P^{s-1}=B S^s-D P^s.
\]
Eliminating \(\Delta^2 P^{s-1}\) yields \(u^s=(C+XD)/(A+XB)\).

Divide \(A,B,C,D\) by their common factor in this last ratio. The resulting primitive coefficients are \(s\)-th powers. To prove this, differentiate the ratio while its left side is a fifth power. At each stage the power of \(x\) in the role of \(X\) is divisible by five, and the coefficient degrees are at most half that power minus one half. Hence a polynomial in \(X\) of degree two whose coefficient degrees are bounded by twice that bound minus one can vanish only if every coefficient vanishes. The two linear forms in a formal indeterminate \(X\) are coprime by the nonzero determinant. The derivative identity then says that all four coefficients have a common logarithmic derivative. This derivative is polynomial by primitivity and is zero by the degree of a nonzero polynomial's derivative. The coefficients are fifth powers over the perfect ground field. Taking fifth roots preserves primitivity and the degree bounds, so iteration proves the claim. Taking the \(s\)-th roots gives the first expression for \(u\) in the statement, and the original ratio \(S/P\) gives the second.

Put \(t=\max(\deg a,\deg b,\deg c,\deg d)\). The polynomials \(a^q+xb^q,\ c^q+xd^q\) have a squarefree greatest common divisor dividing \(ad-bc\). At a common root one row has a nonzero entry by primitivity, and its polynomial has simple derivative there, either \(b^q\) or \(d^q\). The divisibility follows by taking the determinant with the \(q\)-th powers of the second column. Their degree maximum is at least \(qt\), so \(\deg u\ge(q-2)t\). The other expression gives \(\deg u\le L+t\). Hence \((q-3)t\le L\). If \(n<2m\), then \(L\le q/5\), so \(t=0\) and the displayed rational function would be inseparable.

The maximum degree of \(a+x^Lb,\ c+x^Ld\) is at least \(L\), since \(b,d\) are not both zero and \(t<L\). Their common factor divides \(ad-bc\) as well, so \(\deg u\ge L-2t\). If \(2m<n<3m\), write \(L=qR\) with \(R=5^{n-2m}\le q/5\). We have \(t\le R\) from \((q-3)t\le L\), and \(q t+1\ge \deg u\ge qR-2t\) forces \(t=R\).

Let \(H\) and \(H_0\) be the common factors of the two presentations. The ratio identity gives
\[
H(a^q+xb^q)=\lambda H_0(a+x^{qR}b)
\]
for a scalar \(\lambda\ne0\), and the same equation for \(c,d\). Each \(x^{qi}\) block on the left has coefficient of degree at most \(2R+1<q\). On the right the terms are confined to the blocks beginning at \(0\) and \(qR\), since the coefficient degrees are at most \(3R<q\). Hence \(a,b,c,d\) have only degrees \(0\) and \(R\). The ratio would now belong to \(k(x^R)\), contrary to separability.

## Equality of the Hermitian pencils when \(Q=q^2\)

Now \(L=q\) and \(t=1\), since \(t=0\) is inseparable. Write \(N=a+x^qb,\ M=c+x^qd,\ N_0=a^q+xb^q,\ M_0=c^q+xd^q\). Both pairs have the same maximum degree, either \(q\) or \(q+1\). Their monic common factors \(H=\gcd(N,M)\) and \(H_0=\gcd(N_0,M_0)\) therefore have the same degree, at most two, and
\[
H N_0=\lambda H_0 N,\qquad H M_0=\lambda H_0 M
\]
for some nonzero scalar \(\lambda\). Write each coefficient as a linear polynomial, for instance \(a=a_0+a_1x\). The terms below \(x^q\) and the terms divisible by \(x^q\) separate in these two identities since \(\deg H=\deg H_0\le2\). Thus \(H\) divides each of \(H_0a,H_0b,H_0c,H_0d\). Primitivity gives \(H=H_0\). Rescale the four coefficients by a common scalar with \((q-1)\)-st power \(\lambda^{-1}\). Then \(N_0=N\) and \(M_0=M\). For example \(a_0,b_1\in\mathbf F_q,\ a_1=b_0^q,\ b_0\in\mathbf F_{q^2}\), and likewise in the other row. In homogeneous coordinates \(N,M\) are Hermitian binary forms, which remain Hermitian after projectivities of the source over \(\mathbf F_{q^2}\) and linear combinations over \(\mathbf F_q\).

Let \(\delta=ad-bc\), treated as a homogeneous quadratic. The identities \(N=a^q+xb^q,\ M=c^q+xd^q\) give
\[
u'=\frac{\delta^q}{N^2},\qquad u^q-u=\frac{(x^{q^2}-x)\delta^q}{N^{q+1}}.
\]
Since \(v/y\in k(x)\) by hyperelliptic equivariance, the second identity makes \(\delta\) a square up to a nonzero scalar. Therefore its projective vanishing divisor is one double point. This point must be common to \(N,M\). Indeed, at a root \(r\) of \(\delta\) where \(N\ne0\), \(c-u(r)a\) and \(d-u(r)b\) vanish at \(r\). Expanding \(M-u(r)N\) in \(x-r\) gives only a linear term and a term of degree \(q+1\). The linear term vanishes by \(u'(r)=0\), so the local index is \(q+1\). Its different is then \(q\), whereas a double root of \(\delta\) would give \(2q\). Swapping the two forms or moving infinity handles every point outside their common zero set.

A common zero \(r\) of \(N,M\) lies in \(\mathbf P^1(\mathbf F_{q^2})\): at a finite zero, substituting \(a(r)=-r^q b(r),\ c(r)=-r^q d(r)\) into \(N_0,M_0\) gives this because \(b(r),d(r)\) cannot both vanish. At least one derivative \(N'=b^q,\ M'=d^q\) is nonzero there, so the common multiplicity is one. Every common zero is a zero of \(\delta\); hence this is the unique common zero. Move it to infinity by a projectivity over \(\mathbf F_{q^2}\). Then \(b,d\) are constant, and \(\delta\) is constant on the affine chart since it has its double zero at infinity. Its linear coefficient \(\overline b d-b\overline d\) vanishes, where the bar denotes \(q\)-Frobenius. Thus \(b,d\) are proportional over \(\mathbf F_q\), and a target projectivity over that field gives
\[
u=\gamma x^q+\gamma^q x+\beta,\qquad
\gamma\in\mathbf F_{q^2}^{\times},\quad \beta\in\mathbf F_q .
\]
This is the trace preceded by an \(\mathbf F_{q^2}\)-scaling and followed by an \(\mathbf F_q\)-translation. These projectivities lift to the respective Roquette curves since they preserve the branch sets. The sign of the ordinate is accounted for by the hyperelliptic involution.

[Statement](../../Theorems/quotient_geometry/separating_maps_between_nearby_roquette_exponents.md)
