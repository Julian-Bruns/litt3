# Decoding a single pole on an arbitrary abelian level

## The local word

Choose the uniformizer \(t\) at infinity with \(x=t^{-2}\) and \(y=t^{-q}(1-t^{2q-2})^{1/2}\) of leading coefficient one. Use its pullback at every point of \(D\). An actual étale second map, even when its abscissa exists only on a further cover, has \(\operatorname{div}dY=(q-3)D=\operatorname{div}dy\) downstairs. Indeed \(dy=-dx/(2y)\) is nonzero at every finite point and has its entire canonical divisor at infinity. Thus \(dY=c\,dy\) with one \(c\ne0\). Put \(s=q/p\). The difference \(Y-cy=v^p\) for a rational function \(v\) on \(C\).

Use the [local interpolation calculation](finite_phase_residue_criterion_for_roquette_covers.md) with the first two coefficients of \(dY\) equal to \(c,0\). At each mark the new square root of the abscissa is \(b/t+O(t)\), with \(b^{2-q}=c\). Writing \(A=b^q\) gives precisely
\[
 X=cA t^{-2}+O(1),\qquad A^{q-2}=c^{-q},\qquad
 v=(A-c)^{1/p}t^{-s}+O(t^s).
\]
Conversely these conditions on \(A,v\) give the prescribed local ordinate jet \(Y=A t^{-q}-ct^{q-2}/2+O(t^q)\), so the same calculation constructs a connected étale refinement with the required second map.

## Counting the possible words on any source

The leading-coefficient map on \(L_D\) is injective because its kernel consists of regular functions vanishing on \(D\). A nonzero function has poles of order \(s\) on its word's support and zeros of order at least \(s\) on the complement in \(D\). Comparing degrees gives the support bound. If the image contained \(\mathbf1\), the corresponding \(v\) would have \(v^p-y\) regular at every point, hence constant. Differentiation contradicts \(dy\ne0\).

For a second ordinate put \(u=c^{1/p}\) and \(U=(A_P^{1/p})_{P\in D}\) in the local calculation. Then
\[
 U-u\mathbf1\in\mathcal L_D,\qquad U_P^{q-2}=u^{-q}\quad(P\in D).
\]
Thus up to common scaling the entries of \(U\) lie in \(\mu_{q-2}\). Conversely write a word \(w\) with these entries as \(\lambda\mathbf1+\ell\), with \(\ell\in\mathcal L_D\) and \(\lambda\ne0\). Choose \(\rho\) with \(\rho^{2q-2}=\lambda^{-q}\), take \(v\) with leading word \(\rho\ell\), and set \(Y=(\rho\lambda)^p y+v^p\). These choices satisfy the local criterion. Different roots \(\rho\) scale \(Y\) by a constant whose square belongs to \(\mathbf F_q^\times\), a target coordinate change. Multiplying \(w\) by a common \(r\in\mu_{q-2}\) just replaces \(\rho\) by \(\rho/r\), since \(r^{2q-2}=r^q\). If the additive equation splits on \(C\), the choices of \(X\) differ by translations in \(\mathbf F_q\). Conversely a map supplies a root, and two representatives of the same embedded target field differ by an automorphism preserving infinity, so have proportional leading ordinate words. The Hurwitz argument above gives étaleness for any root on \(C\) itself.

Choose \(d+1\) independent coordinate evaluations on \(\mathcal L_D+k\mathbf1\). The evaluations determine a word uniquely and each takes at most \(q-2\) values. The free common scaling by \(\mu_{q-2}\) divides the bound by \(q-2\). Finally \(L_D\subset H^0(C,\mathcal O(sD))\) and contains no nonzero constant. The sharp example below has \(d=1\) and realizes all \(q-2\) directions.

## Residues and the improved count

For \(v\in L_D\), the differential \(x^{(q-2-s)/2}v\,dy\) has at most simple poles on \(D\), with residues proportional to the leading coefficients of \(v\) by one nonzero scalar. This gives the zero sum. For two actual maps use the [mixed residues](phase_moments_for_roquette_maps_with_a_common_pole_fibre.md). If \(p\mid N=|D|\), all phase multiplicities are multiples of \(p\), so \(N<2p\) permits only the constant direction. Otherwise normalize the differential. The words then lie in \(\mathbf1+\mathcal L_D\) with entries in \(\mu_{q-2}\), and their coordinatewise ratios have the identity multiplicity congruent to \(N\) and all others divisible by \(p\). Indeed the ratio is the \(p\)-th root of the ratio of leading ordinates, independent of the chosen common parameter. For Bolza, \(z_P^{-1}=z_P^5\), so summing the ratios gives exactly the asserted Hermitian products.

