# Proof by taking 123rd powers before testing paths

[Statement](../../Theorems/quotient_geometry/geometric_progressions_and_the_distinct_roquette_phase_test_for_eleven.md). Use the [field and equal-sum table](zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md#equal-sums) in the short zero-sum calculation. The order of \(c\) is 2706, the order of the denominator of \(\rho\) is 4264, and \(\rho\) has order 13 by direct powering. The fifth-power action on primitive eleventh roots has two orbits interchanged by inversion. On primitive thirteenth roots it has the three orbits listed, each closed under inversion.

## Exact enumeration

For each of the four ratios replace the key \(S(B)\) of the equal-sum table by \(\xi S(B)\). Explicitly use the following loops, retaining all collisions.

~~~text
for A in four-subsets of {1,...,122}:
    B = A union {0}
    append B to table[xi*S(B)]
for C in five-subsets of {1,...,122}:
    for B in table[S(C)] disjoint from C:
        increment count[(S(B)^123,S(C)^123)]
~~~

These are \(8\,783\,390\) entries and \(207\,288\,004\) lookups per ratio. For \(\lambda\) six edges have count five and two have count ten. The source and target sets meet in one point, belonging to the set of 123rd powers of \(\mathcal O\). For the three thirteenth-root ratios the respective edge counts are \(1,16,7\), all multiplicities are five and the two vertex sets are disjoint. Each vertex has at most one incoming and one outgoing edge since the ratio is fixed. For order eleven the intersection point therefore gives a longest path of two edges, since no edge is a loop. A translation of both exponent sets preserves the edge. Thus each consecutive pair in any progression gives an edge even if the translation needed to normalize changes. Inverting the ratio reverses the graph and preserves the counts, since each translation orbit has five normalized representatives. Fifth powering just relabels everything.

For the orbit calculation, \(c^{123}\) has order 22 and its fifth-power orbit has size five. Thus \(|\mathcal O|=615\). The choice of \(e\) just reindexes the eight terms. By scaling and fifth powering normalize \(v+w=c\). For each \(a\in\mathcal O\setminus\{c\}\), put \(v=(a-c)/(e^2-1)\) and \(w=c-v\). Among these 614 choices zero have \(vw\ne0\) and all six remaining terms in \(\mathcal O\), by direct membership tests.

## Consequences

Apply [recursive cancellation](recursive_pole_cancellation_and_the_distinct_phase_group_tests.md), Part 2. On \(C_{11}\) only singletons survive its test. On \(C_{22}=C_{11}\times C_2\) only the orbit of \(\{(1,0),(1,1)\}\) survives. Restriction to \(C_{11}\) in either case gives a progression of eleven nonzero sums. The same argument excludes singleton supports on \(C_{13}\), where the recursive test leaves only singletons and the orbit of \(\{1,5,8,12\}\). On the two groups of order sixteen a lift of \(\{1,4\}\) on \(C_8\) repeats every value on a pair of disjoint blocks. Thus all eight values belong to \(\mathcal O\), contradicting the orbit calculation.
