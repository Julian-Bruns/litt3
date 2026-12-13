# Proof by comparing the seven affine planes

[Statement](../../Theorems/deformations/seven_witt_lifts_detect_the_fourth_root_of_the_dickson_quartic.md). On seven vertices the affine condition on a list is precisely that the sum on each plane \(\lambda(i)=1\), \(0\ne\lambda\in E^\vee\), vanish. Indeed after choosing an origin for the target, the plane sums depend linearly on \(\lambda\) and impose three independent equations. Affine restrictions have the resulting dimension four. All finite data can be taken on a single level.

Apply the [four-term criterion](cartier_fixed_forms_with_double_zeros_as_minimal_frobenius_lifting_classes.md) to the lifts. If the reciprocal sums do not all vanish, their nonvanishing indices span \(E^\vee\), being the complement of a proper subspace. At those indices the forms themselves sum to zero, hence at every index. Four distinct nonzero field elements of sum zero cannot also have reciprocal sum zero. Clearing denominators gives the product of their three distinct pair sums with one chosen element. This calculation applies to coefficients of the forms. Thus every plane uses the second case, and all seven zero sets are disjoint since every pair lies in such a plane.

Write
\[
              h_i=x+u_i,\qquad u:E\longrightarrow H^0(K)
\]
with \(u\) linear and injective, and \(x\) the possible missing form. It too is Cartier-fixed. For \(\ker\lambda=\langle j,k\rangle\) set
\[
   T_\lambda=u_j u_k(u_j+u_k),\quad M_\lambda=u_j^2+u_j u_k+u_k^2,
   \quad Q_\lambda(v)=\prod_{\lambda(i)=0}(v+u_i).
\]
The assignment \(\lambda\mapsto T_\lambda\), sending zero to zero, is linear and injective. Indeed the product is alternating bilinear in the pair over the prime field, and \(\bigwedge^2 E=E^\vee\) via the unique nonzero volume form. Every nonzero bivector is decomposable. The polynomial \(Q_\lambda(v)=v^4+M_\lambda v^2+T_\lambda v\) is additive.

For \(\lambda(l)=1\) the plane relation reads
\[
            d\sqrt{Q_\lambda(x+u_l)}=c_\lambda T_\lambda,\qquad c_\lambda\ne0 .
\]
Also \(dM_\lambda=T_\lambda\). The Dickson quartic of \(u(E)\) is \(M_\lambda^2+Q_\lambda(u_l)\) by the additive root polynomial. Thus if
\(d\sqrt{Q_\lambda(u_l)}=d_\lambda T_\lambda\) for all \(\lambda\), then
\[
             d\sqrt{D_4(u(E))}=(1+d_\lambda)T_\lambda .
\]
In fact the \(T_\lambda\) are not all proportional, as verified below.

## Excluding a nonzero missing form

Set \(B_\lambda=1/c_\lambda^2\). At any zero \(P\) of \(h_i\) with \(\lambda(i)=1\), the coefficient of \(T_\lambda\) equals \(B_\lambda a_{i,P}\), where \(a_{i,P}\) is the leading quadratic coefficient of \(h_i\). Summing over the four such \(\lambda\) gives zero by linearity. Thus by the same affine test
\[
                    B_\lambda=B_0+L(\lambda)
\]
with \(L\) linear over the prime field. In fact at **every** zero of \(h_i\) and for every \(\lambda\) the coefficient of \(T_\lambda\) is
\[
                   (L(\lambda)+B_0\lambda(i))a_{i,P}.
\]
For \(\lambda(i)=0\) write \(\lambda\) as a sum of two indices taking value one on \(i\).

Suppose \(x\ne0\). Then \(L(\lambda)\ne0\) for each nonzero \(\lambda\). Otherwise \(T_\lambda\) vanishes doubly at all marks of the three nonzero indices in the kernel. Degree forces proportionality to the product of those three forms. That product has coefficient logarithmic derivative \(x\ne0\), whereas \(T_\lambda\) has coefficient derivative zero.

With \(c'_\lambda=1/\sqrt{L(\lambda)}\) we now get
\[
                   d\sqrt{Q_\lambda(x)}=c'_\lambda T_\lambda .
\]
Indeed at the marks of each of the three kernel indices the product of the other three factors, including \(x\), is \(T_\lambda\) there. The local computation of the four-term criterion gives equality at these marks. A nonzero difference would again be proportional to the product of the three forms by its double zeros, impossible by differentiation.

It follows that \(d_\lambda=c_\lambda+c'_\lambda\) in the Dickson identity above. If the \(T_\lambda\) are not all proportional, that identity forces \(d_\lambda=1\) for all \(\lambda\). Then
\[
                       B_0=B_\lambda L(\lambda)
\]
for every nonzero \(\lambda\). This is impossible since the seven distinct nonzero \(L(\lambda)\) cannot all solve \(z(z+B_0)=B_0\).

## The linear case

For \(x=0\), we already have \(d_\lambda=c_\lambda\), so the same Dickson identity gives the fourth-power conclusion as soon as the \(T_\lambda\) are not all proportional. Conversely a fourth power gives \(c_\lambda=1\) for all planes, so all lift relations hold.

To verify the required nonproportionality across both cases, suppose all \(T_\lambda\) were multiples of a single cubic. For any basis \(u,v,w\) of \(u(E)\) this would make the three minors of the two rows
\[
                         (u,v,w),\quad (u^2,v^2,w^2)
\]
constant up to a common factor in a rational parameter frame. Their cross product then gives a nonzero constant linear relation between \(u,v,w\). This contradicts semilinear independence of prime-field independent Cartier-fixed forms.

Finally if an eighth minimal lift completed the second case, omit any one of the original seven instead. There remains a four-point plane from the original seven with nonzero reciprocal sum. Thus the new punctured space too would be of the linear type. The resulting two affine maps to differentials agree on six points spanning \(E\), but send different missing indices to zero, contradicting injectivity. On a full affine three-space every plane therefore has reciprocal sum zero. Any plane in a larger affine space lies in a three-space, proving the final assertion.
