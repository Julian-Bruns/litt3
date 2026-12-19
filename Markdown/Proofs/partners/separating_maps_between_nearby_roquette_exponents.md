# From the Cartier kernel to one matrix

[Statement](../../Theorems/partners/separating_maps_between_nearby_roquette_exponents.md). For a separating map write \(x,y\) for the source coordinates and \(u,v\) for the pulled-back target ones. By the [exponent criterion](power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md), \(u\in k(x)\) is separating of degree \(e\le(Q-3)/(q-3)\).

## The first Frobenius

Put \(r=(p-3)/2\). The coefficients
\[
                    P_i=u^i\frac{du/v}{dx/y},\qquad 0\le i\le r,
\]
belong to the span of \(1,x,\ldots,x^r\) over \(k(x)^p\), by the [Cartier kernel formula](the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md) on both curves. Regard these as polynomials in a variable \(T\) over that subfield. Since \(2r<p\), the relations \(P_iP_0=P_{i-1}P_1\) hold as polynomial identities. Writing \(P_1/P_0=M/N\) in lowest terms, \(N^r\) divides \(P_0\) and \(M^r\) divides \(P_r\). Hence \(M,N\) are linear or constant and \(P_0\) is a scalar times \(N^r\), since the ratio is nonconstant in \(T\).

Clear denominators and remove common factors. At \(T=x\) write
\[
 N=A^p+xB^p,\quad M=C^p+xD^p,\quad P_0=H^p N^r,\quad
 u'= (AD-BC)^p/N^2
\]
with \(A,B,C,D\) primitive polynomials and \(H\) rational. Thus
\[
         (u^q-u)N^{p+1}=(x^Q-x)((AD-BC)/H)^{2p}.
\]
After dividing by \(N^p\), compare the coefficients of \(1,x\) over \(k(x)^p\) and take \(p\)-th roots. This gives
\[
                  u^{q/p}=\frac{C+x^{Q/p}D}{A+x^{Q/p}B}.
\]

## Removing the remaining powers

For any power \(s\) of \(p\) greater than one and primitive matrix of maximum entry degree \(t_0\), the pair \(A^s+x B^s,C^s+x D^s\), homogenized to degree \(st_0+1\), has reduced common divisor contained in the determinant divisor. At a common root the determinant vanishes and one derivative \(B^s,D^s\) is nonzero by primitivity. At infinity interchange columns in the reciprocal chart. Thus the rational map has degree at least \((s-2)t_0+1\).

If \(q>p\), applying this with \(s=p\) and the upper bound on \(e\) gives \(2t_0<Q/p\). Differentiate the last ratio identity. The left side is a \(p\)-th power. On clearing denominators the blocks starting in degrees \(0,Q/p,2Q/p\) are disjoint, since each coefficient polynomial has degree at most \(2t_0\). Thus the ratio \((C+TD)/(A+TB)\) has derivative zero in \(x\) even with \(T\) indeterminate. The two forms are coprime in \(T\) by the nonzero determinant. Consequently all four entries have derivative equal to the same scalar times the entry. This scalar is polynomial by primitivity and zero by degrees. Take \(p\)-th roots of the entries and the identity, preserving the strict degree gap. Iteration gives \(A=a^{q/p},\ldots,D=d^{q/p}\), proving the two presentations. The degree estimate with \(s=q\) and the first presentation give the claimed bounds.

## The lift

For either direction, put \(N_1=a+x^L b,\ N_0=a^q+xb^q\). The presentations give
\[
         u'=\frac{\Delta^q}{N_0^2},\qquad
         \frac{u^q-u}{x^Q-x}=\frac{\Delta^q}{N_1^q N_0}.
\]
For an actual map, \(v/y\in k(x)\) by hyperelliptic equivariance. Conversely the right side is a rational square exactly under the stated square test, and either root times \(y\) gives \(v\). The nonzero derivative proves separability.
