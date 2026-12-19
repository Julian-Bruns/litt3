# The Cartier obstruction and descent of compatible classes

Let \(X\xleftarrow{f}C\xrightarrow{h}Y\) be finite étale maps of smooth connected projective hyperbolic curves over an algebraically closed field of characteristic \(p>0\). For compatible bundles \(E\) write \(W(E)\) for pairs of endpoint \(H^1(E)\) classes with equal pullbacks on \(C\). Put \(W_j=W(T^j)\) for \(T=\omega^{-1}\), and \(B^1=F_*\mathcal O/\mathcal O\).

## A finite range of vanishing

Suppose \(d\ge1\) and
\[
                        W_j=0\qquad(pd-p<j<pd).
\]

* For \(d>1\), \(W(B^1\otimes T^d)=0\), hence \(F^*:W_d\to W_{pd}\) is bijective.
* For \(d=1\), \(W(B^1\otimes T)\) is the line of the Cartier extension
\[
 0\longrightarrow B^1\otimes T\longrightarrow F_*\omega\otimes T
     \xrightarrow{\mathrm{Cartier}}\mathcal O\longrightarrow0 .
\]
Then \(\dim W_p\le1\), with equality exactly when the specified diagram lifts to \(W_2(k)\).

## The joint trace kernel

Suppose now \(k=\overline{\mathbf F}_p\) and the span is clumpless. Put
\[
 Q_d=\ker\bigl(H^0(C,\omega_C^{d+1})
      \xrightarrow{(\operatorname{Tr}_f,\operatorname{Tr}_h)}
      H^0(X,\omega_X^{d+1})\oplus H^0(Y,\omega_Y^{d+1})\bigr).
\]
Cartier tensored with \(\omega^d\) induces \(Q_{pd}\to Q_d\). It has cokernel of dimension one for \(d=1\) and is surjective for \(d>1\). Dually, the obstruction to lifting the diagram to \(W_2\) spans the kernel of every positive Frobenius iterate starting at \(d=1\). Precomposing both legs with a connected finite étale cover preserves the obstruction by injective pullback.

[Proof](../../Proofs/actions/one_cartier_defect_on_the_joint_trace_kernel_of_a_clumpless_span.md)
