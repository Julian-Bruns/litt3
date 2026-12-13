# Proof by bounding poles on pairs of sheets

[Statement](../../Theorems/cartier_and_spin/four_gauss_steps_sharing_a_pencil_force_a_hermitian_cover.md). Write \(n=3\) or \(4\) as in the statement. The linear map from \(\bigwedge^2 U_i\) to \((U_{i+1})^{[q]}\) is an isomorphism. Every \(U_i\) generates \(L\) and for \(i<n\) defines an immersion locally on the source, by the Wronskians. We use immersion here to mean injectivity of the tangent map.

## The common pencil

Choose \(A=\langle\omega,\eta\rangle\), \(U_i=A+\langle\xi_i\rangle\), and write \(f=\eta/\omega,\ u_i=\xi_i/\omega\). Set
\[
    h^q=W(\omega,\eta),\quad s_i^q=W(\omega,\xi_i),
    \quad t_i^q=W(\eta,\xi_i).
\]
Then \(h,s_i,t_i\) form a basis of \(U_{i+1}\), and
\[
                   u_i=f(s_i/h)^q-(t_i/h)^q .
\]

If \(h\notin A\), then \(U_1,\ldots,U_n\) already coincide. The [closed series theorem](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md) gives an étale map to a smooth plane curve of degree \(q+1\). The identity for \(u_0\) shows it descends to this curve. Thus \(\xi_0\) is the pullback of a rational hyperplane section, regular by surjectivity. Such sections form a three-dimensional space, so \(U_0=U_1\).

Otherwise change the basis of \(A\) so \(h=\omega\), by taking \(h\) first and scaling the second vector. Now \(df=\omega^{q-2}\). At a pole of \(f\), \(\omega\) must have order above one by regularity of \(df\), so each \(s_i\) vanishes there.

Suppose the pencil is free. Then \(s_i\notin A\), since \(\eta\) is a unit at the poles and \(s_i,\omega\) are independent. Take \(\xi_{i+1}=s_i\) successively. Expanding \(t_i\) gives
\[
                      u_i=(f-b_i)u_{i+1}^q+P_i(f)
\]
for constants \(b_i\) and polynomials \(P_i\). On each normalized component of \(X\times_f X\) take differences \(\delta\) of the two pullbacks. Now \(\delta u_1\) is regular over finite values, and also at infinity since \((\delta u_1)^q=\delta u_0/(f-b_0)\) and \(u_0/f=\xi_0/\eta\) is regular there. This constant difference vanishes over \(b_1\) by the next recurrence. Thus \(u_1\in k(f)\) by separability. But \(u_1\) has poles only over infinity, of strictly smaller orders than \(f\), so is constant, impossible.

## The two types of base point

At a base point one of the two orders in the pencil is one by immersivity. If \(r=\operatorname{ord}\omega>1\), then \(\eta\) has order one and \(s_i\) vanishes there. Hence \(s_i\in A\) for every \(i<n\). If \(r=1\), then \(s_i\) is nonzero there, so \(s_i\notin A\) for all \(i<n\). These types cannot mix.

* In the first case \(s_i\) has a nonzero \(\eta\) coefficient. It vanishes wherever \(\omega\) has order above one, so all such points are base points. A simple zero would also be a base point by regularity of \(df\), hence impossible. At each zero \(r-1\le q\) by \(W(\omega,\xi_0)=s_0^q\). The leading term with \(\eta\) of order one in \(W(\omega,\eta)\) forces \(r\equiv1\bmod p\). Thus \(r-1=q\) by the leading term with \(\xi_0\) a unit. The poles of \(f\) have order \(q\). We have
\[
                   u_i=c_i u_{i+1}^q+P_i(f),\qquad c_i\ne0
\]
with polynomials \(P_i\). In particular \(u_0\in k(f)+k(X)^{q^n}\) with poles of order \(q+1\) exactly over infinity.

* In the second case all base points have \(\omega\) of order one. Choose \(\xi_{i+1}=s_i\) successively. At any base point \(u_i\) has a simple pole. Writing \(t_i\) in the basis gives
\[
                   u_i=(f-b_i) u_{i+1}^q+P_i(f).
\]
Thus \(f=b_i\) there with multiplicity \(q-1\), so all \(b_i\) are the same \(b\). At every pole of \(f\) the order \(r\) of \(\omega\) exceeds one and \(\eta\) is a unit. Subtract a multiple of \(\eta\) from \(\xi_0\) to give it order one there by immersion. Since \(d(\omega/\eta)\) has order \(qr\), the resulting Wronskian with \(\omega\) has order \(r\). Its root differs from \(s_0\) by a multiple of \(\omega\), so has order \(r/q<r\). The orders of \(U_1\) are \(0,1,r\) at this point by immersion, whence \(r=q\).

Adjoin \(t^{q-1}=f-b\), using the normalized cover \(X'\) of \(X\). It is connected by total ramification at a pole of \(f\). Put \(w_i=t u_i\). Now
\[
              w_i=w_{i+1}^q+t P_i(f).
\]
The \(w_i\) are regular over finite \(t\), including at the base points. At infinity \(t\) has pole order \(q\), and \(w_0\) pole order at most \(q^2\). We can subtract a constant multiple of \(t f\) so the order is exactly \(q^2-q+1\) at one pole, by the same immersion argument. Membership in \(k(t)+k(X')^{q^n}\) persists. Here \(n=4\).

## Recovering a plane

In the first case \(f\) is étale off infinity by its derivative. In the second \(X'\to\mathbf P^1_t\) is also étale there, since the only finite ramification of \(f\) is tame of index \(q-1\) at the base points and the tame base change absorbs these indices. Thus the [small function test](../quotient_geometry/small_functions_over_a_separable_pencil_detect_translation_and_cyclic_quotients.md) applies. Indeed \(q^3>q(q+1)\) in the first case and \(q^4>q^3\) in the second. We get degree \(q\) for \(k(f,u_0)/k(f)\), in the second case first after adjoining \(t\). That tame extension is disjoint from \(k(f,u_0)\), since any intersection is totally ramified at infinity of index dividing both \(q-1\) and \(q\).

Let \(Z\) normalize the image of \(U_0\). The map \(X\to Z\) is étale by immersion. On \(Z\) the pencil \(f\) has degree \(q\) and one simple base point in the plane series. Indeed in the first case there is just one pole. In the second case all base points lie over \(b\) with index \(q-1\), leaving room for only one. Thus the plane degree is \(q+1\). Its arithmetic genus equals the genus of \(Z\), since \(2g_Z-2=(q-2)(q+1)\) by étale pullback of the hyperplane line and its \((q-2)\)-nd power. The image is smooth.

All \(u_i\) belong to \(k(Z)\) by the recurrences and separability of \(k(X)/k(Z)\). Hence every \(\xi_i\) descends as a regular hyperplane section. These form a three-dimensional space, so all \(U_i\) coincide. Apply the closed series theorem.
