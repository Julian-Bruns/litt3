# Proof by splitting a multiset into two sorted lists

[Statement](../../Theorems/quotient_geometry/zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). Use the root \(z\) of the monic degree-20 polynomial over \(\mathbf F_5\) with coefficients in ascending order
\[
 (1,0,0,0,0,3,0,1,0,4,1,3,3,4,3,0,3,2,0,4,1).
\]
The polynomial divides \(T^{123}-1\) and has gcd one with both \(T^{41}-1\) and \(T^3-1\) by direct division. The order of five modulo 123 is 20, so these checks certify the field. All keys in the enumeration are the twenty residues, with exact comparisons even when hashing.

## Zero sums

Delete triples \(\{i,i+41,i+82\}\) and five copies of an exponent as long as possible. A nonempty residual zero sum has at least three terms and at least two different exponents. In the case of distinct terms fix one exponent at zero by translation. With a repetition put **two** copies there. The nonzero fifth-power orbits have least representatives \(1,3,7,9,11,23,41\). Apply a power of Frobenius to put the representative of the first orbit met into the list. The following pseudocode specifies the entire search. Lists in the table are retained with all collisions.

~~~text
for repeat in [false, true]:
  for r in the ordered representatives:
    A = [0,0,r] if repeat else [0,r]
    P = union of the orbit of r and all later orbits
    if repeat: include 0 in P
    else:      remove r from P
    for n from length(A) to 11:
      h = floor((n-length(A))/2)
      insert every sorted h-list B from P at key -sum(z^i for i in A+B)
      for each sorted (n-length(A)-h)-list C from P:
        for B at key sum(z^i for i in C):
          require B+C sorted
          if not repeat: require all entries of A+B+C distinct
          discard if A+B+C contains a triple or five equal terms
          report A+B+C
      clear table
~~~

Both loops over lists use repetitions exactly when the flag is true. The number reported is zero for every length in both cases. This suffices by induction after the deletions. The converse follows from the two elementary zero sums.

## Equal sums

Fix \(0\) in the first exponent set. Table all four-subsets \(B\) of \(1,\ldots,122\) at \(1+\sum_{i\in B}z^i\). For every five-subset \(C\) of the same range, read the entries at \(\sum_{i\in C}z^i\), skipping intersections. There are 50 pairs, with 50 distinct first sets. For a check on the whole output, take the indicated representative in both orders, translate each of the five members of the first set to zero in turn, and apply all twenty powers of Frobenius. The resulting set of pairs has size 50 and agrees with the table. Translation proves uniqueness of a disjoint partner for every first set.

## Passage to curves

At degree ten the [trace vanishes](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md). A single phase on the whole list would be the same on every sheet at every lift by transitivity, contrary to [full-fibre separation](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md). The same argument over the intermediate curve applies to ten-sheet blocks if all sums vanish. Under the distinct-phase hypothesis the two enumerations give the stated block restrictions.

Suppose now that \(x\) already belongs to \(k(Y')\). By [the block expansions](block_traces_and_translation_layers_over_marked_roquette_fibres.md), \(Z=\operatorname{Tr}_{Y'/Y_0}x\) and \(h=(\operatorname{Tr}_{Y'/Y_0}y)^{1/5}\) have leading terms \(S_j u^2,S_j^{1/5}u^{25}\) on \(Y_0\) and no other poles. Taking elementary symmetric functions of \(Z\) gives \(2I\). By Vandermonde on the distinct sums with multiplicities one or two, some \(\sum S_j^{a+1/5}\ne0\) for \(0\le a<k\). The total sum vanishes, so \(a\ge1\). The trace of \(Z^a h\) gives the odd pole.

The polynomial \(\prod(T-S_j)\) has nonzero constant term, so \(k\in I\). Its exponents cannot all be even, all divisible by five, or all divisible by seven. The first would pair opposite roots, the second would force multiplicities divisible by five, and the third would require seventh roots of unity in \(\mathbf F_{5^{20}}\). Thus for \(k=4,5,7,8\) the set \(I\) contains some \(r\) coprime to \(k\). For a semigroup containing \(2r,2k\) and odd \(o\), the gaps are at most
\[
              (r-1)(k-1)+(o-1)/2.
\]
Indeed the even gaps and the odd ones above \(o\) each come from gaps of \(\langle r,k\rangle\). Using \(r\le k-1,\ o\le2k+23\) gives \(21,28,48,61\), all below genus 62. At six, gcd one would give \(5\in I\) or \(3\in I\) and one of \(2,4\in I\), again impossible by the same count. Thus \(\gcd(I)=3\), forcing \(3\in I\).
