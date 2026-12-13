# Three binary sections of a theta cube and the fourth root of the Dickson quartic

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic two. Let \(\theta\) be the canonical theta characteristic, \(K=\theta^2\). Fix \(s\in H^0(\theta^7)\) with simple zero divisor \(D\). For each \(P\in D\) choose \(\lambda_P\in\theta_P^3\) with \(\lambda_P^3=s'(P)\). Define the prime-field space
\[
        W(s,\lambda)=\{t\in H^0(\theta^3): t(P)\in\{0,\lambda_P\}
                                            \text{ for every }P\in D\}.
\]

**The dimension is at most three, even in the union over all connected finite étale levels.** Every member satisfies \(s\,dt+t\,ds=t^4\). At dimension three the seven nonzero sections have simple zeros in \(D\). The divisor \(D\) splits into seven blocks of \(b\) points, one per point of the Fano plane of evaluations. Each nonzero section vanishes on the three blocks of one line.

## Classification at dimension three

Up to scaling \((s,\lambda)\mapsto(c^3s,c\lambda)\), such data are equivalent to a three-dimensional prime-field space \(V\) of regular Cartier-fixed forms with the following properties.

* The seven nonzero forms have pairwise disjoint zero sets, with every zero double.
* Their [Dickson quartic](a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md) \(D_4(V)\) is \(\ell^4\) for a regular differential \(\ell\).

The formulas are
\[
 V=\left\{\frac{tu(t+u)}s:t,u\in W(s,\lambda)\right\},
 \qquad s^2=\prod_{0\ne h\in V}h,\qquad
 W(s,\lambda)=\{\sqrt{h k(h+k)}:h,k\in V\},
\]
using the normalized scaling \(\prod_{0\ne t\in W}t=s^3\) in the reverse direction. The nonzero evaluations recover the labels.

The case **\(\ell=0\)** gives an actual étale map \(X\to B\) to the Klein quartic, and every such map occurs. More generally if \(\ell=L(h_1,h_2,h_3)\) in a basis of \(V\) and \(L\) takes no value one on \(\mathbf F_2^3\), one gets an étale map to the smooth plane quartic \(D_4=L^4\). Conversely every such map supplies these data. In genus three the linear condition is automatic.

## Exact test for a labelled sextic

For the fixed \(s,\lambda\), require a sextic \(U\) with \(dU=s^2\), \(U(P)=\lambda_P^4\) and zero quadratic term at all marks. Such a \(U\) exists on \(X\) exactly when on some connected finite étale level
\[
       \dim W=3,\qquad \prod_{0\ne t\in W} t=s^3,\qquad \ell=0 .
\]
A level of degree dividing 168 suffices if the sextic exists. Once dimension three occurs, the space no longer changes under refinement. The test does not assert that any one of these spaces reaches dimension three.

[Proof](../../Proofs/cartier_and_spin/three_binary_sections_of_a_theta_cube_and_the_fourth_root_of_the_dickson_quartic.md)
