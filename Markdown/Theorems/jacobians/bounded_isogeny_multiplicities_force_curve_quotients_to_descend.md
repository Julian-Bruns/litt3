# Bounded isogeny multiplicities force curve quotients to descend

Version 2. Assign any nonnegative integer weight to each geometric simple abelian isogeny class. Extend to an abelian variety by summing the weights of its simple factors with multiplicities. For a finite separating map \(W\to X\), if the two Jacobians have equal weight, **every** separating map from \(W\) to a hyperbolic \(Y\) whose Jacobian has only positive-weight factors descends to \(X\) with its embedded field. An étale map stays étale. The map to \(X\) may be non-Galois, ramified or of degree divisible by the characteristic.

If the weights of the Jacobians on a directed tower of separating covers are bounded, one finite stage descends all these maps simultaneously, even as the genus, model and isogeny classes of the targets vary. On a nested chain each step introducing a new such field costs at least one unit of weight. In characteristic \(p\) this applies in particular with any of the following choices:

* Bounded \(p\)-rank suffices when every simple factor of \(JY\) has positive \(p\)-rank.
* Bounded defect \(g-f_p\) suffices for every target with purely nonordinary Jacobian, meaning that all its simple factors are nonordinary.
* Bounded height in a fixed set of Newton slopes suffices when every simple factor of \(JY\) meets that set. Bounded total multiplicity in any specified set of isogeny classes suffices for all targets supported on that set.

## Targets with some positive-weight factors

Keep equality of weights for \(W\to X\). Let \(W\to Y\) be separating, \(h=g_Y\ge2\), and let \(a\) be the total dimension of the positive-weight factors of \(JY\), with multiplicities. The map descends to an intermediate curve of degree \(n\) over \(X\) with
\[
 n\le
 \begin{cases}
  (h-1)/(a-1),& a\ge2,\\
  4(h-1),&a=1\ \text{and both maps are étale}.
 \end{cases}
\]
One can take the normalization of the joint image. For a Galois first map with group \(G\), \(n\) is the orbit size of the second map. If \(G\) is abelian and \(n\le D\), the map thus descends to \(W/(QG)\) for \(Q=\operatorname{lcm}(1,\ldots,\lfloor D\rfloor)\).

On a directed **étale** tower with bounded weights, a single stage therefore suffices for all étale second maps with \(a\ge1\) and any fixed upper bound on the target genus. For separating second maps it suffices that \(a\ge2\) and \((h-1)/(a-1)\) be bounded.

For genus one, composing an elliptic isogeny of degree greater than one with the identity map upstairs gives equal Jacobian weights but no descent of that identity.

[Proof](../../Proofs/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md).
