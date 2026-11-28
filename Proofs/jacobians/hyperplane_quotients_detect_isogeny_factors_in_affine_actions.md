# Affine Jacobian factors from one hyperplane

For a subgroup \(G\le E\), let \(e_G=|G|^{-1}\sum_{g\in G}g\) in the rational group algebra. On the Jacobian its image is the pullback of the quotient Jacobian up to isogeny, by the trace-pullback identities, also for wild quotients. The idempotents \(e_H-e_E\) for hyperplanes \(H\) are pairwise orthogonal and sum to \(1-e_E\). Indeed a nontrivial character of \(E\) has exactly one hyperplane as its kernel. These idempotents and \(e_E\) give the stated isogeny. The transitive normalizer identifies the hyperplane quotients geometrically. The equal-weight descent conclusion is [the equal-weight lemma](../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md).

## One odd translation character

Use the [explicit affine level](../../Theorems/quotient_geometry/local_actions/minimal_affine_equivariant_roquette_covers.md) with
\[
Y^{2(q-1)}=K(s-1)^{q-1}(s-3)/s,\qquad x^q-x=Y^2F(s)^2.
\]
On \(C\) use \(L=\sum_{i=0}^{a-1}x^{5^i}\) in place of \(x\). Its Artin–Schreier equation is \(L^5-L=Y^2F(s)^2\) and the remaining translation group is \(\mathbf F_5\). The equations, involution \(Y\mapsto-Y\) and this group descend to \(\mathbb F_5\). The subgroup \(\mu_8\) acts by \(Y\mapsto \xi Y,\ L\mapsto\xi^2 L\), defined over \(\mathbb F_{25}\). It conjugates the four nontrivial translation characters transitively and commutes with Frobenius over that field.

In the odd cohomology, the trivial translation character is \(H^1(U)\), as \(U/\iota\) is rational. The other four eigenspaces have identical Frobenius polynomials. This gives the fourth-power identity. The ratio is a monic rational polynomial with algebraic-integer roots by the cohomology splitting. A monic fourth root is unique and rational by comparing its coefficients from the leading term. The roots being algebraic integers then give \(P_q\in\mathbb Z[T]\).

The genus of \(C\) is \(11q-33\) by the [partial inertia calculation](../../Theorems/quotient_geometry/local_actions/differential_filtration_for_partial_translation_inertia.md). In the quotient by \(\iota\), the same \(q-4\) wild branch points have break one in place of two, and the base \(U/\iota\) is rational. Wild inertia fixed points remain distinct because each is fixed by \(\iota\). The resulting genus is \(4q-20\). Since \(g(U)=q-1\), the dimension of each of the four odd nontrivial spaces is \((2(11q-33)-2(4q-20)-2(q-1))/4=3q-6\).

The five-rank of \(C\) is \(9q-25\), and its two removed factors are ordinary of genera \(4q-20\) and \(q-1\). This leaves \(4(q-1)\) slope-zero eigenvalues across the four equal nontrivial odd factors, hence \(q-1\) on each one. Duality gives \(q-1\) slope-one eigenvalues as well. Thus at \(q=125\) exactly \(121\) eigenvalues lie strictly between these two slopes. After removing the old root at slope one-half, the degree of any additional cyclotomic factor of the normalized polynomial is at most \(120\).

