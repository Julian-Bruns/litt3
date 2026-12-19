# Comparing the two sides of Kodaira–Spencer

[Statement](../../Theorems/lifts/nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md). If \(q:G\to H\) quotients by a finite étale subgroup, the map \(q^*:\omega_H\to E\) is invertible. Functoriality gives
\[
  \theta_G q^*=(\operatorname{Lie}(q^\vee)\otimes1)\theta_H .
\]
Thus \(\operatorname{Lie}(q^\vee)\) is surjective, impossible if its kernel contains the Lie algebra of a nonzero multiplicative \(p\)-group. The same proof works after étale base change and restriction to an open. A nonzero torsion section would generate a nonzero constant subgroup on some open.

For the slope, the de Rham bundle has degree zero. Indeed the graded pieces of its conjugate filtration are the Frobenius pullbacks of the two Hodge graded pieces in reverse order, so its degree equals \(p\) times itself. Kodaira–Spencer identifies the second Hodge piece with \(E\otimes T_X\), giving the slope. To exclude a multiplicative subgroup, trivialize the dual of the \(p\)-torsion of a proposed multiplicative subgroup on a finite étale cover. Its Lie algebra would embed a trivial bundle of positive rank in the pullback of \(E^\vee\), whose maximal slope stays negative by étale descent of the Harder–Narasimhan filtration.

## The two ordinary factors

For any homomorphism the Kodaira–Spencer square identifies pullback on the Hodge bundles with the Lie map of the dual tensored by \(\omega_X\). Over the geometric generic point the two sides detect respectively the multiplicative and étale maps modulo \(p\). Indeed the ordinary \(p\)-torsion there splits into these two factors, with no cross maps, and the Lie functor is faithful on products of \(\mu_p\). If either map is zero the homomorphism kills the whole \(p\)-torsion there, hence everywhere by flatness. It therefore factors through multiplication by \(p\) on the source. Iterating gives the assertion modulo \(p^n\), since multiplication by \(p\) maps each ordinary factor of level \(n\) onto its factor of level \(n-1\).

In bases of the multiplicative groups the maps on invariant differentials are matrices over \(\mathbf F_p\). Their linear independence persists over the geometric generic field. This gives the bound, using completeness and separatedness of the Hom group of \(p\)-divisible groups for the \(p\)-adic filtration. In the stable case the identity spans, and the only rational scalars integral as abelian endomorphisms are integers.

Now suppose both Hodge bundles are stable. Divide a nonzero homomorphism by the largest possible power of \(p\), which exists since a map killing every \(G[p^n]\) is zero. Its Hodge map is nonzero and hence an isomorphism by stability and the common slope. Kodaira–Spencer makes the other graded map invertible too. On every geometric fibre the map on Dieudonné modules modulo \(p\) is thus an isomorphism, so the groups are isomorphic by Nakayama and fibrewise testing on each finite flat truncation.

## Height two

The polarization identifies the Kodaira–Spencer isomorphism with \(L^2\simeq\omega_X\). In the de Rham bundle the conjugate line \(F^*L^\vee\) is horizontal and the quotient is \(F^*L\), writing \(F\) for Frobenius. The Hasse map \(L\to F^*L\) is projection to this quotient. Where the lines coincide its derivative is exactly the second fundamental form of \(L\), namely Kodaira–Spencer. Hence the map is nonzero with simple zeros, of the stated total degree.

Both Hodge lines are stable, so the preceding result proves the isogeny assertion.

## Lifting the pair

Induct from \(W_n(k)\) to \(W_{n+1}(k)\). The base lifts because \(H^2(T_X)=0\), with choices forming a torsor under \(H^1(T_X)\). Grothendieck–Messing theory identifies the local lifts of the group with lifts of its Hodge line, automatically Lagrangian in rank two. The obstruction to gluing lies in \(H^1(L^{-2})\). Changing the base lift by a Čech cocycle of vector fields changes this class by contraction with Kodaira–Spencer, since the connection differentiates the Hodge line. This is an isomorphism on \(H^1\), so exactly one base lift works. The group lift there is unique by \(H^0(L^{-2})=H^0(T_X)=0\). These same vanishings and rigidity give uniqueness for the marked pair.

Algebraize the formal curve by its ample canonical bundle and the finite flat torsion groups with their structure maps by formal existence. On each infinitesimal step every lifted Hodge line works for any lifted alternating perfect pairing in rank two. Hence the underlying curve lift depends only on the group. The isogeny assertion now gives the automorphism claim by functoriality and uniqueness.
