# Proof: bounded effective atlases give finitely many partners

[Statement](../../Theorems/quotient_geometry/bounded_atlas_partner_finiteness.md).

The etale fundamental group of a smooth projective curve over an
algebraically closed field is topologically finitely generated. In
positive characteristic this follows from a lift and the surjective
[specialization map](https://stacks.math.columbia.edu/tag/0C0P).
Consequently a fixed curve has finitely many connected etale covers
of bounded degree: use its finitely many homomorphisms to each S_d.

Given X -> S of degree n<=B, take its Galois closure W -> S in the
finite-etale covering category. Then W -> X is a connected etale
curve cover of degree at most (n-1)! <= (B-1)!, the order of a point
stabilizer in the permutation group. Thus there are finitely many W.
Since g(W)>=2, Aut(W) is finite. Effectivity makes the action of the
Galois group G on W faithful, so S=[W/G] for one of finitely many
subgroups of Aut(W). This proves finiteness of S.

For any one S, pi_1(S) contains the finitely generated pi_1(W) as an
open subgroup and is therefore finitely generated. Its canonical degree
delta=(2g(X)-2)/n is positive. A genus-h curve atlas Y -> S must have
the single degree (2h-2)/delta=(h-1)n/(g(X)-1), or none exists if this
is not integral. There are finitely many such covers of S, proving
the partner assertion.

A uniform bound B in a positive-dimensional family of varying genus-h
curves therefore leaves only finitely many common-orbifold partners.
Removing a finite set from such a family still leaves geometric points
even over an algebraic closure of a finite field. This does not remove
a merely countable union.

The Galois closure above is over an orbifold ALREADY given. No step
constructs a simultaneous Galois envelope for an arbitrary coreless
span, and no bound B is supplied by this lemma.

## Explicit count

A genus-g projective curve in any characteristic has at most
2g topological fundamental-group generators by the same full specialization
surjection above. Thus the possible W->X of degrees at most D number
at most D*(D!)^(2g), and their genera are between2 and G.

For every smooth projective genus-γ curve C, γ≥2,

    |Aut(C)| < 81γ⁴ < 3^(4γ²).

In characteristic zero this follows from the Hurwitz bound. In positive
characteristic, Stichtenoth's bound is |Aut(C)|≤16γ⁴ except for the
Hermitian curve H_q; see [Montanucci–Zini, Section1](https://arxiv.org/pdf/1804.03398),
which also records γ=q(q−1)/2 and Aut(H_q)=PGU(3,q). For q≥3,
q²≤3γ and |PGU(3,q)|=q³(q³+1)(q²−1)<q⁸≤81γ⁴.
Thus |Aut(W)|<3^(4G²), including wild automorphisms.

The Galois group H of W->S embeds in S_n, so |H|<=B!. A subgroup of
that order has at most floor(log_2(B!))<=B^2=L generators. Padding by
identities bounds the possibilities for H inside Aut(W) by 3^(4G^2 L).
Effectivity identifies S with [W/H]. From

    1 -> pi_1(W) -> pi_1(S) -> H -> 1

one gets at most 2G+L generators for pi_1(S), without assuming a split
extension. A genus-h atlas has ONE possible degree m for a fixed S,
as shown above; m<=M. Thus its connected covering objects number at
most (M!)^(2G+L), with no additional sum over m. Multiplication gives K.
Counting extra objects or presentations merely overcounts.

When all orbifold degrees of X obey B, the
[`cored_orbifold_bridge`](../../Theorems/quotient_geometry/cored_orbifold_bridge.md)
gives both actual atlases from every cored bi-etale span. The count
therefore includes every cored partner; it does not require the
original two legs to be Galois.

## Fixed quotients

For \(\mathcal S=[D/G]\), the actual torsor \(D\to\mathcal S\)
is finite étale of degree \(|G|\), even if the action has fixed
points or \(p\mid|G|\). Hence
\(\deg\omega_\mathcal S=(2d-2)/|G|\), and a genus-\(h\)
étale atlas has degree \(n=(h-1)|G|/(d-1)\). The fundamental-group
sequence for this GIVEN quotient is
\(1\to\pi_1(D)\to\pi_1(\mathcal S)\to G\to1\).
As above, \(\pi_1(D)\) has at most \(2d\) generators. The
subgroup-doubling argument gives \(G\) at most
\(\lfloor\log_2|G|\rfloor\) generators; lifts together with the
curve generators generate the extension, whether or not it splits.
Every connected degree-\(n\) cover is counted by a transitive
homomorphism to \(S_n\), so \((n!)^a\) bounds the number of
isomorphism classes of its source curves. Frobenius permutes the
finite set because the quotient is defined over \(\mathbf F_q\).
For each geometric class in the finite union of atlases under
consideration, at most \(c\) parameters of the family define it.
The union therefore has at most \(c\) times the sum of the atlas bounds
as parameter preimages, and is Frobenius-stable. If the prime parameter
degree exceeds \(c\) and that sum, a moduli class from a parameter of
that degree cannot be among the excluded classes. Indeed its orbit
would have this prime length, or it would be Frobenius-fixed. The
latter would put all parameters in the parameter's orbit in the same
fibre of cardinality at most \(c\).