Suppose two maps with identical differentials have just the relative phases \(1,\zeta\). Write \(Y=y+v^p\). At a pole of \(v\) its leading coefficient is \(\zeta-1\), and \(X-x\) has principal part \((\zeta^p-1)t^{-2}\). Thus \(v^2\) minus a fixed multiple of \((X-x)^s\) is regular everywhere by the gap in the expansions. It is constant. Since \(s\) is an odd \(p\)-power, \(v^2\in k(C)^s\) implies \(v=h^s\). Hence for nonzero \(\mu\) and constant \(B\)
\[
       Y=y+h^q,\quad X=x+\mu h^2+B,\qquad
       2y=(\mu^q-1)h^q-\mu h^{2-q}+(B^q-B)h^{-q}.
\]
At a zero of \(h\) the last formula must give a pole of order \(q\). If \(B^q=B\) this is impossible since \(q-2\nmid q\). Otherwise the zero is simple, contradicting \(\mu\,dh=-h^{q-1}dy\) from differentiation. Thus distinct words use at least three relative phases.

No affine line contains three normalized words. Indeed if \(z,w,(1-a)z+aw\) were such words with \(a\ne0,1\), the polynomial
\[
           1-a^q+a^q T^2-(1-a+aT)^2
\]
would vanish on every entry of \(w/z\) since all phases satisfy \(T^q=T^2\). Its linear coefficient is nonzero. Project \(\mathbf1+\mathcal L_D\) isomorphically to \(d\) selected coordinates. For each assignment on the first \(d-1\) coordinates there are at most two choices on the last one. This proves the improved bound.

## Fixed points increase the phase-word distance

After normalizing the common differential, the difference of the ordinates is \(v^5\) with \(v\in L_D\). It is odd since both maps intertwine the involutions and target scalings commute with inversion. Hence \(v\) is odd and vanishes at every fixed point outside \(D\), in addition to vanishing at each point of \(D\) where the phase entries agree. For distinct maps, writing \(m\) for their distance, the pole degree of \(v\) is \(m\). The zero degree is at least \(N-m+r-r_D\), giving the bound. The congruence follows from the preceding residue argument.

For \(M\) words over the three phases the sum of ordered pairwise distances is at least \(M(M-1)\delta\). In each coordinate with symbol multiplicities \(m_1,m_2,m_3\), at most \(M^2-\sum_i m_i^2\le\lfloor2M^2/3\rfloor\) ordered pairs differ. Sum over \(N\) coordinates. Distinct normalized words give the map classes injectively.

## Stabilizing the divisor forces descent of the differential

Preserving the divisor means \(U\) acts by a scalar character on the line of \(\omega\). A \(p\)-group has no nontrivial character with values in \(k^\times\) in characteristic \(p\). Thus \(\omega\) is invariant and descends as a rational differential under the separable quotient. Its local order is \(|U|\) times the downstairs order plus the different exponent. In the pure break case this exponent is \((b+1)(|U|-1)\). For the fibre of an étale map to \(R_q\), the pulled-back \(dy\) has divisor \((q-3)D\). When \(b=2\), the order zero off \(D\) would give \(|U|\mid3\), impossible for a nontrivial group with \(p\ge5\). On \(D\) the congruence gives \(|U|\mid q\). For the application to a Bolza fibre use \(q=5\) here. At the common fixed point the translations have pure break two, since \(x\mapsto x+a\) acts by \(t\mapsto t(1+at^2)^{-1/2}\) in the pulled-back parameter.

## The global code

The Jacobian of \(R_q\) has scalar \(q^2\)-Frobenius \(\pm[q]\). Indeed every nonzero trace-zero value of \(x^q-x\) over \(\mathbf F_{q^2}\) has the same quadratic character, since \(\mathbf F_q^\times\) consists of squares. The point count attains one of the two Weil bounds, and Frobenius is semisimple on the Jacobian. In particular \(R_q\) has zero \(p\)-rank, so its abelian étale group \(G\) here has order prime to \(p\). Also multiplication by \(q\) takes the Abel curve \(P\mapsto[P-\infty]\) onto itself, since its negative is itself under the hyperelliptic involution.

