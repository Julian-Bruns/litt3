# Proof of the Cartier pairing and cross conditions

Write \(K=k(X)\). A rational differential killed by Cartier has a rational primitive, unique modulo \(K^p\). Replacing a primitive by a fifth power in characteristic five, or a \(p\)-th power in general, has no effect on \(C(U\,dV)\) by the Cartier product rule. Alternation follows from \(C(d(UV))=0\). At any point choose a local parameter. If \(dU\) is regular, the negative Laurent terms of \(U\) are all \(p\)-th powers, and subtracting them gives a regular primitive in the completed local ring. The product with \(dV\) and its Cartier image are then regular there. Separability preserves a local separating field parameter for the rational Cartier calculation, giving pullback compatibility.

In a separating parameter \(x\), a \(K^p\)-basis of rational exact differentials is \(d(x^i)\) for \(1\le i<p\). The pairing of \(d(x^i)\) and \(d(x^j)\) is zero except for \(i+j=p\), when it is \(j\,dx\). This gives a perfect alternating form after transporting scalars by the inverse Frobenius. The hyperelliptic involution is minus one on the regular differentials, so every global pairing value is invariant and descends to a regular differential on the rational quotient. Hence it vanishes. The dimension bound follows from isotropy.

For a Roquette endpoint \(R_q:w^2=x^q-x\), the rational span of its regular Cartier kernel is spanned by \(x^i\,dx/w\) for \(0\le i<(p-1)/2\). Since \(dx/w=-2\,dw\) and \(x=x^q-w^2\), this is the span of \(d(w^{2j+1})\) for \(0\le j<(p-1)/2\). It is Lagrangian by the parameter calculation. The planes pulled back from distinct-degree Roquette endpoints are distinct by the [Wronskian degree gap](../../Theorems/quotient_geometry/degree_gap_from_shared_cartier_spaces_on_roquette_covers.md). One plane is its own perpendicular, so the kernel on the other of the cross pairing is exactly their intersection. This gives the rank and nonvanishing conclusions. The weight rule is the Cartier product rule applied to the eigenvalues, using the independence of the primitive.

If \(f:Z\to X\) and \(g:Z\to Y\) are the two legs and the Jacobians have zero mutual Hom, then \(f_*g^*\) and \(g_*f^*\) on regular differentials vanish. Trace along a finite separable map commutes with Cartier, as one verifies in a separating parameter from \(\operatorname{Tr}(a^p)=\operatorname{Tr}(a)^p\) on coefficients. For \(u\in k(X)\) and \(\nu\) from the exact differentials on \(Y\), the projection formula gives
\[
f_* C(f^*u\,g^*\nu)=C(u f_*g^*\nu)=0 .
\]
Alternation gives the other zero trace using a primitive of \(\nu\).

For the [positive control](../../Theorems/quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md), write \(G=x^5-x\), \(F=x^{25}-x=Gz^2\), \(\eta=dx/w\). Its first Bolza canonical pullback is \((z-bG)\eta\). The summand \(-bG\eta\) is in the old Roquette plane. Using the primitive \(-2w\) for \(\eta\), the cross value is \(C(-2z\,dx)\). From \(z=z^5G^2/F^2\), the residue-four coefficient of \(G^2 F^3\) has fifth root \(-2G\), giving
\[
C(-2z\,dx)=4Gz\,dx/F=4\,dx/z .
\]
On \(z^2=1+G^4\), the residue-four coefficient in \((1+G^4)^2\) is \(2\). Indeed \(G^8=G^5G^3\) has no residue-four term. Thus \(C(dx/z)=2\,dx/z\), verifying the asserted Cartier type.

## A maximal system with short zero orders

Over the Frobenius twist, the bundle of locally exact forms has local basis \(dt,t\,dt,\ldots,t^{p-2}dt\) in a parameter. Its pairing is perfect by the same calculation as over the field. Longer terms of an exact form have order at least \(p\). Thus the order condition says precisely that the \(m\) sections remain independent in each fibre. They generate a trivial Lagrangian subbundle, so a perpendicular regular section belongs to it and has constant coefficients. All the hypotheses persist on an étale level.

On a hyperelliptic source, pull back the full canonical series of the superspecial target. It consists of exact forms by the vanishing of Cartier, is isotropic on the source, generates the canonical line and has zero orders at most \(2m-2\). It must exhaust the kernel. In the [interpolation formula](../../Theorems/cartier_and_spin/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md), dimension \(m\) gives \(r=0\) and generation forces \(A=D=\varnothing\). Then \(g=ms\) and \(2g+2=ps+1\), giving \(s=1,\ g=m\). The branch set consists of the fixed points of a projectivity composed with Frobenius. After moving three of them to \(0,1,\infty\), the map is Frobenius and the double is \(R_p\). Hurwitz forces degree one.
