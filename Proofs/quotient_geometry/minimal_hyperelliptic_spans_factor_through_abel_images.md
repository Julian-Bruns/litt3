# Proof using generic divisors and the normalization of incidence

Write \(\pi:W\to X\) and \(h:W\to Y\). The joint field of \(X,Y\) in \(k(W)\) is all of \(k(W)\), since its index divides both \(a\) and \(b\). Over the generic point of \(X\), the points of \(D_x=h_*\pi^*[x]\) therefore have distinct images in \(Y\). They also have distinct hyperelliptic abscissae. Indeed adjoining the \(Y\)-abscissa to \(k(X)\) leaves at most a quadratic extension to \(k(W)\), and a degree two would divide the odd degree \(b\).

The \(b\) distinct abscissae impose \(b\) independent conditions on \(H^0(Y,K_Y)\), using the canonical system pulled back from the polynomials of degree at most \(g(Y)-1\) on the double line. Riemann–Roch gives \(h^0(Y,\mathcal O(D_x))=1\) generically. Thus the Abel image and the image in \(Y^{(b)}\) have the same function field. The map is nonconstant since \(h\) is surjective.

## Descent of both étale legs

Over \(T_X\) the generic divisor gives a degree-\(b\) incidence field, by marking one point of the divisor. Pullback to \(k(X)\) is the field \(k(W)\), so the incidence field is connected. Let \(U\) be its smooth projective model. The evaluation \(U\to Y\) is finite and \(W\to U\to Y\) is \(h\). Both maps are étale, so if \(e_X=\deg(X\to T_X)\), then \(\deg(W\to U)=e_X\) and \(e_X\mid a\). Separability of the incidence and of \(W\to U\) also gives separability of \(X\to T_X\).

The two maps \(X,U\to T_X\) have a normalized fibre product \(W\). At any pair of geometric points with the same image, choose a point of \(W\) over the pair. Such a point exists because the two maps are finite flat and the generic product is integral. Equality of the two composites and étaleness of \(W\) over \(X,U\) force equal local indices for \(X\) and \(U\) at that pair. The index is consequently uniform on each fibre and divides both \(e_X\) and \(b\). These degrees are coprime, so the maps to \(T_X\) are étale.

Interchange the endpoints and denote the second incidence curve by \(V\). In \(k(W)\) we have \(k(U)=k(T_X)k(Y)\), \(k(V)=k(X)k(T_Y)\), and their indices are \(e_X,e_Y\). The index of the joint field \(k(T_X)k(T_Y)\) is at most \(e_Xe_Y\), by adjoining \(k(X)\) and \(k(Y)\) successively. It is a multiple of \(e_Xe_Y\), by the two coprime indices over \(U,V\). It is therefore equal to \(e_Xe_Y\). Both maps from the resulting normalization to \(T_X,T_Y\) are étale, since the maps from \(W\) to both endpoints are étale and factor through it.

The mixed norm \(\beta=h_*\pi^*:JX\to JY\) gives the variation of \([D_x]\). Rank one would give an elliptic \(T_X\). For Roquette endpoints of power-of-two exponent at least two, the [period theorem](../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) excludes a prime-to-five quotient of genus one. It gives the same primitive period on \(JT_X[5]\) as on \(JX[5]\), since \(e_X\mid a\) is prime to five. In particular these endpoints have genus at least two. A map from a hyperelliptic curve to a curve of genus at least two makes the latter hyperelliptic, since the pushforwards of hyperelliptic pairs move in one degree-two linear system. Finally if \(a\) is prime and the exponent of \(X\) is divisible by four, then \(e_X=a\) would give \(g(T_X)=2\), forbidden by the period. Thus \(e_X=1\) in that case.

## The two torsion elements

The class of \(D_x+D_{\iota_X x}\) is constant because \(x+\iota_X x\) is a hyperelliptic fibre. Multiplication by \(a\) gives \(h_*\pi^*[K_X]=h_*[K_W]=a[K_Y]\). This proves \(a\varepsilon_Y=0\). The other identity follows by swapping the endpoints.

If \(\varepsilon_Y=0\), the generic divisor \(D_x+D_{\iota_X x}\) is canonical on \(Y\), hence a union of hyperelliptic pairs. As \(D_x\) uses distinct abscissae, \(D_{\iota_X x}=\iota_Y D_x\) generically. The joint image of \(W\) in \(X\times Y\) is preserved by \((\iota_X,\iota_Y)\), and the action lifts to the normalization. Conversely the action implies this equality of divisors and its counterpart on \(X\). Both torsion elements then vanish.
