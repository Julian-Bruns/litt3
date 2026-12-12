# Two primitives can preclude uniform quadratic completions in characteristic two

Let \(X\) be smooth projective connected over an algebraically closed field of characteristic two. Let \(Q=2^j\ge4,\ b=Q/2+1\). Suppose
\[
        (f)_\infty=2D,\qquad \operatorname{div}df=(Q-2)D
\]
with \(D\) nonempty and reduced. Suppose a second primitive \(z\) and a function \(h\) satisfy
\[
        f=z+h^Q z^2,\qquad \operatorname{ord}_P z=Q-1\quad(P\in D),
              \qquad h\text{ regular outside }D.
\]
The regularity of \(h\) is automatic if \(z\) has no further zeros.

At each pole the completed extension has a unique reduced equation
\[
                v^2+v=A_P f^{Q+1}+B_P f^b+C_P f,\qquad A_P\ne0 .
\]
If **both \(A_P,B_P\) are constant** on \(D\), then \(B_P=0\) and \(h=\lambda f+c\) with \(\lambda\ne0\) constant and \(c\) constant. In particular

* \(X\) itself maps finite étale to \(y^2+y=x^{Q+1}\) up to a change of coordinates, and the linear coefficient is constant as well.
* \(z\) has exactly \(\deg D\) further zeros, all simple.

Conversely a finite étale map to this target supplies such a pair with constant coefficients. In particular the extra zeros are necessary. If \((z)_0=(Q-1)D\), even agreement of the first two coefficients is impossible in every degree.

This explains a limitation of the [construction by higher affine coordinates](one_branch_maps_with_monomial_local_equations_on_tango_towers.md). With \(q=2,\ r=Q+1\) its first construction has precisely the forbidden zero pattern for \(z\). The theorem only restricts comparisons retaining this second primitive.

[Proof](../../../Proofs/quotient_geometry/tame_covers/two_primitives_can_preclude_uniform_quadratic_completions_in_characteristic_two.md)
