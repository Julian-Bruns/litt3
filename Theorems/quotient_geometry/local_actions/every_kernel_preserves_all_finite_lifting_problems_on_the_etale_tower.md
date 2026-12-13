# Every nontrivial kernel permits arbitrary finite lifts on the étale tower

Let \(X\) be a smooth projective connected curve of genus at least two over an algebraically closed field. Write \(\Pi=\pi_1(X)\). All homomorphisms are continuous, and all groups profinite. Fix a surjection \(\alpha:\Pi\to H\) with **nontrivial kernel**. The image \(H\) is allowed to be infinite.

1. For every finite group \(B\) there is an open subgroup \(V\le\Pi\) and a surjection
   \[
                         V\twoheadrightarrow H\times B
   \]
   with first coordinate \(\alpha|_V\). In particular \(\ker\alpha\cap V\) surjects onto \(B\). For any finite quotient \(H\to D\) and any \(B\twoheadrightarrow D\), one can instead realize the entire fibre product \(H\times_D B\) on an open subgroup. Thus every finite embedding problem can be solved after changing to an étale level, preserving any prescribed further finite quotient of the original group.
2. With **closed** in place of open, the product assertion holds for every countably based \(B\). More generally any countably based profinite group mapping onto \(H\) is a quotient over \(H\) of a closed subgroup.
3. For any countably based projective profinite group \(P\) and map \(P\to H\), the injective lifts to \(\Pi\) are a dense \(G_\delta\) among all lifts in the topology of agreement modulo open normal subgroups. In particular any specified tuple in \(H\) has lifts freely generating a free profinite group of that rank, even with arbitrary consistent finite congruences in \(\Pi\).

All assertions start equally well on **any** connected finite étale cover of \(X\). They apply to the joint image of any family of homomorphisms through whose individual images some one fixed finite quotient of \(\Pi\) never factors. In particular on any fixed source one may **preserve the joint image of all its ramified separable maps to smooth projective curves at once**. Refining this source keeps the given maps and does not remove their ramification.

## Simultaneous lifts on intermediate curves

Let \(Z\to X\) be finite étale Galois of group \(D\) and take finitely many \(T_i=Z/D_i\). There is a connected finite étale base change \(X'\to X\) keeping \(Z'\) connected with the following property.
Given finite group surjections \(B_i\twoheadrightarrow D_i\), one can simultaneously lift the natural maps \(\pi_1(T_i')\to D_i\) surjectively to \(B_i\). Moreover the representations on different sheets can have the full possible joint image. Label the sheets \(D/D_i\) using coset representatives. Inducing the given maps to \(D_i\) gives a homomorphism
\[
             D\longrightarrow\prod_i D_i\wr_{D/D_i}D .
\]
Then \(\pi_1(X')\) can be required to surject over \(D\) onto
\[
               D\times_{\prod_i D_i\wr_{D/D_i}D}
                          \prod_i B_i\wr_{D/D_i}D .
\]
Here \(T_i'=T_i\times_X X'\). Each kernel coordinate, for every sheet and every \(i\), can vary independently.

[Proof](../../../Proofs/quotient_geometry/local_actions/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md)
