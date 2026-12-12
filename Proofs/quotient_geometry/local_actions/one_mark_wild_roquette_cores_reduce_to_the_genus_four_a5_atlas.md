# The wild mark and its residues

## The unique quotient stack

Place the marked point at \(t=\infty\). The wild subgroup is \(C_5\), and tame inertia of order two acts by inversion by the break-three character. Over its quadratic tame subfield, with \(z^2=t^{-1}\), the local Artin–Schreier class of the degree-five extension is represented by \(c z^{-3}+b z^{-1}\), \(c\ne0\). In reduced form the even term vanishes since \(z\mapsto-z\) acts by negation on the class. Scaling \(t\) sets the cubic coefficient and translating \(t\) eliminates the linear term in \(z^{-1}\) because the binomial coefficient \(3/2\) is nonzero. Regular terms do not affect the local class. The [completed-local characterization](../../../Theorems/quotient_geometry/local_actions/completed_local_orbifold_rigidity.md) gives uniqueness of the effective orbicurve.

On \(Y:v^3=u^5-u\), the action is
\[
(u,v)\longmapsto
\left(\frac{au+b}{cu+d},\,\frac{v}{(cu+d)^2}\right),
\qquad ad-bc=1
\]
over \(\mathbf F_5\), with the central sign acting trivially. This is \(A_5=\operatorname{PSL}_2(\mathbf F_5)\). The ratio \((u^{25}-u)/(u^5-u)=v^{12}+1\) transforms by \((cu+d)^{-20}\), like \(v^{10}\), proving invariance of \(t\). The six points over \(\mathbf P^1(\mathbf F_5)\) on the \(u\)-line are poles of \(t\) of order ten, so the degree is sixty and \(t\) generates the fixed field. At infinity the order-five translations on \(u\) have lower break three from \(u^5-u=v^3\). The stabilizer has order ten by the transitive action on the six points, so the different exponent is \(9+4\cdot3=21\). The genus is four by the Artin–Schreier equation over the \(v\)-line. Hurwitz now accounts for the whole different with these six points. This proves that the stack realizes the normalized local signature.

## A necessary residue and the exclusion at exponent two

Suppose \(R_q\to\mathcal D\) is an atlas, \(q=5^j\), and let \(f\) be the pulled-back \(t\). Its poles have order ten and their different exponent is twenty-one. Thus \(\omega=df\) is a regular exact differential whose zeros are simple and precisely the poles of \(f\).

At any of those poles the completed field is the specified wild extension. There is a local \(T\) of order two with \(f=T+T^{-5}\). Indeed on \(Y\) take \(T=v^2\) in the completion at any of the five points with \(v=0\). Their completed extensions are the same fixed-base Galois extension at the marked point. If \(s\) is a parameter at the pole, write \(T=c_2s^2+O(s^3)\) with \(c_2\ne0\). The fifth root \(h_P\) of the polar part of \(f\) is the polar part of \(T^{-1}\), and \(dT=df\). In particular
\[
\operatorname{Res}_P(h_P\,\omega)=2 .
\]

On \(R_q:y^2=x^q-x\) the [regular exact forms](../../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md) have coefficients \(L=A(x)^5+x B(x)^5\) in \(\omega=L\,dx/y\), with \(\deg A,\deg B\le(q-5)/10\). All regular forms are odd under hyperelliptic inversion and can only have even zero orders at Weierstrass points. Thus infinity is not a pole of \(f\). The polynomial primitive
\[
F=y\bigl(-2A^5+2x^q B^5+xB^5\bigr)
\]
has \(dF=\omega\), by \(2y\,dy=-dx\). Write \(f-F=H^5\) in \(k(R_q)\). At finite poles \(H\) has polar part \(h_P\). At infinity its polar part is the negative fifth root of that of \(F\). Hence the residue theorem gives
\[
\operatorname{Res}_{\infty}(H\omega)=-2(q-3)\ne0.
\]

In the completed parameter \(s=x^{-1/2}\) at infinity, \(y=s^{-q}(1-s^{2q-2})^{1/2}\). For each monomial \(x^i\) of \(A\), the only negative exponent in its term of \(F\) is \(-q-10i\). For \(x^i\) of \(B\), the \(-q-10i-2\) terms cancel between \(2x^q\) and \(x\), leaving just \(-3q-10i\). The degree bounds ensure all subsequent powers are regular. A term of \(H\omega\) can therefore contribute to the residue only for
\[
i+k=2q/5-1\qquad\text{or}\qquad i+k=q/5-1,
\]
where \(x^k\) occurs in \(L\), hence \(k\equiv0,1\bmod5\). For \(q=25\), one has \(0\le i\le2\). Both required sums are \(4\bmod5\), whereas all possible sums have residues \(0,1,2,3\). This contradicts the nonzero residue. The [coprime genus-defect theorem](../../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md) gives the consequence for its one-mark wild case.

## Connectivity of the \(A_5\) pullback

The regular differentials of \(Y\) have basis \(dv,u\,dv,u^2\,dv,v\,dv\), by the pole orders three and five at infinity and \(\operatorname{div}(dv)=6[\infty]\). The relation \(u=u^5-v^3\) and the Cartier coefficient rule show all four are killed by Cartier. Thus \(JY\) is superspecial.

For a connected component of the \(A_5\)-torsor pulled back to an even-exponent \(R_q\), let \(H\subseteq A_5\) be its monodromy group. The atlas then factors through \([Y/H]\), and \([A_5:H]\) divides \(20(q-3)/2\). This degree is prime to three, so a proper \(H\) is conjugate to \(C_3\), \(S_3\), or \(A_4\), the proper subgroups of \(A_5\) of order divisible by three. Each element of order three acts freely, while each involution fixes two points, by the six order-ten stabilizers and conjugacy of involutions. Thus the quotient by \(C_3\) has genus two and the other two have genus one by Hurwitz. All three groups have order prime to five, so these quotients have superspecial Jacobians.

The degree from \(R_q\) to the corresponding coarse quotient is prime to five since the index of each proper \(H\) uses the single factor of five in \(20(q-3)/2\). Its positive-dimensional superspecial \(5\)-torsion would split into that of \(R_q\), contradicting the [even-exponent Dieudonné periods](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md). Hence \(H=A_5\). The connected pullback gives the two asserted étale maps of the stated degrees.

[Statement](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md)
