# Proof by the two possible tame orders

[Statement](../../Theorems/quotient_geometry/maximality_of_the_klein_quotient_for_its_seventh_differential.md). All curves and fields are over an algebraically closed field of characteristic two.

## The intermediate lines

The pointwise stabilizer of \(X,Y\) has order four and acts on the fibres of \(t\). Projection gives degree four, since the centre is a prime-field point off the quartic. Changes of basis act on \(t\) by the six projectivities preserving zero, one and infinity. The invariant \(j\) has degree six in \(t\), proving the stabilizer assertion.

For a basis of the three linear coordinates use the corresponding [canonical differentials](../cartier_and_spin/a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md), the first two denoted by \(h,k\). Set \(T=h k(h+k),\,M=h^2+h k+k^2\). In the additive root polynomial of the triple the degree-six and degree-seven coefficients are \(U=T^2+M^3,\ V=T M^2\). Indeed the degree-four coefficient is zero. Thus the invariant \(U^7/V^6\) equals \((1+j)^7/j^3\) since \(j=T^2/M^3\). It has degree 168. Its pole at \(j=0\) has order three on the line, hence is the branch with wild inertia on \(B\) by the [Klein quotient calculation](tame_covers/a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md). Its zero has order seven on that line, giving the other branch. For the scalar normalization, at \(j=0\) the quadratic subfield has class \(1/j\), since
\[
                  1/j=L+1+1/L+1/L^2
\]
is an Artin–Schreier difference in \(k(t)\), and \(S_4\) has just one index-two subgroup. The \(A_4\) completed field over the quotient has cubic step followed by the additive four-group with coefficient one. If the normalized quotient coordinate were \(c(1+j)^7/j^3\), the four-group character plane at \(j=0\) would be \(c^{1/3}\mathbf F_4/j\) modulo regular terms. Containment of \(1/j\) forces \(c=1\).

It follows that the index at \(j=0\) is four with the stated equation, and at infinity it is three. There is no other ramification by transitivity. Logarithmic differentiation gives the expression for \(H\). Its divisor on \(B\) is twice the fourteen points over \(R=\infty\), using different exponent 14 there.

## Common subfields

Suppose the intersection of the quotient fields is nonconstant. Write it \(k(Q)\) by Lüroth. The resulting maps are separable, since the two separable subfields are closed under extraction of square roots in the source field. Take the Galois closure \(N\) of the source field over \(k(Q)\). The two subgroups fixing the respective \(R\)'s generate the Galois group by intersection. Hence \(H\) descends to \(Q\), by writing its coefficient in the frame \((dQ)^7\).

The curve of \(N\) is étale over the given source. Here are details since the source need not be Galois over either copy of \(B\). If an inertia element fixes one embedding of the source field pointwise, it fixes every embedding agreeing with it on the first \(R\)-field. Indeed it fixes the corresponding \(B\)-field, which is Galois over that \(R\)-field. Over this \(B\)-field, inertia acts trivially on embeddings of the étale extension, by triviality of the completed extensions. The same reasoning applies to the second field. These two moves reach every embedding by the generation just proved, so the inertia element is trivial. This argument also applies directly to any further quotient with Galois closure étale over \(B\) and with \(H\) descending.

## Counting inertia

Let \(n=[k(R):k(Q)]\). On the curve of \(N\) the zero set of \(H\) lies over a single point of \(Q\), with common inertia order \(e=12n\). Indeed all points over that point must be zeros, hence lie above infinity on the \(R\)-line, so the latter line is totally ramified there. At such a zero the linear term of any inertia automorphism satisfies \(\lambda^9=1\) by invariance of a seventh differential of order two. Thus the odd part of \(e\) is three or nine. Elsewhere it divides seven by the same argument at order zero.

The image of \(R=0\) is consequently a different branch point, with inertia divisible by seven. Riemann–Hurwitz gives
\[
                  -2+\sum_P d_P/e_P=1/(42n),
\]
using the different exponent \(d_P\) on the Galois cover. At the first branch, if \(e=mN_2\) with \(m\) odd, the first two ramification groups give
\[
             d/e\ \ge\ 1+(N_2-2)/(mN_2).
\]
Here \(N_2\ge4,\ m\le9\), so this exceeds \(1+1/42\). The second branch must therefore be tame, of index seven. There is no room for a third branch since its contribution would be at least \(1/2\).

Counting the fibre of the second point on the \(R\)-line gives \(n\equiv1\bmod 7\). There is one point of index one at zero, all others have index seven. If \(m=9\), then \(n=3N_2/4\), impossible since powers of two modulo seven are \(1,2,4\). If \(m=3\) and \(n>1\), then \(N_2\ge8\), giving \(d/e\ge5/4\), also impossible in the displayed genus formula. Hence \(n=1\).

Finally take the normalized product of the two Klein covers with \(j_2=\omega j_1\). Both legs are étale by the two completed fields, and the seventh differentials agree. The two \(R\)-fields are distinct since the unique order-seven zero of the rational function moves (its critical values are zero and infinity, and the pole fibre has two points). This gives the constant intersection in the statement.
