# Proof by the exact line over the cube subfield

[Statement](../../Theorems/tango/tango_pairs_and_five_term_relations_in_characteristic_three.md).

## Pairs

Choose a separating parameter \(s\). The coefficients of exact forms in \(ds\) are the span of \(1,s\) over \(K^3\), of codimension one. Multiplying differentials by a nonzero rational function gives all translations by the logarithmic Cartier criterion and the cube kernel of differentiation. No nontrivial translation preserves the exact line. Indeed any noncube generates \(K\) over \(K^3\). Every line is a translate since composition of a defining functional with multiplication by \(a\in K\) identifies the three-dimensional space \(K\) with its dual.

Thus every nontrivial translation yields exactly one ordered pair on the exact line, by intersection. Explicitly \(h/x=-d(1/x)\) and \(xh=dx\) have logarithmic difference \(h\). At a pole of \(h\) the order is \(-1\) and the residue is the order of \(x\) modulo three. At a nonpole the order of \(x\) is divisible by three. A zero of \(h\) cannot have order two modulo three, by the local Cartier formula. This proves the residual rule.

All allowed pole patterns occur. Indeed \(A-B\) is divisible by three in the Picard group by its degree and divisibility of the Jacobian. Make \(A-B\) principal after adding a triple divisor and take the logarithmic derivative. The choices form a coset of the regular fixed space of size \(3^{f_X}\). Omit zero for the empty pattern. Each \(t_R\) is finite since differences at fixed \(R\) are regular. Taking degrees of the zero divisors gives the support bound. At three-rank two a triple uses six of the eight ordered differences, leaving just one unordered pair. At three-rank three the bound is \(t_R(t_R-1)\le26\), so \(t_R\le5\). Five such points lie in a translate of the three-dimensional space of regular fixed forms and are affinely dependent. The hyperelliptic involution negates a regular form, so must exchange the two classes by pair uniqueness, precluding a third member with the same remainder.

## The first possible dependence

An affine dependence with three entries would equate two successive differences. With four entries it would equate two disjoint differences. For a triple use the projective line of exact classes. Choose a basis \(\omega,\nu\) over \(K^3\) making the three ordered points \([\nu-j\omega]\). The basis is unique up to common scaling by sharp triple transitivity. For \(t=\nu/\omega\), writing \(\omega=a\,ds,\ \nu=b\,ds\), one has
\[
               dt=(ab'-ba')a^{-3}\omega .
\]
The determinant \(ab'-ba'\) is a nonzero cube by the description of exact coefficients. This gives the unique coordinate and also the action of relabelling. The two displayed completions are distinct from each other and the triple by the same basis description. Their difference equals the trace by the product of the three factors \(t-j\), and pair uniqueness proves uniqueness of the completion. Any dependence on five has four plus signs and one minus up to overall sign.

At a finite zero of \(t-j\) the three remainders agree exactly when that zero has order divisible by three. At poles the factors have equal order. Thus agreement is equivalent to regularity of \(d\log(t^3-t)\). Including \([dt]\) requires precisely the additional divisibility at poles. The assertion for the two completing classes follows from the pair rule.

Subtracting \([(t^3-t)dt]\) from the four positive entries gives \(1,(t-j)^2\) times \(dt/(t^3-t)\), by differentiation. With \(s_0=dt/(t^3-t)\) these common cover \(s_0,t s_0,t^2 s_0\). They vanish along \(R\). The [prime-field rational normal curve criterion](projective_images_of_generating_cartier_fixed_systems_by_frobenius_descent.md#prime-field-rational-normal-curve) gives the generating assertion in both directions. Indeed for any such map the four fibres have indices divisible by three, and \(\operatorname{div}(dt)\) has triple orders since its coefficients are the differents less twice the pole orders. Differentiation identifies the canonical line with the pullback of \(\mathcal O(2)\), proving the degree. The degree is divisible by three, and degree three is attained by the [logarithmic pullback construction](realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md) since two divides the number of marks. Classes remain distinct, and generating differences stay generating, under étale pullback.
