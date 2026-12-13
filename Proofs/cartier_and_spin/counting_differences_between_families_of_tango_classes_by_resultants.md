# Proof by taking products of differences

[Statement](../../Theorems/cartier_and_spin/counting_differences_between_families_of_tango_classes_by_resultants.md). Choose any one class as origin. Relative to it, each class gives a regular differential, and changing the origin translates both lists. The product of cross differences is their resultant and is invariant, so descends by étaleness. The differences have triple divisors. The multiplicity product counts exactly the vanishing entries at each point, and the total is invariant in each fibre. This proves the formula and the bound by canonical degree. The Hasse derivative rule just expands each product of nonnegative integers as a sum of ones.

For two pairs, take the four factors \(\delta\pm\sqrt q\pm\sqrt r\). Multiplying opposite signs gives the two paired products. Their product uses \(\Psi(-A-B)=\delta^2-q-r\) by affine interpolation. Two factors can vanish together only if one of the three values vanishes. At a root with one value zero the other two agree up to sign, giving two vanishing factors unless all four vanish. For one paired product the two factors sum to \(2\delta\). This proves both counts.

## Products for opposite triples

The equation \(d(f\hat f)=0\) gives \(i\) on \(V\). The formula for \(H_{a,c}\) follows from the [cross differences](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md) by an invertible linear change of the two translations. Put \(x=g+a\). Multiplying over \(c\) gives
\[
 \prod_c H_{a,c}/h^3=L^2+(1+x^2)(x^2-1)^2
                  =1-i^3-x^6 .
\]
Then \(\prod_a(1-i-(g+a)^2)=(1-i)i^2-R^2=i^2+R^2+L^2\). Thus the products are the cubes of the displayed sections. Regularity and nonvanishing follow from those of the differences. Their zero orders are divisible by three.

Fix a point of \(Z\) and first suppose \(h\) is a unit there. The coordinates are finite by the regularity of \(Th,Uh\). For \(y=S+c\), the vanishing equation is \(1+x^2+y^2=0\). The two products, or cubing this equation in each row and column, force
\[
               x^2=1-i,\qquad y^2=1+i,\qquad
                       R=-ix,\quad L=iy .
\]
For \(i\ne0\) there is at most one pair. If \(i=0\) and a solution exists, then \(R=L=0\), and \(x,y\) range independently over \(\{1,-1\}\) among the solutions. This gives four pairs, two in each vanishing row.

If \(h\) has a simple zero, \(T,U\) both have simple poles by the [triple divisor condition](tango_pairs_and_five_term_relations_in_characteristic_three.md#every-triple-and-the-first-dependence). Indeed a finite value gives order one modulo three for the class with a unit linear factor. A pole of order \(n\) requires \(2n-1\le\operatorname{ord}h\) by \(dT=-fh\) and likewise for \(U\). Regularity of \((T^2+U^2)h\) forces the two leading coefficients to have ratio squaring to \(-1\). Hence \(Th,Uh\) have values independent over \(\mathbf F_3\). Translating \(T,U\) gives nine different values of the cross differences, at most one zero.

For a zero of \(h\) of order \(m>1\), every pole has order at most \((m+1)/2<m\). The terms \(Th,Uh,h\) vanish, so all nine values agree. Counting the vanishing entries at each point proves the formulas, since each point of \(V\) has \(d\) preimages. The maximum uses the canonical degree and the triple orders. Independence makes the translation group of the joint Artin–Schreier extension transitive on all nine differences. With \(g\) split and \(L\) nonsplit it is transitive in each row. The same counts persist after any further étale pullback, normalized by degree.
