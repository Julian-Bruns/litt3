# Proof by inertia orbits and the different of a permutation action

**The two inertia groups.** The [full quotient computation](../towers/full_roquette_orbifolds_are_terminal.md) gives a rational coarse line, a wild point with inertia \(I=V\rtimes C_{2(q-1)}\), \(V=(\mathbf F_q,+)\), and a tame point of order \(q+1\). In lower numbering \(I_1=I_2=V\), \(I_3=1\). The tame complement acts on \(V\) through all field scalars with kernel of order two. A cover of this orbifold amounts to a coarse cover with its local normal closures contained in the prescribed Galois completions. Its source orbifold is determined by the cover and those completions.

Killing \(V\) leaves approximate covers (not unramified, tame) of the line with two branch values. Their group is cyclic with order dividing both tame orders, and the Kummer approximate cover (not unramified) of degree \(d\) realizes the bound. Every abelian quotient kills \(V\), by the nontrivial scalar action. On the degree-\(d\) approximate cover (not unramified) both points are totally ramified and the coarse line is again rational. The two remaining tame orders are coprime. The wild inertia still contains \(V\), now acted on by the \(d\)-th powers of the original scalars. This action is nontrivial for every odd \(q\ge5\) (the scalar image has order \((q-1)/2\)). Hence the new group has no nontrivial abelian quotient. This proves both the perfect-kernel and prosolvable assertions.

## Small inertia orbits

In a transitive noncyclic action of degree \(n<2q\), choose a nontrivial \(V\)-orbit. Its stabilizer \(A\subsetneq V\) is constant along the orbit. The scalars preserving \(A\) form \(\mathbf F_P^\times\) for a subfield of order \(P\), since the scalars carrying \(A\) into itself form a finite subring. Include \(P=q\) when \(A=0\). The conjugate stabilizers require at least
\[
            |V/A|\,(q-1)/(P-1)
\]
sheets. Here \(|V/A|\) is a positive power of \(P\). The bound is at least \(q\), and exceeds \(2q\) if \(|V/A|\ge P^2\). Thus there is exactly one inertia orbit moved by \(V\), of length \(Pt\) with \(t=(q-1)/(P-1)\). Indeed the number of \(V\)-orbits in it is a multiple of \(t\), and two copies already cost \(2q\).

Let \(k\) count the remaining wild-inertia orbits and \(c\) the cycles of tame inertia. In the conductor–different formula the first wild term is \(n-1-k\). The two positive lower groups together add \(t(P-1)/(q-1)=1\). The tame term is \(n-c\), so Hurwitz gives \(2g-2=-k-c\) on the coarse curve. Thus \(k+c=2\).

If \(k=1\), the single tame cycle gives \(n\mid q+1\), hence \(n=q+1\) and \(P=q\). If \(k=0\), two divisors of \(q+1\) sum to \(n=q-1+t\). For \(P<q\), \(t\ge P+1\), so one length must be \(q+1\) and \(t-2\mid q+1=(P-1)t+2\). Thus \(t-2\mid 2P\). If \(q\ge P^3\) this is impossible by size. At \(q=P^2\) it requires \(P-1\mid2\), leaving \(P=3,\ q=9,\ n=12\). If \(P=q\) instead, the two lengths are \((q-1)/2,(q+1)/2\), possible only at \(q=5\).

## The projective quotient

In all the listed cases the central tame involution in wild inertia acts trivially. On each moved \(V\)-orbit the stabilizers distinguish the orbits and the centralizer of the regular abelian image has odd order. At most one other sheet remains. The preimage in \(N_q\) of hyperelliptic inversion and the identity is the group of the rational hyperelliptic line marked to order two at its \(q+1\) branch points. Their inertias are all conjugate in \(N_q\). Killing the indicated involution therefore kills this entire preimage, since the unmarked line has no covers of degree greater than one. This gives exactly \(\operatorname{PGL}_2(\mathbf F_q)\).

