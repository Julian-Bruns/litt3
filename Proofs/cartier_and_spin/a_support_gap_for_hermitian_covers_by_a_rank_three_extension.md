# Proof by restriction to the preimage of the oper line

[Statement](../../Theorems/cartier_and_spin/a_support_gap_for_hermitian_covers_by_a_rank_three_extension.md). For the earlier extension approach in characteristic five see the [archived incidence criterion](https://github.com/Julian-Bruns/litt3/blob/20d4380cf1a8d2d3c07d848aa573d5a2e77c4d8f/Theorems/atlases/intrinsic_atlas_incidence.md). We use support length so that the test also works after étale pullbacks of degree divisible by the characteristic.

## Normalization and dimensions

For a projective structure presented by \(F^*E_0\to L_0\) the second fundamental isomorphism gives
\((\det E_0)^q=L_0^2 K\). Twist \(E_0\) by a line \(P\) with \(P^{q-2}=(\det E_0)L_0^{-1}\), and \(L_0\) by \(P^q\). Such a root exists as soon as the degree is divisible by \(q-2\). This can be arranged on an étale level. Use cyclic covers for prime-to-characteristic factors and, when needed, first obtain [positive \(p\)-rank](a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md) and then a cyclic degree-\(p\) cover.

Every subline \(U\subset E\) has \(\deg U\le d/q\). Indeed \(F^*U\) cannot be contained in \(T\), since it is horizontal and \(T\) has invertible second fundamental map. Use the nonzero map to \(L\). Thus \(E\) is stable, and the bound for \(E^\vee=E L^{-1}\) is \(d/q-d\). These arguments persist on every étale level. Serre duality gives the claimed duality. The negative subline bounds give \(H^0(E^\vee L^{-1})=H^0(E^\vee L^{1-q})=0\). Filter \(F^*E^\vee\) by \(L^{-1}\) and \(L^{1-q}\) and use Riemann–Roch to get both dimensions.

## The extension equation

Let \(0\to L^{-1}\xrightarrow{i}B\xrightarrow{\pi}E\to0\) represent \(c\). Equation (1) is precisely the obstruction to a map \(G:F^*B\to B^\vee\) inducing the indicated end maps
\[
\begin{array}{ccccccccc}
 0&\to&L^{-q}&\to&F^*B&\to&F^*E&\to&0\\
 &&\downarrow a&&\downarrow G&&\downarrow u\\
 0&\to&E^\vee&\to&B^\vee&\to&L&\to&0 .
\end{array}
\]
Indeed push the upper extension forward by \(a\) and pull the dual extension of class \(-c\) back by \(u\). A lift is unique by the same negative bounds.

First \(\beta\ne0\). If it vanished, \(F^*c\) would come from a class in \(H^1(L^{-q-1})\) via the subline \(u^\vee\otimes L^{-q}\subset F^*(E^\vee L^{-1})\). Apply the canonical connection followed by projection to the quotient tensored with \(K\), on cohomology of sheaves of abelian groups. This kills Frobenius pullbacks, while on the subline it is an isomorphism by the dual second fundamental map. Thus \(F^*c=0\). Equation (1) then gives \(c=0\), since tensoring by \(u\) is injective on the relevant \(H^1\) by \(H^0(E^\vee L^{1-q})=0\).

Put \(D_B=(F^*\pi)^{-1}(T)\). This is an extension of \(T\) by \(L^{-q}\) of class \(\beta\), and \(G\) maps it to \(E^\vee\). When \(a\) is nowhere zero, the induced map from \(T\) to \(E^\vee/a(L^{-q})=T\) is a scalar. It cannot vanish, as then we would obtain a retraction of the nonsplit extension \(D_B\) onto \(L^{-q}\). Thus \(D_B\to E^\vee\) and \(G\) are isomorphisms. A zero of \(a\) prevents invertibility.

## Two actual maps

On the scheme of frames in which \(G\) becomes the standard pairing the bundle \(B\) is trivial. This scheme is finite étale and surjective. In local frames solve \(M^t G M^{[q]}=I\) for the invertible matrix \(M\), with brackets denoting entrywise powers. The derivative in \(M\) is invertible. Every geometric orbit of the change-of-frame action on invertible forms is therefore open, so there is just one. Finiteness follows from \(M^{[q^2]}=(G^{[q]})^{-1}G^tM\), which reduces sufficiently high monomials, and the determinant equation.

Choose one connected component. The inclusion \(i\) gives a map to the plane by a local vector \(z\), with \(z^t z^{[q]}=0\) by the diagram. The row \(z^t\) induces \(u\) on the quotient by \(z^{[q]}\). If the plane map had zero differential at a point then \(dz\) would be proportional to \(z\) there, contradicting the second fundamental condition. The resulting map to \(H_q\) is therefore finite étale. The other leg is the frame cover followed by the given étale map from \(X\).

Conversely, on any common étale source take \(B=\mathcal O^3\), \(G=I\), and \(i\) the pulled-back tautological line. Its dual \(L\) satisfies \(L^{q-2}=K\) by adjunction and étaleness. For \(E=B/i(L^{-1})\) the row \(z^t\) and the column \(z^{[q]}\) give \(u,a\). The derivative of the row annihilates \(z^{[q]}\) and is independent of the row by immersion, giving the required isomorphism. The extension cannot split since \(H^0(L^{-1})=0\).

## The support gap

Restrict (1) to \(T\). This gives \(a\beta=0\). Let \(J\) be the zero divisor of \(a\). By saturation and the subline bound,
\[
   \deg J\le(q-1)d+d/q=h-b/q.
\]
If \(J>0\), the map \(L^{1-2q}\to E^\vee L^{1-q}\) given by \(a\) factors through \(L^{1-2q}(J)\) with remaining quotient \(\mathcal O(-J)\). The second map is injective on first cohomology. Thus \(J\) supports \(\beta\).

If \(J=0\), identify \(D_B\) with \(E^\vee\) as above. If \(\beta\) is supported on \(D\), then \(T(-D)\to T\) lifts to \(D_B\). Hence
\[
           (q-1)d-\deg D\le d/q-d,\qquad
           \deg D\ge(q-1/q)d=h+b/q.
\]

For the cup matrix the dimensions follow by Riemann–Roch. Any supporting divisor bounds the rank by its degree by evaluation on that divisor. In the first case this excludes injectivity unless \(d=1\). Indeed \(\lfloor d/2\rfloor>\lfloor d/q\rfloor\) for even \(d>0\), and also for odd \(d\ge3\) since then \(q\) is even. When \(d=1\) and \(\deg J=n\), rank drops on the entire theta translate \(h^0(M(-J))>0\).

In the second case the kernel identifies with
\[
                         H^0(E^\vee M L^{1-q})
\]
by the sequence for \(D_B\) twisted by \(M/T\). This stable rank-two bundle has degree \(2b\) for even \(d\), \(2b-1\) otherwise. The [dimension estimates for stable rank-two bundles](../jacobians/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md#the-dimension-estimates) give exactly the claimed codimension bounds.

## Finiteness and the two separate tests

At a solution in the second case, a tangent \((a',c')\) satisfies \(a'\otimes F^*c+c'\otimes u=0\), hence \(a'\beta=0\). Applying \(\operatorname{Hom}(-,E^\vee)\) to the extension for \(D_B\) shows that \(a'\) extends to a map \(D_B\to E^\vee\). Stability makes this a scalar multiple of the given isomorphism. Therefore \(a'=\lambda a\) and \(c'=\lambda c\) by the injectivity used above. This is precisely the tangent to scaling. The charts normalizing one nonzero entry of \(c\) to one have zero tangent spaces, hence are finite reduced.

For a solution in the first case take a parameter \(z\) at one point and local frames, with the frames of Frobenius pullbacks obtained by pullback. Choose \(v\) with \(v^{[q]}=u(0)\), and let \(c\) have principal part \(v/z\). Then \(\beta\) has pole order \(q-1\) by transversality. Its class is nonzero since \(L^{1-2q}((q-1)P)\) has negative degree. Choose
\[
                            a=-v z^{q-1}+O(z^q).
\]
Such jets are available when \((2-1/q)d>q\) by duality and the subline bound for \(E L^{-2}(qP)\). The two terms in (1) cancel as principal parts.

For the other test, arrange \(2q\mid d\) by étale pullback, using repeated cyclic covers as above. Choose \(c\) with simple principal parts at \(h/q\) distinct points, this time with \(v^{[q]}\) nonzero on \(T\) at each. Then \(\beta\) has exact order \(q\) at each of these points as a principal part, with total pole divisor \(D\) of degree \(h\). For general \(M\), the two degree-\(b\) lines \(M(-D)\) and \(M L^{1-2q}(D)\) are acyclic. The cup map factors as evaluation on \(D\), multiplication by this principal part and the principal-part boundary, all isomorphisms. Thus the support length is exactly \(h\), in the forbidden interval for (1).
