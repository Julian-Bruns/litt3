# Proof of descent by hyperelliptic inversion

The [Raynaud theta formula](../../Theorems/cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md) shows that \(a(X_1)<5\) forces every block length of the Cartier kernel to stabilize at its level-one length. Thus \(a(X_n)=a(X_1)\) for every \(n\ge1\). If there is a Bolza map, its two independent canonical pullbacks lie in the Cartier kernel, so \(a(X_1)\ge2\). When equality holds they span the entire kernel. Every automorphism of \(X_n\) therefore preserves this plane and the embedded Bolza field. Indeed, writing the pulled-back pair as \(\alpha=dx/y,\ \beta=x\,dx/y\), the formulae \(x=\beta/\alpha,\ y=dx/\alpha\) recover that field and are preserved under invertible changes of basis.

The hyperelliptic involution of \(X\) acts by inversion on \(H^1_{\mathrm{et}}(X,\mathbf Z/5^n)\). For \(n=1\) this follows from Artin–Schreier and its action on \(H^1(\mathcal O_X)\). The invariant part of the latter is zero since the quotient line has genus zero and the involution has invertible order. For higher \(n\), the finite étale cohomology exact sequences for the reduction of the constant coefficient groups show that the \(+1\)-eigenspace vanishes inductively, since taking invariants under the involution is exact on \(5\)-primary modules. Thus the involution lifts to \(X_n\) and acts on the deck group by inversion. A lift has order two because its square lies in the cyclic deck group, commutes with the lift, and equals its own inverse.

An order-five subgroup of \(\operatorname{Aut}(B)\) is conjugate to the translations of \(x\) by \(\mathbf F_5\). This follows by reducing to the action on the six Weierstrass points \(\mathbf P^1(\mathbf F_5)\), whose stabilizer on the line is \(\operatorname{PGL}_2(\mathbf F_5)\) and whose action lifts to \(B\). Any automorphism inverting the translations has reduced action \(x\mapsto -x+c\), since it must fix infinity. Each of its two lifts has square the hyperelliptic involution, as it sends \(y\) to \(d y\) with \(d^2=-1\). Hence an order-two lift on \(X_n\) cannot invert a nontrivial order-five image on \(B\). The cyclic deck group acts trivially on the embedded Bolza field. The map factors through \(X\) and remains étale there.

For genus two and \(5\)-rank one, every finite \(5\)-group quotient of the étale fundamental group is cyclic by the Frattini generator criterion applied to \(H^1_{\mathrm{et}}(X,\mathbf F_5)\). All nontrivial cyclic covers occur in the unique \(\mathbf Z_5\)-tower, by the lifting argument in the theta proof. This includes all covers whose geometric Galois closure is a \(5\)-group. A direct étale map \(X\to B\) would have degree one by genus, contrary to their different \(5\)-ranks.

## A nonisotrivial family and an exact calculation at \(c=1\)

Put \(f=x^5+x^4+c x\). On the two affine charts over the \(x\)-line, \(H^1(\mathcal O_X)\) has Čech basis \(y/x,y/x^2\). Frobenius has semilinear matrix \(\left(\begin{smallmatrix}0&2\\0&1\end{smallmatrix}\right)\), using the coefficients of \(f^2\) at \(5j-i\) for row \(i\), column \(j\). Thus the \(5\)-rank is one and \(b=y(4/x+2/x^2)\) is a nonzero Frobenius-fixed class. Decompose \(b^5-b=h_U+h_\infty\), putting the terms \(x^r y\) with \(r\ge0\) in \(h_U\); the remaining exponents satisfy \(r\le-3\). The étale quintic is given by \(z^5-z=h_U\) on the finite chart and by \((z-b)^5-(z-b)=-h_\infty\) around infinity. Its Čech class is nonzero, giving geometric connectedness.

At \(c=1\),
\[
 h_U=y(4x^5+3x^4+4x^3+3x).
\]
Use coefficients \(z^j x^r\) and \(z^j x^r y\) for \(0\le j\le4\), \(r\ge0\), with pole order of \(x^r\) or \(x^ry\) at infinity at most \(2+3(4-j)\), and multiply each by \(dx/y\). Order them by increasing \(j\), then increasing pole order. Require after substituting \(z=(z-b)+b\) that every coefficient of \((z-b)^i\) have pole order at most two. This tests regularity because \(dx/y\) has order two at infinity and the algebra at that chart is free on the powers of \(z-b\). Applying the triangular change of basis in reverse gives the initial pole bound since \(b\) has pole order three. All computations reduce \(y^2=f\).

The resulting subspace has dimension six. In its reduced echelon basis the Cartier matrix, with image columns, is
\[
 \begin{pmatrix}
 0&0&2&0&3&0\\
 2&1&3&0&1&0\\
 0&0&3&0&1&0\\
 0&0&0&0&0&3\\
 0&0&1&0&2&0\\
 0&0&0&0&0&0
 \end{pmatrix}.
\]
For a direct replay, expand \(z^j=(z^5-h_U)^j\). For each summand \((z^i)^5(P+Qy)\,dx/y\), apply Cartier by retaining the \(x^{5r+4}\) coefficients in \(Pf^2\) and \(Q\), sending them to \(x^r dx/y\) and \(x^r dx\), respectively, with \(z^i\) outside. For the echelon calculation the two pole tests on a Laurent coefficient \(P+Qy\) discard the \(x^r\) terms with \(2r>2\) in \(P\) and \(2r+5>2\) in \(Q\). This gives a matrix of rank four and \(a(X_1)=2\).

The quintics glue over the smooth family \(c\ne0,2\), so upper semicontinuity of the Cartier-kernel dimension gives an open locus with \(a(X_1)\le2\) containing \(c=1\). At \(c=2\) the stable fibre is irreducible with one node over the unique double root \(x=3\). This singular stable limit proves nonisotriviality by uniqueness of the stable model.
