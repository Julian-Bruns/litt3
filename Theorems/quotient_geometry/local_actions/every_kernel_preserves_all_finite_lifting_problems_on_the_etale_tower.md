# Every nontrivial kernel permits arbitrary finite lifts on the étale tower

Let \(X/\overline{\mathbf F}_p\) be a smooth projective connected curve of genus at least two. Write \(\Pi=\pi_1(X)\). All homomorphisms are continuous, and all groups profinite. Fix a surjection \(\alpha:\Pi\to H\) with **nontrivial kernel**. The image \(H\) is allowed to be infinite.

1. For every finite group \(B\) there is an open subgroup \(V\le\Pi\) and a surjection
   \[
                         V\twoheadrightarrow H\times B
   \]
   with first coordinate \(\alpha|_V\). In particular \(\ker\alpha\cap V\) surjects onto \(B\). For any finite quotient \(H\to D\) and any \(B\twoheadrightarrow D\), one can instead realize the entire fibre product \(H\times_D B\) on an open subgroup. Thus every finite embedding problem can be solved after changing to an étale level, preserving any prescribed further finite quotient of the original group.
2. With **closed** in place of open, the product assertion holds for every countably based \(B\). More generally any countably based profinite group mapping onto \(H\) is a quotient over \(H\) of a closed subgroup.
3. For any countably based projective profinite group \(P\) and map \(P\to H\), the injective lifts to \(\Pi\) are a dense \(G_\delta\) among all lifts in the topology of agreement modulo open normal subgroups. In particular any specified tuple in \(H\) has lifts freely generating a free profinite group of that rank, even with arbitrary consistent finite congruences in \(\Pi\).

All assertions start equally well on **any** connected finite étale cover of \(X\). If two separable maps \(C\to X,Y\) both ramify, apply them to \(\Pi=\pi_1(C)\) and its joint image in \(\pi_1(X)\times\pi_1(Y)\). Every finite lifting problem as above can be solved by an étale refinement of \(C\) **preserving that whole joint image**. A common étale cover would instead have injective projections from \(\pi_1(C)\). The refinement here keeps the given maps and does not remove their ramification.

[Proof](../../../Proofs/quotient_geometry/local_actions/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md)
