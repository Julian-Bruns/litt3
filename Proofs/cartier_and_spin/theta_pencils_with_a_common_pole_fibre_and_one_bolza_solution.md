# Prescribing a projection while lifting a square

[Statement](../../Theorems/cartier_and_spin/theta_pencils_with_a_common_pole_fibre_and_one_bolza_solution.md). We pass to connected finite étale levels throughout, pulling up all existing data. Write \(K=\theta^2\) and take \(P^3=\theta\), first making \(g-1\) divisible by three. We can increase degrees by prime-to-five cyclic covers and take roots of lines of divisible degree by surjectivity on the Jacobian. Put \(m=\deg P=(g-1)/3\), with degrees measured on the current level.

For \(R_{5^n}:y^2=x^{5^n}-x\), the exact form \(dx/y=-2\,dy\) has divisor \((5^n-3)[\infty]\) and residual divisor \([\infty]\). Thus \(\delta_X\le2/(5^n-3)<1/6\) for \(n\ge2\).

Use the [symplectic and orthogonal flags](../jacobians/a_section_with_split_symplectic_quotient_on_an_etale_level.md#the-two-flags) for the symplectic bundle \(B\) of locally exact forms. Write \(G=\bigwedge^2_0 B\otimes\theta^{-1}=F_*\theta\) by the [Wronskian isomorphism](lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md). We use [positive line pullback](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) for generation and for lifting sections.

## A square divisor in an isotropic plane

Choose an even degree \(l\) with
\[
                      m/2<l<(1-\delta_X)3m/5 .
\]
By the [residual theorem](the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) a line \(L\) of this degree embeds isotropically in \(G\) with ordinary evaluation \(w\in H^0(\theta L^{-5})\) having only simple zeros. The corresponding Lagrangian \(E\) has exact sequence
\[
                      0\to L^2\to E\to\theta L^{-1}\to0 .
\]
Choose a nonzero section \(t\) of \(P L^{-1/2}\) with divisor \(J\) disjoint from the zeros of \(w\). Lift \(t^2:P\to\theta L^{-1}\) to \(P\to E\). The kernel \(L^2P^{-1}\) has positive degree. Varying the lift we may avoid zero at all points of \(J\), hence obtain a subbundle. Ordinary evaluation now gives \(s\in H^0(KP^{-5})=H^0(P)\) with simple zeros \(D_0\) disjoint from \(J\). Indeed away from the zeros of \(w\) the orders in \(E\) are \(0,1\), with order zero on \(L^2\). At the zeros they are \(0,2\), with the higher order on \(L^2\), which \(P\) avoids there.

In \(G\) the ordinary section \(a=s^3\) generates an isotropic line. In fact \(a^2=s^6\) is the exact form obtained by evaluating \(P\subset B\) on \(s\), and the orders of \(a\) are zero or three. The corresponding Lagrangian \(E_a\) contains \(P\) by saturation of that exact square, with quotient \(P^2\). Thus the plane \(U=(P\wedge P^\perp)\theta^{-1}\) contains both \(L\) and \(\mathcal Oa\).

The divisor of \(a\bmod L\) in \(U/L=P^2L^{-1}\) is **exactly \(2J\)**. In frames from a sixth root of \(dz\), write \(s,w\) also for local coefficients. By the [two successive Wronskians](split_symplectic_quotients_and_theta_pencils_in_characteristic_five.md#two-successive-wronskians), \(W(w,a)\) is \(s^2\) times the fifth power of the determinant of the two vectors in \(U\), up to a unit. On the other hand
\[
                  W(w,s^3)=3s^2(ws'-2w's).
\]
The last parenthesis is the fifth power of the projection of \(P\) to \(E/L^2\) up to a unit. Indeed complete the local generator of \(P\) to a basis of \(E\) and use the [formula expressing \(w^2\) in that basis](lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md). Its coefficient on the second generator is \(-(ws'-2w's)\), and \(w^2\) generates \(L^2\) on the twist. This proves the claimed divisor.

## The fixed projection

Set \(S=P(-J)\), of degree \(l/2\). The inclusion \(S^2\to P^2\) lifts through \(L\subset U\), since the image of \(L\) in \(U/\mathcal Oa=P^2\) is exactly \(P^2(-2J)\). We will construct a section of \(E_a\) with projection \(s^2\) in \(E_a/P=P^2\), still allowing variation in \(S\).

We have
\[
 U^\perp/L=P E L^{-1},\qquad U^\perp/\mathcal Oa=P E_a,\qquad
 U^\perp/U\simeq\theta .
\]
Lift \(s^2:P\to\theta\) to a map \(P\to U^\perp/L\), possible since the kernel for this lifting is \(P L^{-1}\) of positive degree. Choose \(0<C\le J\) with \(\deg C<l/2\), increasing the level if needed. Restrict to \(R=P(-J-C)\) and lift to
\[
                            \eta:R\to U^\perp
\]
using positivity of \(LR^{-1}\). Modulo \(J+C\) this map lands in \(L\), which agrees there with the line of \(a\) since \(J+C\le2J\). We may make it generate that line there and avoid the line of \(a\) at \(D_0\), by varying in the generated \(LR^{-1}\). This uses disjointness and independence of the two lines at \(D_0\).

Modulo \(a\), division by \(J+C\) gives a section \(v\) of \(E_a\) projecting to \(s^2\) up to a nonzero scalar. This section cannot vanish off \(D_0\), nor there by avoidance. Also \(\eta\) is a subbundle inclusion. Apply [polynomial lifting](../jacobians/lifting_bundle_polynomials_by_varying_the_linear_term.md) to
\[
            \xi\in S\ \longmapsto\ (v+\xi)^2\in\operatorname{Sym}^2 E_a,
        \qquad a^\perp\twoheadrightarrow\operatorname{Sym}^2 E_a .
\]
The square term lifts through \(L\). The extension of \(S\) by \(\mathcal Oa\) for the mixed term contains \(R\) via \(2\eta\) and \(R\subset S\). It is saturated by nonvanishing of \(\eta\), and \(0<\deg R<\deg S\).

We obtain an affine family of corrections with lifts \(b\) of \(\omega^2\), \(\omega=v+\xi\). At every point of \(D_0\) the correction varies freely in \(P\), so we can take \(\omega\) nowhere zero as a bundle section. It has simple zeros as an ordinary form. At \(D_0\) it spans \(P\) of order one, and elsewhere the orders of \(E_a\) are \(0,1\). By the flag identities \(a,b\) span the plane of \(\omega\). By the theta pencil theorem scale \(b\) to have \(W(a,b)=\omega^2\).

## The functions

Put \(f=\omega/s^6\). The projection of \(\omega\) gives \(df=s^6\) up to scale. Indeed in the rational frame \(s\) of \(P\) and a separating primitive \(z\) of \(s^6\), the plane \(E_a\) has basis \(dz,z\,dz\) since their Wronskian is \((dz)^3\). Projection onto the second coordinate is constant nonzero in the frame \(s^2\). Thus \(f\) is a fifth power plus a nonzero constant times \(z\). Normalize \(\omega\) and \(b\) accordingly. The poles of \(f\) are exactly \(5D_0\).

The [theta identities](split_symplectic_quotients_and_theta_pencils_in_characteristic_five.md) give \(\omega^3=ar^5+bv_1^5\) with \(r,v_1\) generating \(\theta\). Dividing by \(a^6\) and differentiating gives
\[
 f^3=(r/a)^5+(b/a)(v_1/a)^5,\qquad
 d(b/a)=f^2df,\qquad (v_1/a)^5=3 .
\]
Set \(x=-3b/a,\ y=r/a\). This proves the formulas, including the pole orders by generation. Away from the poles \(dx=-3f^2df\) gives the indices, and at the poles the index is three. The coincidence divisor follows by clearing the denominators at \(D_0\).

## The test and its converse

For a fixed triple of functions satisfying the statement, \(\omega=f\,df\) has simple zeros \(D\). The [second derivative test](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) gives \(u=\lambda/f\), since \((d/\omega)^2u=3\lambda/f^5=2u^5\). At zeros of \(f\) take the primitive \(f^2/2\), and at poles \(u\) vanishes. The constant terms therefore vanish as required. The expansion \(u=u^5(f^2/2)^2\) in the rational chart shows zero discriminant.

Conversely the three functions always give the split theta data. Take \(a^2=df\) in \(\theta=\mathcal O(3D_0)\) and \(b=-ax/3\). Their products are exact since \(x=y^5-f^3\) and \(df,f^3df,f^6df\) are exact. Their Wronskian is \(\omega^2\). The cubic identity gives the indicated second pencil. Thus another solution is equivalent to equality of the two conic systems by the theta theorem and impossibility of dimension two. This is equivalent to \(y\) affine in \(x\), since the fields of ratios must agree and the pole divisors coincide. It gives the actual étale map to \(Y\). Conversely any common cover with Bolza can be refined by a connected component of its étale fibre product with \(Y\). Pull up \(f=v,\ x=y=t\) from \(Y\), with \(D_0\) the inverse image of infinity.

At a pole subtract the terms of a Laurent expansion of \(f\) in orders divisible by five, and take a seventh root of the remainder of order seven. This gives the stated parameter. The polar parts are
\[
       x\sim -3 A^{10}z^{-3},\qquad
       y\sim A^3z^{-3}+3A^2Bz^{-2}+3(A^2C+AB^2)z^{-1},
\]
where \(\sim\) denotes equality modulo regular functions. Thus the coefficient test is exactly proportionality of principal parts. To see directly that failure is possible, prescribe the correction on the first infinitesimal neighbourhood of one pole using the jet assertion there, after making both filtration degrees exceed two. Varying \(\xi\) changes \(f\) by \((\xi/s)^5\) up to a fixed nonzero scale. This lets us keep \(A\ne0\) and choose \(B\ne0\) at that fibre, with avoidance at all remaining poles. The solution space then stays one-dimensional.
