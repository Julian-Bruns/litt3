# Proof using subdegrees and the degree equation

## The large step

The factorization in the [statement](../../Theorems/monodromy/large_roquette_atlas_steps_are_almost_simple.md) has composite \(R_Q\to\mathcal S\). For sufficiently large \(Q\), \(d<Q/10\). The [linear recovery theorem](../../Theorems/monodromy/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) makes \(R_Q\to\mathcal T\) Galois on coarse fields. The order \(2Q(Q^2-1)\) of \(\operatorname{Aut}(R_Q)\) is coprime to \(a_Q=(Q-3)/2\) for every \(n\ge2\). A Galois intermediate atlas of degree dividing \(ka_Q\) must consequently have degree dividing \(k\). In particular \(d\mid k\), and the atlas to \(\mathcal S_0\) of degree \(dN\) is non-Galois and has \(dN\ge Q/10\). Hence \(e=ka_Q/(dN)<5k\).

The [short-suborbit theorem](../../Theorems/monodromy/short_suborbits_detect_roquette_fields.md) gives minimum off-diagonal subdegree at least \(Q/(10d)>N/(5k)\), uniformly for bounded \(d\). Each undirected orbital graph is connected by primitivity and its valency exceeds \(N/(5k)\). Closed neighborhoods of every third vertex on a geodesic are disjoint, giving the stated diameter bound.

## Excluding nonabelian socles with several factors

In any sequence of primitive groups of growing degree \(N\), if all off-diagonal subdegrees are bounded below by a fixed positive multiple of \(N\), nonabelian socles with several simple factors can occur only finitely often. To see this, use the [O'Nan–Scott types of Liebeck, Praeger and Saxl](https://doi.org/10.1017/S144678870003216X).

* In product action of degree \(s^b\), \(b\ge2\), the sheets at Hamming distance one from a given sheet form a stabilizer-invariant set of size \(b(s-1)\). Its size divided by the degree tends to zero as the degree grows.
* In twisted wreath action the regular socle \(T^b\) identifies the sheets with its elements. The stabilizer acts by automorphisms, so the elements supported in one simple factor give a stabilizer-invariant set of size \(b(|T|-1)\) in degree \(|T|^b\), again of vanishing relative size.
* In simple diagonal action with \(b\ge3\), the degree is \(|T|^{b-1}\). Cosets represented by a nonidentity element in one factor form a stabilizer-invariant set of size at most \(b(|T|-1)\), with the same conclusion. For \(b=2\), identify the sheets with \(T\) by the ratio of the two coordinates. The full diagonal stabilizer acts by automorphisms and inversion. The permutation rank is therefore at least half the number of \(\operatorname{Aut}(T)\)-orbits on \(T\). That number tends to infinity by [Kohl's finiteness theorem](https://stefan-kohl.github.io/articles/autorb.pdf#page=1), contradicting bounded rank. This also covers the action with two regular simple minimal normal subgroups.

## Excluding affine socles

For every fixed positive rational \(c\), the degree \(c a_Q\) is a proper perfect power for only finitely many \(n\) (even or odd). Indeed, writing \(Q=\varepsilon x^2\) with \(\varepsilon\in\{1,5\}\) and \(x=5^{\lfloor n/2\rfloor}\), the equation has the form
\[
 \varepsilon x^2-3=C z^t,\qquad C=2/c,\quad z\ge2,\quad t\ge2.
\]
For \(t>2\), apply the finiteness result of [Schinzel and Tijdeman](https://doi.org/10.4064/aa-31-2-199-204) to the rational polynomial \((\varepsilon X^2-3)/C\), which has two simple zeros. For \(t=2\), the two factors \(x\sqrt\varepsilon\pm z\sqrt C\) in \(\mathbf Q(\sqrt\varepsilon,\sqrt C)\) are integral outside the primes of the denominator of \(C\) and have product \(3\). After dividing by \(2x\sqrt\varepsilon\) they are \(S\)-units summing to one, with \(S\) fixed by \(C\). Each solution fixes \(z/x\), then \(x\), so [the \(S\)-unit equation theorem](https://arxiv.org/abs/math/0409604) proves finiteness.

For the large step, \(N=c a_Q\) with \(c=k/(de)\) in a finite set. The only possible affine degree for sufficiently large \(n\) is therefore prime. This prime exceeds \(k\) and divides \(a_Q\), and the bound \(Q>20kd\) holds. The [large prime step exclusion](../../Theorems/monodromy/large_prime_steps_force_nonsolvable_roquette_monodromy.md) rules out its solvable affine group. By O'Nan–Scott the step is almost simple.

A maximal chain of subgroups between the atlas sheet stabilizer and its monodromy group gives a tower of representable finite étale orbicurves by quotienting the Galois closure. At its first cumulative degree outside the divisors of \(k\) the preceding degree \(d\) divides \(k\). Thus the assertion applies to every such chain. The [natural alternating action theorem](../../Theorems/monodromy/alternating_socles_force_natural_roquette_monodromy.md) applies to \(R_Q\to\mathcal S_0\), since its proof uses only a bounded ratio of total degree to \(a_Q\) and a bounded \(d\). The standard classical action conclusion is [Theorem 1.1(2) of Liebeck, Macpherson and Tent](https://www.ma.imperial.ac.uk/~mwl/LIEMACTEN_9_3_09.PDF#page=6).

## Minimum spans

Work on the given smooth common source \(W\). For \(N=A=a_Q\), perfect powers are excluded by the same Diophantine argument with \(c=1\). By the O'Nan–Scott degree formulas the only remaining nonaffine, non-almost-simple type would have degree \(|T|=A\) in the two-factor diagonal action. This is impossible by the odd order theorem since \(A\) is odd. The affine case would have prime degree \(A\), when the [minimum span nonsolvability theorem](../../Theorems/monodromy/minimal_roquette_spans_force_nonsolvable_monodromy.md) applies to the actual two legs. The proof gives a uniform threshold in the smaller exponent.