Both \(C/\iota\) and \(U\) are ordinary by the cited affine level and partial inertia calculations. Among weight-one eigenvalues over \(\mathbb F_{25}\), the ones belonging to geometric supersingular factors are exactly \(5\) times roots of unity. This follows from the Weil eigenvalue description of geometric isogeny factors by taking a finite extension making the supersingular eigenvalue scalar. Thus the number of such eigenvalues in the fourth power is twice the supersingular dimension. The quotient \(R_q/H=R_5\) comes from \(L\) and \(y\). Its \(H^1\) splits into the four one-dimensional nontrivial translation characters, since the scalar normalizer conjugates them and the translation quotient is rational. Over \(\mathbb F_{25}\) the only points on \(R_5\) are its six Weierstrass points, as each nonzero trace-zero value of \(L^5-L\) is a nonsquare. Hence all four Frobenius eigenvalues on it are \(5\). Applying the hyperplane formula shows that absence of any extra such eigenvalue forces equal supersingular dimension with \(R_q\). A descended étale map on \(R_{125}\) is excluded by the [Cartier zero-order test](../../Theorems/quotient_geometry/cartier_zero_orders_recognize_roquette_branch_points.md).

## Trace sum and cancellation at branch points

Put \(Z=Y^2/(s-1)\). Then \(U/\iota=\mathbf P^1_Z\), \(Z^{q-1}=K(s-3)/s\), and \(U\) is the double cover \(Y^2=b=Z(s-1)\). The curve \(C/\iota\) is the normalization of the \(\mathbb F_5\)-translation cover of this line with right-hand side \(bF(s)^2\). The curve \(C\) is its normalized base change to \(U\). At every point of this line where \(b\) has odd order, every point of \(C/\iota\) over it has odd ramification index, either one or five. The double cover is then totally ramified above all those points and has the same residue fields. There is no point-count difference contributed by them. In particular this handles \(Z=\infty\) and all \(Z^{q-1}=K\), where \(b\) has a simple pole. At all remaining \(Z\) the Artin–Schreier right-hand side is regular. If \(b=0\), the quadratic field has one point above \(Z\) in either count; the zeros from \(Z=0\) or \(s=1\) are simple. For the other finite points, the difference in the number of quadratic lifts and the base count multiplies the Artin–Schreier count by \(\chi_2(b)\). The latter count is five if the trace vanishes and zero otherwise. Subtract the \(U-\mathbf P^1\) difference and negate the result, since it is a difference of point counts. The fourth-power identity divides it by four to give the trace formula.

For the reduced right-hand side, replace \(L\) by \(L-K^{-1/5}Z^{q/5}s\). The subtracted fifth power is \(K^{-1}Z^q s^5=Z(s-3)s^4\). Direct expansion in characteristic five gives
\[
 (s-1)(s^2-s+1)^2-(s-3)s^4=3s-1 .
\]
This yields \(A\) and leaves finite-field traces unchanged wherever the functions are regular. The denominator \(K-Z^{q-1}\) is squarefree. At infinity the term with \(s\) is regular and \(-Z\) has a simple pole. Thus the reduced equation has only simple poles. In the degree-\(21\) control \(A=-Z\).

## Tame projections on both quotient curves

Put \(h=q/5\), \(D_0=K-Z^{q-1}\). At a root of \(D_0\), cancellation in \(A\) occurs exactly when \(Z^{h-1}=2K\). Taking fifth powers and using \(Z^{q-1}=K\) gives \(Z^4=3\). Conversely all four such roots satisfy \(Z^{q-1}=K\) and the cancellation equation, since \(3=2^{-1}\) in the ground field. All other finite poles and the pole at infinity are simple. Hence \(A:\mathbf P^1_Z\to\mathbf P^1\) has degree \(q-4\).

The derivative has the identity
\[
 M:=Z^2D_0^2\,\frac{dA}{dZ}
 =3K^2 Z^2+4K Z^{q+1}-Z^{2q}-3Z^{q+h},
 \qquad M'=KZ D_0 .
\]
Its zeros away from \(Z D_0=0\) are simple. At the canceled roots the numerator \(M\) vanishes to exactly order two since \(M'\) has a simple zero, so \(A\) is unramified there. At zero \(A'\) has value \(3\), and at the retained poles \(A\) is unramified because the poles are simple. This proves that every ramification index of \(A\) is two. On \(C/\iota\), the \(L'\)-projection is obtained by base change along \(L'^5-L'\). The base change is étale at finite \(L'\), and \(A\) is unramified over infinity. Thus the projection has the same possible indices.

