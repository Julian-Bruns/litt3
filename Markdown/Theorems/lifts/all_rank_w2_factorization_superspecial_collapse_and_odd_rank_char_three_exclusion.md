# A rank-two factor controls every liftable family

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) in odd characteristic over an algebraically closed field. Let a prime-to-\(p\) polarized abelian scheme of dimension \(r\), or a principally quasi-polarized \(p\)-divisible group of height \(2r\) and dimension \(r\), have invertible Kodaira–Spencer map. Suppose the polarized family lifts over a marked \(W_2(k)\)-lift \(\widetilde X\).

Choose \(L^2=\omega_X\). Write the Hodge bundle as \(E=L\otimes U\), with the symmetric perfect form on \(U\) given by Kodaira–Spencer. Write \(F^*\) for absolute Frobenius pullback.

**Factorization.** The flat symplectic de Rham bundle is
\[
                        H=V\otimes F^*U ,
\]
where the second factor has its canonical connection. The first depends only on \((\widetilde X,L)\). It is a symplectic extension
\[
       0\longrightarrow F^*L^{-1}\longrightarrow V
          \longrightarrow F^*L\longrightarrow0
\]
with Deligne–Illusie class and everywhere rank-one nilpotent \(p\)-curvature.

**Two possibilities.** The bundle \(E\) is always semistable. The marked lift is unique, and liftability is preserved and reflected by connected finite étale covers. Exactly one of the following holds.

* \(V\) is unstable. The family is generically ordinary and \(E\) is strongly semistable.
* \(V\) is semistable. Then \(4\mid r\), the Hasse map has rank \(r/2\) **at every point**, and \(F^*U\) has slopes \(g-1,1-g\) with equal multiplicity. For its positive subbundle \(W\) one has \(E=V\otimes W\). The second fundamental form gives a perfect alternating pairing \(W\otimes W\to\omega_X\).

In particular the first case is forced if \(4\nmid r\), if \(F^*E\) is semistable, or if even one fibre has Hasse rank different from \(r/2\). The two possibilities depend only on the marked base lift.

**Recovering the Hodge bundle in the first case.** There is a unique maximal line \(M\subset V\), of degree \(g-1\). Its second fundamental form identifies \(M^2\) with \(\omega_X\), so \((V,M)\) is a nilpotent \(\mathrm{SL}_2\)-oper. Then
\[
 E=M\otimes F^*U,\qquad
 \eta=M\otimes L^{-1}\in\operatorname{Pic}(X)[2],\qquad
 \Phi:U\simeq\eta\otimes F^*U
\]
with \(\Phi\) an isometry. The Hasse map \(E\to F^*E\) is the product of \(\Phi\) and
\[
 h:M\longrightarrow F^*L,\qquad
 0\ne h\in H^0(\omega_X^{(p-1)/2}\otimes\eta)
\]
with simple zeros. Thus the nonordinary divisor with reduced structure depends only on the marked base lift. At every such point the Hasse map is zero and all elementary divisors have order one.

**Finite monodromy in the first case.** The twist is trivial in odd rank. On a connected finite étale Galois cover \(U\) becomes constant as an orthogonal bundle and the filtered flat bundle becomes a sum of \(r\) copies of the rank-two one. In a suitable basis the deck group embeds in
\[
 \{A\in O(q)(\mathbf F_{p^2}): A^{(p)}=\pm A\}
\]
for a nondegenerate form \(q\) over \(\mathbf F_p\). Only the plus sign is needed when \(\eta\) is trivial. Stability of \(E\) implies strong stability.

[Proof](../../Proofs/lifts/all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md)
