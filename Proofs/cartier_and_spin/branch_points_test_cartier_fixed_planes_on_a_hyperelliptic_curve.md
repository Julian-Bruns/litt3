# Proof by the even orders at the branch points

[Statement](../../Theorems/cartier_and_spin/branch_points_test_cartier_fixed_planes_on_a_hyperelliptic_curve.md). All regular differentials are anti-invariant under the hyperelliptic involution, so the ratio factors through \(x\) and ramifies at every branch point of \(x\). The [Wronskian identity](../../Theorems/cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md) shows that \(D_F\) vanishes wherever a branch point maps to \(\Sigma_F\). This quadratic differential is invariant under the involution, so its orders there are even. Indeed the involution is negation in a suitable parameter. Since \(2(2g-1)>4g-4\), the stated number forces \(D_F=0\). Conversely, with \(D_F=0\), the identity puts every zero of the Wronskian over \(\Sigma_F\).

## The matrix calculation

For a column \(u\) write \(h=(\ell u)\,dx/y\). Cartier sends its column to \((Mu)^{[1/3]}\) by writing the form as \(y^{-3}f(\ell u)\,dx\) and extracting exponents two modulo three. If \(u,v\) are fixed columns then \(u^{[3^a]}=M_a u\) for \(a=1,2\), and likewise for \(v\). Thus
\[
 B_a(u\wedge v)
 =(\ell u)(\ell v)^{3^a}-(\ell v)(\ell u)^{3^a}.
\]
For a generating pair this vanishes at a point exactly when the projective value lies in \(\mathbf P^1(\mathbf F_{3^a})\). The homogeneous convention gives the same formula at infinity. Vanishing at all finite branch points is divisibility by \(f\). Nonvanishing there is coprimality with \(f\). The test with \(B_1\) therefore removes exactly the unwanted prime-field values.

The exterior Cartier operator fixes every such bivector. The iteration keeps every bijectively stable subspace, and when the dimension stops dropping the map is bijective there. By semilinear descent there is a basis of fixed vectors, and projectively fixed lines have representatives fixed as vectors, unique up to sign. A nonzero decomposable fixed bivector determines a Cartier-stable two-plane on which Cartier acts bijectively. This plane too has a fixed basis. Its wedge differs from the original fixed vector only by a prime-field scalar. The binary forms of the plane have no common projective zero exactly when their differentials generate the canonical line. This proves both directions.

## Checking the implementation

Run `sage -python Proofs/cartier_and_spin/hyperelliptic_branch_test.py --cross-check`. The [implementation](hyperelliptic_branch_test.py) tests the stable kernel before adjoining constants. If the dimension exceeds one, the fixed vector equation in a basis has the form \(v^{[3]}=Nv\). Over \(\mathbf F_{3^r}\) its \(r\)-fold iterate is \(v^{[3^r]}=Gv\) with \(G=N^{[3^{r-1}]}\cdots N\). An extension of degree the order of \(G\) suffices for all solutions. The enumeration returns an unresolved result if its dimension or extension limit intervenes.

The independent small-rank check forms every prime-field plane from a fixed basis of differentials. For columns with polynomials \(u,v\) it tests the equality
\[
 f(uv'-vu')^2=(u^2+v^2)(u^4+v^4)
\]
directly. It also counts the two kinds of multiple zeros on this level by factoring on the line and treating infinity separately.
