# The ramification measure and a Hilbert space of étale fields

Fix \(\Omega=k(t)^{\rm sep}\) over an algebraically closed field \(k\), with no restriction on characteristic. Use one-variable function fields \(F\subset\Omega\) over which \(\Omega\) is algebraic separable. Write \(G_F=\operatorname{Aut}(\Omega/F)\), \(F^{\rm ur}\) for the union of the finite extensions unramified everywhere, and
\[
  s(F)=\frac{[L:k(t)]}{[L:F]},\qquad h(F)=\frac{g_F-1}{s(F)}
\]
for any common finite overfield \(L\subset\Omega\) of \(F,k(t)\). In particular \(s(K)=[K:F]s(F)\) for \(K\supset F\).

## A single measure

In the group \(\Gamma=\operatorname{Aut}_k(\Omega)\) with pointwise convergence, take the open set \(U=\bigcup_F(G_F\setminus\{1\})\). There is a positive Radon measure \(\mu\) on \(U\) supported precisely on the elements fixing a place of \(\Omega\) over \(k\). For any \(F,G\),
\[
 \mu(G_F\setminus G_G)=h(FG)-h(F)
           =\frac{\deg\operatorname{Diff}(FG/F)}{2s(FG)} .
\]
On a nonidentity coset of a finite Galois quotient of \(G_F\) its mass is the summed local fixed point multiplicity of the corresponding automorphism of the covering curve, divided by twice the scale of that curve.

Writing \(I_F=G_F\cap\operatorname{supp}\mu\), we have
\[
       I_F\subset I_G
           \ \Longleftrightarrow\ G\subset F^{\rm ur}
           \ \Longleftrightarrow\ G^{\rm ur}\subset F^{\rm ur},
       \qquad I_{FG}=I_F\cap I_G .
\]
In particular these formulas do not require a [core](../../Definitions/correspondences.md).

## Geometry and the common-cover question

The vectors \(v_F=\mathbf 1_{G_{k(t)}}-\mathbf 1_{G_F}\) in \(L^2(U,\mu)\) satisfy
\[
 v_{FG}=\max(v_F,v_G),\qquad
 \|v_F-v_G\|_2^2=2h(FG)-h(F)-h(G).
\]
The squared distance is itself a metric on embedded maximal étale fields. The group \(\Gamma\) acts by affine similarities, with squared scale \(1/s(\gamma k(t))\) for \(\gamma\in\Gamma\). A hyperbolic field's stabilizer at \(v_F\) acts by isometries.

**Two curves share a finite étale cover exactly when their vectors are in the same orbit.** For fixed embeddings equality of vectors gives the two actual étale maps on the smooth curve of \(FG\). Closeness of orbits alone gives no such implication.

In particular, for fields \(F_i\) at the vertices of any finite rooted tree with edges directed away from vertex zero,
\[
  h\left(\prod_i F_i\right)-h(F_0)
     \le\sum_{i\to j}\big(h(F_i F_j)-h(F_i)\big).
\]
Thus a chain of separable comparisons controls the different on one actual common source, the smooth curve of the compositum.

For a finite family \(F_i\) and a nonempty proper subset \(S\) of its indices, let \(B\) be the compositum outside \(S\). Then
\[
           \sum_{J\subseteq S}(-1)^{|J|+1}
                    h\left(B\prod_{j\in J}F_j\right)\ \ge\ 0 .
\]
This is the mass of automorphisms fixing \(B\) and moving every \(F_i\) with \(i\in S\) nontrivially. In particular all these inequalities are exact even when the fields have constant intersection.

[Proof](../../Proofs/sections/the_ramification_measure_and_a_hilbert_space_of_etale_fields.md) · [Computing the directed masses by Frobenius algebras](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md)
