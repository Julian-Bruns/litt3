# Two Frobenius kernels on an elliptic curve give the unmarked Roquette test

For odd \(q\ge5\) put \(Y_q:w^2=x^q-x\) over \(\overline{\mathbf F}_q\). Choose any four points of \(\mathbf P^1(\mathbf F_q)\), take their elliptic double \(E\) over \(\mathbf F_q\), and use a ramification point as origin. Write \(\pi\) for its \(q\)-Frobenius and put \(u=(\pi-1)/2,\ v=(\pi+1)/2\) in \(\operatorname{End}(E)\). These are étale isogenies and \(v-u=1\). The elliptic curve with double marks
\[
 M=(\ker u\setminus\{O\})\ \sqcup\ (\ker v\setminus\{O\})
\]
has exactly the same unrestricted common-cover partners as \(Y_q\). The degree-two étale cover of \(Y_q\) obtained using these four points maps with degree eight to \(E\), uniformly of index two above the \((q-3)/2\) marks and étale elsewhere. If both kernels have order at least three, the translation stabilizer of \(M\) is trivial.

In characteristic five take the harmonic four points with elliptic curve \(E:y^2=x^3-x\). Choose \(i\) in its endomorphism ring \(\mathbf Z[i]\) up to conjugation. For \(q=125\) the two kernels can be written as those of \(u=5+i\) and \(v=6+i\). Their orders are 26 and 37. For \(q=5\) the construction gives just one double mark on the same elliptic curve, which we translate to \(O\).

Consequently \(Y_{125}\) and \(B=Y_5\) admit a common finite étale cover **if and only if** for some \(n\ge1\) a single smooth connected projective curve \(C\) of genus \(61n+1\) has separating maps \(a,b:C\to E\) of degrees \(4n,244n\), respectively, for which the following two integral divisors are even:
\[
 (u\circ a)^*[O]+(v\circ a)^*[O],\qquad b^*[O].
\]
Every such pair has linearly independent pullbacks of the invariant elliptic differential. If it exists, it can be chosen with disjoint critical loci and \(C\) the normalization of its image in \(E^2\), immersed everywhere. For every \(C\) satisfying the test the different of \(a\) consists of \(122n\) simple points over \(M\), and the different of \(b\) of \(122n\) simple points over \(O\).

All four-point choices for \(q=125\) are ordinary. They give 21 different geometric elliptic \(j\)-invariants. Among these only the harmonic four-point configurations give an elliptic curve geometrically isogenous to \(E:y^2=x^3-x\). For every four-point choice the reduced 61-mark presentation already excludes a common atlas with any ordinary once-marked elliptic curve having proportional differential pullbacks. The existence of two independent maps satisfying the test is open.

## What happens on the rational quotient

For the degree-61 comparison take the quotient of the 61-mark elliptic curve by negation. Its rational line has one point of order four and 33 points of order two, all rational in a single \(\mathbf F_{125}\)-coordinate. It has **no** presentation as the marked quotient of an elliptic isogeny of degree 61 to a once-double-marked elliptic curve. This includes every alternative choice of four branch coordinates on the same rational source and elliptic structures not originally defined over \(\mathbf F_{125}\).

More generally, suppose such an odd-degree elliptic isogeny presentation, of degree \(n\), has all the marks on its rational source individually rational in an \(\mathbf F_q\)-coordinate, \(q\) odd. Then \(4n\le(\sqrt q+1)^2\).

A direct representable étale map of the rational 34-mark source to a line with weights \(4,2,2,2\), if one exists, has degree 61. The normalized pullback of the target's elliptic double is a hyperelliptic curve of genus \(h\) with \(2\le h\le16\), all its branch coordinates in \(\mathbf F_{125}\). It admits a geometrically primitive elliptic map of degree 61 to that double. Its \(2h-2\) ramification points are all simple and all over the origin. Its origin fibre also has \(65-4h\) unramified points.

[Proof](../../Proofs/quotient_geometry/two_frobenius_kernels_on_an_elliptic_curve_give_the_unmarked_roquette_test.md).
