# Iterated alternating monodromy by switching branch points

## Two level test

Let \(T\) be a finite nonabelian simple group with a faithful doubly transitive action on \(n\) letters. Write \(W_m=W_m(T)\) for the group of automorphisms of a rooted \(n\)-ary tree of height \(m\) with all local permutations in \(T\), and \(W_0=1\). In particular \(|W_m|=|T|^{(n^m-1)/(n-1)}\).

Consider a tower \(Z_m\to\cdots\to Z_1\to Z_0\) of connected finite étale maps of curves with each step having this monodromy. Its full geometric monodromy is \(W_m\) if every consecutive two-step composite has monodromy \(W_2\). For two steps it suffices that \(Z_2\to Z_1\) does not descend to a degree-\(n\) finite étale cover of \(Z_0\), meaning it is not isomorphic to such a pullback.

More generally the same pair test holds for different doubly transitive nonabelian simple groups at successive levels, with orders nondecreasing from the root \(Z_0\) outwards. Use the corresponding group at each depth. In the two-step descent criterion the degree downstairs is that of the second step.

Also every normal subgroup of \(W_m\) is the kernel of truncation to some \(W_j,\ 0\le j\le m\). If the least proper subgroup index of \(T\) is \(n\), any subgroup of index \(e\) in \(W_m\) contains the kernel of truncation at depth \(\min(m,\lfloor\log_n e\rfloor)\).

[Proof](../../../Proofs/quotient_geometry/local_actions/switching_branch_points_gives_full_wreath_monodromy.md#two-level-test)

## Switched chains

Fix \(q=p^a\), \(p\ge5\), with \(a\ge2\) or \(q=5\). Set \(n=2q\), and take \(T=A_n\) in its natural action for \(a\ge2\), or \(T=A_6\) in degree ten for \(q=5\). Compose \(m\) of the [two-legged degree-\(n\) returns](../one_weierstrass_fibre_on_abelian_roquette_covers.md) on copies of \(R_q\), always with the Galois leg on the left. For each step call the distinguished point on the right its infinity, and the two points defining the left quadratic cover its zero and infinity, in the coordinates of the construction.

At each junction choose the preceding right infinity to be the following left **zero**. This can always be done by an automorphism. All the phases may be chosen independently among the nontrivial ones.

The full product is connected and jointly minimal, with degrees \(n^m\) on both sides. Its monodromy over the left endpoint is solvable. Over the right endpoint it is the entire [iterated wreath product](#two-level-test)
\[
 W_m(T),\qquad |W_m(T)|=|T|^{1+n+\cdots+n^{m-1}} .
\]
For \(q=125\) this supplies actual étale self-spans of degrees \(250^m\) with \(1+250+\cdots+250^{m-1}\) copies of \(A_{250}\) in the right Galois closure.

[Proof](../../../Proofs/quotient_geometry/local_actions/switching_branch_points_gives_full_wreath_monodromy.md#switched-chains)
