# Proof by removing the local inertia killed by a projective system

Let \(T\) be the stabilizer in \(N_q\) of the virtual class. Its index \(n\) is finite since the group of the starting level is open and fixes the class. Take the normal core \(U\) of the starting level group in \(N_q\), and restrict the system to \(U\). Conjugacy of two dense restrictions on a still smaller open subgroup implies conjugacy on \(U\): use its normal core in \(U\), connectedness of the Zariski closure and the trivial projective centralizer. Thus every element of \(T\) acts through a unique intertwining projectivity on the representation of \(U\). These define a continuous homomorphism on \(T\) extending that representation.

The orbifold for \(T\) is a connected representable finite étale cover of the full Roquette orbifold; call its coarse curve \(S\). Its canonical degree, computed as \(2g(S)-2\) plus the sum of the local normalized differents \(d/e\), equals
\[
 n\eta_q,\qquad \eta_q=\frac{q-3}{2q(q^2-1)}.
\]
At each mark replace the prescribed Galois completion by its subfield fixed by the kernel on local inertia. By transitivity of the different the canonical degree can only decrease. This reduced branch datum has a smooth finite Galois atlas: the compact projective image is profinite, so choose a single finite quotient that is injective on the finitely many finite inertia images. The resulting coarse Galois cover has exactly the prescribed reduced completions. The projective representation restricts to an everywhere-unramified representation of that smooth atlas, still dense. Its curve must have genus at least two, as the geometric fundamental groups of the proper line and of elliptic curves are abelian. Thus the reduced canonical degree is strictly positive. This argument uses the branch data of the representation in characteristic five. [Kumar and Parameswaran on formal orbifolds](https://arxiv.org/abs/1512.03235)

**Possible surviving wild marks.** Before reduction every wild inertia is a subgroup of the Roquette affine inertia, with an additive subgroup \(W\subset\mathbf F_q\) of lower break two and tame order \(m\) acting by a scalar of order \(m/\gcd(2,m)\). This follows by restriction in lower numbering. In the projective image over characteristic zero a surviving \(W\) has order five. Its normalizer acts by \(\pm1\); for any other scalar both differences from \(\pm1\) act bijectively on \(W\), ruling out survival. Hence \(m\le4\) and \(m\in\{1,2,4\}\). At \(m=4\) a tame generator acts by inversion, and every inverting projectivity has order two. Thus the surviving tame order \(m'\) is at most two. The upper break remains \(2/m\) on this quotient, giving lower break \(b'=2m'/m\) equal to one or two. The normalized different of the effective wild mark is
\[
 1+A,\qquad A=\frac{4b'-1}{5m'}\in\{3/10,3/5,7/10,7/5\}.
\]

**Small-index covers of the two-mark line.** Put \(E=2q(q-1)\), \(L=q+1\), and \(\alpha=(q-3)/(q+1)=1-4/L\). Suppose \(q\ge25\) and \(n\le E/4\). The full upstairs area is \(\alpha n/E<1/4\); the reduced area is positive by the smooth atlas argument. Thus the coarse upstairs curve is rational. Indeed genus at least two is impossible, and a genus-one curve would need a mark contributing at least \(1/2\). For a point over the wild value, with upstairs stabilizer of order \(e\), the local coarse degree is \(E/e\). Summing over this fibre gives
\[
 n/E=\sum_{\mathrm{over\ wild}}1/e\le1/4 .
\]
Every such point is marked of order at least four. There are at most three marks in total, since four with one of order at least four already have area at least \(1/4\), even using only the tame contributions. With a single mark the only way to have positive area is a wild group of size \(vm\), \(v\) a nontrivial power of five and \(m\) tame. Its area is \((2v-3)/(vm)-1\), negative for \(m\ge2\) and at least \(2/5\) for \(m=1\).

With three marks exactly one lies over the wild value: two or more there would give total reciprocal sum at most \(1/4+1/2\) and hence area at least \(1/4\). Denote its order by \(e\), so \(n=E/e\). Let the other two orders be \(b\le c\), both divisors of \(L\). If the unique point over the wild value is itself wild, its contribution is \(1+(2v-3)/e\) and the other marks contribute at least one together. Its area would be at least \((2v-3)/e>\alpha/e\). It is therefore tame, and equality of the areas gives
\[
 e(1-1/b-1/c)=2-4/L.
\]
If \(b\ge3\), then \(4\le e<6\). For \(e=5\) the reciprocal sum exceeds \(3/5\), forcing \(b=c=3\) and \(e=6-12/L\), not integral for \(L\ge26\). For \(e=4\) the sum is \(1/2+1/L\). The local order \(e=4\) already uses the whole degree allowance. To determine the equality signature, if \(b\ge4\) the sum is at most \(1/2\); if \(b=3\) then \(c=6L/(L+6)<6\). The values \(c=3,4,5\) give respectively \(L=6,12,30\), none of the form \(5^a+1\) with \(a\ge2\).

For \(b=2\) the equation becomes
\[
 (e-4)(c-2)=8-8c/L .
\]
Here \(c>2\) and \(L/c\) divides eight. Since \(L\equiv2\pmod4\), either \(c=L\), giving \(e=4\), or \(c=L/2\), giving \((e-4)(c-2)=4\), impossible for \(L\ge26\). This proves the claimed three-mark threshold and signature.

With two marks at least one wild group survives projectively, since a two-mark tame line has cyclic fundamental group. Write \(e=vm\) for the corresponding original inertia. Then \(m=1,2,4\). Both original marks cannot be wild, since their total area would exceed \((2v-3)/(vm)\ge7/20\). Write \(s\) for the tame order of the other mark.

If that mark lies over the tame value then \(n/E=1/e\) and
\[
 s=\frac{vm}{2v-4+4/L}.
\]
For \(m\le2\) this is less than two. For \(m=4\) it lies strictly between two and four; the value three would give \(2v=12-12/L\), impossible. If both marks lie over the wild value then \(s\mid2(q-1)\) and \(n/E=1/e+1/s\). Equating \(\alpha(1/e+1/s)\) with \((2v-3)/e-1/s\), and putting \(k=q/v\), gives
\[
 s=\frac{m(q-1)}{q+1-2k}.
\]
For \(k=1\) one gets \(s=m\le4\), contrary to the fibre sum. Otherwise \(m<s<5m/3\), using \(v\ge5\). Also \(s>4\) by the same fibre sum. Only \(m=4\) is possible and \(s\) must be six, since five does not divide \(2(q-1)\). The equation then gives \(k(v-6)=-5\), hence \(v=k=5\), \(q=25\), and \(n=260\).

At \(q=5\) an orbit of degree less than five factors through the cyclic quotient of order two by the [permutation theorem](minimal_permutation_actions_recover_roquette_deck_groups.md). Its stabilizer contains the preimage of \(\operatorname{PSL}_2(5)\). The [order-four inverter argument at five](automorphism_orbits_of_dense_projective_systems_on_roquette_curves.md) makes the projective image of the geometric deck group finite, contradicting density on its open subgroup. In every case the constructions in that proof attain the bounds.

For an actual common source and a system on a further Bolza level, first take a connected component of its pullback along the Bolza leg. This keeps both original maps étale. The normal core of the resulting level group in \(N_{125}\) defines a single smooth connected curve finite étale over this component. All orbit representatives restrict there and remain distinct on any further finite étale level. The product assertion follows from the [projective Goursat argument](automorphism_orbits_of_dense_projective_systems_on_roquette_curves.md).

**Recovering the minimum from algebraic monodromy.** More generally let a profinite group act continuously in characteristic zero and let \(M\) be the Zariski closure. Conjugation permutes the \(A_1\) factors of the adjoint semisimple quotient of \(M^\circ\) (quotient first by its solvable radical). The inverse image of \(M^\circ\) is open and dense in \(M^\circ\) under the representation. Projection to an \(A_1\) factor defines a virtual projective system. Distinct factors are virtually inequivalent because the image on their product is dense; a group element stabilizing the factor stabilizes the virtual class since all its algebraic automorphisms are inner. Thus the number of such factors is bounded below by the least virtual orbit. Conversely extend a virtual system to its stabilizer by the intertwiner construction and induce its three-dimensional adjoint representation to the whole group. On a normal open subgroup the blocks have full product monodromy by projective Goursat, and the finite permutation action does not change the identity component. This realizes equality in the factor count, with three dimensions per factor.

In any faithful matrix realization of \(M\), a Levi subgroup in characteristic zero has a semisimple Lie algebra containing these \(m\) copies of \(\mathfrak{sl}_2\). Restricting the faithful defining representation to their direct sum, a simple summand supported on \(h>0\) copies has dimension at least \(2^h\ge2h\). The supports must cover the \(m\) copies, giving dimension at least \(2m\). For a local-field product with a finite permutation action, take an orbit of isomorphic factors, use the adjoint representation in each and permute the blocks. An open image of the compact open \(N_q\) contains an open subgroup of the product on this orbit, Zariski dense in its product algebraic group after coefficient embedding. Its geometric factor count is the size of the orbit. This implication uses an open product model; a merely dense image in the ambient topology need not contain that open subgroup.
