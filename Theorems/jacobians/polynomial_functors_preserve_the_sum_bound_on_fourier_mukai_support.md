# Polynomial functors, Fourier–Mukai support and generic vanishing

Let \(A\) be an abelian variety over an algebraically closed field of arbitrary characteristic. For a vector bundle \(V\) put
\[
 V^i=\{\alpha\in\widehat A:H^i(A,V\otimes\alpha)\ne0\},
 \qquad \Sigma(V)=\bigcup_i V^i,\qquad
 v(V)=\min_{i>0}(\operatorname{codim}V^i-i).
\]
Use codimension \(+\infty\) for the empty set. Thus \(v\ge0\) means generic vanishing and \(v>0\) means \(M\)-regularity.

For any homogeneous polynomial representation \(P\) of \(\mathrm{GL}_{\operatorname{rk}V}\) of degree \(d\), the associated bundle satisfies
\[
 \Sigma(P(V))\subseteq
 \underbrace{\Sigma(V)+\dots+\Sigma(V)}_{d\ \mathrm{summands}} ,
 \qquad
 v(P(V))\ \ge\ s(d)\,v(V)\quad(d>0,\ v(V)\ge0).
\]
Here \(s(d)=d\) in characteristic zero and is the base-\(p\) digit sum in characteristic \(p>0\). The empty sum means \(\{0\}\). For tensor products the indices add as a lower bound when both are nonnegative.

The bounds apply also to a two-term complex \(V=[D\to C]\) of vector bundles in degrees \(-1,0\), using hypercohomology, derived tensor products and polynomial functors applied to the corresponding simplicial bundle followed by normalization. For exterior power the complex is
\[
 \Gamma^d D\longrightarrow\Gamma^{d-1}D\otimes C
   \longrightarrow\cdots\longrightarrow\bigwedge^d C ,
\]
with divided powers on the left and the last term in degree zero.

In particular, if the Fourier–Mukai transform of \(V\) is a sheaf on a curve in degree \(\dim A-1\), every polynomial functor has **no positive cohomology under a general degree-zero twist**, at every degree. Below degree \(\dim A\) all cohomology vanishes there. See the [section test on abelian covers](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md).

[Proof](../../Proofs/jacobians/polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md)
