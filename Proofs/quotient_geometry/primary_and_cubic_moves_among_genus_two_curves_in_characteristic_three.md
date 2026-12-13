# Proof by changing the distinguished pair on five points

[Statement](../../Theorems/quotient_geometry/primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md). We use [primary confluence](../../Theorems/quotient_geometry/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md). Two endpoints admit a common source with both monodromies primary for \(\ell\) precisely when their terminal \(\ell\)-orbicurves agree. One can choose any sequence of cyclic order-\(\ell\) stack quotients to reach the terminal object. In a tame line quotient double the weights at fixed points, taking an unmarked point to have weight one. Keep the weight on pairs. Equivalences that use several common sources give a single common source by taking connected components of successive étale fibre products.

## Odd primes

Every automorphism acts on the branch line of the hyperelliptic double, with kernel the hyperelliptic involution. An automorphism of prime order greater than three must have order five, since at most two of the six marks are fixed. Its branch set is projectively unique, one orbit and one fixed point. Thus there are no moves to a different curve for these primes.

For order three the action on the line is conjugate to translation by one. The branch points are two entire orbits. Translating the coordinate gives
\[
 y^2=(w^3-w)^2-\lambda ,
\]
which is \(H_\lambda\) by the discriminant of the quadratic for \(x\). The [critical values](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) have multiset \(\{1,-\lambda,-\lambda,-\lambda\}\), proving ordinariness and uniqueness of the parameter.

Quotient by translation on \(H_\lambda\). The marked line has the two local Artin–Schreier classes of \(x+\lambda/x\) up to prime-field scaling. There is no further order-three quotient, since an order-three projectivity cannot preserve two points. A genus-two partner has degree three over this stack by canonical degrees. It too must be a cyclic cubic. With the quotient lines identified, its completed fields at zero and infinity must be the same. Reducing the Artin–Schreier equation leaves just the two simple polar terms, each up to independent signs, since the base is rational and the constant is removable. These give exactly \(H_{\pm\lambda}\). The [sign change](fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md) realizes the move.

## Powers of two

First quotient by the hyperelliptic involution. On the resulting six points of weight two, either no involution acts, in which case the class is a singleton, or one acts freely on the marks. Indeed if it fixes two, put its fixed pair at \(0,\infty\) and the other marks at \(\pm u,\pm v\). The involution \(z\mapsto uv/z\) acts freely on the six.

Quotient by a free action on the marks. The result is a set \(S\) of five points of weight two, with two distinguished as the branch values of this quotient. Reverse by placing the distinguished pair at \(0,\infty\) and taking the square roots of the remaining three points. Call this the pair construction.

* If \(S\) has no involution, it is terminal and all ten pair choices give distinct classes. Its automorphism group is trivial. An order-three element cannot preserve five points and an order-five orbit also admits a reflection. For any pair construction the involution of the six points giving \(S\) has normalizer of order two, since the normalizer descends to \(S\). It is therefore Sylow by the normalizer condition in a finite 2-group. So any isomorphism can be adjusted to respect these involutions, and must respect the distinguished pairs downstairs.
* Otherwise an involution fixes one mark and exchanges two pairs. Its other fixed point is unmarked. The quotient \(T\) has one point of weight four at infinity and three finite points of weight two. It is terminal unless these three form an arithmetic progression, by the description of affine involutions. The terminal case is counted below.
* In the progression case put the three finite points at \(0,1,-1\). Negation gives the triangle \((2,4,8)\), which is terminal. All three choices in the reverse double are equivalent by translations. They give \(S=\{\infty,1,-1,i,-i\}\), \(i^2=-1\).

These lists are exhaustive. Each nonsingleton candidate may itself be reduced by the free involution procedure, and the terminal lines at the different stopping steps have distinct signatures.

For the triangle case, rotations of the four finite points reduce the distinguished pairs to \(\{1,-1\},\{1,\infty\},\{1,i\}\). Apply respectively \((z-1)/(z+1),z-1,(z-1)/(z-i)\) before taking square roots. The resulting sextics are, up to scaling the coordinate, the three in the statement starting with \(H_{-1}\). Their distinct critical-value coordinates are given in the first three rows of the statement.

All three distinguished pairs contain \(1\). Over the five-point line, the composite degree-four cover for a pair \(\{1,v\}\) is biquadratic. It is the compositum of the quadratic covers branched at \(\{1,v\}\) and at \(S\setminus\{1\}\), as seen by pulling the second one up to the first. For two distinct choices the common quadratic factor gives compositum degree eight. The induced doubles are étale since the ramification sets and tame indices agree.

## Exact count over a terminal triple

Put \(T=(\infty;a,b,c)\), with a nonprogression of finite marks. Its automorphism group is trivial. The three inverse doubles give the five-point sets
\[
           S_a=\{\infty,\pm\sqrt{b-a},\pm\sqrt{c-a}\}
\]
and its analogues. The involution giving \(T\) has normalizer of order two on each \(S_a\), so is Sylow. Conjugacy of these Sylow groups forces any isomorphism between two such sets to respect the distinguished branch mark downstairs after adjustment. Thus the three sets are distinct.

