# Proof by contraction with the differential

[Statement](../../Theorems/deformations/deforming_cartier_eigenforms_with_prescribed_zero_orders.md). For the exact fibre with a fully prescribed divisor see also [Hippold, The Moduli Space of Twisted Exact Differential Forms on Curves in Positive Characteristic](https://arxiv.org/abs/2606.19241). We give the argument for the whole family, including lower bounds on orders and the tangent calculation over another curve.

## Equations and tangent dimension

The Hodge bundle over the stack of smooth \(n\)-pointed curves has dimension \(3b+n+g\). At fixed \(\lambda\) there are \(g\) Cartier equations. Locally at a section, in a parameter \(z\), put \(h=\sum c_j z^j\,dz\). On the Cartier locus
\[
                      c_{pj+p-1}=\lambda c_j^p .
\]
Consequently only \(a_i-\lfloor a_i/p\rfloor\) additional coefficients must vanish at mark \(i\). This gives the stated dimension as a lower bound, and one more when \(\lambda\) varies.

On \(X^{(p)}\) let \(B_A\) be the kernel of Cartier on \(F_*\omega_X(-A)\). There is an exact sequence
\[
  0\longrightarrow\mathcal O_{X^{(p)}}(-M)
   \longrightarrow F_*\mathcal O_X(-A-Z)
   \xrightarrow{d} B_A\longrightarrow0,\qquad
            M=\sum_i(1+\lfloor a_i/p\rfloor)P_i^{(p)} .
\]
Check on completed stalks. An exact series vanishing to order \(a_i\) has a primitive of order at least \(a_i+1\) by integrating its terms with exponent different from \(p-1\) modulo \(p\). The functions with zero derivative are the series in \(z^p\). Thus \(\chi(B_A)=-\sum_i(a_i-\lfloor a_i/p\rfloor)\).

For fixed \(\lambda\) the tangent space is the first hypercohomology of
\[
          F_* T_X(-Z)\xrightarrow{\,v\mapsto d(h(v))\,} B_A
\]
in degrees zero and one. Indeed trivialize a first-order deformation on small opens preserving each section. The local variations of \(h\) lie in \(B_A\), since the first-order term of the twisted form vanishes, and the difference on overlaps is the Lie derivative along the change of trivialization. This gives exactly the cocycles and coboundaries of the complex. Here the relative Cartier map on a trivial first-order chart is linear over the dual numbers.

Degree-zero hypercohomology vanishes because \(H^0(T_X)=0\). The arrow is generically onto by contraction with \(h\) and local exactness. Its cokernel is supported on finitely many points, so degree-two hypercohomology vanishes. The Euler characteristic now gives tangent dimension \(3b+n+\chi(B_A)\). This proves smoothness of every fibre. The total tangent dimension is at most one larger, so the total space is smooth by the lower bound, and the tangent map to the line is surjective. This proves relative smoothness.

To preserve a whole divisor mark all its zeros with their actual orders. Smoothness permits \(\lambda\ne0\) nearby. Scaling by a \((p-1)\)-st root of \(\lambda\) gives a Cartier-fixed form, hence a logarithmic differential. At fixed nonzero \(\lambda\) the choices on a given curve are finite because Cartier-fixed differentials form a finite prime-field vector space, and marks lie among finitely many zeros.

## The tangent image

The image in pointed deformations is the kernel on first cohomology of the displayed arrow. Factor the arrow through \(F_*\mathcal O_X(-A-Z)\) by contraction. By the exact sequence and Serre duality, the dual of \(H^1(B_A)\) identifies with
\[
              \{\psi\in H^0(\omega_X(A+Z)): C\psi=0\}.
\]
Indeed Cartier is dual to inclusion of the \(p\)-th powers, also with these pole bounds, by the local residue pairing. The dual of contraction multiplies by \(h\). Forgetting marks gives the inclusion \(H^0(\omega_X^2)\subset H^0(\omega_X^2(Z))\) on duals, so intersect the image with regular quadratic differentials. This is exactly the bound \(E\).

A finite étale cover lifts uniquely up to unique isomorphism across a nilpotent thickening with specified special fibre. Thus the map on tangent spaces from base curves to source curves is pullback of vector-field cocycles. Its dual is trace on quadratic differentials. Taking the inverse image of the allowed tangent space gives the asserted annihilator, also for degrees divisible by \(p\).

## The multiple-zero locus

At \(p=3\) the order two is forbidden by the Cartier equation. Mark \(s\) zeros with lower bounds three, at cost one each. The [binary form construction](../cartier_and_spin/the_cost_of_multiple_zeros_on_a_hyperelliptic_curve_in_characteristic_three.md) supplies a point for every indicated \(s\), so finite fibres give the codimension. The locus of order at least four at a chosen mark has strictly greater cost, as does the incidence with one more multiple zero. Their images cannot contain an incidence component, proving the generic profile.