The zeros and poles of \(b\) are disjoint from the ramification of \(A\). For zero, infinity and the roots of \(D_0\) this has already been checked. The other zeros of \(b\) have \(Z^{q-1}=3K\). The derivative numerator there could vanish only if \(Z^{h-1}=4K\), which gives \(Z^4=2\) on taking fifth powers. Then \(Z^{q-1}=K^{-1}\), incompatible with \(Z^{q-1}=3K\) since \(K^2=4\) for odd \(a\). Therefore the ramified double cover \(C\to C/\iota\) introduces an index two only over points where \(C/\iota\to\mathbf P^1_{L'}\) has index one. This proves the asserted bound also for \(C\).

The same argument for the trace sum applies to the explicit model for \(q=5\). Here \(C=D\) and \(K=3\). The [degree-\((4q+1)\) construction](../quotient_geometry/local_actions/minimal_affine_equivariant_roquette_covers.md#the-unique-map-at-equality) then coincides with this model: the same finite zero indices apply, and \(3Y^2/s\) in the shifted Artin–Schreier equation is regular at the pole \(s=\infty\), since \(s\) has pole order two. The normalized field has an étale map of degree \(21\) to \(R_5\). The only wild point of \(C\to U\) is the full fixed point. Passing to the involution quotient gives one break-one point, so \(C/\iota\) is rational. This recovers \(3q-6=9\) in the control and its étale \(R_5\) contributes the only supersingular root by the ordinary-complement calculation for a single wild point.

## Normalized Frobenius over the prime field

Use the additive character \(t\mapsto\zeta^t\) with \(\zeta=\exp(2\pi i/5)\), and write \(\rho=\zeta+\zeta^{-1}-\zeta^2-\zeta^{-2}=\sqrt5\). In the point count of the odd character, the finite point \(Z\) contributes the quadratic sign \(\chi_2(b)\) and the additive phase \(\zeta^{\operatorname{Tr}(A)}\). This follows by taking the additive character projection on the translation torsor and the minus projection on the quadratic torsor. The choice of inverse character gives the same sum, because \(\mu_4\), defined over \(\mathbf F_5\), conjugates the character to its inverse. At a quadratic branch point the minus projection is zero, also when the Artin–Schreier torsor ramifies there, by the odd indices used in the point-count argument. Consequently the \(j\)-th power sum of \(\mathbf F_5\)-Frobenius in the one character is
\[
 \sum_{t\in\mathbf F_5} d_t\zeta^t,\qquad
 d_t=-\sum_{\substack{Z\in\mathbf F_{5^j},\ Z^{q-1}\ne K\\ \operatorname{Tr}(A)=t}}\chi_2(b).
\]
The action of \(\xi\in\mu_8\) of order eight conjugates a character to its square-class opposite and intertwines prime-field Frobenius with its negative on odd cohomology, since \(\xi^5=-\xi\) and \(-1\) acts as \(\iota\). Thus the generator \(\zeta\mapsto\zeta^2\) of \(\operatorname{Gal}(\mathbb Q(\zeta)/\mathbb Q)\) negates the eigenvalues as a multiset while also negating \(\rho\). The eigenvalues divided by \(\rho\) give a rational polynomial, with denominators at most powers of five since the unnormalized roots are algebraic integers. Duality and the \(\mu_4\) action identify the original eigenvalues with \(5/\alpha\), proving inversion symmetry after normalization. On \(R_5\) the one-dimensional character has trace \(-\sum_{y\in\mathbf F_5}\zeta^{y^2}=-\rho\), giving the normalized eigenvalue \(-1\).

The [replay](affine_spectrum/affine_roquette_residual_frobenius_traces.py) checks the reduced equation pointwise and calculates the two histogram symmetries \(d_1=d_4\) and \(d_2=d_3\). For even \(j\) the normalized power sum is \((d_0-d_1)/5^{j/2}\), using \(d_1=d_2\). For odd \(j\) it is \((d_1-d_2)/(2\cdot5^{(j-1)/2})\), using \(2d_0=d_1+d_2\). The first four sums in the [degree-21 control](affine_spectrum/degree_621_frobenius_determinant.md) are \(-1,-3/5,19/5,13/5\). Remove the known root \(-1\); the remaining polynomial has even degree eight, reciprocal pairs and no roots \(\pm1\) by the ordinary complement. Newton identities and reciprocity give
\[
 T^8+\tfrac45T^6-\tfrac85T^5-\tfrac2{25}T^4-\tfrac85T^3+\tfrac45T^2+1 .
\]
The first seven sums for [degree \(621\)](affine_spectrum/degree_621_frobenius_determinant.md) agree in the even exponents with the independent trace formula over \(\mathbf F_{25}\) after division by the indicated powers of five. They give initial coefficients for the cyclotomic test below.

## Parity of the supersingular gain

Write \(A=N/P\) with \(P\) monic. Its finite simple poles have polynomial \(P=(Z^{q-1}-K)/(Z^4-3)\). Put \(F=Z(Z^{q-1}-3K)(Z^4-3)\), so that \(b\) has square class \(PF\), as \(-1\) is square. The [finite ring Gauss sum](../../Theorems/jacobians/simple_pole_quadratic_additive_sums_have_resultant_signs.md) gives the constant term of the normalized characteristic polynomial as \(\chi_{\mathbf F_5}(\operatorname{Res}(P,NP'F))\).

At \(P(\gamma)=0\) put \(a_\gamma=N(\gamma)/P'(\gamma)\). Using \(\gamma^{q-1}=K\) in \(A\) gives
\[
 a_\gamma=3\gamma(3\gamma+K^{-1}\gamma^{q/5}),\qquad
 a_\gamma^5=4\gamma^6(\gamma^4-3).
\]
Thus the local quadratic sign of \(a_\gamma\) equals that of \(\gamma^4-3\). The local sign of \(NP'F\) equals that of \(a_\gamma F(\gamma)\), and hence that of \((K-1)\gamma\). The product over places is the ground-field quadratic character of \((K-1)^{q-5} P(0)\). Since \(P(0)=K/3\) and \(K\) is \(2\) or \(3\) for odd \(a\), this is a square. At \(q=5\) the pole product is empty and also gives sign \(+1\).

Together with inversion symmetry this makes the normalized polynomial reciprocal. Removing the inherited \(T+1\) gives an even-degree reciprocal polynomial of constant term \(+1\). Nonfixed roots of unity pair with their inverses, and the multiplicities at \(1\) and \(-1\) are each even in this even reciprocal polynomial. So any supersingular gain adds at least two eigenvalues to \(P_q\), at least four dimensions to the supersingular part of \(JC\), and at least \(4(q-1)/4=q-1\) dimensions on \(D\) by hyperplane transitivity. At \(q=125\) this is at least \(186\) dimensions including the old \(62\).

## A lift of the degree-242 projection and its integral frames

At \(q=125\), write \(A=N/D_0\) in reduced form with \(D_0\) monic of degree \(120\) and \(N\) of degree \(121\). Let \(d=121\). The critical-value polynomial obtained by eliminating \(Z\) between \(N'D_0-ND_0'\) and \(N-vD_0\) is squarefree of degree \(240\), with factor degrees \(8,18,18,20,176\). It is coprime to both \(v+v^5+v^{25}\) and \(v^4-3\). The [finite-field calculation](affine_spectrum/affine_roquette_tame_lift.py) takes this resultant and verifies these properties over \(\mathbf F_5\).

The \(125\) finite zeros of the original \(b\) are exactly \(Z\in\mathbf F_{125}\). They map under \(A\) to the trace-zero values, since there \(A(Z)=2Z+3Z^{25}\). The four canceled roots \(Z^4=3\), which are poles of \(b\) and finite for \(A\), have \(A\)-value \(3Z\) by the quotient of derivatives at the cancellation. Thus their image is in \(v^4-3=0\). The other poles of \(b\), including infinity, map to \(v=\infty\). All these sets avoid the branch values of \(A\).

Lift \(N,D_0\) coefficientwise to \(\mathbb Z_5\), keeping their degrees, leading coefficients units and \(D_0\) monic. Their resultant stays a unit, so they define a finite rational morphism over the ring. Its critical points and critical values lift as smooth reduced divisors, since the \(240\) critical points and their \(240\) values are respectively distinct after reduction. For the zeros of the lifted \(b\), take the monic factor \(B\) of
\[
 \widetilde N\widetilde D_0^{24}+\widetilde N^5\widetilde D_0^{20}+\widetilde N^{25}
\]
lifting \(Z^{125}-Z\). For the extra four poles take the monic factor \(S_0\) of \(\widetilde N^4-3\widetilde D_0^4\) lifting \(Z^4-3\). Both factors have coprime complements modulo five because the marked value polynomials are separable and their roots are unramified values of \(A\). The two Hensel factors determine
\[
 \widetilde b=-B/S,\qquad S=\widetilde D_0 S_0.
\]
The replay computes them to arbitrary specified precision. The [precision-four certificate](affine_spectrum/degree_621_frobenius_determinant.md) also records the critical-value factor degrees. This choice of lifts keeps all coincidences among the images of the marked zeros and poles: they lie above the same simple lifted roots of the two value polynomials or above infinity.

On the double cover \(Y^2=\widetilde b\), use \(w=SY\), with \(w^2=-BS\). Its projection to the \(Z\)-line has even and odd pushforwards \(\mathcal O\) and \(\mathcal O(-q)\), the latter with finite generator \(w\) and generator \(Z^{-q}w\) at infinity. Compose with the lift of \(A\), then base change by \(v=x^5-x\) where \(x=L'\). Above finite branch values the base change has five distinct residue roots and unit derivative, so the finite relative branch sections and their reduced inverse sections stay smooth. Over \(x=\infty\) the rational projection on the \(Z\)-line is unramified, with \(d\) distinct simple poles of \(A\). Each is a simple pole of \(\widetilde b\). Its order after base change is \(-5\) in the parameter \(1/x\); the normalized double cover is smooth there with odd local generator \(x^{-3}Y\), whose square has order one. Equivalently the base-changed odd sheaf acquires the twist \(\mathcal O(2)\) at infinity. This constructs the claimed lift with smooth reduced branch and inverse branch divisors.

To get integral bases over the two \(x\)-charts apply the [homogeneous complement formula](../../Theorems/quotient_geometry/rational_cover_frames_from_homogeneous_complements.md) to \(\mathcal O\) and \(\mathcal O(-q)\) on \(\mathbf P^1_Z\). Before the \(x\)-base change the two pushforwards are
\[
 \mathcal O\oplus\mathcal O(-1)^{d-1},
 \qquad \mathcal O(-2)^{d-3}\oplus\mathcal O(-3)^3 .
\]
In the finite \(v\)-chart the odd generators are \(w P_i/\widetilde D_0^2\) for the degree-\((d-4)\) monomials \(P_i\), and \(w Q_i/\widetilde D_0^3\) for three complementary homogeneous forms \(Q_i\) of degree \(2d-4\). The even generators are \(1\) and \(Q'_i/\widetilde D_0\) with \(Q'_i\) complementary to \(\widetilde N,\widetilde D_0\) in degree \(d\). All the complements are chosen by residue-field linear algebra. Pull back these finite generators along \(v=x^5-x\). In the infinity chart multiply the even nonconstant generators by \(x^{-5}\) and the two odd groups by \(x^{-8}\) and \(x^{-13}\), respectively. The factors account for the degree-five base change and the normalization twist. These two frames supply the geometric lift and integral lattices for a rigid-cohomology calculation along this projection. The following Frobenius calculation uses a rank-one projection instead. [Tuitman's point-counting setup](https://arxiv.org/abs/1412.7217).

## Certified middle slopes and residual orders at degree 621

Use the [rank-one calculation](../../Theorems/jacobians/rank_one_frobenius_reduction_for_simple_pole_sums.md) instead of the degree-\(242\) projection. The precision-12 matrix generated by the [rank-one replay](affine_spectrum/affine_roquette_rank_one_frobenius.py) contains \(369\) rows at absolute precision \(\pi^{12}\). The quartic congruences on the matrix entries give a rational normalized matrix of absolute precision at least \(5^2\). For the sign, the primitive fifth root used by the splitting function is congruent to \(1+\pi\) modulo \(\pi^2\). Its quadratic Gauss sum is congruent to \(-3\pi^2\) modulo \(\pi^3\) by expansion, so the choice \(\epsilon\pi^2\) with \(\epsilon\equiv2\bmod5\) agrees with the signed histogram normalization. Reversing the additive character leaves this Gauss sum unchanged.

For the pencil \(5^3(TI-\widetilde A)\) of an exact representative, the three constant pivot ranks are \(2,11,46\), giving \(1033\) stripped powers of five. Its exact determinant has Gauss valuation \(1045\). The residual linear pencil has \(12\) independent polynomial kernel vectors of degree at most one, certified by evaluation. Thus the [Gauss determinant criterion](../../Theorems/jacobians/gauss_determinants_from_truncated_frobenius_pencils.md) gives the primitive determinant modulo five. The [replay](affine_spectrum/degree_621_frobenius_determinant.md) gives normalized Gauss valuation \(1045-3\cdot369=-62\) and residual polynomial \(T^{124}(T+1)(T^{12}-1)^{10}\). The \(124\) negative ordinary normalized slopes already contribute \(-62\), so there is no other negative slope. Reciprocity gives no other positive slope. This leaves the \(121\) unit roots.

After removal of \(T+1\), any monic cyclotomic factor must divide the unit residual polynomial modulo five. The prime-to-five part of its order must divide \(12\). For an order \(5^e m\) with \(5\nmid m\), reduction raises the \(m\)-th cyclotomic factor to the power \(\varphi(5^e)\). Since the multiplicities left in the unit polynomial are ten, \(e\le1\). Finally [the \(-1\) pencil](affine_spectrum/degree_621_frobenius_determinant.md) has at least \(368\) certified pivots. Frobenius on a Jacobian over a finite field is semisimple on \(H^1\). The old root is therefore the only \(-1\) eigenvalue.

## Exclusion of the degree-621 source

The precision-20 matrix generated by the same replay, with weight cutoff 250, gives rational entrywise precision at least \(5^4\) by the quartic grading. The same constant pivot ranks and twelve polynomial kernel directions certify the primitive determinant modulo \(125\). After dividing out \(T+1\), monic division modulo \(125\) excludes orders \(5,10,15,20,30,60\), as recorded in the [determinant replay](affine_spectrum/degree_621_frobenius_determinant.md). The [precision-16 local pencils](affine_spectrum/degree_621_frobenius_determinant.md) have full certified rank at orders \(1,3,6,12\). The precision-12 pencil already bounds the multiplicity at \(-1\) by one. Both [fourth-root pencils](affine_spectrum/degree_621_frobenius_determinant.md) have full rank at precision 20. Each rank is certified by successive residue pivots and division on the remaining block, with each division strictly within the available precision.

This exhausts the possible orders. The source has precisely the inherited \(62\) supersingular Jacobian dimensions, so every separating Bolza map descends to Roquette by the weight argument above. An étale descended map would contradict the Cartier zero-order test.
