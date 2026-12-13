# Matching a reduced canonical divisor on genus-two curves

Work over an algebraically closed field of characteristic \(p\ge5\). On a genus-two curve \(Y\) mark a reduced hyperelliptic fibre \(D\). Use the [full preserving quotient](a_gap_for_correspondences_preserving_one_frobenius_primitive.md) for a differential with divisor \(D\), independent of its scale.

The following list gives the quotient. Use the first applicable row.

| Condition | Quotient | Degree |
|---|---|---|
| One of the five marked curves below, \(p=5\) | Rational, one wild mark of order ten and break three | 20 |
| A [once-marked elliptic atlas](../partners/one_marked_elliptic_atlases_and_bolza.md) with ramification locus \(D\) | The elliptic curve with that double mark | 4 |
| An elliptic double with ramification locus \(D\) | The elliptic curve with its two branch points marked double | 2 |
| Otherwise | \(Y\) with the divisor \(D\) retained | 1 |

Two such marked curves have finite étale maps from one smooth connected projective curve pulling back the two divisors to the same divisor **if and only if** their entries have isomorphic marked quotients. In the first row the wild quotient is unique. In every row all jointly minimal solutions are obtained by normalizing fibre products after identifying the quotients, with compatible differential lines.

## The five curves in characteristic five

Write the two marked points over infinity. The list, with no repetitions even after forgetting the marking, is
\[
 \begin{array}{ll}
 y^2=x^6+2c^2x^4+c x^2+1,& c=0\ \text{or}\ (c^3)^3=-1,\\
 y^2=x^6+x^4+2x.&
 \end{array}
\]
Use one \(c\) per value of \(c^3\). The first at \(c=0\) is Bolza. Each other curve has five-rank one and a unique exact differential line. The final curve has only the hyperelliptic involution as nonidentity automorphism. The proof gives the five degree-20 maps explicitly.

For an elliptic double with ramification locus \(D\), the wild case occurs exactly for \(p=5\), supersingular elliptic target and branch difference either nonzero two-torsion or a nonidentity point fixed by a group automorphism of order three.

[Proof](../../Proofs/equations/matching_a_reduced_canonical_divisor_on_genus_two_curves.md)
