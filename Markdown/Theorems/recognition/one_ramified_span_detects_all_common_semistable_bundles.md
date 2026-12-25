# One common approximate cover detects all common semistable bundles

Let \(X,Y\) be smooth projective connected hyperbolic curves over an algebraically closed field of characteristic \(p>0\). Fix \(q=p^e>1\) and write \(S=X^{(e)}, T=Y^{(e)}\). Use the [full algebra frame group](../sections/slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md) \(G=\operatorname{Aut}_{\rm alg}(k[z]/z^q)\), with associated bundles \(M_X,M_Y\) for a representation \(M\).

There exists **one** smooth projective connected \(C\) with finite separable maps \(f:C\to X,\ h:C\to Y\) [matching at \(q\)](../sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md) with the following property. Put \(D=C^{(e)},\ s=f^{(e)},\ t=h^{(e)}\). For **all ranks simultaneously**, let \(A,B\) be semistable bundles on \(S,T\) with
\[
 \mu(A)/(2g_X-2)=\mu(B)/(2g_Y-2).
\]

* Every nonzero morphism \(s^*A\to t^*B\) has the form
\[
 s^*A\twoheadrightarrow s^*M_X
 \xrightarrow{\ \sim\ }t^*M_Y\hookrightarrow t^*B
\]
for a semistable representation \(M\). The outer arrows are pulled back from the endpoints and the middle arrow is induced by the algebra match.
* In particular \(s^*A\simeq t^*B\) exactly when \(A\simeq M_X,\ B\simeq M_Y\) for one representation. Such bundles agree on **every** match at \(q\). For stable \(A,B\) even a nonzero morphism suffices.
* The only strongly semistable common bundles are direct sums of one power of the canonical line in odd characteristic, or of the canonical theta characteristic of locally exact forms in characteristic two. In particular this classifies the common line bundles.

The common cover can have all the [simple ramification, monodromy and corelessness properties](../sections/matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md) of the complete intersection construction. Its match stops **exactly at \(q\)**. A common étale source for the same endpoints would have to be a different span.

[Proof](../../Proofs/recognition/one_ramified_span_detects_all_common_semistable_bundles.md)
