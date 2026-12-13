# Proof by pushing the pencil down both legs

[Statement](../../Theorems/quotient_geometry/hyperbolic_etale_quotients_of_curves_with_a_prime_pencil_without_total_fibres.md). Let \(d=\deg f\). The pushforwards of the fibres of \(v\) are linearly equivalent by the norm and have no fixed point by finiteness of \(f\). Their complete series has dimension exactly one. Otherwise three independent sections without common zero would give a nondegenerate plane image, necessarily birational of degree \(\ell\) by primality. Its arithmetic genus contradicts the bound.

Write \(s:Y\to\mathbf P^1\) for the resulting pencil. The moving divisors give a rational map \(l\) of degree \(d\) with \(s f=l v\). Indeed the divisors vary algebraically by the map on symmetric powers, and the degrees follow from this identity. All maps are separable since a purely inseparable prime-degree pencil has total fibres. The pair \((f,v)\) is birational onto its image, since otherwise primality forces a nonconstant map from the line to \(Y\). Comparing degrees over the \(v\)-line proves the normalization assertion.

## Total fibres

At a ramification point of \(l\) its index divides every index in the corresponding fibre of \(s\). In fact each point of that fibre occurs in the pushed divisor and \(f\) is étale. Hence \(s\) is total there and the index of \(l\) is \(\ell\). Conversely above a total fibre of \(s\) every sheet of \(l\) must ramify, since \(v\) has no total fibre. Then \(v\) is unramified above that sheet. In particular the completed maps of \(l\) above one branch value are all isomorphic to the corresponding completed map of \(s\).

Let \(c_j\) denote their common different exponent at the \(j\)-th branch value. Riemann–Hurwitz gives
\[
             2d-2=(d/\ell)\sum c_j .
\]
Since \(\ell\mid d\), we have \(d=\ell\) or \(2\ell\). The latter sum would be \(2\ell-1\). This is impossible in the tame case since all terms are \(\ell-1\). In the wild case it requires one term \(2\ell-1\), impossible since a local derivative in characteristic \(\ell\) cannot have that leading order.

Thus \(d=\ell\). In the tame case \(l\) has two total fibres and is a power map in suitable coordinates. In the wild case it has one, with different \(2\ell-2\). Moving it to infinity gives a degree-\(\ell\) polynomial with nonzero constant derivative, again cyclic. Base change gives the cyclic group of \(f\) acting faithfully on the pencil.

## Comparing groups

The finite group of automorphisms of \(X\) preserving the pencil embeds in \(\mathrm{PGL}_2\). Indeed a nontrivial kernel makes \(v\) cyclic of prime degree, impossible since it ramifies and has no total fibre. Outside characteristic \(\ell\), a Sylow \(\ell\)-subgroup is cyclic. A central element of order \(\ell\) has two fixed points and the subgroup fixes each since its order is odd. Thus all the order-\(\ell\) groups are conjugate.

In characteristic \(p=\ell\) conjugate one of the two groups in this pencil stabilizer to put both in the same Sylow subgroup. The quotient curve changes only by isomorphism. The Sylow subgroup acts by translations in one coordinate, using the unique fixed point of a nontrivial central element and the absence of multiplicative \(p\)-torsion. Distinct groups now generate a plane \(W\) over \(\mathbf F_p\). They act freely on \(X\), so the fibre at infinity has \(p\) points. The action of \(W\) on it is transitive with common stabilizer a line \(I\) distinct from either group.

Put \(R=X/W\) and \(t=\prod_{a\in W}(v-a)\). The action on \(v\) shows that \(X\) is the compositum of \(R\) with the rational \(W\)-cover, and \(t\) has degree \(p\) on \(R\). It has one total fibre at infinity and none elsewhere by unramified base change on the affine line. The completion of \(R\) there is the field fixed by \(I\) in the completed rational cover. Also \(g_R>0\), since otherwise \(X\to R\) would have a nontrivial everywhere unramified quotient by \(I\).

Each line \(J\subset W\) cuts out a rational subcover with equation \(y^p-y=\gamma t\). Indeed use a rescaled \(\prod_{a\in J}(v-a)\), an additive polynomial on which the residual translations act by \(\mathbf F_p\). The coefficient lines \(\mathbf F_p\gamma\) are distinct even locally, since a nonzero scalar times \(t\) has a simple pole on the base. They form the projective lines of one two-dimensional space of coefficients, by adding the Artin–Schreier generators. Rescale the two selected generators so their difference gives the line of \(I\). This gives the asserted \(\beta,\beta+\alpha\).

## Converse

Over the rational \(t\)-line the two independent equations give an elementary abelian cover, totally ramified at infinity since every nonzero character has a simple pole there. Its curve is rational. Indeed for \(c^p=(\beta+\alpha)/\beta\) one has
\[
                (y_2-cy_1)^p-(y_2-cy_1)=(c-c^p)y_1 .
\]
Over \(R\) the equations stay independent. Otherwise \(R\) itself would be a rational degree-\(p\) subfield over \(k(t)\), contradicting positive genus. Locally the completion of \(R\) is precisely the character subfield for \(\alpha\). The two individual equations thus give the same nontrivial extension there. Everywhere else both are étale. Hence the connected compositum is étale over both curves. Its degree-\(p\) map to the rational compositum splits completely at infinity and has no total fibre elsewhere by étale base change.
