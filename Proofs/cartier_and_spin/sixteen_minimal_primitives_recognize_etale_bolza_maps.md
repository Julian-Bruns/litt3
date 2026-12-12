# Proof by counting vertices of a hyperplane

[Statement](../../Theorems/cartier_and_spin/sixteen_minimal_primitives_recognize_etale_bolza_maps.md). Hamming distance counts unequal signs. The constant and the five coordinate functions on \(S\) are linearly independent by character orthogonality. Thus \(dF=\omega\), \(V_i=g_i^5\), and the functions \(F,V_i\) have poles bounded by \(5D\).

## The local linear algebra

A nonzero affine form on \(S\) vanishes at most ten times. If it vanishes more than eight times, it is proportional to
\[
                        1-\sum_i u_i\epsilon_i,\qquad u\in S.
\]
Indeed use six signs of product one modulo simultaneous negation, with the first sign normalized to one. The affine equation becomes homogeneous. Flipping any pair of signs pairs the sixteen vertices. More than eight zeros give a pair of zeros for each flip, forcing the corresponding two coefficients to agree up to sign. Thus all six coefficients are nonzero and equal up to sign. Six signed units add to zero in characteristic five only with three of each sign. This gives the stated product condition, and the zeros are exactly the ten vertices at distance two. In particular all affine forms vanishing on those ten vertices are proportional. Otherwise one could cancel a coefficient.

At each mark the coefficient of order \(-5\) of \(r_\epsilon\) is a nonzero affine form by the covering assumption. Exactly \(5b/8\) marks are zeros of each \(r_\epsilon\) by [minimality](sharp_pole_counts_for_primitives_with_two_marked_fibres.md). Hence the average number vanishing per mark is ten, so every mark reaches ten. This gives the label \(u\). All coefficients of orders \(-5\) through \(2\) vanish on those same ten vertices.

The label multiplicities are uniform. Convolution on \(S\) with the distance-two sphere sends them to the constant \(5b/8\). Over the rationals its eigenvalues on the constant, single-sign and two-sign characters are \(10,2,-2\), respectively, by counting pairs of flipped signs. These are all the characters.

## The map

At a mark choose any parameter \(t\). Apply proportionality first to the coefficient of order \(-5\), then to the constant term. For some \(A\ne0,B\) depending on the mark,
\[
       F=A^5 t^{-5}+B^5+O(t^3),\qquad
       g_i=u_i(A t^{-1}+B)+O(t).
\]
Here \(dF=\omega\) gives the stated gap. It follows that \(g_i^2-g_j^2\) are regular, hence constant, and nonzero for distinct indices since every sign pattern occurs. Write \(x=g_1^2\). The differential
\[
                          \frac{dx}{\prod_i g_i}
\]
is regular. At a finite zero of \(g_i\) use \(dx=2g_i\,dg_i\) and disjointness. At the poles it has divisor \(2D\), so equals \(c\omega\) for one nonzero scalar \(c\).

At each mark now use \(x=t^{-2}\). Then \(A^2=1\) and \(B=0\). Since \(\prod_i u_i=1\), the leading term of \(\prod_i g_i\) is \(A^5 t^{-5}\). From \(dF=dx/(c\prod_i g_i)\) we get
\[
              F=A^5t^{-5}-\frac{2}{3cA^5}t^3+O(t^5).
\]
Indeed \(\prod_i g_i\) has no term of order \(-4\). Consequently \(F^2-x^5\) has the same principal parts as \(-4x/(3c)\). This gives \(F^2=x^5+\lambda x+\mu\) with \(\lambda\ne0\), an affine form of Bolza. The map is separating by \(dx\ne0\), of degree \(b\) by the double poles, and étale by Hurwitz.

## Producing all sixteen

On \(B:f^2=x^5-x\), adjoin \(g_i=\sqrt{x-a_i}\) for the five \(a_i\in\mathbf F_5\), choosing signs with \(\prod g_i=f\). All five divisors are even so the normalized cover is étale. Its degree is sixteen. Indeed a product of the \(x-a_i\) is a square in the quadratic field of \(f\) only for the empty and full sets, by the square classes on the rational line. Above infinity use \(x=t^{-2}\) with \(f=t^{-5}+O(t^3)\). The leading signs of the \(g_i\) run over \(S\), each once. They have no constant terms. Also \(df\) has divisor twice the fibre of infinity.

Set \(r_\epsilon=f-\sum_i\epsilon_i g_i^5\). At a sign \(u\) the leading term cancels precisely at distance two, where there is a triple zero by \(dr_\epsilon=df\). Ten triple zeros account for the entire pole degree \(6\cdot5\). This verifies all conditions. For any given étale map to \(B\), take a connected component of its pullback of this elementary abelian cover. Both maps remain étale.
