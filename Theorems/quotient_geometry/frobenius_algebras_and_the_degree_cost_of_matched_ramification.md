# Frobenius algebras and the degree cost of matched ramification

Work over an algebraically closed field of characteristic \(p>0\) with smooth projective connected curves. Fix \(q=p^e>1\). For a finite separable map \(f:C\to X\) use the subalgebra
\[
 \mathcal A_q(f)=\mathcal O_C^q[f^{-1}\mathcal O_X]\subset\mathcal O_C.
\]
This is the image of the pullback of the algebra of the \(e\)-fold relative Frobenius of \(X\) to \(C^{(e)}\), identifying the topological spaces under Frobenius. Locally after completion it is \(k[[t^q]][x(t)]\), where \(x\) is a target parameter and \(t\) a source parameter. The inclusion keeps track of regular coefficients in expansions in \(1,x,\ldots,x^{q-1}\).

For \(X\xleftarrow{f} C\xrightarrow{h}Y\) with both legs finite separable, require
\[
 \mathcal A_q(f)=\mathcal A_q(h).
\]
Equivalently the two algebras pulled back from the targets are isomorphic over \(C^{(e)}\). This condition has the following properties.

* It is invariant under finite separable source refinement in **both directions** and passes to every component of composition. Existence defines an equivalence relation on curves, unchanged by replacing an endpoint by an étale cover. Increasing \(e\) strengthens the condition.
* It forces equality of the two different divisors, including wild exponents. For \(q=2\) this equality suffices. A single span satisfies the condition at all \(e\) exactly when both maps on the normalization of its joint image are étale.
* At finite \(q\), pass to that joint normalization and write \(d_X,d_Y\) for its two degrees. Put \(A=d_X(g_X-1)=d_Y(g_Y-1)\). The common different on the normalization has degree \(2R\) with
\[
 qR\le d_Xd_Y+A.
\]
In particular \(d_Xd_Y+A<q\) guarantees a common finite étale source.

For hyperbolic \(X,Y\), let \(b_q(X,Y)\) be the minimum of \(d_Xd_Y+A\) over spans satisfying the algebra condition, or infinity for the empty set. There is a dichotomy.

1. If \(X,Y\) have a common étale source, \(b_q\) eventually equals the minimum for genuine étale spans.
2. Otherwise \(b_q\ge q\) at every level.

Thus it suffices to construct spans with matching Frobenius algebras and degrees \(o(\sqrt q)\) along any unbounded sequence. [Every finite level is attainable](matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md). The [polynomial upper bounds](cubic_degree_bound_for_frobenius_matching_via_projective_structures.md) fall short of this growth. In particular the quantifier over a single span at all \(e\) cannot simply be exchanged with the quantifier over levels.

[Proof](../../Proofs/quotient_geometry/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md)

## A vector bundle test

Assume \(X,Y\) hyperbolic. On the \(e\)-th Frobenius twist of \(X\) put
\[
 E_X=(F_X^e)_*\mathcal O_X,\qquad B_X=E_X/\mathcal O_{X^{(e)}},
\]
with \(F_X^e\) the relative \(q\)-Frobenius. Write \(E_f,B_f\) for the pullbacks along \(f^{(e)}\), and similarly for \(h\).

1. Without any degree balance,
\[
 \operatorname{Hom}(E_f,E_h)=
 \begin{cases}
 k\cdot\mathrm{incl}&\mathcal A_q(f)\subseteq\mathcal A_q(h),\\
 0&\text{otherwise}.
 \end{cases}
\]
Here the maps tested are merely linear maps of bundles.
2. For \(q\ge3\), equality of the algebras is equivalent to an isomorphism of the **projective bundles** of \(B_f,B_h\) over \(C^{(e)}\). In fact for balanced degrees \(d_X(g_X-1)=d_Y(g_Y-1)\), even a nonzero morphism \(B_f\to B_h\otimes L\) with \(\deg L=0\) suffices. Such a morphism forces \(L\) trivial and is scalar in the common generic fibre after trivialization. This gives a rank-two test at \(q=3\).

[Proof of the bundle test](../../Proofs/quotient_geometry/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md#a-vector-bundle-test)

## Sharpness

For every \(q=p^e\) with \(e\ge2\) and \(q\ge8\), take the smooth projective models
\[
 X:\ w^p-w=z^{q-1},\qquad Y:\ v^p-v=z^{q-1}+z^{p-1}.
\]
On the normalization of the fibre product over \(z\), both maps have degree \(p\). Their Frobenius algebras agree at \(q\), yet both ramify. One has \(R=p(p-1)/2\) and **equality** \(d_Xd_Y+A=qR\). In characteristic two this gives a ramified pair exactly at the cutoff \(q\). The example concerns these maps, without ruling out other common sources.

[Proof of sharpness](../../Proofs/quotient_geometry/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md#sharpness)
