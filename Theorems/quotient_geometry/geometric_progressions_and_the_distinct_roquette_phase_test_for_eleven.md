# Geometric progressions and the distinct-phase test for eleven

In characteristic five let \(z\) be the primitive 123rd root fixed in the [short zero-sum calculation](zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). Put \(S(B)=\sum_{b\in B}z^b\) for a five-element subset of \(\mathbf Z/123\). Take
\[
 c=S(0,1,10,93,108),\qquad \lambda=c^{246},\qquad
 \rho=\frac{S(9,15,24,48,111)}{S(0,21,84,108,117)} .
\]
Here \(\lambda,\rho\) have orders 11 and 13. For a fixed ratio \(\xi\), count ordered pairs of disjoint five-subsets with \(0\in B_0\) and \(S(B_1)=\xi S(B_0)\). Make a directed edge from \(S(B_0)^{123}\) to \(S(B_1)^{123}\).

| Ratio up to fifth powers and inversion | Pairs | Distinct edges | Longest path in edges |
|---|---:|---:|---:|
| \(\lambda\) | 50 | 8 | 2 |
| \(\rho\) | 5 | 1 | 1 |
| \(\rho^2\) | 80 | 16 | 1 |
| \(\rho^4\) | 35 | 7 | 1 |

Consequently a geometric progression of sums of pairwise disjoint five-subsets with ratio of order 11 has length at most three. With ratio of order 13 it has length at most two.

The orbit \(\mathcal O=\{z^i c^{5^j}\}\) of equal-sum values has size 615. It cannot contain all eight terms \(v e^j+w(-1)^j\), \(0\le j<8\), with \(e\) of order eight and \(vw\ne0\).

## Matched spans

At \(q=125\) take the hypotheses of [the recursive group test](recursive_pole_cancellation_and_the_distinct_phase_group_tests.md), Part 2, including **distinct phases** and a top ordinate step of degree five. For every abscissa layer this excludes \(C_{11}\) and \(C_{22}\), bringing the exclusion count to 25 of the 37 abelian groups of orders at most 24. For \(C_{13}\) it excludes singleton supports, leaving only the orbit of \(\{1,5,8,12\}\). For \(C_{16}\) or \(C_8\times C_2\) it excludes supports pulled back from \(\{1,4\}\) on \(C_8\).

[Proof and enumeration](../../Proofs/quotient_geometry/geometric_progressions_and_the_distinct_roquette_phase_test_for_eleven.md)
