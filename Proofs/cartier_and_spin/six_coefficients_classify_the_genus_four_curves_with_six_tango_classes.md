# Proof using two actions on the same quadric

[Statement](../../Theorems/cartier_and_spin/six_coefficients_classify_the_genus_four_curves_with_six_tango_classes.md). Use the [surface and the genus-four classification](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md). In its coordinates make the linear substitution
\[
 X_{\epsilon,j}=e-\epsilon(d+(1+j^2)a)+j(\epsilon b-c),
                  \qquad \epsilon=\pm1,\quad j\in\mathbf F_3 .
\]
This identifies the five-dimensional space with \(e_1=0\). Indeed the six entries sum to zero and the two quadratic polynomials in \(j\) recover all five coefficients. Expansion gives
\[
            e_2=b^2+c^2-ad,\qquad e_3=-e^3+e\,e_2+bc(a-d).
\]
The hyperplanes of the classification are exactly those admitting the normalization \(\sum\lambda_i=1\), unique up to adding a common constant. The ten singular points have three coordinates \(1\) and three \(-1\) up to scale. Indeed there are ten such points, and at them \(de_3\) is proportional to \(de_1\). The smoothness test follows. The six coordinate sections are distinct prime-field choices and exhaust the six found in the classification.

## The two permutation actions

Put \(W=\{\sum x_i=0\}/\langle(1,\ldots,1)\rangle\) over \(\mathbf F_3\) with the sum-of-squares form. In the \(X\)-coordinates passage to this quotient forgets the fifth entry \(e\) of the surface model. The form becomes \(b^2+c^2-ad\), since \(-2=1\). The projection to the corresponding quadric has one geometric point per fibre by the cubic equation.

The projective orthogonal group, meaning the isometries divided by their scalar centre, consists exactly of the 720 coordinate permutations. In fact the quadric has ten rational points, nine in \(a=1\) and one in \(a=0\). There are 20 choices for the first nonzero isotropic vector of a hyperbolic pair and nine for a second isotropic vector pairing to one. This follows by choosing its two coordinates in the orthogonal complement of a fixed hyperbolic pair freely, then using isotropy. The anisotropic plane left over has eight isometries, by choosing an orthonormal basis. Thus the order is \(20\cdot9\cdot8/2\). Permutations act faithfully even projectively, since the lines of the differences of coordinate vectors distinguish all unordered pairs.

For the second action write the six logarithmic derivatives of the Tango classes modulo a shared translation. In the coordinates given by the four canonical forms \((a,b,c,d)=(h,th,uh,(t^2+u^2)h)\) they are represented by
\[
             -(1+j^2)a-jb,\qquad (1+j^2)a+jc+d
                     \qquad(j\in\mathbf F_3).
\]
Indeed subtract the logarithmic derivative of \(h\) and add \(t^2h\) in the formulas of the triple construction. Their sum is zero. Their differences span all four coordinates and their sum of squares is \(ad-b^2-c^2\) as a polynomial. Hence they give another linear identification with \(W\), changing the quadratic form only by a sign. Relabelling them acts by projective isometries in the first identification too. The action differs by an outer automorphism. Exchanging \(j=1,-1\) in just the first triple negates \(b\) alone. Lifting by negating \(e\) also, it exchanges \(X_{+,j}\) with \(X_{-,-j}\) up to overall sign, giving three transpositions.

## Isomorphisms

An isomorphism permutes the six intrinsic classes and pulls back their differences. It acts on the canonical model by the second action above, hence induces a unique coordinate permutation on the quadric. The permutation lifts to the symmetric surface, and the one-point fibres force its restriction to agree everywhere with the isomorphism. The canonical series spans the hyperplane of the curve, so the normalized lists must agree up to permutation and translation. Conversely these operations give isomorphisms. The affine equation on the coefficients and the common translation each cost one dimension. For a coordinate section precisely the permutations fixing that coordinate preserve its list up to translation, proving the automorphism assertion.
