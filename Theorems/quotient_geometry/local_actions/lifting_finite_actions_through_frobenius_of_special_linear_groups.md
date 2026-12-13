# Lifting finite actions through Frobenius of special linear groups

Let \((X,x)\) be a smooth projective connected pointed curve of genus \(b+1\ge2\) over an algebraically closed field \(k\) of characteristic \(p>0\). A pointed torsor is saturated if its map from Nori's fundamental group scheme is faithfully flat. Use relative Frobenius with \(q=p^a>1\) and scalar twist \((q)\).

## Comparing different lifts of one point

Let \(H\twoheadrightarrow G\) be a surjection of finite group schemes with kernel \(A\) killed by \(F^a\). Write \(j:G\to H^{(q)}\) for the factorization of \(F_H^a\). Suppose a pointed \(G\)-torsor \(T\) on \(X\) has a pointed lift \(R\) to \(H\) on a connected finite étale \(u:Y\to X\), with \(u^*T\) saturated. We have
\[
             F_Y^{a*}R^{(q)}\simeq u^*(T\times^G H^{(q)})
\]
using \(j\) on the right. At each \(y\) above \(x\) there is a unique point of \(R_y\) over the given point of \(T_x\). Its Frobenius twist gives a frame on \(qy\), since \(F_Y^a\) is constant there. Regard all these frames as sections of the same torsor over \(qx\).

If \(H'\subset H\) is the image of the lifted torsor, all ratios of these frames belong to
\[
                         (H'\cap A)^{(q)}(qx).
\]
In particular suppose \(A=L[a]\) for a smooth group \(L\), the kernel of its \(a\)-fold Frobenius. If the derivatives of the ratios span \(\operatorname{Lie}(L^{(q)})\), the lift is saturated.

## Lifts with full image

Write \(\lambda_X\) for the [exact extension threshold](../../jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md). Fix \(n\ge2\) satisfying
\[
 w_n b<\lambda_X,\qquad
 w_2=1,\quad w_3=3/2,\quad w_n=2-2/(n(n-1))\quad(n\ge4).
\]
This allows rank two in every characteristic, rank three in characteristic three and every rank when \(\lambda_X=2b\), in particular in characteristic two.

For a finite set \(I\) put \(L=\mathrm{SL}_n^I\rtimes\mathfrak S_I\). Take any saturated pointed finite \(G\)-torsor on \(X\), any \(\theta:G\to L^{(q)}\), and set
\[
                         H=G\times_{L^{(q)},\,F^a} L .
\]
On a connected finite étale level there is a **saturated** pointed \(H\)-lift. One can keep any prescribed finite étale quotient, and solve finitely many such problems simultaneously on intermediate curves by [changing the base and preserving the sheet actions](../../jacobians/changing_the_base_while_preserving_a_finite_etale_action.md).

[Proof](../../../Proofs/quotient_geometry/local_actions/lifting_finite_actions_through_frobenius_of_special_linear_groups.md)
