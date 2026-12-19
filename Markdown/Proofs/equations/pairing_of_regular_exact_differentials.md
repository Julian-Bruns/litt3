# Proof of the Cartier pairing and cross conditions

Write \(K=k(X)\). A rational differential killed by Cartier has a rational primitive, unique modulo \(K^p\). Adding a \(p\)-th power to a primitive has no effect on \(C(U\,dV)\) by the Cartier product rule. Alternation follows from \(C(d(UV))=0\). At any point choose a local parameter. If \(dU\) is regular, the negative Laurent terms of \(U\) are all \(p\)-th powers, and subtracting them gives a regular primitive in the completed local ring. The product with \(dV\) and its Cartier image are then regular there. Separability preserves a local separating field parameter for the rational Cartier calculation, giving pullback compatibility.

In a separating parameter \(x\), a \(K^p\)-basis of rational exact differentials is \(d(x^i)\) for \(1\le i<p\). The pairing of \(d(x^i)\) and \(d(x^j)\) is zero except for \(i+j=p\), when it is \(j\,dx\). This gives a perfect alternating form after transporting scalars by the inverse Frobenius. The hyperelliptic involution is minus one on the regular differentials, so every global pairing value is invariant and descends to a regular differential on the rational quotient. Hence it vanishes. The dimension bound follows from isotropy.

One Lagrangian is its own perpendicular, so the kernel on the other of the cross pairing is exactly their intersection. The weight rule is the Cartier product rule applied to the eigenvalues, using the independence of the primitive.

For legs \(f:Z\to X\) and \(g:Z\to Y\) a zero mixed Jacobian map and its dual induce zero \(f_*g^*\) and \(g_*f^*\) on regular differentials. Trace along a finite separable map commutes with Cartier, as one verifies in a separating parameter from \(\operatorname{Tr}(a^p)=\operatorname{Tr}(a)^p\) on coefficients. For \(u\in k(X)\) and \(\nu\) from the exact differentials on \(Y\), the projection formula gives
\[
f_* C(f^*u\,g^*\nu)=C(u f_*g^*\nu).
\]
This vanishes in the indicated case. Alternation gives the other trace using a primitive of \(\nu\).

## A maximal system with short zero orders

Over the Frobenius twist, the bundle of locally exact forms has local basis \(dt,t\,dt,\ldots,t^{p-2}dt\) in a parameter. Its pairing is perfect by the same calculation as over the field. Longer terms of an exact form have order at least \(p\). Thus the order condition says precisely that the \(m\) sections remain independent in each fibre. They generate a trivial Lagrangian subbundle, so a perpendicular regular section belongs to it and has constant coefficients. All the hypotheses persist on an étale level.

On a hyperelliptic source, pull back the full canonical series of the superspecial target. It consists of exact forms by the vanishing of Cartier, is isotropic on the source, generates the canonical line and has zero orders at most \(2m-2\). It must exhaust the kernel. The target is hyperelliptic since its canonical ratios pull back to functions on the hyperelliptic line of the source. Thus its canonical image is rational and the canonical map has degree two.

More generally, on any source the first hyperelliptic target supplies a self-perpendicular space by the same order bound. Vanishing of all cross entries puts the second canonical space inside the first, hence gives equality by dimension. The common ratios again define a rational field, so the second target is hyperelliptic as well. The two quadratic extensions of this rational field have identical branch sets, detected by index two on the common source by étaleness. Hence they coincide. The converse follows by isotropy.

To identify a superspecial hyperelliptic target, put a branch point at infinity and write \(y^2=f(x)\) with \(\deg f=p\). At any finite root \(a\), set \(t=x-a\). Exactness of \(t^{m-1}dx/y=t^{m-1}f^m dx/y^p\) forces the coefficient at \(t^{p-1}\) in its polynomial numerator to vanish. This coefficient is \(m f'(a)^{m-1}f''(a)/2\). Thus \(f''\) vanishes at all \(p\) roots and is identically zero. The resulting separable polynomial \(Ax^p+Bx+C\) gives \(R_p\) after rescaling and translation.

In the [interpolation formula](../../Theorems/partners/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md), dimension \(m\) gives \(r=0\) and generation forces \(A=D=\varnothing\). Then \(g=ms\) and \(2g+2=ps+1\), giving \(s=1,\ g=m\). The branch set consists of the fixed points of a projectivity composed with Frobenius. After moving three of them to \(0,1,\infty\), the map is Frobenius and the double is \(R_p\). Hurwitz forces degree one.
