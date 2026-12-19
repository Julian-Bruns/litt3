# Proof by subgroup orbits and the subdegree bound

## Subdegrees of non-natural alternating actions

Suppose a primitive permutation group of degree \(N\) has socle \(A_s\). In an unbounded family \(s\) tends to infinity, so we may assume \(s\ge7\), where \(A_s\le G\le S_s\) in the natural permutation representation of its socle. Let \(H\) be a maximal subgroup giving the degree-\(N\) action. Exclude the index-two case by taking \(N>2\).

If \(H\) is intransitive on the \(s\) natural letters, it is the full stabilizer in \(G\) of a subset of size \(r\le s/2\), by maximality. For \(r=1\) this is the natural action. Otherwise the \(r\)-sets obtained by one exchange form an invariant set of \(r(s-r)\) neighbors, giving an off-diagonal subdegree at most this number. For \(r=2\), \(N=\binom{s}{2}\) and this bound is \(O(\sqrt N)\). For \(r=3,4\) it is \(O(s)\) with \(N\) of order \(s^r\). For all \(5\le r\le s/2\), one has \(N\ge\binom{s}{5}\) and the subdegree is \(O(s^2)\). Thus the bound is \(o(\sqrt N)\) uniformly for \(r\ge3\).

If \(H\) is transitive but imprimitive on the natural letters, it is the full stabilizer in \(G\) of a partition into \(r\) blocks of size \(b\), where \(s=br\) and \(b,r\ge2\). Exchanging a pair in distinct blocks gives an off-diagonal subdegree at most \(s^2/2\). Both \(S_s\) and \(A_s\) are transitive on the partitions, since their stabilizer in \(S_s\) contains a transposition. The number \(N\) of partitions grows faster than every fixed power of \(s\). If \(b\ge\sqrt s\), repartition the union of two blocks in \(\binom{2b}{b}/2\) ways. Otherwise \(r>\sqrt s\), and permuting one chosen entry per block gives \(r!\) distinct partitions because each block retains an entry distinguishing it. This again gives a subdegree \(o(\sqrt N)\).

If \(H\) is primitive on the natural letters, its order is at most \(4^s\) by Praeger–Saxl, since it is proper and cannot contain \(A_s\) at index \(N>2\). Every subdegree is at most \(|H|\), while \(N\ge s!/(2\cdot4^s)\). Thus all subdegrees are \(o(\sqrt N)\). [Praeger and Saxl](https://doi.org/10.1112/blms/12.4.303)

## Application to the two kinds of span

In the normalized atlas, the Galois case would give \(ka_Q\mid|\operatorname{Aut}(R_Q)|\). In characteristic five, the defect \(a_Q=(Q-3)/2>1\) is coprime to \(2Q(Q^2-1)=|\operatorname{Aut}(R_Q)|\). Thus the total atlas is non-Galois. The [intermediate subdegree bound](short_suborbits_detect_roquette_fields.md) makes each off-diagonal subdegree at least \(Q/(10d)\), which is a fixed positive fraction of \(N\le K_0a_Q/d\). This excludes the non-natural actions above.

On the minimum span, \(A\nmid B|\operatorname{Aut}(R_Q)|\) by coprimality. The primitive subdegree bound makes each off-diagonal subdegree at least \(Q/(10B)\). Since \(m\le n/2\), this is at least \(\sqrt Q/5\) and hence bounded below by a fixed positive multiple of \(\sqrt A\). All non-natural actions except the two-subset case have a smaller subdegree for sufficiently large \(n\). The two-subset case would give \(s(s-1)=Q-3\). For \(x=5^{n/2}\) the relation reads
\[
(2x-(2s-1))(2x+(2s-1))=11 .
\]
Since \(11\) is prime, its only positive integer solution has \(x=3\), impossible for a power of five. The only surviving alternating-socle action is natural. Both arguments retain the two finite étale legs in each application of the subdegree bound.

[Statement](../../Theorems/monodromy/alternating_socles_force_natural_roquette_monodromy.md)
