# Comparing orders over the field of \(p\)-th powers

At a point subtract a \(p\)-th power from \(f\) to make the first Laurent exponent prime to \(p\). This does not change \(P_f\). The exponent is \(1+\operatorname{ord}df\), so the possible orders modulo \(p\) in \(P_f\) are exactly \(s_z(f)I-1\). There is no cancellation between the displayed basis elements with coefficients in \(F\), since their residues are distinct. A subspace supported on \(r\) of those residues has dimension at most \(r\) by projection to the corresponding \(r\) coordinates. Both planes are Lagrangian, so the kernel on one side of the cross pairing is their intersection.

For the three labels, after subtracting one the lists are
\[
 [0,b-1],\qquad \{0,2,\ldots,2b-2\},\qquad
 \{jb-1\bmod p:1\le j\le b\}.
\]
Odd \(j\) in the last list give \(\lceil b/2\rceil\) consecutive integers ending at \(b-1\). Even \(j\) give \(\lfloor b/2\rfloor\) consecutive integers ending at the odd integer \(p-2\). Each pair of lists overlaps in at most \(\lceil b/2\rceil\) places.

## Geometric sources

For the hyperelliptic double the [primitive parameter](primitive_powers_and_projective_changes_of_parameter_for_cartier_spaces.md) is \(f=1/(x-\phi^p)\). At a branch point with both coordinates finite the denominator has order two and \(df\) order \(-3\). Elsewhere \(df\) is a unit with this coordinate choice. One can move the coordinates at any point by compatible projectivities since the marked pole of the plane transforms with the abscissa. The residues are unchanged on étale pullback.

For an additive solution put \(m=(q-1)/2\). The forms \(u^i\omega\) are regular since \(i\le b-1\le m-1\). They are exact since \(u\) is quadratic in the local primitive \(w\) over \(K^q\), and \(2i\le p-3\).

For nonzero discriminant the [map supplied by the solution](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) pulls back \(du/v\) to \(\omega\) on the model \(v^2=4u^{q+1}+\mathrm{const}\). The \(b\) independent forms are therefore the pullback of the rational Cartier plane by dimension. A tame local index \(j\) multiplies the label by \(j\). The only ramification is of index \(m\equiv-1/2\) over unramified abscissa zero. This proves the labels in this case.

For zero discriminant one has \(du=\pm 2u^{m+1}\omega\). Then \(P_{1/u}\) is the stated plane, since the exponents in \(u^{-i-2}du\) relative to \(\omega\) are \(m-1-i\equiv b-1-i\bmod p\). Every zero of \(u\) has order divisible by \(p\), by the derivative equation. Thus
\[
                   d(1/u)=\mp 2u^{m-1}\omega
\]
has order congruent to \(m-1\) at the marks without a pole, and to zero elsewhere.

Finally the first double with \(N\) branch points has \(2g-2=N-4\). The ratio of the size of the inverse branch set to \(2g_Z-2\) is \(N/(N-4)\), strictly decreasing. A singular solution has no label \(-2\). A nonsingular one either has a label \(-1/2\) or already gives an étale leg to \(R_q\), when the count applies. The regular pairing on hyperelliptic curves vanishes by inversion.
