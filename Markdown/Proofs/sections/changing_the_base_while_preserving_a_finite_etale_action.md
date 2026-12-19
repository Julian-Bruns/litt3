# Proof by a Sylow normalizer and trace

[Statement](../../Theorems/sections/changing_the_base_while_preserving_a_finite_etale_action.md). Enlarge \(Z\) to one finite étale Galois cover \(W\to X\) where every bundle in question has a positive line filtration. This is possible uniformly under the [sharp quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md#a-uniform-positive-filtration), and by hypothesis in the other uniform case. Preserving the enlarged group \(G\) preserves the original one.

## Carrying out the line construction over the top curve

Consider one Galois step of group \(B\) on \(W\) in the [positive-line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients), avoiding all primes of \(|G|\). Take its Galois closure over \(X\) with group \(J\) and kernel \(K\) over \(G\). A complement to \(K\) gives the desired change of base by taking its fixed curve. Indeed the full pullback of \(W\) is then the connected Galois closure itself. Here \(K\) embeds as a subdirect product of copies of \(B\) by restriction to all conjugates.

For \(|B|\) prime to \(|G|\) use Schur–Zassenhaus. The other steps have \(B=M\rtimes C_\ell\) with \(\ell\nmid |G|\), \(M\) abelian of order prime to \(\ell\), and cyclic norm zero. Then \(M^{C_\ell}=0\), so the Sylow \(\ell\)-subgroups of \(B\) are self-normalizing. For a Sylow \(\ell\)-subgroup \(S\) of \(K\), the normalizer \(N_K(S)\) projects into these Sylow groups in every coordinate, so equals \(S\). By conjugacy in \(K\), \(N_J(S)\to G\) is onto. Its kernel is \(S\), so Schur–Zassenhaus now gives the required complement.

Repeat on the current pullbacks. One uniform line construction per flag factor kills pullback on first cohomology on the top curve by the extension argument in the sharp quotient theorem. On the base itself the genus adjustment there, with the primes of \(|G|\) avoided, gives permitted changes of degree divisible by any prescribed primes. Repeat for their powers.

## Trace and independent jets

For \(w:W\to T_i\), trace \(H^1(W,w^*E)\to H^1(T_i,E)\) is onto even for degrees divisible by the characteristic. The sheaf trace is locally summation and its kernel has no \(H^2\). Trace commutes with base change. Thus killing pullback upstairs kills it on \(T_i\). Apply this also to \(E(-L)\) for the prescribed data on \(L\).

For independent jets take an initial permitted base degree greater than \((n+1)|G|\), so that the pulled-up line factors on the top curve have degrees greater than this bound. Denote the current curves again by \(X,T_i,W\), with \(v_i:T_i\to X\). Fix \(x\in X\). For all \(z\in X\) the bundles
\[
                        E\otimes v_i^*\mathcal O_X(-nx-z)
\]
still have positive flags on \(W\). Apply the uniform trace argument. The restriction sequence at \(z\) then generates \(((v_i)_*E)(-nx)\) on the new base, since an arbitrary vector in each old fibre lifts on every sheet. Here and below direct image commutes with base change.

Finish with [uniform bounded interpolation](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) on the base for the pullback of \(\mathcal O_X(nx)\), disjoint from the current Galois cover. Multiplying by the preceding generators interpolates the untwisted direct image over every length-\(n\) scheme on the final base. This gives independent data on the whole preimage. Any length-at-most-\(n\) subscheme upstairs has scheme-theoretic image of length at most \(n\). Finally a generated bundle with a positive flag upstairs admits no trivial quotient, so [the generation criterion](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) gives a positive flag already on the changed intermediate curve.

Finally choose a rational \(h>t\) smaller than all jumps of \(P_{>t}E\), ignoring the zero subbundle. On a permitted level choose a line of normalized degree \(h\) by degree divisibility. Twist this subbundle down by that line. It has a positive flag on some auxiliary cover by definition. Apply the trace argument and undo the twist. Generation supplies individual line maps spanning the generic fibre and saturation can only increase their degrees. No larger subspace can occur because all the allowed levels are finite étale levels. The argument applies simultaneously to a finite list by enlarging the diagram and taking a common rank bound.
