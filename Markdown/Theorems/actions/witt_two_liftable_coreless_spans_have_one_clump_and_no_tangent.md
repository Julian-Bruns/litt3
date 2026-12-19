# A coreless étale span lifting to the second Witt vectors has one clump and no tangent

Let \(X\xleftarrow{f}C\xrightarrow{h}Y\) be a coreless finite étale span of smooth connected projective hyperbolic curves over \(k=\overline{\mathbf F}_p\), \(p\ge3\). Suppose the entire span lifts to \(W_2(k)\). There is a unique nonempty finite matched set \(S_C=f^{-1}S_X=h^{-1}S_Y\), and an integer \(m\ge1\) such that at either endpoint \(Z\)

\[
 |S_Z|=(p^m-1)(g(Z)-1),\qquad
 \mathcal O_Z(2S_Z)\simeq\omega_Z^{\,p^m-1}.
\]

In characteristic three there is one further possible numerical case, \(m=1\) with \(3S_Z\sim 2K_Z\) and \(|S_Z|=4(g(Z)-1)/3\). Here and below the first displayed formula is replaced by this alternative in that case.

The marked diagram has zero first-order deformation space. At each Witt length at which a lifting exists, the lifting is unique up to unique marked isomorphism.

On a clumpless span **in every characteristic** the completed marked deformation ring over \(W(k)\) is \(k\). In particular Bolza and \(R_{125}\) have a common étale cover exactly if they have one with this absolute completed deformation ring. If they do, infinitely many distinct jointly minimal spans have this property. This uses a change of source via the clumpless Bolza construction. It imposes no lifting hypothesis on the initially given source.

### Endpoint criterion for a specified span

Conversely let \(S_X,S_Y\) be nonempty reduced divisors with equal inverse images on the given source, and suppose \(2S_Z\sim(q-1)K_Z\) on both endpoints for the same \(q=p^m\), \(m\ge1\). On each endpoint take a rational section of \(\omega_Z^{1-q}\) of divisor \(-2S_Z\). Its double-pole coefficients determine simple principal parts in \(T_Z^q\) by inverse differentiation of the leading term in horizontal frames. Their cohomological boundary spans a line \(P_Z\subset H^1(T_Z^q)\). For a coreless span, existence of a second-Witt lift is equivalent to existence of such matched divisors and exponent with the following endpoint test on both sides:
\[
 P_Z\ \cap\ F^{(m-1)*}\bigl(\delta_{Z,0}+F^*H^1(T_Z)\bigr)\ne\varnothing.
\]
Here \(\delta_{Z,0}\) is the local Frobenius lifting class for any one smooth second-Witt lift of the endpoint. The test only uses the two maps to verify equality of the inverse images. In the additional characteristic-three case take the tensor of divisor \(-3S_Z\) and use both pole coefficients of orders three and two to recover principal parts of orders two and one.

[Proof](../../Proofs/actions/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md)
