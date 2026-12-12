# Proof by controlling the primary components of the lifts

[Statement](../../../Theorems/quotient_geometry/tame_covers/lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md). For multiplication prime to \(p\), the identity \(L_M\pi=\pi[M]\) shows that the local index at \(\pi(P)\) is the ratio of the stabilizer orders at \([M]P\) and \(P\). The remaining issue is to achieve the prescribed values.

**A parameter criterion.** Let \(z_i(t)\) be projectivities and take the smooth projective curve \(C\) of a compositum of the function fields \(\pi_i(P_i)=z_i(t)\) over \(k(t)\), with projections \(h_i:C\to E_i\). Suppose
\[
              (h_{i*})_i:J(C)\longrightarrow\prod_i E_i
\]
is surjective. Thus the image of \(C\) in the product generates by differences. Choose lifts \(T_i\) of \(y_i\). By [prescribing primary components](../../../Theorems/jacobians/torsion/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md), a dense set of points of that image satisfy \([M]P_i=T_i\) simultaneously for an arithmetic progression of \(M\) as required. Avoid the finitely many points above branch values or excluded parameters. Then \(L_{i,M}(z_i(t))=y_i\) with the claimed indices.

Surjectivity holds if for each \(i\ne j\) a deck transformation fixes \(h_j\) and induces a nonidentity origin-preserving automorphism \(\tau\) on \(E_i\). In fact \(h_{i*}h_j^*\) takes values in the finite kernel of \(\tau-1\), hence vanishes. The diagonal compositions are multiplication by the degrees. This criterion applies in particular to pairwise distinct cyclic extensions of the same prime degree, even when the full family is dependent.

**General interpolation.** Choose a projectivity \(B\) making all branch sets finite and \(A_0\) making the inputs finite. Rescale \(A_0\) so the sets \(B(B_i)-A_0x_i\) are pairwise disjoint, excluding only finitely many scalars. Take \(z_i(t)=B^{-1}(t+A_0x_i)\). The extensions are linearly disjoint as a family, since each meets the compositum of the others in an everywhere unramified extension of the parameter line. The criterion applies, giving \(A(x)=B^{-1}(t+A_0x)\) with \(t\) finite.

## First jets in characteristic two

[Statement](../../../Theorems/quotient_geometry/tame_covers/lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md#first-jets-in-characteristic-two). For a weak quadratic extension in coordinate \(z\) write \(c\) for its simple-pole coefficient, so the equation is \(v^2+v=c/z\) modulo regular terms. Under an unramified change \(w=d z+O(z^2)\), the same extension has coefficient \(dc\) in \(w\).

**Elliptic double.** For \(u,v\ne0\) use \(E:\ s^2+s=u/x+v x\), with the point over zero as origin. The projection is the quotient by negation. The pullback of \(dx/x\) is a nonzero invariant differential by the different exponent two at each branch. Thus an odd multiplier gives
\[
 d\log L_M(x)=d\log x .
\]
Over \(0,\infty\) each ramified sheet has precisely the completed extension of \(E\). Indeed \([M]\) is étale and at a ramified sheet the projection from \(E\) on the input side is unramified by the stabilizer formula. Input \(0,\infty\) map into \(\{0,\infty\}\).

**Interpolation using only rescaling.** For distinct finite nonzero \(z_i\), use the parameter criterion with \(z_i(t)=t z_i\). The quadratic fields given by \(s_i^2+s_i=u/(t z_i)+v t z_i\) are pairwise distinct since their simple-pole coefficients differ. Take \(t\ne0,\infty\).

**Two successive elliptic maps.** Use coordinates making the \(x_i\) finite. Specify the desired first derivatives by nonzero \(d_i\), the coefficient of the pullback of \(d\log x\) in the input coordinate at \(x_i\). Denote the prescribed coefficient at one by \(\lambda\). Put
\[
 A(x)=(x-a)/(x-b),\qquad R(t)=(t+k_0)/(t+1),\qquad
 h_i=\frac1{x_i-a}+\frac1{x_i-b}.
\]
Choose \(a,b\) general so the \(d_i/h_i\) are distinct. Indeed \(1/h_i=(x_i+a)(x_i+b)/(a+b)\), and these functions have different zeros. We seek intermediate values \(t_i\) with
\[
 \frac{d\log R}{d\log t}(t_i)=d_i/h_i .
\]
In \(w_i=R(t_i)\) the equation becomes
\[
 w_i+k_0/w_i=(1+k_0)D_i,\qquad D_i=1+d_i/h_i .
\]

Take any \(k_0\ne0,1\) and any solutions. They are distinct, finite and nonzero. None equals \(1,k_0\) since \(D_i\ne1\). Hence the \(t_i\) are also distinct, finite and nonzero.

Use the first elliptic double with coefficients
\[
 u=\lambda k_0/(1+k_0),\qquad v=\lambda/(1+k_0).
\]
Choose its scaled Lattès map after \(A\) sending \(A(x_i)\) to \(t_i\). For the second elliptic double use the prescribed coefficients at zero and infinity. After \(R\) use its scaled Lattès map sending \(w_i\) to \(y_i\), and \(k_0,1\) to \(1\).

Both scaled Lattès maps preserve the logarithmic differential. Thus the composite has the specified jets. The second map including \(R\) is unramified at the first branch values \(0,\infty\), sends both to one, and has derivatives \((1+k_0)/k_0,1+k_0\) there in the respective local parameters. This transforms both first coefficients to \(\lambda\). Every remaining ramified sheet comes from the second elliptic map and has the prescribed extension over zero or infinity. The two multipliers give the degree assertion.

## First jets in characteristic three

For \(a\ne0\) use the elliptic quotient \(\pi:E\to\mathbf P^1\) given by \(s^3-s=a x^2+b x\), with origin over infinity. The only branch point is infinity, with different exponent six. The form \(dx\) therefore pulls back to an invariant differential without zeros. For \(M\equiv1\bmod3\), the induced Lattès map has derivative identically one. Its ramified sheets have exactly the given cubic extension at infinity by étaleness of multiplication and the stabilizer formula.

**Translations alone suffice.** For distinct finite \(z_i\) use \(z_i(t)=t+z_i\). The cubic fields given by \(s_i^3-s_i=a(t+z_i)^2+b(t+z_i)\) are pairwise distinct. Every nontrivial \(\mathbf F_3\)-linear combination of two of the right sides has a pole of order one or two. The parameter criterion applies with \(M\equiv1\bmod3\).

**Two steps.** Use a projectivity \(A\) making all inputs finite, with the prescribed derivatives \(d_i\) in these new input coordinates pairwise distinct. Moving the pole of \(A\) achieves this, since in a coordinate with finite inputs the derivatives change by a common scalar times \((x_i-\operatorname{pole}(A))^2\). Take the first elliptic quotient with coefficients \(a_0,b_0\). By translation interpolation send the new inputs to \(w_i\) with \(-1/w_i^2=d_i\). Invert the coordinate. For the second quotient use \(a_\infty,b_\infty\) and send \(1/w_i\) to the desired outputs and zero to zero, again by translation interpolation.

The first branch value now maps unramifiedly to zero. In the parameter \(u\) reciprocal to the first output, the final output is \(u+O(u^3)\) since the second map has derivative identically one. Thus both polar coefficients at zero are unchanged. All other ramification comes from the second quotient, and the derivative of the inversion gives exactly the prescribed first jets.
