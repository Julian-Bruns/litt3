# A quartic polynomial and a reciprocal pair

[Statement](../../Theorems/quotient_geometry/quartic_maps_join_genus_two_classes_in_characteristic_three.md). We use the [primary and cubic classification](primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md), including its notation for a terminal line. For two uniform atlases of the same tame line take any component of the normalized fibre product. Their completed extensions match at every point, so both projections are finite étale. Use connected components of successive étale fibre products for a path or a finite tree of such comparisons.

## All nontriangular tame quotients

For positive coarse genus the only nontrivial possibilities by Hurwitz are elliptic, with one or two double marks and respective degrees four or two. In the first case compose with the quotient by negation about the mark to obtain the line of orders \(4,2,2,2\). The second case is primary.

For a rational line with at least four marks of orders \(e_i\) and atlas degree \(n\), each \(e_i\mid n\), \(3\nmid e_i\), and \(\sum(n-n/e_i)=2n+2\). There are at most six marks. With five or six all are double by the same equality. With four, one order greater than two requires \(n\le8\), giving only \(2,2,4,4\) and \(2,2,2,4\). The all-double cases have degree two or four with 2-group monodromy. For \(2,2,4,4\) the degree is four and the monodromy modulo the normal Klein group in \(S_4\) is a tame quotient branched at most at the last two values with inertia dividing two. Its order is at most two by Hurwitz.

For \(4,2,2,2\) take the weight-four point to infinity. A progression of finite marks is the 2-primary triangle case of the earlier classification. Otherwise normalize their sum to one and translate two of them to an opposite pair. This gives \(T(w)\). Reordering changes \(r\) by \(\pm r+j\), \(j\in\mathbf F_3\), exactly the ambiguity in \(w\). For any finite triple \(a,b,c\) use \(r=(b-c)/(a+b+c)\) up to this ambiguity.

