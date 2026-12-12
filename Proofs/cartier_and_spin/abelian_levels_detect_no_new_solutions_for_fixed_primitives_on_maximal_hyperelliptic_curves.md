# Hyperelliptic inversion, two half-fibres and the projective action

Let \(\iota\) be inversion, \(m=(q-1)/2\) and \(h=m+1\). Replacing \(w\) by \(-w\) leaves the [linear equation](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) unchanged, changing just the sign of the middle coefficient. For prime \(q\) the differential determines the input and is odd under inversion. Thus in the stated situation every lift of inversion acts on the solution space whenever it acts on the level.

## The abelian case reduces to an étale double

Suppose an abelian level carries a nonzero solution. If its space is one-dimensional, its deck character cuts out a cyclic level of degree dividing \(q-1\) carrying that solution. Inversion lifts there and conjugates the deck group by inversion. Indeed the Kummer class lies in prime-to-characteristic torsion of the Jacobian, on which \(\iota\) acts by negation. On a one-dimensional space this makes the character its own inverse. Thus the solution is already on an étale double.

Otherwise the space has dimension three by the linear test. The projective image acting on it is abelian. If a nonidentity element has order other than two, choose a determinant-one representative with nonzero trace. Every other lift commutes with it, since conjugation cannot take it to its negative. Its trace-free part gives a nonzero fixed vector under the identification of trace-free endomorphisms with determinant-valued quadratics. This contradicts the base hypothesis. If every nonidentity element is an involution, simultaneous diagonalization gives a solution on an étale double again.

## Two quotients of an actual double

Let \(Z\to X\) be such a double, with free involution \(\sigma\). Its solution space has dimension one. In dimension three \(\sigma\) would have a nonzero invariant by the same trace-free argument, using a representative of \(\sigma\) itself if nontrivial. Thus \(\sigma u=-u\) for a generator \(u\). A lift of \(\iota\) can be taken of order two by fixing one point above a Weierstrass point. It sends \(u\) to \(\pm u\) and \(v=du/\omega\) to \(\mp v\). The discriminant cannot vanish. Otherwise \(v=\pm2u^h\) with \(h\) odd, giving the same sign on both.

Rescale the two functions by constants so that \(v^2=u^{q+1}-1\). They give a separating map to a Roquette model. On \(X\) the pair
\[
       z=u^2,\qquad b=uv
\]
gives a separating map \(f:X\to Y\) with \(Y:b^2=z(z^h-1)\). It intertwines inversion with \(b\mapsto-b\). Over the two points \(A,B\) at infinity all indices are two. Indeed \(u\) has only simple poles and \(Z\to X\) is étale. Other branch values are allowed here.

## Rational division rules out the double

The displayed \(Y\) is maximal over \(k=\mathbf F_{s^2}\). The model above it is a quotient of the Hermitian curve over \(\mathbf F_{q^2}\) by taking an \(h\)-th power of one coordinate and scaling by a square root of \(-1\). Maximality persists over an odd-degree extension. Let \(O\) be the point of \(Y\) over zero. In coordinates \(T=1/z,\ V=b/z^{(h+1)/2}\) the equation is \(V^2=1-T^h\). The functions \(V\mp1\) give \(h(A-O)=h(B-O)=0\) in the Jacobian, and \(\operatorname{div}z=2O-A-B\).

All Weierstrass points of \(X\) are rational over \(k\). Indeed scalar Frobenius \([-s]\) fixes the two-torsion, and differences of distinct Weierstrass points distinguish their unordered pairs. Their images under \(f\) are fixed by negation on \(Y\) and rational by its equation. The map \(f\) descends to \(k\) by basing at one such point and its image, since the induced homomorphism of Jacobians commutes with the common scalar Frobenius.

Write \(f^*A=2D_A,\ f^*B=2D_B\). The two half-fibres are exchanged by \(\iota\), so their sum is linearly equivalent to an even multiple of a rational Weierstrass point. Also \(JX(k)\) is killed by \(s+1\equiv2\bmod4\). Apply [rational division](../quotient_geometry/rational_division_and_lifting_through_cyclic_covers.md) with \(m=2\) there. The odd-order midpoint is \(O\), so \(f^*z\) is a square geometrically on \(X\). This contradicts \(\sigma u=-u\) on the connected double.

## The full tower

A one-dimensional union would occur on a cyclic level. Thus the [growth theorem](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) gives the dichotomy. In the three-dimensional case an invariant line over the algebraic closure would be fixed pointwise by the commutator subgroup. The nonzero invariant space of that subgroup would already be nonzero over \(\mathbf F_q\) by linear algebra, giving a solution on an abelian level. An invariant plane also gives an invariant line by the nondegenerate discriminant pairing. A fixed projective point or pair would yield a line of quadratics, so neither occurs.

At \(q=5\) the projective group is \(A_5\). Its proper subgroups lie in \(A_4\), a dihedral group of order ten, or \(S_3\), as seen from the action on five letters and the normalizer of a Sylow five-subgroup. Every proper subgroup other than \(A_4\) has a cyclic subgroup of index at most two, giving invariants over a double. For an actual nonzero quadratic, the stabilizers in \(A_5\) have orders five for a double root, two for split roots and three for conjugate roots. These are the translation and two torus stabilizers in the linear test. They intersect \(A_4\) in groups of order at most three, and an order-three group does occur. Orbit sizes give the exact degrees, attained by taking the fixed fields of stabilizers. An element with conjugate roots has its zeros off the marks, so the induced Roquette map is étale by the local index formula. Faithfulness gives the last column. A solvable Galois group cannot surject onto the simple nonabelian \(A_5\), which gives the solvable restriction by passing to the Galois closure.

Finally in the [genus-four model](../quotient_geometry/local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md) the quotient of \(Y_2\) by \(A_4\) is a supersingular elliptic curve. Its three involutions fix two points apiece and its elements of order three act freely. Thus there is one branch orbit, all indices two. For monodromy \(A_4\) the normalized pullback component is étale over \(Y_2\) and over \(X\), equivariantly for this subgroup. Taking the quotient gives the asserted indices and degree \(4(g_X-1)\). Conversely all supersingular elliptic curves in characteristic five are isomorphic, since for \(y^2=x^3+a x+b\) the Hasse invariant is \(2a\). Translate to match the branch point and compose the elliptic map with the quotient to the \(J\)-line. Its completions are those of \(Y_2\) since the indices over the elliptic curve match tamely. Hence this gives a passing input with monodromy contained in \(A_4\), necessarily equal to it under the hypotheses for \(R_{125}\).