Use the character decomposition \(v=\sum v_\chi\) of this function on \(C\). At the points of \(D\), a simply transitive \(G\)-set, each component has polar coefficient proportional to its character, followed by \(O(t^s)\). A zero coefficient makes the whole component regular and vanishing, so it is zero. There is no trivial component: its only possible pole would have odd order \(s<q\) at infinity on \(R_q\), whose pole semigroup is \(\langle2,q\rangle\).

Embed the character group in \(J_{R_q}\) by taking the class of the descended principal divisor of a rational eigenfunction. This is well-defined since equal characters have invariant ratio. It is injective since a principal divisor downstairs would make the eigenfunction an invariant times a constant. The hyperelliptic involution lifts to \(C\), interchanging opposite characters: it acts by inversion on the Jacobian and hence preserves the defining subgroup of torsion line bundles, by the Kummer classification of abelian covers. Choose the lift fixing one point above infinity, so it is an involution.

For each nonzero component, \(v_\chi\iota(v_\chi)\) belongs to \(k(x)\), has no finite poles and has expansion equal to a nonzero multiple of \(t^{-2s}\) plus \(O(1)\). It is \(a x^s+b\). Since \(s\) is a \(p\)-power it has only one finite zero on the rational line. The positive divisor of \(v_\chi\) descends to degree \(s\) supported on one hyperelliptic fibre \(P+\iota P\); its negative part descends to \(s\infty\). Thus \(\chi=r[P-\infty]\) after possibly exchanging \(P,\iota P\), with \(r\) positive odd and \(r\le s\). At a branch point this class is simply \([P-\infty]\).

The word \(U=A^{1/p}\) on \(G\) has Fourier support \(0\) and precisely those \(\chi\). Its nonzero values satisfy \(U^q=\kappa U^2\) for a single \(\kappa\ne0\). The left side is supported on \(0\) and the characters \(q\chi\), which again are single *odd* multiples of Abel points of weight at most \(s\).

We use the elementary uniqueness of reduced hyperelliptic divisors of degree at most \(g=(q-1)/2\): cancel conjugate pairs (including two copies of a branch point), replacing them by \(2\infty\). The remaining finite divisor is unique for its degree-zero class in this range. One proof uses the usual Mumford representation. Here \(2s\le g\) because \(p\ge5\). If any non-branch point occurs, choose an orientation \(P\) occurring and the largest positive \(r\) in that orientation. In \(U^2\) the frequency \(2r[P-\infty]\) has only the diagonal contribution from \(r[P-\infty]\). Indeed all sums have weight at most \(2s\); a reduced divisor \(2rP\) can only arise from that same orientation, and using a conjugate subtracts multiplicities. It cannot occur in \(U^q\) since its multiplicity is even. This contradiction leaves only branch points. Two different branch frequencies have a unique sum represented by two distinct points, also absent in \(U^q\); its coefficient is twice the product of two nonzero coefficients. At most one nontrivial character survives.

For its branch point \(b\), \(v_\chi^2\) descends to \(R_q\) with the same even leading term and bounded remainder at infinity. It equals \(a(x-b)^s\), by its zero divisor. Thus \(z=\sqrt{x-b}\) belongs to the given cover and \(v_\chi\) is proportional to \(z^s\). Here \(s\) is odd. This proves \(Y=c(y+\lambda z^q)\), including the possibility \(\lambda=0\).

## Realization and its exact price

At the two signs of \(z\) over infinity, \(z^q=\pm(t^{-q}+O(t^q))\). The leading coefficients of \(Y\) are \(c(1\pm\lambda)\). The local criterion gives precisely \(c^{2q-2}(1\pm\lambda)^{q-2}=1\). Their quotient gives \(((1+\lambda)/(1-\lambda))^{q-2}=1\) when the *same* \(t\) and the original ordinate \(y\) are used at both sheets.