Each five-point group is either of order two or dihedral of order ten. In fact order three is impossible, and an element of order five gives a regular pentagon, projectively \(\mu_5\). Its order-five group is normal since the Sylow number divides eight and is one modulo five. The projectivities normalizing it and preserving the pentagon are exactly the rotations and reflections.

For a distinguished pair in \(S_a\) with trivial stabilizer the new involution upstairs on the six marks has normalizer of order two and is Sylow. As in the terminal five-point case, such solutions are classified without repetitions by the pair orbits. This gives four classes from each five-point group of order two, since exactly two of the ten pairs are preserved by the involution. No such pairs occur on the pentagon.

For a pair with stabilizer, conjugate its reflection to the indicated negation. The pair is the fibre of \(b\) or \(c\), say \(b\). The composite of the two line maps is the biquadratic extension obtained by adjoining \(\sqrt{x-a},\sqrt{x-b}\) on \(T\). The six marks are two over infinity and four over \(c\). Thus the order of \(a,b\) does not matter. Its four group is Sylow since any normalizer descends to an automorphism of \(T\). Conjugacy recovers the choice of \(c\), giving exactly three more classes across all three sets. These cannot occur in the previous list by Sylow order.

Hence the size is \(15\), or \(11\) if one set is a pentagon. For that pentagon use \(r=z+1/z\) and put the weight-four point \(r=-1\) at infinity by \(1/(r+1)\). The three finite values are \(-1\) and the two roots of \(r^2+r-1\), not a progression. Any normalized triple \(\{0,1,\tau\}\) with \(\tau\in\mathbf F_9\setminus\mathbf F_3\) gives this same \(T\), since the six reorderings are distinct and exhaust those elements.

## Which five-point sets allow a cyclic cubic move?

For \(H_\lambda\) negate \(w\) on the branch line. This gives
\[
 S(a)=\{\infty,0,a^2,(a-1)^2,(a+1)^2\},\qquad \lambda=(a^3-a)^2 .
\]
We give the small exceptional-parameter calculation in detail. Define
\[
 A(L)=L^3+L^2-L+1,\quad B(L)=L^2-L-1,\quad C(L)=L^3+L^2+L-1.
\]
Use the labels \(I,O,P,Q,R\) in the displayed order for \(S(a)\). Replacing \(a\) by \(\pm a+j\), \(j\in\mathbf F_3\), permutes the last three arbitrarily.

To distinguish a new ordered pair send its entries to zero and infinity. For the other three coordinates \(s_1,s_2,s_3\) the condition to have this same presentation is \(e_1^2=e_2\), using elementary symmetric functions. Indeed the three original squares have sum \(-1\), second elementary function \(1\) and product \(\lambda\). If the condition holds then \(e_1\ne0\) by separability, so rescale to sum \(-1\) and recover the new parameter \(-e_3/e_1^3\). The resulting cubic is \(s^3+s^2+s-\lambda_{\rm new}\).

The tables give the vanishing tests up to factors invertible for \(a\notin\mathbf F_3\). In the first table use \((z-u)/(z-v)\) for the ordered pair \((u,v)\), dropping a factor involving infinity. In the second, put the fixed point at infinity by inversion after translation, or keep it there. Test equality of the two pair sums. Write \(r=a^4+a^2-1,\ s=a^3-a^2+1,\ t=a^3+a^2-a+1,\ u=a^6-a^2+1\).

| Ordered pair | Numerator of \(e_1^2-e_2\) |
|---|---|
| \(O,I\) | zero |
| \(I,O\) | \(\prod_{j\in\mathbf F_3}((a+j)^2+1)\) |
| \(I,P\) or \(P,O\) | \(u\) |
| \(P,I\) | unit |
| \(O,P\) | \(r\) |
| \(P,Q\) | \(((a+1)^2+1)t\) |

| Fixed point | Exchanged pairs | Difference of sums |
|---|---|---|
| \(I\) | \(OP,QR\) | unit |
| \(O\) | \(IP,QR\) | \(r\) |
| \(P\) | \(IO,QR\) | \(a^2+1\) |
| \(P\) | \(IQ,OR\) | \(s\) |

For example the last row compares \(1/(1+a)\) with \(-1/a^2+1/(1-a)\). The rows exhaust the possibilities by permutation of \(P,Q,R\). Multiplying each test factor over \(\pm a+j\) gives, up to sign, respectively
\[
\begin{array}{c|ccccc}
 \text{factor}&a^2+1&r&s&t&u\\ \hline
 \text{product}&(\lambda+1)^2&B(\lambda)^2&C(\lambda)&C(\lambda)&A(\lambda)^2 .
\end{array}
\]
These identities follow by substitution of \(a^6+a^4+a^2\) for \(\lambda\).

Consequently outside \(-1\) and the roots of \(A,B,C\), the class has ten members and only one parameter permitting a cyclic cubic move. This applies at \(\lambda=1\). Of the three triangle entries only \(H_{-1}\) has a critical value repeated at least three times, so its sign change gives precisely the ten further endpoints described in the statement.

## Completing the primary components

