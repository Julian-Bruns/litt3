# Branch points test Cartier-fixed planes on a hyperelliptic curve

Let \(Y:y^2=f(x)\) be a smooth hyperelliptic curve of genus \(g=b+1\ge2\) in characteristic three over an algebraically closed field, with \(f\) squarefree of degree \(2g+1\) or \(2g+2\). Use all \(2g+2\) branch points, including infinity in odd degree.

For any [genus-two target](one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md#arbitrary-genus-two-targets) with six branch values \(\Sigma_F\), take a generating ordered pair \(h,w\) of regular differentials on \(Y\) matching the two Cartier columns of the target. It comes from an étale map to this target exactly when \(w/h\) sends **at least \(2g-1\)** of the branch points into \(\Sigma_F\). In that event it sends them all there.

## A linear test for the six points outside the prime field

For the ordinary target \(Q=0\) the following algorithm finds all the qualifying planes, using matrices over the field of definition of \(f\) up to the final enumeration. Write
\[
  \ell=(1,x,\ldots,x^b),\qquad M_{ij}=f_{3i+2-j}\quad(0\le i,j\le b),
       \qquad M_1=M,\quad M_2=M^{[3]}M ,
\]
using zero for missing coefficients. Brackets mean entrywise powers. For \(a=1,2\) form the row of binary forms
\[
       B_a=\ell\wedge(\ell^{[3^a]}M_a)
\]
of degree \((1+3^a)b\) by homogenization. Use the rows of coefficients of \(B_2\bmod f\), and the row at infinity in odd degree, as equations on bivectors \(p\).

1. Inside their common kernel take the largest subspace on which \(p\mapsto((\bigwedge^2 M)p)^{[1/3]}\) acts bijectively. Intersect the current space with its image until stable.
2. Enumerate the projective fixed vectors in the resulting dimension \(d\). There are \((3^d-1)/2\). For \(d=1\) any nonzero vector spanning the line suffices.
3. Keep the decomposable vectors whose associated plane of degree-\(b\) binary forms is base-point-free and for which \(B_1p\) vanishes at **none** of the branch points. These are precisely the desired planes.

In particular \(d=0\) rules out any direct étale map from \(Y\) to \(z^2=(t^2+1)(t^4+1)\), even over the algebraic closure. This test on one source does not exclude higher covers.

[Proof](../../Proofs/cartier_and_spin/branch_points_test_cartier_fixed_planes_on_a_hyperelliptic_curve.md) · [SageMath implementation and exhaustive cross-check](../../Proofs/cartier_and_spin/hyperelliptic_branch_test.py)
