# Lifting a square by correcting in a positive line

Write \(G=\bigwedge^2_0 B\otimes H^{-1}\). We freely pass to connected finite étale covers, pulling up all existing data. For any bundle filtered by positive lines we can achieve global generation and kill pullback on first cohomology. Induct on the filtration using the [positive line theorem](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), first generating the quotient and then killing the obstructions to lifting its generators. We use both conclusions also for interpolation with a specified kernel.

## The two flags

A Lagrangian plane \(E\subset B\) corresponds by its determinant to the isotropic line \(L\subset G\). For a line \(P\subset B\) let
\[
             U_P=(P\wedge P^\perp)H^{-1}\subset G .
\]
This is a maximal isotropic plane with determinant \(P^2\). It contains \(L\) exactly when \(P\subset E\). These correspondences work in families. Indeed isotropy of a bivector is decomposability and contraction zero means its plane is Lagrangian. Two independent orthogonal such bivectors have planes intersecting in a line \(P\), recovering \(U_P\). In particular a trivial isotropic plane gives \(P^2=\mathcal O\). If its recovered line is nontrivial, first trivialize \(P\) by an étale double for the equivalence in the statement.

For an incident flag we have
\[
 L^\perp/L=\operatorname{Sym}^2 E\otimes L^{-1},\qquad
 U_P/L=P^2 L^{-1},\qquad U_P^\perp/L=(P\cdot E)L^{-1}.
\]
Indeed \(B/E=E^\vee H^2=EH L^{-1}\). Modulo \(\bigwedge^2 E\) the mixed bivectors give \(E\otimes E\otimes L^{-1}\) after twisting, and contraction removes the alternating part. The form becomes the binary discriminant up to a unit. The last two assertions follow by using a basis starting with \(P\).

## Choosing the first section

Put \(l=\deg L\). Choose a line \(P\) with \(l/2<\deg P<l\), first increasing degrees by a finite étale cover if needed. The bundle \(EP^{-1}\) has a positive filtration. After generation a general section gives a subbundle \(P\subset E\), since a zero costs two conditions at a varying point. For each specified rank test choose \(P\) to have nonzero image everywhere, avoiding just one direction at each exceptional fibre. The same avoidance works after Frobenius since the field is perfect.

Put \(U=U_P\). It is filtered by \(L\) and \(P^2L^{-1}\), both positive. Also \(U^\perp P^{-1}\) is filtered by \(LP^{-1}\) and \(EL^{-1}\), so has a positive line filtration. Generate \(U\) and choose a nowhere-zero section \(a\) whose image in \(P^2L^{-1}\) has divisor \(D\) avoiding the exceptional fibres. Let \(E_a\) be the Lagrangian corresponding to \(\mathcal Oa\), so \(\det E_a=H\) and \(P\subset E_a\). It agrees with \(E\) on the nonempty \(D\). Its own rank tests thus have generic rank two and all exceptional fibres outside \(D\).

Use the same flag identities with \(\mathcal Oa\) in place of \(L\). The problem is now to lift \(\omega^2\) through
\[
                a^\perp\longrightarrow\operatorname{Sym}^2 E_a
\]
with kernel \(\mathcal Oa\). Put \(S=P(-D)\), of positive degree \(l-\deg P\). Every square \(\xi^2\) for \(\xi\in H^0(S)\) already lifts through \(L\subset U\), since the image of \(L\) in \(U/\mathcal Oa=P^2\) is \(P^2(-D)\).

## The mixed term

Choose an effective \(J\ge D\) with \(\deg D<\deg J<\deg P\), clearing the strict margin by another cover if necessary. Put \(R=P(-J)\). Construct a map
\[
                  \eta:R\longrightarrow U^\perp
\]
whose restriction to \(J\) generates the line of \(a\) there. This is possible on a level by interpolation with kernel \(U^\perp P^{-1}\). Its image modulo \(a\) in \(P\cdot E_a\) vanishes along \(J\), hence gives a section \(v\) of \(E_a\) by division. Varying \(\eta\) by sections of the generated kernel varies \(v\) freely in every fibre. Take \(v\) nowhere zero and generically independent of \(P\). Then \(\eta\) is a subbundle inclusion, also at \(J\) by construction.

Inside \(a^\perp\) let \(C\) be the inverse image of the line \(S\cdot v\), using the inclusion \(S\subset P\). More precisely take the pullback extension along \(S\xrightarrow{\cdot v}\operatorname{Sym}^2 E_a\), so \(C\) is an extension of \(S\) by \(\mathcal Oa\). It contains \(R\) via \(\eta\) since \(J\ge D\). This line is saturated since \(\eta\) is nonzero in every fibre of \(U^\perp\). Both \(R\) and \(C/R\) have positive degree by the strict inequalities.

Local lifts of \(v^2+2\xi v\), allowing \(\xi\) to vary locally in \(S\), form a torsor under \(C\). Kill its class in \(H^1(C)\) and generate \(C\) on a further level. Thus such a lift exists globally and the section \(\xi\) can be varied freely in any single fibre of \(S\). Add the previous lift of \(\xi^2\) to obtain a global section \(b\) projecting to \((v+\xi)^2\).

Take \(\omega=v+\xi\). It is nonzero along \(D\), and elsewhere can vanish only at the finitely many points where \(v\) belongs to \(P\). Avoid cancellation there. Also avoid zero images at the exceptional fibres of \(E_a\), since \(P\) has nonzero image and these fibres are outside \(D\). These are finitely many proper conditions on the space of corrections. Now \(a,b\) span \(U_{\mathcal O\omega}\) in every fibre by the flag identities. This plane is \((\omega^\perp/\mathcal O\omega)H^{-1}\), giving the assertion.