By [descent from the marked line](one_marked_elliptic_atlases_and_bolza.md#descent-from-the-marked-line), the only atlas beyond 2-groups comes from a polynomial \(z^4+a z^2+b z\) with three distinct critical values. In characteristic three \(a\ne0\) by separability of the derivative, and rescaling makes \(a=1\). Write \(b=r-r^3\). The critical points are \(c=r+j\), with values \(-c^2\), distinct exactly for \(r\notin\mathbf F_3\). Translating by \(r^2+1\) gives \(1,r,-r\). Thus a progression admits no such atlas and \(T(w)\) admits exactly one up to isomorphism over the marked line. Replacing \(r\) by \(-r\) corresponds to negating \(z\).

The fibre identity is
\[
 z^4+z^2+(r-r^3)z+c^2=(z-c)^2(z^2-cz+1).
\]
Its six simple points over the three marks are precisely the preimages of \(r+\mathbf F_3\) under \(z+1/z\). The latter double has branch values \(\pm1\). Hence taking the hyperelliptic double of the six points gives \(A(w)\) with exactly the asserted indices over **both** lines. Every 2-primary class of \(T(w)\) is represented by reversing the three possible doubles and choosing pairs on the resulting five-sets. All these models do have degree-eight atlases with 2-group monodromy. The curve \(A(w)\) belongs to the 2-primary class of \(S(w)\).

The [fivefold triangle classification](tame_covers/hyperelliptic_curves_with_three_totally_ramified_fibres_at_the_minimal_degree.md) adds just \(C_5\leftrightarrow H_1\) by the [explicit identification](fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The former has three-rank zero, so has no order-three automorphism. Its branch set \(\mu_5\cup\{\infty\}\) cannot have a transitive group, as then three would divide the group order. Thus infinity is fixed, and the mean of the other five is fixed too. Only the rotations remain. It is a singleton under the earlier moves, including the nine non-Galois pairs.

## When does the new five-set meet another move?

Put \(B(w)=w^2-w-1,\ C(w)=w^3+w^2+w-1\). The table records the lower line obtained by an involution of \(S(w)\), the parameters with \(H_\lambda\) given by a pair on it, and every \(w'\) with \(S(w')\simeq S(w)\).

| Condition | Lower line | \(\lambda\) | \(w'\) |
|---|---|---|---|
| \(w=-1\) | progression | \(-1\) | \(w\) |
| \(w=1\) | none | \(1\) | \(w\) |
| \(C(w)=0\) | \(T(w^9)\) | \(w^9\) | \(w\) |
| \(B(-w)=0\) | none | none | \(w,w^3\) |
| otherwise | none | none | \(w\) |

Here is the calculation, with an [exact certificate](genus_two_elliptic_moves.py). Invert at a proposed fixed point and equate the sums of the two proposed pairs. For a cyclic parameter put a proposed ordered pair at \(0,\infty\) and test \(e_1^2=e_2\) on the other three coordinates, giving \(\lambda=-e_3/e_1^3\). For an alternative presentation send the three points outside a proposed pair to \(1,-1,0\). Their six orderings give affine changes over \(\mathbf F_3\). The two remaining images \(u,v\) must satisfy \((u-v)^2=1\), giving \(w'=((u+v)^3-u-v)^2\). A pole at one of the two cannot work.

In the variable \(r\), clear denominators and take the squarefree product of the distinct factors of degree greater than one across each test. Omitting the original pair in the last test gives respectively
\[
           (w+1)C(w),\qquad (w^2-1)C(w),\qquad (w+1)C(w)B(-w)
\]
up to units. There are only \(15,20,9\) expressions. The denominators in the first two are units off the prime field. In the last, cross multiplication introduces no root at a single pole. The combined product without repetitions has 42 distinct roots in \(\mathbf F_{3^{12}}\). Substitution gives the table. The calculation checks all roots, including the precise Frobenius powers.

It remains to place the [non-Galois cubic pairs](../../Theorems/quotient_geometry/nine_pairs_of_genus_two_curves_with_a_common_non_galois_cubic_in_characteristic_three.md). Only rows one and five could add a merger to a new line. Rows two and four have singleton 2-primary classes and row three is internal. With \(a^2-a=1\), reconstruct the first endpoint in rows one and five, of keys \((2,a,2+a,2+2a)\) and \((1,a,0)\), and quotient the six points by a free involution. In row one the five-set has an involution giving \(T(w)\) with \(B(w)=0\). In row five the terminal five-set has no presentation \(S(w)\). Both checks use the same formulas above. The other endpoints are the respective Frobenius conjugates.

## Counting and realizing degrees

Use the earlier primary classification. The \(T(-1)\) class has size eleven and belongs to the component of size 31 with the parameters \(B(\lambda)=0\) and their negatives. The two values \(w=\pm1\) join this to the original thirteen, the fifteen of \(T(1)\), and \(C_5\). For \(C(w)=0\) the three components of size 25 are cyclically joined by the ninth power. The two \(T(w)\) for \(B(w)=0\) are already paired by a cubic, and each gains ten. The two for \(B(-w)=0\) gain the same ten between them. Every remaining \(T(w)\) pairs its fifteen with ten. The earlier sizes left outside these mergers are \(1,2,10,20,40\), all attained. In particular the forty coming from the three roots of \(L^3+L^2-L+1\) remains separate.

For the degree table the [geometric keys](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) of \(A(-1), A(1)\) are \((2,-1,-1,1),(2,0,1,-1)\). The former has a common double with \(H_{-1}\), the latter is \(H_1\). Use degree eight to \(A(w)\), then the double or the cyclic cubic. Pulling back a double either stays connected or splits, in which case an extra connected étale double restores the stated degree. The cubic stays connected by coprimality. The curve \(y^2=x^5-x^3-x\) maps to \(T(-1)\) by \(x^2-1/x^2\), with indices four over infinity and two over \(1,\pm\sqrt{-1}\). The two steps from \(C_5\) have coprime degrees five and three.

For \(B(-\lambda)=0\), use degree sixteen to \(H_{-\lambda}\), the cyclic cubic to \(H_\lambda\), then the common degree dividing four for a change of pair. The last span is Galois of 2-power degree over both curves by the biquadratic construction. Any missing factor in \(192\) is a power of two, supplied by connected étale doubles. The certificate generates every label by taking the square roots for all pair choices over \(\mathbf F_{3^{24}}\), checks disjointness and counts Frobenius orbit lengths. No search bound on the field of the input is needed.
