# Two binary quadratics compare a section with its Frobenius transform

Let \(X\) be smooth projective connected over an algebraically closed field of characteristic \(p\), \(q=p^e\ge4\). Take a rank-two bundle \(E\) of positive determinant \(L\), a line \(M\) with \(M^2=L^{q-1}\), and nowhere-zero sections
\[
           s\in H^0(E),\qquad S\in H^0(E'),\qquad E'=F^{e*}E\otimes M^{-1}.
\]
Fix the indicated identification, so \(\det E'=L\). Assume \(S\) is projectively separating in Frobenius frames. All its projective ramification must lie on \(C=[S=s^{[q]}]\), and every multiplicity of \(C\) must be prime to \(p\). Here directions are compared. The projective derivative is intrinsic since changes of Frobenius frame have zero derivative up to scalar.

Consider the \(\mathbf F_q\)-space
\[
     V=\{Q\in H^0(\operatorname{Sym}^2 E^\vee\otimes L):
                              Q(s)=Q^{[q]}(S)\}.
\]
Use the determinant identification for the right side. Evaluation at \(s\) is injective.

## Growth on étale levels

Write \(V_\infty\) for the union on pointed connected finite étale levels. It has dimension at most three. The following are equivalent.

* \(\dim V_\infty=3\).
* There is a return \((E',kS)\simeq(E,ks)\) on some such level.
* There is a return on \(X\).

In this case the action on the three-dimensional space is through a subgroup of \(\operatorname{PGL}_2(\mathbf F_q)\) on determinant-valued binary quadratics. On every level take the invariants of the corresponding subgroup. If instead \(\dim V_\infty=1\), a cyclic étale step of degree dividing \(q-1\) gives that line, of degree at most two if its discriminant is nonzero.

**Two independent solutions** force one of the following. In all cases \(\dim_{\mathbf F_q}V\le3\).

* Some solution has two distinct projective roots. Work on \(X\) itself, except that in characteristic two we may first need a connected étale double to order those roots. Then \(E=H^{\oplus2}\), \(H^2=L,\ H^{q-1}=M\). In compatible frames \(s,S\) give the same pencil, up to a constant projectivity. On this level \(V\) consists of all binary quadratics over \(\mathbf F_q\) in suitable coordinates, up to a common scalar. Its dimension is three.
* In characteristic two only, \(V\) has dimension two and consists of forms with zero polar form. Its two evaluations at \(s\) generate \(L\). If the union still has dimension two, deck transformations act through \(\operatorname{SL}_2(\mathbf F_q)\).

## Deciding a return from one solution

**One nonsingular solution** already decides whether the first alternative occurs after further connected finite étale pullback. Here nonsingular means two distinct projective roots. This happens precisely when the zeros of \(Q(s)\) are either all on \(C\) or all off \(C\). In the first case a step of degree dividing \(q-1\) suffices, in the second one of degree dividing \(q+1\). These bounds are after ordering the roots as above. Mixed zeros exclude even a return \((E',kS)\simeq(E,ks)\) after any such pullback.

**One singular solution** \(Q\ne0\) gives the following test.

1. Its double root must be rational over \(k(X)\) and \(Q\) must vanish in no fibre as a quadratic. Rationality is automatic in odd characteristic.
2. With \(H\) the quotient by that root, both \(E,E'\) are then extensions of \(H\) by \(H\). Identify the quotients by matching the projections of \(s,S\), which have the same nonempty zero divisor \(J\). On \(J\) the two sections lie in the two sublines. In any isomorphism of these sublines on \(X\), their ratio on the **whole scheme** \(J\) must be a nonzero constant.

These conditions suffice. A Galois étale step of degree dividing \(q\) gives dimension three.

[Proof](../../Proofs/cartier_and_spin/two_binary_quadratics_compare_a_section_with_its_frobenius_transform.md) · [Application to Roquette and Hermitian covers](two_additive_solutions_recognize_roquette_and_hermitian_covers.md)
