# The leading Euler coefficient is a finite ring Gauss sum

Put \(M=P^2F\), \(m=\deg M\) and \(\psi(t)=\zeta^t\). The coefficient in degree \(n\) of \(L\) sums the prescribed weights over monic polynomials \(f\) of degree \(n\) coprime to \(M\), with zeros counted with multiplicity. The quadratic weight is the product of quadratic characters of \(f(\gamma)\) at the places of \(PF\), by resultants and the fact that \(-1\) is square. At a finite pole \(\gamma\) of \(A\) put \(a_\gamma=N(\gamma)/P'(\gamma)\). The rational function evaluated at the roots of \(f\) contributes the exponent
\[
 f_{n-1}+cn-\sum_{P(\gamma)=0} a_\gamma f'(\gamma)/f(\gamma),
\]
where the sum is over geometric roots. This follows by the logarithmic derivative of \(f\). All weights except \(\psi(f_{n-1}+cn)\) therefore depend only on \(f\bmod M\). If \(n>m\), vary the next-to-leading coefficient of the monic quotient of \(f\) by \(M\); the additive character sums to zero. At \(n=m\) put \(f=M+r\) with \(\deg r<m\). Up to \(\psi(M_{m-1}+cm)\) the top coefficient is the sum over \(r\bmod M\) of the multiplicative weight just described times \(\psi(r_{m-1})\).

The coefficient \(r_{m-1}\) is the sum of the residues of \(r\,dZ/M\) at the finite roots of \(M\). At a place of \(F\) with residue field \(K_\gamma\), it is the trace of \(u/M'(\gamma)\), with \(u=r(\gamma)\). The sum of the resulting additive character against the quadratic character of \(u\) is \(\chi_{K_\gamma}(M'(\gamma))\) times the quadratic Gauss sum of \(K_\gamma/\mathbf F_5\). In degree \(s=[K_\gamma:\mathbf F_5]\) that Gauss sum is \((-1)^{s-1}(\sqrt5)^s\). Indeed it equals the sum of \(\psi\circ\operatorname{Tr}(y^2)\) over \(y\in K_\gamma\). Diagonalizing this trace quadratic form gives the sign of its discriminant. A square root of the discriminant is the determinant of an embeddings matrix, and Frobenius acts on its rows by an \(s\)-cycle. Since \(M'(\gamma)=P(\gamma)^2F'(\gamma)\), the product of the signs \(\chi_{K_\gamma}(M'(\gamma))\) is the sign of Frobenius on the roots of \(F\) by the same discriminant argument. It cancels the product of the signs \((-1)^{s-1}\).

At a place of \(P\) put \(M_\gamma=M/(Z-\gamma)^2\). The two independent residue coordinates are \(u=r(\gamma)\ne0\) and \(v=r'(\gamma)\). The additive exponent at the place is the trace of
\[
 \big(M_\gamma(\gamma)^{-1}-a_\gamma/u\big)v
 -u M'_\gamma(\gamma)/M_\gamma(\gamma)^2.
\]
The sum over \(v\) vanishes unless \(u=a_\gamma M_\gamma(\gamma)\), in which case it contributes \(|K_\gamma|\) times a fifth root of unity. The remaining quadratic sign is \(\chi_{K_\gamma}(a_\gamma M_\gamma(\gamma))=\chi_{K_\gamma}(NP'F(\gamma))\), since \(M_\gamma(\gamma)=P'(\gamma)^2F(\gamma)\). The Chinese remainder decomposition multiplies these local factors. Their magnitudes give \(5^{m/2}\), and their signs give the claimed resultant. A rational fifth root of unity is one.
