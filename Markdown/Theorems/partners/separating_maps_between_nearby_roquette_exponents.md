# A Frobenius matrix test for separating Roquette maps

Work over an algebraically closed field of characteristic \(p\ge5\). Write \(Q=p^n,\ q=p^m\) with \(n>m\ge1\), and \(L=Q/q\). For existence and the trace case see the [exponent criterion](power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md).

The abscissae of separating maps \(R_Q\to R_q\) are exactly the rational functions given by polynomials \(a,b,c,d\) with no common factor, \(\Delta=ad-bc\ne0\), satisfying both tests
\[
 u=\frac{c+x^L d}{a+x^L b}
   =\frac{c^q+xd^q}{a^q+xb^q},\qquad
 \Delta(a+x^L b)(a^q+xb^q)\ \text{is a square}.
\]
Each gives two maps, differing by hyperelliptic inversion. Put \(t=\max(\deg a,\deg b,\deg c,\deg d)\). The degree \(e\) of either map satisfies
\[
              (q-2)t+1\le e\le L+t,\qquad
               t\le\left\lfloor\frac{L-1}{q-3}\right\rfloor .
\]
In particular at \(Q=125,q=5\) this gives \(e\le37\).

[Proof](../../Proofs/partners/separating_maps_between_nearby_roquette_exponents.md)
