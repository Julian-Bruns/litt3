# Orthogonal curve maps after étale base change

Let \(A\to T, A\to Y\) be finite étale maps of smooth projective connected curves over an algebraically closed field. Choose a finite étale Galois cover \(N\to T\) dominating \(A\). For a connected finite étale map \(W\to T\), place its function field and \(k(N)\) in a common separable closure, and let \(I\) be the curve with field \(k(W)\cap k(N)\). Use these embeddings to select the component \(D\) of \(W\times_T A\). Write \(p:D\to W\) and \(h:D\to Y\) for the induced maps.

Then \(p_*h^*=0\) if and only if the mixed norm from \(JY\) to \(JI\) on the maps from \(N\) vanishes. In particular either of the following is sufficient.

* The mixed norm on \(A\) vanishes and \(\operatorname{Hom}(JY,\ker^0(JI\to JT))=0\), where \(\ker^0\) denotes the reduced identity component.
* Some subgroup of \(\operatorname{Gal}(N/I)\) has zero averaging operator on the pulled-back image of \(JY\), in the rational endomorphism algebra of \(JN\).

In either case \(\deg p\le [k(A):k(T)]\), and \(h\) has zero mixed norm with any curve map retained from \(W\). Mutually orthogonal legs retained from \(A\) stay mutually orthogonal. To lift a finite group \(G\) acting on \(W\) and fixing a point, one can refine further to a connected cover of total degree at most \([k(N):k(T)]^{|G|}\) over \(W\), keeping all these conclusions.

[Proof](../../Proofs/recognition/orthogonal_curve_maps_after_etale_base_change.md).