If \(\lambda=0\), \(c^2\in\mathbf F_q^\times\), and the abscissas are \(c^2x+b'\) for \(b'\in\mathbf F_q\). Otherwise take the degree 2 cover \(T\) defined by \(z^2=x-b\). It has equation \(w^2=z^{2q-2}-1\) with \(w=y/z\). For every \(a\in\mathbf F_q^\times\), \(aY^2\) contains a nonzero term proportional to \(z^{q+1}w\). If \(aY^2=u^p-u\) then \(u\) has poles at most \(2s\) at each infinity of \(T\) and none elsewhere. The affine ring \(k[z,w]\) shows every such function is polynomial in \(z\), since \(2s<q-1\) and the two leading signs of \(w\) prevent simultaneous cancellation. This is impossible. The \(\mathbf F_p\)-characters of \(X^q-X=Y^2\) have Artin–Schreier classes \(aY^2\); thus its full group is \(\mathbf F_q^+\). It remains connected over the given prime-to-\(p\) extension of \(T\).

## One source for every direction, and loss of the core

Write \(k_0=c^2\). From \(r^q=r^2\) and \(\lambda=(r-1)/(r+1)\) we have \(\lambda^q=2\lambda/(1+\lambda^2)\) and \(k_0^q=k_0(1+\lambda^2)\). The denominator is nonzero: a root of unity of odd order cannot satisfy \(r^2=-1\). Hence \((k_0\lambda)^q=2k_0\lambda\). Substitution into the two displayed coordinates gives \(X^q-X=Y^2\) on the single curve \(2V^q-V=z^q y\). For \(\lambda\ne0\) the new \(X\) and \(z\) recover \(V\), so the preceding degree computation applies. The involution \((z,V)\mapsto(-z,-V)\) fixing \(x,y\) acts by inversion on the \(q\) translations of \(V\). This gives the whole Galois group. The two Roquette fields together recover \(z^q\) from \(Y,y\), hence \(z\) by separability, so jointly generate the source field.

For exhaustion on this nonabelian source itself, use \(t=1/z\) on \(T\), translating \(x\) to set \(b=0\). Let \(L\) consist of functions with no poles away from the infinity fibre and expansion \(a_Pt^{-s}+O(t^s)\) at each such point. The additive deck group \(P\) of \(S_q/T\) acts on \(L\). Its invariant subspace is just \(kz^s\): on \(T\) functions of polar bound \(s<q-1\) at both infinities are polynomials in \(z\), and the gap leaves only the top monomial. If \(L\) were larger, the \(p\)-group on \(L/kz^s\) would have a nonzero fixed vector. A representative would be \(f=z^s L_0(V)+F\) for \(F\in k(T)\): the differences of \(f/z^s\) are an additive function on the translations, interpolated by a linearized polynomial \(L_0\) of degree \(m\in\{1,p,\ldots,s\}\). If all differences vanished the representative would already be invariant. Since \(V\) is regular on the affine part and has leading terms \(\pm z^2/2\) at the two infinities, \(F\) has pole bound \(s+2m\le3s<q-1\) and is regular elsewhere; hence it too is polynomial in \(z\). It cannot cancel the two opposite leading terms of \(z^s L_0(V)\) at order \(s+2m>s\). Thus \(L=kz^s\). In the coordinate \(1/z\) the two leading signs of \(y\) are opposite but its constant and its degree-\((q-1)\) coefficients still vanish. The same local calculation puts \((Y-cy)^{1/p}\) in \(L\), proving exhaustion. Distinct \(\lambda\) give distinct embedded fields since an automorphism preserving the infinity point scales the ordinate.

The translations of \(V\) induce all translations of \(X\) by \(\mathbf F_q\) on the second field. A function common to the two Roquette fields must therefore belong to \(k(Y)\) and be invariant under the involution of \(T/R_q\). This involution sends \(U=y+\lambda z^q\) to \(U'=y-\lambda z^q\); both have the same two poles on \(T\), and \(dU=dU'=dy\ne0\).

If \(L=k(U)\cap k(T)^\iota\) is nonconstant, it contains a nonconstant polynomial in \(U\). Indeed \(L\) is rational by Lüroth and relatively closed under purely inseparable roots in \(k(U)\) by uniqueness of the root. In a finite Galois closure of \(k(T)/L\), the subgroup fixing \(k(U)\) and a lift of \(\iota\) generate the full group, by the definition of \(L\). Both preserve the entire set above the poles of \(U\). Consequently the point of \(L\) below infinity on the \(U\)-line has only infinity above it on that line. A coordinate of \(L\) with its pole there is a polynomial in \(U\).

