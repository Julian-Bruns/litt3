# Lifting finite torsors on the étale tower

Let \(X/k\) be a pointed smooth projective connected curve of genus at least two over an algebraically closed field of characteristic \(p>0\). Write
\[
 P_X=\pi_1^{\rm Nori}(X),\qquad \Pi_X=\pi_1^{\rm et}(X),\qquad
 \Lambda_X=\ker(P_X\to\Pi_X).
\]
View \(\Pi_X\) as proconstant. A surjection of group schemes means a faithfully flat homomorphism. A pointed finite torsor is saturated if its classifying homomorphism is surjective.

**Lifting theorem.** Given surjections
\[
                     P_X\twoheadrightarrow G \longleftarrow H
\]
to and between finite \(k\)-group schemes, assume \(\ker(H\to G)\) meets the condition below. Every kernel with solvable identity component qualifies. There is a connected finite étale \(Y\to X\) and a surjection \(P_Y\twoheadrightarrow H\) inducing the supplied map to \(G\) by restriction. One can keep any prescribed finite étale quotient of \(\Pi_X\) surjective, even keeping its joint image with the new component group as large as the original data allow.

More generally, if \(P_X\twoheadrightarrow D\twoheadrightarrow G\) is prescribed, one can realize the whole fibre product \(D\times_G H\) over \(D\) on such a level. The étale part of the kernel is arbitrary. All assertions apply anew on every connected finite étale cover.

**Diagrams of covers.** For finitely many problems on intermediate curves \(T_i\) of one connected étale Galois cover \(Z\to X\), one can make all the lifts on \(T_i\times_X Y\) by a single change of the base \(Y\to X\), keeping \(Z\times_X Y\) connected. The kernels can have different ranks and actions on the different curves.

## Allowed kernels

Put \(b=g_X-1\). Use the ranks \(n\ge2\) satisfying the [flag width test](lifting_finite_actions_through_frobenius_of_special_linear_groups.md#lifts-with-full-image) \(w_n b<\lambda_X\). These include rank two always and all ranks in characteristic two. Let \(S_n\) be the image of the first Frobenius kernel of \(\mathrm{SL}_n\) in \(\mathrm{PGL}_n\).

The connected part of the kernel is required to have a series of subgroup schemes normal in \(H\), starting with the identity, with factors of the following kinds.

* Any solvable group scheme.
* A power \(S_n^I\) for an allowed rank, with the following condition on the action. In the quotient of \(H\) by the preceding term there is a homomorphism to \(\mathrm{PGL}_n^I\rtimes\mathfrak S_I\) restricting on that factor to its indicated inclusion.

The action condition is automatic for \(n=2,\ p\ne2\). For a connected acting group it is automatic whenever \(p\nmid n\) or \(n\ge5\). This formulation allows, for example, an arbitrary extension with kernel \(\mathrm{SL}_2[a]^I\) in any characteristic, by filtering by Frobenius kernels. For \(p=2\) these kernels are solvable.

## Connected quotients

Pullback identifies \(\Lambda_Y\) with \(\Lambda_X\). Every diagram
\[
                 \Lambda_X\twoheadrightarrow B\longleftarrow A
\]
of surjections with \(A,B\) finite connected and the same condition on the kernel inside \(A\) has a surjective lift to \(A\).

Over \(\overline{\mathbf F}_p\) compare any two curves using a fixed set of ranks satisfying the width test for both curves. Require each selected rank to satisfy \(p\nmid n\) or \(n\ge5\). Take all finite connected quotients admitting a normal series as above with these ranks. The resulting inverse limits are **isomorphic**, compatibly with any single prescribed common quotient in this class. The empty set of ranks gives the maximal prosolvable quotient. This comparison forgets the conjugation action of the étale fundamental group.

[Proof](../../../Proofs/quotient_geometry/local_actions/lifting_finite_torsors_on_the_etale_tower.md) · [Étale lifting](every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md)
