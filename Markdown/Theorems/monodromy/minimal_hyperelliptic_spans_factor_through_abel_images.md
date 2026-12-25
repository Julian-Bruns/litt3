# Minimal hyperelliptic common covers factor through their Abel images

Let \(X,Y\) be smooth projective connected curves of genus at least two over an algebraically closed field of any characteristic, with coprime genus defects \(a=g(X)-1\), \(b=g(Y)-1\). Suppose
\[
X\xleftarrow{\,b\,}W\xrightarrow{\,a\,}Y
\]
is a common cover of the minimal possible degrees. For \(x\in X\) and \(y\in Y\), let \(D_x\) and \(E_y\) be the respective pushed-forward fibre divisors on the opposite endpoint. Write \(T_X,T_Y\) for the normalizations of their images in \(\operatorname{Pic}^b(Y)\) and \(\operatorname{Pic}^a(X)\).

If \(Y\) is hyperelliptic, the generic \(D_x\) has distinct abscissae and is the unique effective representative of its class. The class map therefore recovers the joint image and its normalization with both maps. The map \(X\to T_X\) is finite étale of degree \(e_X\mid a\), and the mixed norm has image of dimension at least two.

## The smallest pair of endpoints

Suppose both endpoints are hyperelliptic. Then so are \(T_X,T_Y\). The normalization \(W_0\) of their joint image gives an actual connected span
\[
 T_X\xleftarrow{\,b/e_Y\,}W_0\xrightarrow{\,a/e_X\,}T_Y,\qquad
 W=X\times_{T_X}W_0\times_{T_Y}Y ,
\]
where \(e_Y=\deg(Y\to T_Y)\mid b\). In particular \(W\to W_0\) is étale of degree \(e_Xe_Y\). The maps to \(T_X,T_Y\) factor through every pair of étale endpoint quotients from which the common cover is obtained by full pullback. Both Abel class maps for \(W_0\) are birational onto their images.

For \(X=R_Q\), \(Q=5^j\), one has \(e_X=1\) or \(e_X>\sqrt Q/2\). The genus of \(T_X\) is divisible by \(2^{v_2(j)}\), with the original primitive period on its \(5\)-torsion for \(j\) a power of two. If \(4\mid j\) and \(W\to Y\) is primitive (in particular, of prime degree), then \(e_X=1\).

## The involutions

The fibre classes give two torsion elements
\[
\varepsilon_Y=[D_x+D_{\iota_X x}-K_Y]\in JY[a/e_X],\qquad
\varepsilon_X=[E_y+E_{\iota_Y y}-K_X]\in JX[b/e_Y].
\]
Their orders are unchanged on passing to the smaller span. They vanish simultaneously, exactly when there is an involution of \(W\) inducing the two hyperelliptic involutions.

[Proof using generic divisors and the normalization of incidence](../../Proofs/monodromy/minimal_hyperelliptic_spans_factor_through_abel_images.md)
