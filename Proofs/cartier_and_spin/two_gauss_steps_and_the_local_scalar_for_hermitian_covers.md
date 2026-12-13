# Proof by lifting the third coordinate in a rank-two bundle

[Statement](../../Theorems/cartier_and_spin/two_gauss_steps_and_the_local_scalar_for_hermitian_covers.md). Use absolute Frobenius throughout. All changes of level are connected finite étale, with the data already chosen pulled back.

Put \(m=(q+1)(q-2)\) and \(n=m+1=q^2-q-1\).

## The two inputs

In both cases we use a subbundle \(E\subset F^e_* L\) of rank two. Its sections have pairwise Wronskians in \(q\)-th powers, and \(E(-D)\) has a filtration by two positive lines. Consequently we can prescribe the fibre of a section of \(E\) along \(D\) after further pullback, by applying the [positive line theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) twice to kill the obstruction.

### With a Tango structure

Apply the [monomial construction](../quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md) with \(r=q+1\). Denote its pole line by \(M=R^q=\mathcal O(D)\), its defining section by \(w\), and set
\[
  L=M^{q+1},\qquad T=w^{q+1},\qquad S=fT .
\]
Thus \(L^{q-2}=K\) and \(df=T^{q-2}\). In local power frames \(w_i=h_i^q+t_i^q x_i\) with \(dx_i\) the corresponding canonical frame. Use
\[
 E=\mathcal P\otimes R^{q+1},\qquad E(-D)=\mathcal P\otimes R
\]
for the [affine coordinate bundle](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). The extension there gives the positive filtration. In these frames membership means being linear in \(x_i\) over \(q\)-th powers, so the Wronskian assertion follows by differentiation. Both \(T,S\) belong. Indeed \(w_i^{q+1}\) does, and the formula for \(f\) gives \(S_i\) as a \(q\)-th power times \(T_i\) plus \(w_i^{q^2}/(n t_i^q)\). Rational membership suffices for a regular section since the bundle is saturated.

At \(P\in D\), \(z=w_i\) is a parameter and \(1,z\) are a basis over local \(q\)-th powers since \(t_i\) is a unit. Here
\[
              f=a z^{-q}+c z^n+O(z^{q^2}),\qquad ac\ne0.
\]
Use \(b=0\) in the construction below.

### For \(q=3\) on an arbitrary tower

Take \(L=K,\ E=B_1\) the bundle of locally exact forms. Its coefficients in a parameter are linear in the parameter over cubes, giving the Wronskian assertion. Use [exact fourth powers on every tower](../quotient_geometry/tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md) to choose \(\omega=df\) with divisor \(4D\) and \((f)_\infty=3D\). Keep \(D\) reduced and pull it back throughout. We can and do require that \(B_1(-D)\) has a filtration by two positive lines, as in that proof. There is an exact sequence
\[
 0\to B_1(-D)\to F_*(K(-3D))
               \xrightarrow{\mathcal C} K(-D)\to0
\]
with \(\mathcal C\) Cartier on forms. Thus on a further étale level every section of \(K(-D)\) from the current level can be written \(\mathcal C(h\omega)\) with \(h\in H^0(\mathcal O(D))\). Indeed \(\omega\) identifies \(\mathcal O(D)\) with \(K(-3D)\), and pullback kills the first cohomology obstruction in the kernel by the [positive line theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) applied twice. The same argument makes the kernel generated.

