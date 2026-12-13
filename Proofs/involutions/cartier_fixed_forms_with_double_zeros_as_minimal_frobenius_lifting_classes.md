# Proof by the divided differential and the degree of a polar divisor

[Statement](../../Theorems/involutions/cartier_fixed_forms_with_double_zeros_as_minimal_frobenius_lifting_classes.md). We recall the lifting calculation to check it in characteristic two. Smooth lifts exist since curves have no second tangent cohomology. They form a torsor under \(H^1(T)\). Local semilinear Frobenius lifts on a given lift differ, after division by two, by sections of \(T^2\). Their differences define \(\delta\), which changes by \(F^*v\) when the lift changes by \(v\in H^1(T)\). Indeed a change of gluing by \(1+2v\) changes the coordinate discrepancy by twice the square of the coefficient of \(v\), since derivations kill squares. This is the [local lifting calculation](../actions/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md) without a core hypothesis.

In a lifted coordinate \(z\) the map \(z\mapsto z^2+2u\) has divided differential \(z\,dz+du\) in the horizontal frame of \(T^2\). The divided differentials differ by differentiation of the discrepancy coefficients. Use
\[
      0\longrightarrow T\longrightarrow F_* T^2
                    \xrightarrow{d} T\theta\longrightarrow0,
\]
where the last term uses locally exact forms and the canonical theta characteristic. Its negative degree proves injectivity on first cohomology for the first arrow.

## Minimal support

If \(\delta\) is represented by simple principal parts, the Frobenius lifts admit a rational choice with just those parts relative to regular local lifts, by the principal-parts sequence. The divided differential is then a rational section of \(K^{-1}\) with coefficient of derivative one, and exactly double poles at those points. This gives \(2n\ge2b\). In equality the reciprocal \(h\) is regular with just double zeros. Its coefficient \(H\) satisfies \(H'=H^2\), precisely Cartier fixedness.

Conversely \(1/h\) has coefficient of derivative one. Subtract regular local divided differentials. The differences have coefficients of derivative zero, hence locally exact as differentials in horizontal frames. Local primitives have the simple parts in the statement since the pole coefficient is \(1/a_P\) and there is no simple term. In Čech terms this says that the boundary of the simple parts and the original \(\delta\) have equal images in \(H^1(T\theta)\). Their difference therefore comes from a unique change of lift. This proves both existence and uniqueness. Two distinct lists of at most \(b\) simple parts cannot give the same class since \(\deg T^2=-4b\).

The construction pulls back by formal étaleness. On a fixed span, agreement of the two induced marked source lifts is equivalent to lifting the maps by invariance of finite étale covers over nilpotent thickenings. Equal inverse images of the reduced zeros give proportional forms and hence equal forms by fixedness.

## Four lifts

By injectivity and additivity of Frobenius on tangent classes, an affine four-term relation holds exactly when the four lists of parts add to a rational section of \(T^2\). If they cancel pointwise then \(\sum 1/h_i\) is regular and hence zero. Indeed these vector fields have no simple terms and their double coefficients are those same scalars. The converse is identical.

Otherwise the pole bound \(4b\) forces disjoint sets and a section \(v\) with pole divisor exactly their union, without zeros. Now \(v^2\prod h_i\) is a nonzero constant. Differentiating coefficients gives \(\sum h_i=0\) by fixedness. Conversely this sum makes \(Q=\prod h_i\) a square. Its inverse square root matches the four lists up to a single scalar exactly when the local ratios in the statement are constant.

Write \(U=(h_1+h_2)(h_1+h_3)(h_2+h_3)\). At a zero of \(h_i\) it evaluates to the product of the other three, and \((d\sqrt Q)^2\) has coefficient \(a_{i,P}\) times the coefficient of \(U\). Thus the ratio test is proportionality there. Both cubic differentials have coefficient derivative zero, the second by summing the three logarithmic derivatives of its factors. Agreement at the \(4b\) points implies agreement to order at least two, and \(8b>6b\) proves the global identity. Finally the reciprocal sum cannot vanish in the disjoint case by its poles.
