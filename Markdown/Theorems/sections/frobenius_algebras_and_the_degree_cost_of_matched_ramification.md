# Frobenius algebras and the degree cost of matched ramification

Work over an algebraically closed field of characteristic \(p>0\) with smooth projective connected curves. Fix \(q=p^e>1\). For a finite separable map \(f:C\to X\) use the subalgebra
\[
 \mathcal A_q(f)=\mathcal O_C^q[f^{-1}\mathcal O_X]\subset\mathcal O_C.
\]
This is the image of the pullback of the algebra of the \(e\)-fold relative Frobenius of \(X\) to \(C^{(e)}\), identifying the topological spaces under Frobenius. Locally after completion it is \(k[[t^q]][x(t)]\), where \(x\) is a target parameter and \(t\) a source parameter. The inclusion keeps track of regular coefficients in expansions in \(1,x,\ldots,x^{q-1}\).

## Measuring partial agreement

For \(X\xleftarrow{f}C\xrightarrow{h}Y\) with both legs finite separable, put \(A=\mathcal A_q(f)\), \(B=\mathcal A_q(h)\), and let \(AB\) denote the span of their products. Use total lengths over the twist. Measure the extra functions needed to adjoin \(B\) to \(A\) by
\[
           \lambda_f(q)=\ell(AB/A),\qquad
           \Delta_f(q)=\ell((A+B)/A).
\]
These lengths multiply by the degree of any finite separable source refinement. For the next formulas take the **joint normalization** as source, and use degrees \(d_X,d_Y\), \(a_X=d_X(g_X-1),\ a_Y=d_Y(g_Y-1)\) and \(R_f=g_C-1-a_X=\deg\operatorname{Diff}(f)/2\). Then
\[
\begin{gathered}
 \Delta_f(q)\ \le\ \lambda_f(q)\ \le\ (\max_P e_h(P))\,\Delta_f(q),\\
 (q-1)R_f-\lambda_f(q)=(q-1)R_h-\lambda_h(q)=c_q,\qquad
             0\le c_q\le d_Xd_Y+a_Y-R_f .
\end{gathered}
\]
Here \(c_q\) increases weakly, eventually equalling the sum over individual branches of the colengths of \(k[[x(t),y(t)]]\) in \(k[[t]]\), for endpoint parameters \(x,y\). This stabilization holds as soon as \(q\ge2(d_Xd_Y+a_Y-R_f)\). Consequently \(\lambda_f(q)/(q-1)\to R_f\), computing the [directed ramification mass](the_ramification_measure_and_a_hilbert_space_of_etale_fields.md) after division by the field scale. The analogous assertions hold on interchanging the legs.

Thus for a **fixed** pair, even \(\Delta_f(q)=o(q)\) along an unbounded sequence forces the first map on the joint normalization to be étale. At a single level \(q\), \(q>d_Xd_Y+a_Y+\lambda_f(q)\) suffices for this conclusion.

## Exact agreement

Equality \(A=B\) is equivalent to isomorphism of the two algebras pulled back from the targets over \(C^{(e)}\).

* It is invariant under finite separable source refinement in both directions and passes to every component of composition. Existence defines an equivalence relation on curves, unchanged by replacing an endpoint by an étale cover. Increasing \(e\) strengthens the condition.
* It forces equality of the different divisors, including wild exponents. For \(q=2\) this equality suffices. For a match, \(a_X=a_Y\), \(R=R_f=R_h\), and the bound reads \(qR_f\le d_Xd_Y+a_X\).

## Minimizing over all separable pairs

For hyperbolic \(X,Y\), minimize the following cost over **all** joint normalizations of separable pairs, with no matching requirement:
\[
  b_q(X,Y)=\min\left(d_Xd_Y+
        \max\{a_Y+\lambda_f(q),\,a_X+\lambda_h(q)\}\right).
\]
Each minimum is attained and is a problem of bounded degrees. For all sufficiently large \(q\) one fixed pair attains it and
\[
 b_q(X,Y)=qR_*+S_*,\qquad
 R_*=\min \max(R_f,R_h).
\]
Among pairs attaining \(R_*\), \(S_*\) is the smallest eventual value of
\[
     d_Xd_Y+a_X+a_Y-(g_C-1)-c_q .
\]
This nonnegative integer includes the intersections between distinct branches of the joint image. The primary cost \(R_*\) counts **absolute** different degrees divided by two.

Consequently a common étale cover exists exactly when \(b_q<q\) for some \(q\), equivalently when the costs stay bounded. Then they eventually equal the least \(d_Xd_Y+a_X\) for genuine étale spans. Otherwise \(b_q\ge q\) at every level. The same dichotomy holds if one restricts the minimization to exact matches. Thus degrees \(o(\sqrt q)\) for matches along an unbounded sequence would suffice. [Every finite level is attainable](matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md), but [known polynomial degree bounds](../pencils/cubic_degree_bound_for_frobenius_matching_via_projective_structures.md) fall short. The fixed-pair threshold does not bound the degrees of an optimal pair.

[Proof](../../Proofs/sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md)

## A vector bundle test

Assume \(X,Y\) hyperbolic. On the \(e\)-th Frobenius twist of \(X\) put
\[
 E_X=(F_X^e)_*\mathcal O_X,\qquad B_X=E_X/\mathcal O_{X^{(e)}},
\]
with \(F_X^e\) the relative \(q\)-Frobenius. Write \(E_f,B_f\) for the pullbacks along \(f^{(e)}\), and similarly for \(h\).

1. Without any degree balance,
\[
 \operatorname{Hom}(E_f,E_h)=
 \begin{cases}
 k\cdot\mathrm{incl}&\mathcal A_q(f)\subseteq\mathcal A_q(h),\\
 0&\text{otherwise}.
 \end{cases}
\]
Here the maps tested are merely linear maps of bundles.
2. For \(q\ge3\), equality of the algebras is equivalent to an isomorphism of the **projective bundles** of \(B_f,B_h\) over \(C^{(e)}\). In fact for balanced degrees \(d_X(g_X-1)=d_Y(g_Y-1)\), even a nonzero morphism \(B_f\to B_h\otimes L\) with \(\deg L=0\) suffices. Such a morphism forces \(L\) trivial and is scalar in the common generic fibre after trivialization. This gives a rank-two test at \(q=3\).

[Proof of the bundle test](../../Proofs/sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md#a-vector-bundle-test)

## Sharpness

For every \(q=p^e\) with \(e\ge2\) and \(q\ge8\), take the smooth projective models
\[
 X:\ w^p-w=z^{q-1},\qquad Y:\ v^p-v=z^{q-1}+z^{p-1}.
\]
On the normalization of the fibre product over \(z\), both maps have degree \(p\). Their Frobenius algebras agree at \(q\), yet both ramify. One has \(R=p(p-1)/2\) and **equality** \(d_Xd_Y+a_X=qR\). In characteristic two this gives a ramified pair exactly at the cutoff \(q\). The example concerns these maps, without ruling out other common sources.

[Proof of sharpness](../../Proofs/sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md#sharpness)
