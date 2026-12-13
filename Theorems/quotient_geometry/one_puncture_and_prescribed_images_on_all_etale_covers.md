# One puncture and prescribed images on all étale covers

Let \(X_1,\ldots,X_s\) be smooth projective connected curves over \(\overline{\mathbf F}_p\), \(s\ge2\). Choose any \(P_i\in X_i\). There is **one** smooth projective connected curve \(Z\) and finite separable maps \(f_i:Z\to X_i\) such that

* the reduced fibres \(f_i^{-1}(P_i)_{\rm red}\) are the same set \(T\), and every \(f_i\) is étale off \(T\),
* for **every** choice of connected finite étale covers \(Y_i\to X_i\), the simultaneous pullback
\[
                   Z\times_{\prod X_i}\prod Y_i
\]
is connected.

Equivalently \(\pi_1(Z)\to\prod_i\pi_1(X_i)\) is surjective. One can instead prescribe **any open subgroup** of this product as image, up to base paths. For instance, for two connected Galois covers with an identification of their groups one can make their pullbacks connected and isomorphic. The image can be the full inverse image of the diagonal in the finite product.

## More generally

Take \(U_i=X_i\setminus S_i\) for any nonempty finite sets \(S_i\). Fix \(B\ge0\). There is one smooth connected affine \(W\) with finite étale maps to all \(U_i\) such that
\[
             \pi_1(W)\longrightarrow\prod_i\Pi_{\le B}(U_i)
\]
is onto. This works over any algebraically closed field of positive characteristic when each \(\omega_{U_i}\) is torsion. The [bound](../../Definitions/wild_ramification.md#covers-with-bounded-ramification) concerns ramification of the covers being pulled back, with no restriction on their degrees. For fixed marked endpoints the maps from \(W\) can be taken of degree \(O((1+B)^{s-1})\) and the smooth completion of genus \(O((1+B)^s)\). Prescribing an open image of index \(d\) multiplies the degree bound by \(d\).

[Tamagawa's affine theorem](https://www.problemsilike.com/3) gives a common affine cover. The extra condition here concerns all simultaneous pullbacks. No unramifiedness at \(T\) follows. Indeed an étale map of projective curves induces an injection with open image, and a joint surjection to two nontrivial groups has a kernel on each projection.

[Proof](../../Proofs/quotient_geometry/one_puncture_and_prescribed_images_on_all_etale_covers.md)
