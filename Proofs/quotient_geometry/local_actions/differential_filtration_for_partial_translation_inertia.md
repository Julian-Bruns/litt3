# A monic basis adapted to every inertia subgroup

[Statement](../../../Theorems/quotient_geometry/local_actions/differential_filtration_for_partial_translation_inertia.md). Put \(A_J(X)=\prod_{\lambda\in J}(X-\lambda)\) for any translation subgroup \(J\). This is a monic separable additive polynomial. Let \(u=A_G(x)\) and \(\eta=dx/y\); these descend to \(C\). The field \(k(D)=k(C)(x)\) since \(x\) has trivial stabilizer in \(G\). Away from \(S\), \(A_G(X)-u\) gives a finite étale algebra with the monic power basis and \(\pi\) is étale there. Thus all ordinary coefficient sheaves are \(\omega_C\) there.

At \(P\in S\), fix a point upstairs with stabilizer \(J\subset G\), of order \(h=h_P\), and put \(v=A_J(x)\) in the completed field of \(C\) at \(P\). Indeed the completed extension at the chosen branch has group \(J\). The completed algebra splits into \(m/h\) branches indexed by \(\lambda\in G/J\), with \(A_J(x)\) on that branch equal to \(v+A_J(\lambda)\). The change from the power basis to
\[
 x^i(A_J(x)-v)^b,\qquad 0\le i<h,\quad 0\le b<m/h
\]
is monic triangular in the degrees \(i+hb\). It preserves the filtration and the top coefficient. Write the corresponding differential coefficients as \(\phi_{i,b}\) on \(C\). On branch \(\lambda\), collect the coefficients for a fixed \(i\) to get \(\phi_{i,\lambda}=\sum_b A_J(\lambda)^b\phi_{i,b}\). The valuation of \(x\) is \(-2\), and by the étale lift of the Roquette local action the different of the branch over \(C\) is \(3(h-1)\). Thus a nonzero term has differential order
\[
 h\,\operatorname{ord}_P(\phi_{i,\lambda})+3(h-1)-2i .
\]
These orders are distinct modulo \(h\) for different \(i\), so each term must be regular independently. The Vandermonde matrix in the distinct constants \(A_J(\lambda)\) is invertible over \(k\). For each \(i\) the condition on all \(\phi_{i,\lambda}\) is therefore exactly the same pole bound on all \(\phi_{i,b}\). This gives the claimed frames and graded sheaves, also when \(h=1\).

With the involution, \(x\) and \(v\) are even. Indeed the involution acting on a fibre over a fixed point of \(C\) commutes with the regular \(G/J\)-action, so acts trivially on the set of branches, whose cardinality is odd. At a fixed point a pole of order at most one in an odd differential is not possible: in an odd local coordinate \(t\) the differential \(t^{-1}dt\) is even. The floor in the statement is at most two, and is two exactly on \(S_j\). Take the odd parts of the filtration after pushing to \(C/\iota\); the eigenspace functor is exact. Every graded piece has zero odd \(H^1\), since by equivariant Serre duality the space dual to it consists of odd functions in \(H^0(C,\mathcal O_C(-2S_j))\), and all global functions are constant. Hence the filtration on global sections is exact at every step. The principal-parts sequence on \(C\) also gives one free odd order-two pole coefficient per point of \(S_j\).

## Exactness and trace

Write the additive equation \(x=c\,u+T^p\) with \(c\in k^\times\) and \(T\) a polynomial of degree \(m/p\) in \(x\) with nonzero leading coefficient. For any rational differential \(\sum_i x^i\omega_i\), separate \(i=pb+r\) with \(0\le r<p\). Functoriality and Frobenius semilinearity of Cartier show that it is exact precisely when
\[
 \mathrm{Car}_C\!\left(\sum_{r=t}^{p-1}\binom rt(cu)^{r-t}\omega_{pb+r}\right)=0
 \quad(0\le b<m/p,\ 0\le t<p).
\]
Indeed the multipliers \(x^bT^t\) on the pulled-back Cartier outputs have distinct degrees \(b+t(m/p)<m\), so no cancellation occurs between these equations. In particular at the highest nonzero index \(j=pb+r\), the equation for \(b,t=r\) says \(\mathrm{Car}_C(\omega_j)=0\). The space of exact leading coefficients injects modulo its regular exact part into the allowed double polar coefficients, giving the first bound. This argument does not require the individual coefficients below degree \(j\) to have the same pole bounds in the unadapted \(x\) basis.

