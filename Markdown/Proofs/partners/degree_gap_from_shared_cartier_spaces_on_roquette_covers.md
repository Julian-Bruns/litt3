# Wronskians and marked fibres in every characteristic at least five

By the [hyperelliptic interpolation formula](../../Theorems/partners/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md) the two rational spans have dimension \(b=(p-1)/2\). They have power bases in the two hyperelliptic coordinates, with the fixed divisor factors absorbed in the generators. Use coordinates finite at the points in question, since inversion just rescales the power span. At an endpoint the order residues plus one are
\[
                  \sigma(x)\{1,\ldots,b\}.
\]
Indeed away from mismatches they are \(1,\ldots,b\) or \(1,3,\ldots,p-2\), the latter equal to \(-2\{1,\ldots,b\}\). A missing mark shifts the ordinary progression by \(b\), an extra branch mark shifts the odd progression by \(2(b+1)\equiv1\). These give labels \(-1,2\), respectively. The multiplier is unique since the sum of \(1,\ldots,b\) is nonzero modulo \(p\).

Tame pullback multiplies these shifted residues by the index. At a wild point apply the [power-basis residue formula](wronskian_residues_force_ramification_for_shared_differential_spaces.md). The generator has order \(\delta_h\bmod p\) and the step is \(1+\delta_h+e_h(e_x-1)\equiv1+\delta_h\) by transitivity of the different. This gives the signed rule.

Put \(c_f=c(f(P)),\ c_h=c(h(P))\). In the tame case \(e_h c_f\equiv c_h\bmod p\), so \(e_h c_f\ge c_h\). Hence
\[
 \delta_h\ge e_h(1-1/c_h)-(1-1/c_f).
\]
This holds also for wild points since \(\delta_h\ge e_h\). Sum and use Hurwitz for the weighted inequality.

There are \(j(q+1)\) points over the source marks. Outside these, a tame index over a target mark satisfies \(2e_h\equiv\pm1\), hence \(e_h\ge b\). By the same cost estimate the different has degree at least \(w((r+1)\deg h-j(q+1))\). Hurwitz gives the claimed inequality. For a direct map use functoriality of Cartier and equality of dimensions.

For the additional Wronskian assertion on a full set, use the even-degree model with infinity off the marks. A basis over \(p\)-th powers is \(x^i\eta_q,\ 0\le i<b,\ \eta_q=dx/y\). Its Wronskian is a nonzero constant times \(\eta_q^b(dx)^c\) with \(c=\binom b2\). This has order \(c\) at each mark, zero at other finite points, and \(b(q-p)/2\) above infinity, divisible by \(p\).

## A transverse space on the first degree 2 cover

For a proper subfield, the branch marks of \(R_r\) form a proper subset of those of \(R_q\). The distinct quadratic fields have connected compositum. At a shared mark the unique tame quadratic local extension cancels; the projection to \(R_q\) is étale. The other projection ramifies over the two points above each of the \(q-r\) additional values. Put \(z=y_q/y_r\). Relative to \(\eta_q\) the spaces are \(L,zL\), where \(L\) has basis \(1,x,\dots,x^{b-1}\) over \(k(V)^p\). At an added mark \(x=c_0\) one has \(\operatorname{ord}(x-c_0)=2,\operatorname{ord}(z)=1\). In the translated monomial bases, possible valuation residues of the first space are \(0,2,\dots,p-3\); those of the second are \(1,3,\dots,p-2\). Distinct residues in each expansion prevent cancellation. The spaces therefore span \(p-1\) independent directions; this is the full rational Cartier kernel by the separating-parameter basis. Every direction in either basis is represented by a pulled-back global Cartier-killed form.

## How many Weierstrass points an exact form can meet

Use the same local calculation in odd characteristic. With \(M=(q-3)/2,\ s=(p-3)/2,\ t=(q/p-1)/2\), the kernel polynomials are \(P(x)=\sum_{j=0}^s x^j A_j(x)^p\), with \(\deg A_j\le t\) since \(M=pt+s\). At \(c\in\mathbf F_q\), \(P(c)=0\) exactly when \(H(c)=0\) for \(H(X)=\sum_{j=0}^s X^{jq/p}A_j(X)\), because \(H(c)^p=P(c)\). Its degree is at most \(D=sq/p+t\), and it is nonzero since its allowed degree blocks are disjoint. A zero of the differential at infinity means \(\deg P<M\), which removes the top coefficient of \(A_s\) and gives \(\deg H<D\). Homogenizing \(H\) to degree \(D\) therefore counts infinity as well. This proves the displayed bound.

For \(p=5\) use \(P=A^5+xB^5\). At a point off the branch locus with \(x=c\), the two terms in \((A+c^{1/5}B)^5+(x-c)B^5\) have orders in disjoint residue classes zero and one modulo five. A zero of order two is impossible there. For a separating elliptic map the pullback of an invariant form has divisor the different. The source has [stable Cartier rank zero](cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md), so any elliptic quotient of its Jacobian has zero \(p\)-rank, hence is supersingular. Thus its invariant form is Cartier-killed. Subtract twice the Weierstrass bound from \(2g-2=q-3\) to obtain \(2(q/5-1)\). For \(p=3\) the kernel formula is \(A^3\eta\), while \(\operatorname{div}\eta=(q-3)\infty\), giving the stated divisibility.