The roots of \(A,B,C\) are distinct from each other, from their negatives and from \(\pm1\), by the three irreducible polynomials over \(\mathbf F_3\) and their negatives. For a root of \(A\) the set \(S\) is terminal. Choose the parameter \(a\) with \(u=0\). The ordered pair \(I,P\) gives \(-a^2\lambda=\lambda^3\) by \(a^6=a^2-1\). Thus the three conjugate parameters are all in this same ten-member class. No other parameter can occur in it, since \(B,C,-1\) give nonterminal sets and the nonexceptional parameters have unique presentations. Each of the three negatives has its own ten-member class. This gives exactly forty.

Next consider the nonterminal five-point sets. At a root of \(B\) take \(r=0\) and use the involution fixing \(O\). At a root of \(C\) take \(s=0\) and use the involution fixing \(P\). The triples of finite points of \(T\), up to affine transformation, are \(\{0,1,\tau\}\) where respectively
\[
 \tau=\left(1+\frac{a^2}{(a-1)^2}\right)^2=-a^2-1,\qquad
 \tau=\left(1-\frac{a+1}{a^2}\right)^2=a^2-a-1.
\]
Indeed in the inverted coordinate square the distances from the common midpoint of the two pairs. Neither triple is a progression. The first parameter lies in \(\mathbf F_9\setminus\mathbf F_3\), the second in \(\mathbf F_{27}\setminus\mathbf F_3\), so their six possible reorderings cannot coincide across types. In the latter case \(\tau^3=\tau+1\) and \(\tau^9=\tau-1\). Neither is among \(\tau,1-\tau,1/\tau,1/(1-\tau),1-1/\tau,\tau/(\tau-1)\), since any such equality would give a nonzero polynomial of degree at most two. Hence the three classes for \(C\) are separate. Thus the two roots of \(B\) give the one eleven-member class and each root of \(C\) gives a different fifteen-member class. Each negative parameter supplies its own ten-member class by the generic calculation. This gives \(11+20=31\) and \(15+10=25\). All other primary components with a nontrivial cyclic cubic move consist of two ten-member classes, apart from the thirteen and forty already treated.

## Adding all cubic moves

Use the [nine pairs](nine_pairs_of_genus_two_curves_with_a_common_non_galois_cubic_in_characteristic_three.md), with rows in the order of that table. The last part of the [same certificate](genus_two_cubic_collisions.py) determines the following data.

| Row | Two-primary classes | Parameters for cyclic cubic moves |
|---|---|---|
| 1 | two different terminal triples, fifteen each | none |
| 2 | two singletons per pair | none |
| 3 | already in the same terminal five-point class for each pair | one root of \(L^2+L-1\) per class |
| 4 | two singletons per pair | none |
| 5 | two different terminal five-point classes | none |

No two rows or two different pairs use a common two-primary class. To verify the table, enumerate involutions by the images of one ordered triple, imposing trace zero on the projectivity. For a free involution on the six points use the product of a ratio and its translate, up to scale, as quotient coordinate. The two fixed points and the three pairs give the five marks. If needed descend by the involution of the five marks by squaring about its centre with the fixed mark at infinity. Normalize all triples to compare six- and five-point sets, and all ordered pairs of finite marks for affine triples. In the last case the certificate reverses all three doubles and tests all pair choices, checking the number fifteen as well. To find cyclic parameters it uses exactly the test \(e_1^2=e_2\) above.

The new mergers have sizes two, twenty and thirty, and cannot continue. This proves the list. The generic singleton, ten-member and fifteen-member possibilities all occur: the six-point moduli have dimension three with a general configuration having trivial stabilizer, five-point moduli have dimension two with the involution and \(H_\lambda\) loci of dimension at most one, and terminal affine triples have dimension one with only finitely many exceptions here. Triviality for a general six-set also follows from four distinct critical values.

## The thirteen labels

Use the [critical-value algorithm](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) on the three triangle entries and on the ten pair constructions for \(S(a)\) with \(\lambda=1\). The [implementation](genus_two_branch_sets.py) verifies the table by substituting the thirteen models, with all marks split over \(\mathbf F_{3^{12}}\). For the ten choices the standard pair is \(\{0,\infty\}\). A change of one entry costs an étale double by the same biquadratic argument as in the triangle case. For disjoint pairs, use the four quadratic fields on the line for the two pairs as in that argument. The compositum has degree sixteen over the five-point line: each pair contributes its two-element set and a four-element set obtained by deleting one of its members from the five. These four branch vectors are independent over \(\mathbf F_2\), as seen first at the unused fifth point and then at the two entries of each pair. The resulting projections have degree four and are étale. Composing with the cubic span gives connected degrees \(3,6,12\) by coprimality.

The [extremal genus-four curve](../cartier_and_spin/six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#counting-the-differences-with-two-triple-zeros) maps by an étale cubic to the third row. Pulling back the étale double of that row gives the claimed span, connected by coprimality.

The last three parameter polynomials in the table are irreducible cubics over the prime field. Thus the rational label count is four or thirteen as stated. Apply the uniform projective orbit count to obtain the probability.
