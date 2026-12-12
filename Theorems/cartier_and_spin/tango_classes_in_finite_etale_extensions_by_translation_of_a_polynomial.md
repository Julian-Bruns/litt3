# Tango classes in finite étale extensions by translation of a polynomial

Let \(K=k(X)\) for a smooth projective connected hyperbolic curve in characteristic three over an algebraically closed field. Fix any separating \(x\in K\) and put \(\partial=d/dx\). A [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) is a rational exact differential with triple divisor modulo cubes. Its **degree over \(X\)** is the degree of its smallest field of definition inside the indicated finite étale extension.

The following test on \(X\) describes all such classes of degree \(n\), up to conjugacy, except \([dx]\) when it is a class. Use an irreducible separable polynomial
\[
           P(T)=\sum_{j=0}^n c_j T^j=\prod_i(1-a_i T),\qquad c_0=1
\]
over \(K\). Require the following.

1. \(P\) splits in every completed field of \(X\).
2. With \(c_{n+1}=0\), impose
\[
            \partial c_j+(j+1)c_{j+1}=c_1c_j,\qquad 0\le j\le n .
\]
3. At a point with parameter \(z\), put \(r=-\operatorname{ord}(dx)\) in \(\mathbf F_3\). All elementary symmetric functions of
\[
                 a_i\,dx/dz-r/z
\]
must be integral.

Each root gives the class \([dx/a_i]\) on the connected étale cover with field \(K(a_i)\). In particular all \(c_j(dx)^j\) have poles of order at most \(j\) supported where \(\operatorname{ord}(dx)\) is nonzero modulo three. The second test requires that \(-c_1 dx\) be logarithmic, with residues \(nr\) by the third test. Thus there are finitely many choices of \(c_1\) and the coefficient conditions for each choice are affine linear over \(k\). For the splitting test one need only check the poles of coefficients and the zeros of the discriminant of the monic polynomial \(\prod_i(U-a_i)\).

## The trace-zero form

If \(c_1=0\) the differential equations amount to
\[
          P(T)=1+T^3\sum_{i=0}^{n-3} b_i^3(T-x)^i,\qquad b_i\in K .
\]
There are no such nonconstant polynomials of degree below three. In degree three they are inseparable. In degree four they have the form
\[
   P(T)=1-F T^3+E^3 T^4,\qquad \partial F=E^3,\quad E\ne0 .
\]
The splitting condition then forces \(\operatorname{div} E\) to be even.

In particular, when \(X\) has three-rank zero and \(dx\) has triple divisor, every other Tango class on any finite étale level has degree at least four. These tests describe a single leg. By the [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md), a second class alongside \([dx]\) is equivalent to a nonzero regular Cartier-fixed form with triple divisor on that level.

[Proof](../../Proofs/cartier_and_spin/tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md)
