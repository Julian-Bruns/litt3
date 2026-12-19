# Interpolation by osculating planes on a rational normal curve

## The elementary modifications

Take infinity outside \(B\cup S\). The graph equation defining \(S\) has bidegrees giving \(ps+1\) zeros counted with multiplicity. At each zero the derivative of the first coordinate in a local parameter is a unit and that of the other is zero.

Write a regular form as \(P(t)\,dt/y\), with \(\deg P\le g-1\). Since \(y^p=y f^m\), the Cartier coefficient rule says that the form is exact precisely when
\[
                    P f^m=\sum_{i=0}^{p-2} h_i(t)^p t^i .
\]
The right side has degree at most \(pg+p-2\) exactly when \(\deg h_i\le g\). At each branch point \(b\), reduction modulo \((t-b)^m\) replaces \(h_i(t)^p\) by \(h_i(b)^p\). Thus divisibility by \(f^m\) is precisely the condition that \(\sum h_i(b)T^i\) belong to \(L_{b^{1/p}}\). Conversely division gives the stated bound on \(\deg P\). This proves the section identification. Homogenizing the identity makes the coefficient variable transform by the inverse Frobenius twist.

Use the perfect alternating pairing on \(V=\operatorname{Sym}^{p-2} k^2\) induced by the determinant. On pure powers of linear forms it is the \((p-2)\)-nd power of their determinant, extending by bilinearity. In monomial coordinates it pairs opposite indices by signed inverse binomial coefficients, all defined and nonzero. The \(L_z\) are Lagrangian, as seen at zero and by changing coordinates. Distinct ones are complementary by degree.

On \(\mathcal E_B\) the form takes values in \(\mathcal O(2g)(-B)\simeq\mathcal O(-2)\). It is perfect there. Locally at a branch point use a symplectic basis with first half spanning the required plane and multiply the second half by a parameter.

The subbundle \(L_{\phi(t)}\) in the constant bundle is \(\mathcal O(-ms)^m\), by multiplication of arbitrary forms of degree \(m-1\) by the \(m\)-th power of the moving linear factor. After twisting by \(g\) its intersection with \(\mathcal E_B\) requires vanishing just at \(D\), by complementarity. This intersection is saturated, since the quotient embeds into a vector bundle. It gives the subbundle \(\mathcal O(r)^m\) and the perfect pairing identifies the quotient with its dual twisted by \(-2\). Local Lagrangian splittings exist by symplectic bases. Their differences are symmetric maps from the quotient to the subbundle by isotropy. Pairing the resulting boundary with a second quotient section by Serre duality gives the symmetric matrix in the statement.

## Reading the forms

For \(r\ge-1\) the quotient has no sections. Write \(\phi=U/W\) in coprime homogeneous coordinates of degree \(s\). Every section then has coefficient polynomial
\[
        D(t)(W(t)T-U(t))^m\sum_{i=0}^{m-1} c_i(t)T^i .
\]
Taking \(p\)-th powers of the coefficients and substituting \(T=t\) yields the factor \(D^p(tW^p-U^p)^m\). Since \(tW^p-U^p\) cuts out \(S\), division by \(f^m\) gives \(A^m D^{p-m}\) up to scalar, as claimed. To read orders, move the point below to zero and keep infinity off the marks. The factor \(dt/y\) is a unit differential there. Once the common factor is removed the monomials \(t^{pj+i}\) form a basis, with distinct orders \(e(pj+i)\) starting at zero. This also proves the fixed divisor assertion. Finally for a subset obtained by removing \(h\) points from \(\mathbf P^1(\mathbf F_q)\), one has \(r=(s-1-h)/2\).

## Reading successive digits

For \(y^2=P(t)^p-t\), the regular forms are spanned by \(\omega_j=t^j dt/y\), \(0\le j<g\). Expanding \((P(t)^p-t)^m\) against \(t^j dt/y^p\) shows that \(C\omega_{pi+d}=0\) for \(0\le d<m\), and \(C\omega_{pi+m}=(-1)^m\omega_i\). For \(p\deg P=p^a\), the indices with last digit \(m\) leave exactly \(0\le i<(p^{a-1}-1)/2\). At step \(l\) the new killed indices supplied by this rule number \(m(p^{a-l}+1)/2\), disjoint from all earlier ones. Equality at the first step follows from the full kernel above with \(\phi=P\), since infinity belongs to the branch set and to the comparison set.