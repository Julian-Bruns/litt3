# Recovering étale maps from the common part of first cohomology

Let \(f:C\to X,\ g:C\to Y\) be finite separable maps of smooth projective connected curves over an algebraically closed field, with \(b_X=g_X-1,\ b_Y=g_Y-1>0\). Use compatible geometric points and \(\Pi_T=\pi_1(T)\). Write \(H(T)=H^1_{\mathrm{et}}(T,\mathbf Q_\ell)\) for any prime invertible in the field. Define
\[
  I=f^*H(X)\cap g^*H(Y),\qquad
  A=\frac{(\dim I-2)_+}{2\max(b_X,b_Y)} .
\]
This compares continuous characters of the projective fundamental groups. The subtraction discards the contribution possible from an elliptic quotient.

## A test on one span

Let \(D\) be the normalization of the joint image in \(X\times Y\). Write \(X_0,Y_0\) for the largest connected étale intermediate covers in \(D/X,D/Y\), respectively. The following are equivalent.

1. \(D\to X,Y\) are both étale. Equivalently the two maps from \(C\) factor together through a genuine common étale cover.
2. \(\ker f_*=\ker g_*\) on \(\Pi_C\). Equivalently the joint image is the graph of an isomorphism between open subgroups.
3. For the maps from \(D\) to \(X_0,Y_0\) we have \(A>1/2\).
4. After some connected finite étale changes of \(X,Y\), on some component of the simultaneous pullback, \(A>1/2\).

In this case \(X_0,Y_0\) are both equal to \(D\), and \(A=1\) there. The test is finite on a given algebraic span. Over \(\overline{\mathbf F}_p\) one can just normalize the joint image and check differents. This does not decide existence when the maps may vary.

There is a **one-sided version**. Testing just étaleness of \(D\to X\) amounts to \(\ker f_*\subseteq\ker g_*\). In the numerical tests replace \(\max(b_X,b_Y)\) by \(b_Y\), using the new genus after a change of endpoint. Above the same cutoff the characters from the second curve all come from the first.

## Bounds on every refinement

Write \(d_X=[k(D):k(X)]\), and analogously for \(d_Y\). Then
\[
       A\ \le
       \frac{\big(\operatorname{Tr}(P_f P_g)/2-1\big)_+}{\max(b_X,b_Y)}
       \ \le\ \frac{1}{\max(d_X,d_Y)},
\]
where \(P_f=f^*f_*/\deg f,\ P_g=g^*g_*/\deg g\) on \(H(C)\) use cohomological trace. More precisely, for \(\delta\) the length lost in normalizing the joint image,
\[
 \operatorname{Tr}(P_fP_g)/2
       = 1+\frac{d_X b_X+d_Y b_Y-b_D-\delta}{d_Xd_Y}.
\]
For the one-sided test divide instead by \(b_Y\) and use the upper bound \(1/d_X\). Thus even the larger trace expression can replace \(A\) in the test. The common space \(I\) itself is the pullback of \(H\) of the common quotient with field \(k(X)\cap k(Y)\), taken as zero if this field is constant.

After arbitrary connected finite étale changes of the endpoints, take **any** component. The bounds hold with the new joint degrees, which are multiples of \(\deg(D/X_0),\deg(D/Y_0)\), respectively. In particular any local index \(e\) on either leg of \(D\) bounds both scores by \(1/e\) on every such component. Further finite separable refinements of the source do not change the scores.

If the two-sided test fails, **both scores tend uniformly to zero** as the endpoint covers shrink to cofinal open subgroups. For any requested bound one sufficiently deep pair of finite étale levels works on all further levels. If it passes, one can instead attain one above every pair of levels by choosing compatible refinements.

## Keeping one map and replacing the other

Let \(T\to X\) be the largest étale intermediate cover of **\(C/X\)**. There exists a finite separable replacement \(h:C\to Y\) making the joint normalization with \(f\) an étale span exactly when \(T\) admits an étale map to \(Y\). Every such replacement comes by composition from \(T\). If \(\deg(f)b_X=\deg(g)b_Y\), all replacements have the original degree over \(Y\) and different divisor \(\operatorname{Diff}(f)\).

This is also a finite test on the supplied data. If a solution of first degree at most \(m\) exists, every comparison starting over the intersection of all index-at-most-\(m\) subgroups of \(\Pi_X\) allows this replacement. The bound \(m\) is an input. Failure on such a level excludes degrees through that bound. It gives no upper bound for a solution.

[Finite characters with an explicit modulus](../jacobians/finite_character_agreement_and_the_degree_of_a_separable_comparison.md) · [Proof](../../Proofs/quotient_geometry/recovering_etale_maps_from_the_common_part_of_first_cohomology.md) · [Application to arbitrarily small ramification](arbitrarily_small_relative_different_from_two_branch_values.md#comparison-with-a-known-solution)
