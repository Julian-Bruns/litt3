# Short zero sums of Roquette phases with repetitions

In characteristic five let \(U=\mu_{123}\). The finite-field assertions below are exact enumerations.

* Every zero-sum multiset in \(U\) of length at most eleven is a union, with multiplicities, of cosets of \(\mu_3\) and groups of five identical terms. In particular every zero sum of ten terms has all multiplicities divisible by five.
* Unordered pairs of **disjoint five-element subsets** with equal sums form one orbit under multiplication by \(U\) and fifth powering. With the generator in the proof, the exponent sets of a representative are \(\{0,1,10,93,108\}\) and \(\{6,55,67,79,87\}\). A given five-element subset has at most one disjoint partner.

## Marked spans

Take a [one-point matched span](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md) with \(q=125\) and the ordinate differential descending. Count phases at a lift of the mark in the Galois closure, one per **distinct ordinate conjugate**.

If the ordinate degree is ten, exactly two phases occur, each five times. More generally, in a ten-sheet block with zero sum, each phase occurs a multiple of five times. If this block comes from a degree-ten step and its trace vanishes at every mark, some block has two different phases.

**Distinct-phase hypothesis.** Suppose all the counted phases are pairwise distinct at one lift, equivalently at every lift. This is extra information about the span. Then the ordinate degree is at most 123 and cannot be ten. For a degree-five top step \(Y'\to Y_0\) the block sums \(S_j\) are nonzero, no two are opposite and each sum occurs at most twice. The sum of **any two** blocks has length ten in distinct phases. These consequences are used in the [group tests](recursive_pole_cancellation_and_the_distinct_phase_group_tests.md).

If the abscissa belongs to \(k(Y')\), write \(k=[Y_0:Y]\) and \(I=\{r\ge2:e_r(S)\ne0\}\). The pole semigroup at the mark contains \(2I\) and an odd integer between 27 and \(2k+23\). In particular \(k=4,5,7,8\) are impossible. At \(k=6\) the same test requires \(\gcd(I)=3\) and a pole of order six. The [residue-polynomial test](residue_polynomials_and_imprimitive_quotients_with_distinct_phases.md) treats the remaining small degrees under the same hypothesis.

[Proof and reproducible enumeration](../../Proofs/quotient_geometry/zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md)
