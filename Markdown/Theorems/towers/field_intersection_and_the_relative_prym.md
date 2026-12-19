# Common subfields determine Jacobian intersections and relative Prym gains

Version 4. For finitely many finite separable maps from one smooth projective connected curve over an algebraically closed field, the reduced identity component of the intersection of the pulled-back Jacobians is the Jacobian pulled back from the intersection of the embedded function fields. A constant or rational intersection contributes zero.

On a fixed source, inclusion of the actual pulled-back Jacobians is equivalent to inclusion of the corresponding quotient fields whenever the smaller Jacobian comes from a target of genus at least two. Thus its embedded abelian subvariety alone determines the separating map up to target isomorphism, with the same stabilizer under automorphisms or coefficient Galois action. The norm endomorphism also recovers the field explicitly by taking the relative purely inseparable closure of its Abel-image field. These conclusions allow ramification and degree divisible by the characteristic.

In particular let \(C\to D,\ C\to Y\) generate \(k(C)\), with \(n=\deg(C/D)>1,\ h=g(Y)\ge2\). Write \(I=k(D)\cap k(Y)\). The image of \(JY\) in the relative Prym of \(C/D\), up to isogeny, is \(JY/JI\), where \(JI\) denotes its image by pullback. Its lost dimension is at most \(1+\lfloor(h-1)/n\rfloor\). If both legs are étale and \(n>4(h-1)\), the entire \(JY\) occurs in that single Prym. The first two conclusions allow ramification.

For an involution \(\iota\) of \(C\) and a separating map \(h:C\to Y\) with \(g(Y)\ge2\), the following are equivalent in **any characteristic**.

* The mixed norm \(\pi_*h^*:JY\to J(C/\iota)\) vanishes, where \(\pi\) is the quotient.
* \(Y\) is hyperelliptic and \(h\iota=\iota_Y h\) for its hyperelliptic involution.

The norm condition holds in particular when the quotient is ordinary and \(Y\) has zero \(p\)-rank. If two distinct involutions satisfy the condition and their product fixes a point, \(h\) cannot be étale.

[Proof by Abel maps, norm projectors and Hurwitz](../../Proofs/towers/field_intersection_and_the_relative_prym.md).