Take such an invariant nonconstant polynomial \(F\) of least degree. Differentiation of \(F(U)=F(U')\) gives the same identity for \(F'\), which must therefore be constant. Its constant \(a\) is nonzero by minimality since a \(p\)-th root preserves the identity. Write \(F(u)=au+G(u)^p\). At either point of \(T\) with \(z=0\), the two arguments are regular and differ to order exactly \(q\). The difference of the two \(G\)-values vanishes to order at least \(q\), so its \(p\)-th power cannot cancel the linear difference. This contradiction proves corelessness. Any second clump would give disjoint nonempty matched sets after Boolean operations. Torsion of degree-zero divisor classes over the finite-field closure then gives nonconstant functions on the two endpoints with proportional pullbacks after taking powers, contradicting corelessness. In detail, use degree-zero multiples of the difference of the two weighted sets and the equality of their pulled divisors. Thus the matched singleton is unique.

Take all normalized joint images of iterates, allowing transposes and the diagonal. If this set were finite the [finite étale groupoid theorem](../../Theorems/towers/finite_correspondence_groupoid.md) would give an effective common orbifold quotient, hence a nonconstant common function on the original pair. The degrees are unbounded: the proper curve has finitely generated étale fundamental group, hence finitely many covers in bounded degree, and a fixed source has finitely many separating maps to a fixed hyperbolic target (the graphs in fixed degree form a finite-type scheme with zero tangent space). Every step preserves infinity. Equivalently in the maximal étale field, the orbit of the embedded Roquette field under these identifications and the deck group is infinite: a finite orbit would bound all the joint degrees. Pullback to any pre-existing common source keeps this field and its other map on the same tower.

For the clumpless example put the Galois legs of two such common covers toward the middle \(R_q\). Use a change of target coordinates so that the two middle singletons differ and their two defining Weierstrass pairs give different quadratic characters. Distinct pairs do give different classes, by uniqueness of reduced hyperelliptic divisors of degree two. The two middle extensions are linearly disjoint since each nontrivial quotient of the generalized dihedral group of odd kernel has its unique order-two quotient. In their connected full fibre product every pair of sheets above each middle point occurs. A matching of finite sets on the two outer endpoints would therefore descend to a matching on each side with the same middle set, which would have to be both distinct singletons. Joint normalization preserves the exclusion and only decreases degrees.
## A degree-twelve example with exactly two classes

The degree 2 approximate cover (not unramified) \(w^2=3v^4+1\) is smooth of genus one. The Artin–Schreier extension by \(z\) has two poles of order two on that curve, at \(v=0\), and splits locally at the two \(v\)-poles where its right side has positive order. It is connected and wild Hurwitz gives \(g(C)=13\). To check the equations, put \(u=v^4\). Then
\[
w^5-w=w v^4(1-v^4),\qquad
(3u+1)(1-u)^2=1+u+3u^3
\]
in characteristic five. Expanding \(y^2\) using these identities gives \(x^5-x=y^2\). The defining expression for \(y\) gives \((x+w)^5-(x+w)=(y+v^5)^2\).

Over \(v=0\) on the elliptic base the points have \(w=1,-1\), and \(w-w(P)\) has order four. Thus \(y\) has a simple pole at each, as does \(Y=y+v^5\). At a point over \(v=\infty\) take \(t=1/v\) and write \(w=\mu t^{-2}+O(t^2)\), with \(\mu^2=3\) and \(\mu^5=-\mu\). Then
\[
y=a_\mu t^{-5}-\frac{\mu}{2}t^3+O(t^7),\qquad
a_\mu=\frac{-\mu-1}{2}.
\]
The coefficient of \(t^{-5}\) for \(Y\) is \(a_\mu+1\). Both leading coefficients are nonzero, so the two ordinates have degree \(12\) on the elliptic base. Both maps from \(C\) have degree \(12\), comparing the degrees to the ordinate line, and are separating since \(dY=dy\ne0\). Hurwitz therefore forces both to be étale. Their common reduced fibre consists of the two points over \(v=0\) and the ten over \(v=\infty\). At the former the relative phase is \(1\). At the latter the relative polar ordinate ratio is \((\mu-1)/(\mu+1)\), a nontrivial cube root of unity. The two signs give reciprocal phases, with five points each. Distinct normalized words show the maps are inequivalent.

Express a function of \(L_D\) as \(\sum_{j=0}^4 a_jz^j\) with coefficients on \(E\). Its coefficients are regular away from the four special points by the monic étale basis. At each \(v\)-pole the Vandermonde matrix on the five distinct residues of \(z\) forces each \(a_j\) to have pole order at most one. At each \(v\)-zero the five valuations of terms are distinct modulo five, since \(z\) has pole order two. Thus \(\operatorname{ord}(a_j)\ge\lceil(2j-1)/5\rceil\). The value is zero for \(j=0\), one for \(1\le j\le3\) and two for \(j=4\). Hence \(a_4=0\) by degrees, and \(a_1,a_2,a_3\) are multiples of \(v\), since its elliptic pole divisor has degree two and its functions are spanned by \(1,v\). The same pole bound gives \(a_0\in\langle1,v\rangle\). The involution \(v\mapsto-v,\ w\mapsto w,\ z\mapsto z\) fixes all the points of \(D\) and intertwines inversion. Terms involving \(v\) are odd and have zero constant coefficient in the pulled-back odd parameter. The constant coefficient condition on \(L_D\) removes the constant term of \(a_0\). This proves \(L_D=v\langle1,z,z^2,z^3\rangle\).

Any normalized ordinate of a map with the same fibre has the form \(y+(vP(z))^5\) with \(\deg P\le3\). At either \(v\)-pole its five phase entries are values of \(1+\gamma P(t_1)\) for \(t_1\in\mathbf F_5\) and fixed \(\gamma\ne0\). Their sum is zero because the polynomial has degree at most three. Five entries in \(\mu_3\) can have sum zero only when they are constant: their three multiplicities must coincide modulo five and sum to five. Hence \(P\) is constant. For nonzero constant \(P\), the two nonzero leading coefficients of \(vP\) must be the two numbers \(\zeta-1,\zeta^2-1\) for \(\zeta\) a primitive cube root, by the nonidentity-phase restriction. The exhibited map has \(P=1\); a different \(P\) would exchange the two numbers by scaling. Their sum is nonzero, so exchange is impossible. The word recognition theorem leaves precisely the two claimed maps.

The involution quotient is the degree-five Artin–Schreier cover of the conic \(w^2=3u^2+1\), \(u=v^2\), with equation \(z^5-z=4/u\). It has two simple poles, giving genus and five-rank four by Hurwitz and Deuring–Shafarevich, respectively. The involution fixes the two points over \(v=0\) and all ten over the \(v\)-poles, and has no other fixed points.

## Exhaustion of the degree-twelve control

The elliptic base \(E\) is ordinary since the coefficient of \(v^4\) in \((3v^4+1)^2\) is nonzero. Deuring–Shafarevich gives \(p\)-rank nine on \(C\), so its Cartier kernel has dimension at most \(13-9=4\). Put \(s=1/v\). Four independent exact forms are
\[
                        dy,\quad ds,\quad x\,dy,\quad z\,ds .
\]
They come from the displayed map and the separating map \((z,2s)\) to Bolza, since \(z^5-z=4s^2\). Independence follows from \(ds/dy=2w\) and the degree-five basis over \(k(E)\).

For any étale Bolza map write its [normalized canonical pair](../../Theorems/partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md) as \(f\,dy,g\,dy\). Both coefficients are linear in \(z\) over \(k(E)\), say with leading coefficients \(u,v_1\) in \(\langle1,2w\rangle_k\). Differentiate with respect to \(y\). Since \(z'\in k(E)\) and \(z^5=z+4s^2\), the right side of
\[
                     (fg'-gf')^2=fg^5-f^5g
\]
has degree at most two in \(z\). The left side has degree at most four, still below the extension degree. Its fourth coefficient gives \(uv_1'-v_1u'=0\). Since \(dw\ne0\), the two leading coefficients are dependent over \(k\). Thus the plane contains a nonzero form \((a+bw)dy\).

At the two points over \(v=0\) this form vanishes to order at least two. A canonical form on a genus-two target with a double zero has no other zeros, so **all** zeros upstairs have order two. If \(b\ne0\), the value \(-a/b=\pm1\) gives excessive vanishing over \(v=0\). Every other finite value of \(w\) gives simple zeros away from \(D\), since \(v^4=(w^2-1)/3\) and the Artin–Schreier step is étale there. Thus \(b=0\), and the plane contains \(dy\). Its double zeros pick out the common fibre \(D\), so the two classes already found exhaust the maps.
