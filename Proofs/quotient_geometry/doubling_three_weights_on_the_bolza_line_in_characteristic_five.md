# An étale map from a multiquadratic curve

[Statement](../../Theorems/quotient_geometry/doubling_three_weights_on_the_bolza_line_in_characteristic_five.md). Use the index order \(0,1,-1\). Put
\[
  T=z^5-z,\qquad F_i=z^4-i z^2+1,\qquad D=\prod_i F_i,
  \qquad a^2=2,\qquad (c_i)=(1,a,2a).
\]
On \(H:w^2=TD\) adjoin \(r_i^2=F_i\) to obtain \(W\). We always take smooth projective models. The four radicands over \(k(z)\) are independent by their odd places. The three extensions over \(H\) are unramified since the zeros of the \(F_i\) are branch values of \(H\). Thus \(W\to H\) is étale of degree eight and \(g_W=57\).

## The second map

Choose the three rows
\[
 (P_i,Q_i)=
 \begin{pmatrix}
 z^4&-z\\
 3z^5-z^3+z&-z^4+z^2+2\\
 3z^5+z^3+z&z^4+z^2-2
 \end{pmatrix}.
\]
Write \((A,C)=\sum_i c_i r_i(P_i,Q_i)\) and \(\Delta=AC'-CA'\), differentiating in \(z\). The identity giving the map is
\[
                  AC^5-A^5 C=2DT\Delta^2 .
\]
It is a polynomial check. In \(D\Delta\) replace each \(D(P_i r_i)'\) by
\((D P_i'+3(D/F_i)F_i'P_i)r_i\) and likewise for \(Q_i\). Substitute \(r_i^5=F_i^2r_i\) on the left. After multiplying the displayed identity by \(D\), the coefficients of \(1,r_0r_1,r_0r_{-1},r_1r_{-1}\) agree using \(r_i^2=F_i\).

The two sections of the pullback of \(\mathcal O(7)\) have no common zero. Indeed the product over the four even changes of signs for a row of coefficients \(P=(P_i)\) is \(2\sum d_i^2-(\sum d_i)^2\) with \(d_i=c_i^2P_i^2F_i\). For \(P,Q\) these products are respectively
\[
 z^4(z^4+2)^2(z^8+4z^4+2)^2,\qquad
 (z^4+3)^2(z^8+2z^4+3)^2.
\]
They are coprime and the first has degree 28. Now
\[
      u=C/A,\qquad v=a w\Delta/A^3,\qquad
      g^*(du/v)=A\,dz/(aw),\qquad g^*(u\,du/v)=C\,dz/(aw)
\]
give \(g:W\to B\). The degree of \(u\) is \(16\cdot7=112\), so \(g\) is separable of degree 56 and étale by Hurwitz. A sign change over \(H\) preserving \(u\) has all three signs equal, by independence of the pair products and nonvanishing of the three row minors. Total negation reverses \(v\), proving joint minimality.

## The new markings

Simultaneously negating \(w\) and all three \(r_i\) fixes \(g\). This involution acts freely, since the finite inertia generators flip \(w\) alone or \(w\) and just one \(r_i\), and at infinity only \(w\) changes sign. Its quotient \(W_0\) has genus 29 and maps étale to \(B\) in degree 28.

Put \(t=z^2+z^{-2}\). The map of degree four has index two at the six points of \(S\) over \(\infty,2,-2\). The fibres over \(0,1,-1\) cut out \(D\). The ramification of \(W_0\to z\) is precisely double over \(S\) and the roots of \(D\). This gives the claimed degree-32 atlas. Projectivities over \(\mathbf F_5\) move the heavier triple arbitrarily. The hyperelliptic double of this marked line retains exactly three double marks. The stabilizer of the heavier triple is \(S_3\). Each involution fixes one point in each triple and an element of order three fixes the two points in a single orbit outside \(S\). Its quotient therefore has weights \(8,4,3\).

For any other atlas of one of these marked targets, pull back \(W_0\) over the marked line or triangle and normalize. Matching tame indices make both projections étale on each connected component. Compose the projection to \(W_0\) with its map to \(B\).

## The singularities of the joint image

Take \(X=H(\sqrt D)\), so \(W\to X\) uses the four even changes of signs and \(g_X=15\). Averaging \(A,C\) gives zero. We compute collisions of the four images and the zeros of the projective derivative in the [degree-four trace theorem](../jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md).

Over \(z\in S\) all four images agree. Their abscissa is \(-z\) except that zero and infinity are exchanged. In a parameter on \(B\) the four velocities are a common nonzero multiple of \(\mathbf F_5^\times\). Indeed in the differential nonzero at the image use \(A\), or \(C\) at \(u=\infty\), taking the degree-seven term at \(z=\infty\). The three summands have squares \(0,2,3\) in some order. These give twelve ordinary quadruple points. The local graphs are odd in coordinates negated by \(w\mapsto-w\) with all \(r_i\) fixed. With source parameter \(s\) and target parameter \(y\), their product equation modulo \(s^4\) is divisible by \(y^3\), by the four velocities and oddness. The line bundle in the target direction is constant modulo \(s^5\) in the Frobenius frames. Thus the coefficients through order three lie in the same one-dimensional space of sections vanishing to order at least three at the image, by degree one after subtraction. This contributes at least three to \(l\) per point of \(X\).

At each root of \(F_i\), write \(j,k\) for the other two indices. Negating \(r_j,r_k\) has the same effect there as the free involution defining \(W_0\), since \(w=r_i=0\). The resulting pairs have distinct images from one another, as \(P_jQ_k-P_kQ_j\) is prime to \(F_i\). Within each pair the velocities are opposite by the differential formulas. These are two ordinary double points over each of 24 points of \(X\). The product equation is constant up to a unit modulo \(s^2\) at both images, giving at least one zero of the projective derivative there.

Here is a univariate check excluding all other collisions. For each cyclic order \(i,j,k\), let \(m_{ij}=P_iQ_j-P_jQ_i\). Agreement of \(u\) under negation of \(r_j,r_k\) gives
\[
 c_j r_j m_{ij}+c_k r_k m_{ik}=0.
\]
Outside \(TD=0\), squaring leaves only roots of
\[
      L_i=z^8+2i(z^6+z^2)+1
\]
after removing factors supported on \(T\). The product \(P_i m_{ik}\) is prime to \(L_i\). Put
\[
 h=Q_i/P_i,\qquad U=c_i^2 F_i P_i^2,\qquad
 V=c_j^2 F_j P_i^2 m_{jk}^2/m_{ik}^2 .
\]
Then \(u=h\) and the two values of \(A\) are \(c_i r_i P_i\) plus or minus a square root of \(V\). If \(v\) also agrees, adding the two equations \(aw(C'-uA')=A^2v\) gives \(aw c_i r_iP_i h'=(U+V)v\). This is impossible since for each \(i\)
\[
 \gcd\!\left(L_i,\operatorname{num}\big(2DTU(h')^2-(U+V)^2(h^5-h)\big)\right)=1
\]
by substitution in \(\mathbf F_5[z]\).

Thus \(\delta=12\cdot6+24\cdot2=120\) and \(l\ge60\), so \(\delta=2l\) by the trace theorem. A fixed pencil would have \(20(g_X-1)-\delta=0\). Four nodes would force all fibres to be pulled back along one elliptic double of \(B\). Each of the six different quadruple images would then have to be a ramification point of that double, which has only two. This leaves exactly three nodes.

## Why this is the only three-node construction

In our example \(v_0=w/(r_0r_1r_{-1})\) descends to \(W_0\), which over \(Z\) adjoins the products \(r_i r_j\). Hence \(W_0\to Z\) is Klein four with the stated ramification. The original source is the normalized pullback to \(X\), which over \(Z\) adjoins \(\sqrt D\).

Take any three-node span. By the [three-node calculation](../jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md#three-nodes) its pencil parameter factors through a separable map \(\rho:X\to Z'\) of degree \(d\) followed by a single Frobenius. The curve \(Z'\) is the inverse twist of the genus-two normalization of the theta divisor. Moreover the family of pencils is unique up to isomorphism of the target. Indeed the [three pairs on the target](../jacobians/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md#three-nodes) are projectively unique. Twist one node to the origin. Its two other pair quadratics span the pencil there and thus determine the extension of \(K_B\) by \(\mathcal O_B\), hence the whole family.

Trivialize the projective pencil using the three node sections. Above each node the two points of \(Z'\) form a pair of Weierstrass points, since inversion fixes exactly the six points above the nodes. Write \(E_i\) for the corresponding degree-two divisors. The three extra directions have distinct constant values \(a_i\), the same on both branches of a node. The selected section is a function \(\tau\) of degree \(8d\). The equality case in the trace theorem gives
\[
                        \tau^*[a_i]=4\rho^* E_i.
\]
Indeed all six fibres of \(\rho\) are unramified and every point there uses its extra direction with order four. Send two values to zero and infinity. Since \(2E_i\sim2K_{Z'}\), the resulting function is pulled back from \(Z'\), and its scalar is fixed by the third value. Thus the whole degree-four divisor on \(B\) is determined by the point of \(Z'\), independently of \(X\).

In the explicit example \(Z'\) identifies with \(Z\) over \(X\). Both maps from the genus-15 curve have degree two and target genus two. If distinct as subfields they would generate its field and Castelnuovo–Severi would give genus at most nine. Consequently the universal four points just determined are exactly those given by \(W_0\to Z,B\). For any span the joint image is therefore the pullback generically. Joint minimality implies that its normalized pullback is connected and recovers the source and both maps.

Finally \(X\to Z\) must have exactly the stated indices. On the normalized pullback both maps to \(X,W_0\) are étale, the latter since its composite to \(B\) is étale. Conversely the prescribed indices give two étale projections, and the four general images in \(B\) are distinct. After pulling \(X\) and the original genus-15 atlas to one common étale refinement over the marked \(Z\), the families of divisors agree. Trace zero and the osculating pencil descend through that refinement, so this gives precisely the three-node case.
