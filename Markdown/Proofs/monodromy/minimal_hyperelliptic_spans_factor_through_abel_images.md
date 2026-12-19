# Proof using generic divisors and the normalization of incidence

Write \(\pi:W\to X\) and \(h:W\to Y\). The joint field of \(X,Y\) in \(k(W)\) is all of \(k(W)\), since its index divides both \(a\) and \(b\). Suppose \(Y\) is hyperelliptic. If adjoining its abscissa to \(k(X)\) leaves a proper subfield, the remaining degree is two. Thus \(b\) is even and \(a\) is odd. The resulting involution on \(W\) lies over the identity on \(X\), so is free by étaleness. But it lifts hyperelliptic inversion on \(Y\), hence acts on the odd fibre of \(h\) over any fixed point, a contradiction. This works also in characteristic two since the hyperelliptic pencil is separable and has ramification. Consequently \(D_x=h_*\pi^*[x]\) has distinct abscissae generically.

The \(b\) distinct abscissae impose \(b\) independent conditions on \(H^0(Y,K_Y)\), using the canonical system pulled back from the polynomials of degree at most \(g(Y)-1\) on the double line. Riemann–Roch gives \(h^0(Y,\mathcal O(D_x))=1\) generically. Thus the Abel image and the image in \(Y^{(b)}\) have the same function field. The map is nonconstant since \(h\) is surjective.

## Descent of both étale legs

Apply the [incidence construction](abel_images_factor_degree_two_spans.md). The incidence curve \(U\) over \(T_X\) has degree \(b\), and \(W\to U\) has degree \(e_X\mid a\). Since \(\gcd(a,b)=1\), both \(U\to T_X\) and \(X\to T_X\) are étale. In particular \(T_X\) has genus at least two, so the incidence theorem gives the mixed norm bound.

Suppose now that both endpoints are hyperelliptic. Interchange the endpoints and denote the second incidence curve by \(V\). In \(k(W)\) we have \(k(U)=k(T_X)k(Y)\), \(k(V)=k(X)k(T_Y)\), and their indices are \(e_X,e_Y\). The index of the joint field \(k(T_X)k(T_Y)\) is at most \(e_Xe_Y\), by adjoining \(k(X)\) and \(k(Y)\) successively. It is a multiple of \(e_Xe_Y\), by the two coprime indices over \(U,V\). It is therefore equal to \(e_Xe_Y\). Both maps from the resulting normalization to \(T_X,T_Y\) are étale, since the maps from \(W\) to both endpoints are étale and factor through it.

Call this normalization \(W_0\). The indicated full pullback has degree \(e_Xe_Y\) over \(W_0\) and contains the joint image of \(W\) birationally since \(X,Y\) generate its field. Equality of degrees exhausts that pullback, which is already smooth by étaleness.

For any such descent the fibre \(D_x\) is pulled back from the corresponding fibre downstairs and depends only on the image of \(x\). Thus the Abel class map factors through that endpoint quotient, proving minimality. It also factors through the class map on \(T_X\) for the new span, followed by pullback of divisor classes to \(Y\). Since \(T_X\) already normalizes the original class image, the new class map is birational. The same holds on the other side. The pushforwards of hyperelliptic pairs move in one degree-two system on each new endpoint, proving hyperellipticity and compatibility of the involutions.

For \(X=R_Q\), use the [low-degree quotient theorem](low_degree_positive_genus_roquette_quotients_are_galois.md) for the lower bound. Since \(e_X\mid a\) is prime to five, \(JT_X[5]\) splits off \(JX[5]\) by pullback and norm. Apply the [period theorem](../../Theorems/monodromy/roquette_p_torsion_periods_separate_tame_common_quotients.md). If \(W\to Y\) is primitive, its factorization through \(U\) forces \(e_X=1\) or \(a\). The latter gives genus two, impossible for \(4\mid j\).

## The two torsion elements

The class of \(D_x+D_{\iota_X x}\) is constant because \(x+\iota_X x\) is a hyperelliptic fibre. Multiplication by \(a\) gives \(h_*\pi^*[K_X]=h_*[K_W]=a[K_Y]\). This proves \(a\varepsilon_Y=0\). Apply this first on \(W_0\), giving the asserted annihilator \(a/e_X\) there. The class pulls back exactly to \(\varepsilon_Y\) by the fibre description and étale pullback of the canonical class. Its order is preserved since the norm composite multiplies by \(e_Y\), coprime to \(a/e_X\). Swap the endpoints for the other identity.

If \(\varepsilon_Y=0\), the generic divisor \(D_x+D_{\iota_X x}\) is canonical on \(Y\), hence a union of hyperelliptic pairs. As \(D_x\) uses distinct abscissae, \(D_{\iota_X x}=\iota_Y D_x\) generically. The joint image of \(W\) in \(X\times Y\) is preserved by \((\iota_X,\iota_Y)\), and the action lifts to the normalization. Conversely the action implies this equality of divisors and its counterpart on \(X\). Both torsion elements then vanish.