The square of function fields \(k(R_q/G),k(R_q),k(C),k(D)\) is a separable base change: the degree \(m\) over \(k(C)\) is the full Galois degree of \(k(R_q)/k(R_q/G)\). The trace to \(R_q\) is therefore the coefficientwise differential trace to \(R_q/G\), with the same power basis. At a partially ramified point the index of \(C\to R_q/G\) is \(e=m/h_P>1\) and its different is \(3(e-1)\), by different transitivity in the local quotient tower. A differential of pole order at most two has coefficient of valuation at least \(-2-3(e-1)\) with respect to a base regular generator. The local inverse-different trace bound adds \(3(e-1)\) before division by \(e\), so the trace has order at least \(\lfloor-2/e\rfloor=-1\). The remaining possible simple pole vanishes because its residue is the sum of upstairs residues, all zero for these odd differentials. At the unramified points with \(h_P=m\), the double polar coefficients in the base parameter sum. A trace-zero coefficient therefore satisfies one nonzero linear relation whenever \(S_j\) contains such a point. Subtract this relation and use \(a^-(C)_0\) for the regular part, giving the second bound.

## The affine level with two inertia sizes

In the [degree-\(5q-4\) affine model](minimal_affine_equivariant_roquette_covers.md#the-explicit-degree-5q-4-level), the full translation group \(E\) has one fixed point and \(q-1\) orbits of length five over Roquette infinity. The tame scalars act transitively on its \((q-1)/4\) hyperplanes, so each occurs as the stabilizer of four of the length-five orbits. For the chosen hyperplane \(G\), those four orbits give \(20\) points with \(h_P=q/5\) on \(C\), and the original fixed point gives one more. Every other length-five orbit is transitive under \(G\) and gives a point on \(C\) with \(h_P=q/25\). The degree sum is \(21+5(q-5)=5q-4\). All these points are fixed by the central involution.

When \(q=125\) the partial inertia order \(q/25\) is five, so no partial point contributes \(S_j\) at \(j\equiv2,3,4\bmod5\). More generally the partial points contribute exactly when \(j\bmod(q/25)\le(q/25-3)/2\). The \(21\) full-inertia points occur in \(S_j\) for \(j\le(q/5-3)/2\), and yield \(20\) additional trace-zero polar directions there.

For the genus and five-rank, write \(U=D/E\) and \(K=2^{-(q-1)/4}\). Its equation is \(Y^{2(q-1)}=K(s-1)^{q-1}(s-3)/s\). With \(Z=Y^2/(s-1)\), we have \(Z^{q-1}=K(s-3)/s\), and a hyperelliptic equation for \(U\) is
\[
 W^2=Z(2K+Z^{q-1})(K-Z^{q-1}).
\]
Indeed \(s=3K/(K-Z^{q-1})\), and multiplying \(Y\) by \(K-Z^{q-1}\) gives \(W\). The polynomial is squarefree of degree \(2q-1\). Put \(l=q-1\) and call the polynomial \(F(Z)\). Its square has five nonzero terms at exponents \(2+i l\), \(0\le i\le4\), since \(((2+T)(1-T))^2\) has coefficient list \(4,1,2,2,1\) in characteristic five. In the Cartier matrix \([Z^{5u-v}]F(Z)^2\), \(1\le u,v\le l\), exactly one exponent works per column, as \(l\) is invertible modulo five. The resulting \(5u=v+2+i l\) satisfies \(5\le5u\le5l\), and different columns have different rows because their differences are smaller than \(l\). Hence the matrix is monomial and \(U\) is ordinary.

The quotient map \(C\to U\) is cyclic of degree five and branches over \(q-4\) points, each of break two: the full fixed point and the \(q-5\) length-five orbits with stabilizer unequal to \(G\). Hurwitz gives \(2g(C)-2=5(2q-4)+12(q-4)\), and Deuring–Shafarevich gives \(f_5(C)-1=5(q-2)+4(q-4)\). Its even quotient is ordinary since it is a quotient of the ordinary \(D/\iota\). Therefore the odd defect is \(2q-8\), strictly greater than the defect two of \(R_5\), so its odd relative Prym is nonordinary.

## One frame on all partial fibres of the full translation quotient

Let \(F(s)=s^2-s+1\), so \(y=F(s)Y\), and put \(u=s/Y^2\). The function \(u\) is a unit at every point of \(U\) over \(s=\infty\), with residue \(a_0\) satisfying \(a_0^{q-1}=K^{-1}\). Since \(\gamma^{q-1}=K\), the function \(L=(\gamma u)^{q-1}\) satisfies
\[
 L=\frac{s^q}{(s-1)^{q-1}(s-3)},\qquad
 v^5-v=(L-1)w+\gamma\left(sF(s)^2 L-s^5+2s\right),
\]
using \(\gamma^{1/5}=2\gamma\). At \(s=\infty\), \(L-1\) vanishes to first order in \(s^{-1}\), and
\[
 sF(s)^2 L-s^5+2s=\frac{3s}{s-3}+O(s^{5-q})
\]
by replacing \(L\) by \((s-1)/(s-3)\) and expanding. Since \(w\) has pole order two and \(s^{-1}\) has order \(2(q/5)\) upstairs, the right side of the equation for \(v\) is regular. So \(v\) is regular, with residue satisfying \(\bar v^5-\bar v=3\gamma\). Translation of \(x\) by \(\beta\in\mathbf F_q\) adds \(\operatorname{Tr}(\gamma a_0\beta)\) to \(\bar v\); \(\gamma a_0\in\mathbf F_q^\times\). The five residues are distinct.

The frame \(w^i v^b\) is triangular in \(x\) since \(w\) is linear and \(v\) has degree \(q/5\). To verify the local bounds, write the coefficients as differentials \(\phi_{i,b}\) on \(U\) and put \(\mu_i=\min_b\operatorname{ord}_P(\phi_{i,b})\) at the given partial point \(P\). The order on any branch is at least the smallest of \(h\mu_i+3(h-1)-2i\), \(h=q/5\). These bounds are distinct modulo \(h\). For the index with the smallest bound, its leading coefficient in at least one branch is nonzero, by evaluating a nonzero polynomial of degree at most four at the five distinct residues of \(v\). In that branch the bound is attained and the other indices cannot cancel it. Thus regularity on all branches is equivalent to nonnegativity of every bound, exactly as for the local frames. The scalar action on \(x\) and \(Y^2\) is the same, and it fixes \(s\), so it fixes \(w,v\).

For the character calculation the frame can be taken over \(\mathbf F_5\). Divide \(w,v\) by \(\gamma\), so \(w_0=sx/Y^2\) and \(v_0=\sum_{i=0}^{a-1}3^i w_0^{5^i}-2s\), using \(\gamma^{5^i}=3^i\gamma\). This rescales each basis vector by a nonzero constant and changes no lattice.

## Exactness in the top nonzero block

Suppose \(b\) is the largest exponent of \(v\) in the adapted frame of an odd regular exact differential. At a partial point, every transition coefficient from \(w^iv^b\) to an \(x^j\) with \(j\ge bh\) is regular. Using the constant term \(-\gamma^{1/5}s\) of \(v\) lowers the \(x\)-degree by at least \(h\), producing an index below \(bh\). The other coefficients are regular because \(s/Y^2\) is a unit. Thus the upper-triangular transition within this block preserves the odd double-pole bound, and at \(j=bh+i\) above the pole cutoff every coefficient contributing to \(\phi_j\) was already regular. At the full inertia point, distinct valuations of \(x^j\phi_j\) modulo \(q\) give the stated individual bounds in the \(x\)-basis. Away from those points the monic separable equation for \(x\) is étale with its power basis.

Use the Cartier block equations with \(x=x^{q}-y^2\). At a partial point in the coordinate \(Y^{-1}\) on \(U\), replace \(y^2\) by \(y^2-a_0^4Y^{10}\). A fifth-power change of the scalar term is a triangular recombination of the equations by Cartier semilinearity. The replacement has leading pole order two with nonzero coefficient \(3\). At the full point \(y^2\) already has pole order two. Since \(h\) is a multiple of five, each five-consecutive-index group lies entirely in the top block. In such a group write the entries as \(\phi_{5c+r}\). The entry with \(r=4\) is exact. The equation with \(t=2\) contains the term \(\binom42\) times the square of the modified scalar times \(\phi_{5c+4}\). Its order-\(-6\) coefficient is a nonzero multiple of the double polar coefficient. All other terms have order at least \(-4\) and have no residue, since the coefficients are odd and the scalar is even. The order \(-6\) produces a double pole after Cartier. This forces the double polar coefficient to vanish at each point where it could occur. Ordinarity kills the now regular exact \(\phi_{5c+4}\). Equations \(t=1,0\) kill entries \(r=3,2\) in turn. Each is exact once the higher entries vanish.

The two surviving equations are \(\operatorname{Car}(\phi_{5c+1})=0\) and \(\operatorname{Car}(\phi_{5c}-y^2\phi_{5c+1})=0\). If two pairs have the same principal parts, subtract and apply ordinarity first at index \(5c+1\), then at \(5c\). Therefore the associated graded block injects into its permitted double polar parts. At each partial point the number of allowed indices in each of the five blocks is \(h/5+1\); at the full point across all blocks there are \(q/5+1\). The dimension bound is \(5(q-1)(h/5+1)+q/5+1\). In the top block \(b=4\) no full point contributes, so a highest index above the partial pole cutoff has a regular exact coefficient and is impossible.

## The top block is forced by trace-zero leading jets

At \(s=0\), a term \(\phi_j x^j\) has order \(q\,\operatorname{ord}(\phi_j)+3(q-1)-2j\), and these orders are distinct modulo \(q\). Order \(m=0\) or \(2\) must therefore come from \(j=(q-3-m)/2\) with a double pole of \(\phi_j\). If the whole \(x\)-degree is less than \(j+2h\), any monomial in the adapted \(w,v\) frame contributing to that coefficient has used the pole-bearing constant term of \(v\) at most once. Each use of that term lowers the \(x\)-degree by \(h\) or more. Other coefficients are regular at the partial points. The permitted double pole in the adapted frame therefore gives a pole of order at most four for \(\phi_j\) on \(U\) at every partial point.

Trace \(D\to R_q\) acts coefficientwise by \(U\to\mathbf P^1_y\), by the base-change argument above with the full translation group. Each partial point has index five in \(U\to\mathbf P^1_y\), and a differential with pole order at most four traces to one with at most a simple pole there, by the local trace bound. These partial contributions have zero residue because \(\phi_j\) is odd. The full point of \(U\) at \(s=0\), where \(y\) has a simple pole, is unramified over \(y=\infty\). Its double pole therefore survives this trace. This contradicts trace zero. The lower degree \(j+2h\) and the universal top cutoff prove the asserted bounds. Zero mixed Jacobian norm makes the trace of both pulled-back canonical differentials zero. Equivariance makes the image of the affine point Weierstrass, so their adapted vanishing orders are zero and two.

## Finite Laurent presentations of the character cohomology

Put \(M=2(q-1)\), write the character as an integer \(0\le\chi<M\), and choose \(0\le j_i<M\) with \(j_i+2i\equiv\chi\bmod M\) for \(0\le i<q\). The integral basis on finite \(s\) is
\[
 e_i=s^{A_i}(s-1)^{-B_i}x^iY^{j_i},\qquad
 A_i=\left\lceil\frac{2i+qj_i}{Mq}\right\rceil,\qquad B_i=\lfloor j_i/2\rfloor.
\]
At \(s=0\) there is a single point, with valuations \(Mq,-2,-q\) on \(s,x,Y\) respectively. Distinct \(i\)'s have distinct valuations modulo \(q\), hence modulo \(Mq\); the indicated \(s\)-powers give the independent integral conditions. At finite \(s\ne0\), the monic \(x\)-equation defines the étale basis over \(U\). Thus each coefficient of \(x^i\) must be integral there separately. The only additional allowance is at \(s=1\), where \(s-1\) has order two on \(U\) and \(Y\) has order one. At \(s=3\), \(Y\) has order one over index \(M\), so there is no further allowance. This proves the basis over \(k[s]\).

Over the completed \(s=\infty\) disc an integral basis is
\[
 s^{-C_i}w^i v^b Y^\chi,\qquad
 C_i=\left\lceil i/h+\chi/2\right\rceil,\quad
 0\le i<h=q/5,\quad 0\le b<5.
\]
Use the same minimum-and-residue argument as above with local orders \(-2h,-2,0,-h\) on \(s,w,v,Y\), the third order here meaning nonnegative at every branch. At infinity the pole order of \(e_i\), measured in units of the pole order of \(s\), is \(A_i+i/h+(j_i\bmod2)/2\), bounded by eight. Hence \(s^{-8}e_i\) and all its higher negative powers are already integral there.

In the finite basis \(e_i\), every coefficient of an integral frame vector at infinity has pole order at most four in \(s\). Indeed a term of \(w^i v^bY^\chi\) with \(x\)-degree \(d\) is a scalar times \(s^{d+f}Y^{\chi-2d}x^d\) with \(0\le f\le b\). Write \(\chi-2d=j_d+M\ell_d\). Its coefficient relative to \(e_d\) has pole order
\[
 d+f+(q-1)\ell_d-A_d+B_d=\lfloor\chi/2\rfloor+f-A_d.
\]
Subtraction of \(C_i\) leaves at most four. This also gives the exact transition matrix by expanding the two polynomials \(w,v\).

The transition is triangular in \(x\)-degree and the leading term has \(f=0\) in the preceding bound. Its determinant thus has degree \(\sum_d(\lfloor\chi/2\rfloor-A_d-C_{d\bmod h})\) in \(s\). This is the degree of the rank-\(q\) character bundle over \(\mathbf P^1_s\), with the convention that \(s^n\) as transition gives \(\mathcal O(n)\). Set \(c_i=C_i-\lfloor\chi/2\rfloor\). Riemann–Roch, and \(H^0\) consisting only of constants of character zero, give
\[
 h^1_\chi=\sum_d(A_d+c_{d\bmod h})-q+\mathbf1_{\chi=0}.
\]
All the \(A_d\) are one except \(A_0=0\) when \(\chi=0\), and one extra unit when an index \(d\ge(q+1)/2\) has \(j_d=M-1\). The latter occurs exactly for odd \(\chi\ge q\). For even \(\chi\), \(c_i=1\) except \(c_0=0\). For odd \(\chi\), \(c_i=1\) up to \(i=(h-1)/2\), and two thereafter. Each \(i\) occurs five times. This gives the dimension assertions.

The cohomology is the quotient of the completed meromorphic lattice at infinity by the sum of the integral lattice there and the sections on finite \(s\). In \(e_i\)-coordinates the latter kill all nonnegative powers of \(s\). Powers \(s^{-8}\) and lower of each \(e_i\) are killed by the integral lattice at infinity. Thus the quotient is represented by \(s^{-k}e_i\), \(1\le k\le7\). Its relations are the projections of the integral frame vectors multiplied by \(s^{-t}\), \(0\le t\le11\), to this range. Multipliers of degree at least twelve already lie below the retained range because every frame coefficient has pole order at most four. Precisely the coefficients from exponent \(4\) to exponent \(-7\) suffice.

Raise representatives to the fifth power in the field equations and reduce to the lattice quotient for character \(5\chi\bmod M\). This computes semilinear Frobenius. If a representative \(f\) dies under Frobenius, write \(f^5=g_0+g_\infty\) in the two lattices; the differential \(dg_0=-dg_\infty\) gives its kernel lift. The finite function \(g_0\) can be read off from the finite positive-degree part of \(f^5\) after subtracting an integral Laurent relation at infinity. Serre pairings with these lifts reduce to residues of traces to \(k(s)\), as in the [Hasse–Witt kernel pairing](../../jacobians/superspecial_factors_from_the_hasse_witt_kernel_pairing.md). This is an exact presentation for each exponent. It does not assert a value of the resulting superspecial pairing rank on the affine level.

More explicitly the fifth power of \(s^{-k} e_i\) has at most five terms in the finite basis for the new character. Write \(5i=q u+i_0\) with \(0\le u\le4\); expand \(x^{5i}=x^{i_0}(x+F^2Y^2)^u\). For \(0\le v\le u\) put \(d=i_0+v\), and let \(j'_d,A'_d\) refer to the character \(5\chi\bmod M\). Write \(5j_i+2(u-v)=j'_d+M l\). Then the coefficient of the corresponding \(e'_d\) is
\[
 \binom uv K^l s^{5(A_i-k)-A'_d-l}
       (s-1)^{2(j_i\bmod2)+u-v}(s-3)^l F^{\,2(u-v)}.
\]
The displayed factors other than the power of \(s\) are polynomial. The \((s-1)\)-exponent follows by substituting \(\lfloor(5j_i+2(u-v))/2\rfloor=5B_i+2(j_i\bmod2)+u-v\) in the Kummer reduction. This avoids any rational denominator cancellation in the Frobenius step.

For the pairing, differentiate using \(Y'=(Y^M)'Y/(M Y^M)\) and \(x'=-(F^2Y^2)'\), where prime denotes \(d/ds\). After reduction to \(x\)-degree less than \(q\), the trace over \(U\) sends \(x^{q-1}\) to \(-1\) and all the other powers to zero, by summing the translations by \(\mathbf F_q\). The remaining Kummer trace over \(k(s)\) keeps only powers of \(Y\) divisible by \(M\), multiplying by \(M\). This supplies the pairing using rational residues in a single variable.

## Applying the same-fibre count to the affine level

Let \(N=(5q-4)(q-3)/2\). This is the degree of a hypothetical étale Bolza map and is prime to five. All such maps are equivariant for the central involution. The even cohomology dimensions give quotient genus \((q-1)(q-5)\), so the fixed-point count is \(r=q^2+5q-4\) by Hurwitz. These points all lie in the six inverse Weierstrass fibres. One fibre has \(r_D\le r/6\). The [fixed-point phase bound](../../../Theorems/quotient_geometry/one_weierstrass_fibre_on_abelian_roquette_covers.md#a-fixed-point-bound-for-involution-equivariant-maps) gives distance at least \((N+5r/6)/2>2N/3\) since \(5r-2N=44q-32>0\). The map count is at most \((6N+5r)/(5r-2N)\). At \(q=125\), the six-fibre estimate uses \(r_D\le2707\), hence \(\delta\ge25710\). Among the five fibres missing the affine point one has \(r_D\le3249\), hence \(\delta\ge25440\) after rounding to a multiple of five. The real-valued bounds give \(M\le56,136\), respectively. The candidate equalities violate \(M(M-1)\delta\le37881\lfloor2M^2/3\rfloor\), giving \(55,135\).

## A fixed-point jet algebra for the Bolza test

At \(s=1\), choose the odd parameter \(Y\), put \(u=Y^2\), and set \(Z=Y^2/(s-1)\). The fixed points are parametrized by \(\nu=Z(0)\) with \(\nu^{q-1}=3K\) and \(x_0\in\mathbf F_q\). There are \(q(q-1)\) such points: the central quotient branches there and the translation extension is étale with \(x^q-x=0\) on the residue field. Substituting \(s=1+u/Z\) into the equation for \(Z\) gives \(Z^q+uZ^{q-1}+2KZ-Ku=0\). Modulo \(u^{15}\) the \(q\)-th power is \(\nu^q\), so solve
\[
2K Z^2+(\nu^q-Ku)Z+\nu^q u=0,\qquad Z(0)=\nu.
\]
The derivative with respect to \(Z\) at \(u=0\) is \(2K\nu\) in characteristic five, a unit. Then \(s=1+u/Z\) and \(x=x_0-uF(s)^2\) in the same truncation. The calculations take place over the product algebra with relations \(\nu^{q-1}=3K\), \(x_0^q=x_0\).

For an odd kernel lift \(dg_0\) in character \(\psi\), a finite-frame entry of \(g_0\) is \(a_i(s)s^{A_i}x^iY^{j_i}(s-1)^{-\lfloor j_i/2\rfloor}\) with \(j_i\) odd. In the jet algebra this is \(Y a_i(s)s^{A_i}x^i Z^{\lfloor j_i/2\rfloor}\). If \(g_0=Y G(u)\), its differential coefficient is \(G+2uG'\). The fifteen coefficients thus require only the truncated polynomial operations shown here. By the [Wronskian jet criterion](../../../Theorems/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md#the-wronskian-equation-from-bounded-jets-at-fixed-points), they determine whether the equation holds globally, since \(30q(q-1)>12N\). The ramified trace map with abscissa \(\sum_{i=0}^{a-1}x^{5^i}\) and ordinate \(y\) passes the Wronskian test, while its pulled-back pair has common zeros over Roquette infinity. Replacing its abscissa in the pencil by \(x\) already fails at a fixed point with \(x_0\notin\mathbf F_5\).