At each \(P\in D\), use the [normalized local expansion](../quotient_geometry/tame_covers/one_branch_maps_of_break_four_or_two_from_exact_powers.md#local-calculation)
\[
            f=A z^{-3}+B+C z^3+z^5+D_2 z^6+\cdots,\qquad
            \omega=5z^4 dz .
\]
The value of \(\mathcal C(h\omega)\) in the fibre of \(K(-D)\) is determined bijectively by the coefficient \(h_1\) of \(z\) in \(h\), since it extracts \((5h_1)^{1/3}z\,dz\). Any desired values there extend to a global section on a further level because \(K(-2D)\) is positive. Lift through Cartier as above and replace \(f\) by \(f+h^3\). This permits prescribing \(C\) arbitrarily, in particular making it zero at every pole. Variations in the generated kernel let us avoid cancellation of \(A\) everywhere, since \(z^{-1}\omega\) is locally Cartier killed. The local calculation now gives precisely the asserted two-term form of the Artin–Schreier equations. Translation by a constant \(c\) varies the reduced linear term of \(A_P(f+c)^4\) by \(A_P c^3+(A_P c)^{1/3}\), a surjective function. Scaling handles \(A_P\).

Put \(T=\omega,\ S=f\omega\), both exact by the primitives \(f,f^2/2\). Use \(a=A,\ b=B,\ c=1\) and the frame \(5\,dz\) of \(K\), so \(T\) has coefficient \(z^4\).

## The two steps

In either case prescribe the fibre of \(V\in H^0(E)\) by the following expansion of its coefficient in the specified frame at each pole,
\[
              V_i=a^{(q+1)/q}+a b^{1/q} z+O(z^q).
\]
These are exactly two entries in the fibre, by the local bases above. Write
\[
               v=V/T,\qquad u=v^q-f^{q+1},\qquad U=uT .
\]
The only terms of \(f^{q+1}\) of pole order at least \(q+1\) are
\[
 a^{q+1} z^{-q(q+1)}+a^q b z^{-q^2}+a^q c z^{-(q+1)} .
\]
The first two cancel in \(u\). Thus \(U,V\) are regular, both units along \(D\). Also \(U=v^qT-f^q S\) belongs to \(E\) by saturation. In particular every pair among the four sections admits the bracket.

Dividing Wronskians by \(T^q\) amounts to taking the Wronskians of the ratios with derivative \(d/df\). Since \(du/df=-f^q\), this proves all three bracket identities. At \(D\), \(Z^q=T^q\,dv/df\) gives order one for \(Z\), and \(W(S,V)\) is a unit. Thus each plane has three independent entries of orders \(q+1,1,0\) there. Away from \(D\) the section \(T\) generates and \(df\) is a unit. This proves generation and the first two immersion assertions, also giving étale maps to the respective normalizations. Their fields coincide since \(v^q=u+f^{q+1}\) and \(k(X)/k(f)\) is separable.

## The freedom in the last plane

Pass to a level where \(E(-D)\) [separates all subschemes of length three](../../Theorems/jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). Vary \(V\) by all its sections. Off \(D\), \(T,S\) form a basis of \(E\) since their determinant is \(T\) under the bracket identification. In the affine chart of the last plane given by this determinant, the other two coordinates are the two components of \(V\) in that basis up to signs. Thus their jets on any length-three subscheme off \(D\) are arbitrary.

Failure of immersion costs two conditions at a point, and equality of images costs two conditions at a pair of distinct points. By dimension of incidence, a general choice has no failure of immersion off \(D\) and only finitely many such pairs. At \(D\) immersion already holds by the orders. Thus the map is birational onto its image. General second jets at a fixed point also give generic orders \(0,1,2\), precluding another Gauss step since orders one and two give a Wronskian of order two. The first two maps are birational as well. The last field lies in the preceding field since the ratios raised to the \(q\)-th power are tangent ratios and \(X\) is separable over that field.

## Reading the scalar

The leading coefficients of \(dv\) and \(f^q df\) give
\[
         (Z/S)(P)^q=c^{-1}a^{-n/q}.
\]
Indeed \(-(q+1)/n=1\) in the field. The local equations of the two inputs both give \(A_P^{q-1}=(-1)^q c^{-q}a^{-n}\), by the monomial calculation or the cubic reduction above. This proves the formula. When the equations are monomial the [normalized fibre product](../quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md#what-remains-for-a-common-cover) gives the two actual étale legs as soon as these classes agree.

Suppose further that the second step keeps the pencil. The orders along \(D\) imply \(Z=\lambda S+\mu T\) with \(\lambda\ne0\). Hence \(dv=(\lambda^q f^q+\mu^q)df\). In the monomial case the polar part of \(v\) is \(a^{(q+1)/q}z^{-(q+1)}+d z^{-1}\). The right side has no coefficient at order \(-2\) by the gap in \(f\). Thus \(d=0\) at every pole. Now the only polar term of \(u\) is \(-a^q c z^{-(q+1)}\). Its coefficient times \(-\lambda^q\) is the leading coefficient of \(v\). Consequently \(v+\lambda^q u\) is constant.

## Recognizing the Hermitian curve

For any data with the stated brackets and divisors we have \(df=T^{q-2},\ du/df=-f^q,\ v^q=u+f^{q+1}\). If \(v=\alpha+\beta f+\gamma u\), then \(\gamma\ne0\) by pole orders. Substitution and scaling give \(y^q-y=A f^{q+1}+B f+C\), \(A\ne0\). Replacing \(f\) by \(f+d\) in the leading term changes the reduced linear coefficient by \(A d^q+(A d)^{1/q}\), which takes every value. The reduction subtracts a \(q\)-th power minus its root, hence is a change of \(y\). Remove the constant and scale \(f\) to obtain the Hermitian equation. The resulting separable map has degree \(\deg D\) by the poles of \(f\), and \(2g_X-2=(q-2)(q+1)\deg D\) proves étaleness. Composition with \(X\to Y\) on the other side gives the required span.

Conversely on \(u^q-u=f^{q+1}\) take \(T\) the homogenizing coordinate, \(S=fT,\ U=V=uT\). The infinite point has hyperplane multiplicity \(q+1\), and \(df\) has divisor \(m\) times that point. Identify \(T^{q-2}=df\). The same calculation gives the brackets, preserved by any finite étale pullback.