In degree \(q+1\), the unique \(V\)-fixed point is fixed by the entire affine subgroup, which has exactly the required index. This is the natural action. At \(q=5\) use \(\operatorname{PGL}_2(5)\simeq S_5\). A noncyclic image is faithful by simplicity of \(A_5\), and every automorphism of \(S_5\) is inner. Indeed it preserves transpositions by class size and order, hence permutes the five stars of four pairwise noncommuting transpositions. At \(q=9\) degree twelve occurs since \(\operatorname{PSL}_2(9)\simeq A_6\) contains \(A_5\) of index six. An intransitive action seeing \(V\) already sees it on one orbit, proving minimality.

Inside the projective kernel an index-two torsion-free subgroup must send every marked inertia nontrivially to \(C_2\), since these inertias inject by the hyperelliptic double. There is just one quadratic extension of the rational line branched precisely there by Kummer theory. Its smooth curve is \(R_q\), whose geometric étale fundamental group is torsion-free. This proves the intrinsic description. [Stix, Corollary 4.10](https://www.math.uni-frankfurt.de/~stix/research/preprints/STIXdissB.pdf)

## The perfect subgroup

Write \(K\) for the kernel of the cyclic quotient. Killing \(V\) there gives only the trivial action. If \(q\equiv3\bmod4\), the acting squares have the same orbits of additive subspaces as the full scalars, since \(-1\) preserves every subspace. Thus any nontrivial action has degree at least \(q\).

Let \(q\equiv1\bmod4\), so \(d=2\). Consider a nontrivial transitive \(K\)-action of degree \(n\le q\). The wild point now has tame part \(q-1\) and the other inertia has odd order \(l=(q+1)/2\). If a \(V\)-orbit is regular then \(n=q\). The wild term is \(q-1+2\), so \(2g-2=1-c\). As one cycle cannot suffice, three divisors of \(l\) sum to \(2l-1\). At most one is \(l\) and the others are at most \(l/3\), forcing \(l\le3\).

For a proper nonzero stabilizer the square scalars must halve the previous orbit size. This requires \(\mathbf F_P^\times\) to consist of squares in \(\mathbf F_q^\times\), so \(q\) is an even power of \(P\). The old size bound divided by two still excludes \(|V/A|\ge P^2\). There is exactly one moved inertia orbit since its size \(Pt\), now with \(t=(q-1)/(2(P-1))\), exceeds \(q/2\). Its two positive ramification groups contribute \(2t(P-1)/(q-1)=1\), so again \(k+c=2\). As \(Pt=l+t-1>l\), we have \(c=2,\ k=0\). One cycle must have length \(l\) and the other \(t-1\), giving \(t-1\mid l=(P-1)t+1\), hence \(t-1\mid P\). This forces \(q=P^2\) by size and then \((P-1)/2\mid P\), giving only \(q=9,\ n=6\). The projective-line action restricts nontrivially to \(K\). This proves the stated bounds, including lower bounds six and five for \(K\) at nine and five.

## Tree actions

After barycentric subdivision the compact \(N_q\) fixes a vertex, the centre of a finite invariant subtree. Subdivision preserves the valence bound and compactness of vertex stabilizers. At this vertex the neighbour action is cyclic, so \(K\) fixes every neighbour. At any later vertex already reached there is one fixed edge back toward the centre. The remaining degree is strictly below the minimum for \(K\), so induction puts \(K\) in the action kernel.

The kernel is then compact open normal. Its fixed field is a nonconstant curve field since the kernel is commensurable with the deck group. Its [setwise stabilizer](../towers/cored_orbifold_bridge.md#stabilizers-of-curve-fields) is compact, a contradiction. On a shared Bolza and \(R_{125}\) tower the two normalizers are [distinct maximal compact subgroups](../towers/full_roquette_orbifolds_are_terminal.md), so generate a noncompact open subgroup.
