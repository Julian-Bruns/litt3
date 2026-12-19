# Proof by Sylow conjugacy

[Statement](../../Theorems/towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md). Every step is representable finite étale on stacks. A map of this kind has \(\ell\)-group monodromy exactly when it factors into cyclic steps of order \(\ell\), by subnormality in finite \(\ell\)-groups in one direction and iterated wreath products in the other.

## Termination

For a descendant \(S\) of degree \(d\) from \(X\), its canonical degree is \((2g-2)/d\). In the tame case this is at least \(1/42\) by the hyperbolic signature bound. In characteristic \(\ell\), write \(C\) for the coarse curve of \(S\) and \(e_x\) for the nontrivial stabilizer orders. Deuring–Shafarevich on the Galois closure of \(X\to S\), first over \(X\) and then over \(C\), gives
\[
              (\gamma-1)/d=\gamma(C)-1+\sum_x(1-1/e_x).
\]
Indeed the cover of \(X\) is étale and the inertia orders over \(C\) are exactly \(e_x\).

* A positive right side is at least \(1-2/\ell\) for odd \(\ell\) and at least \(1/4\) for \(\ell=2\). In coarse rank zero two marks are necessary, and two marks of order two give zero.
* Equality to zero leaves no marks (hence \(g(C)\ge2\) and canonical degree \(2g(C)-2\ge2\)), or two of order two in characteristic two (where each local quadratic different is even by the odd Artin–Schreier break, so the canonical degree is a positive integer).
* If \(\gamma=0\), the Galois closure over \(X\) is trivial since otherwise it has an étale cyclic quotient of order \(\ell\). Thus \(X\to S\) itself is Galois.

These are the stated bounds.

## Independence of choices

The automorphism group of \(S\) is finite. Its étale fundamental group has the finitely generated open subgroup \(\pi_1(X)\), so only finitely many covers of degree \(d\) exist up to isomorphism. The stabilizer of the atlas class lifts to the finite group \(\operatorname{Aut}X\), and a lift determines the automorphism by restriction to the generic point and normality.

Two choices of cyclic subgroup can therefore be put in one Sylow subgroup after conjugating one. Both quotients descend to the quotient by that Sylow subgroup. Induction on the remaining chain length gives uniqueness.

Given a common source, descend from it through either map to get the same terminal orbifold. Conversely take any connected component of the fibre product over the identified orbifold. Both projections are finite étale with \(\ell\)-group monodromy by base change. The component is a smooth projective curve since it is finite étale over one.
